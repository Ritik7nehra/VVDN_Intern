#Requires -Version 5.1
<#
.SYNOPSIS
    Pre-checks a batch of scanned documents against the intake rules before upload.

.DESCRIPTION
    Validates each file in a batch folder against business rules BRL-04 to BRL-08:
      - filename convention  {EmployeeID}_{DocType}_{YYYYMMDD}_{Seq}.pdf   (BRL-07)
      - extension is pdf/tif/tiff, file size within limit                  (BRL-06)
      - a metadata row exists for the file                                 (BRL-04)
      - employee ID exists in the employee master                          (FR-07)
      - document type is in the controlled list                            (BRL-05)
      - DPI and quality score meet the minimum                             (BRL-06)
      - possible duplicate by employee/type/date or by identical content   (BRL-08)
    Writes a CSV report and prints a summary. With -QuarantinePath, failing files are
    moved there (supports -WhatIf / -Confirm).

.PARAMETER BatchPath          Folder containing the scanned files.
.PARAMETER MetadataCsv        CSV with columns FileName, EmployeeID, DocType, ReceivedDate, DPI, QualityScore.
.PARAMETER EmployeeMasterCsv  CSV with a column EmployeeID.
.PARAMETER DocTypeCsv         CSV with a column DocTypeCode (see standards\document-types.csv).
.PARAMETER ReportPath         Output CSV path.
.PARAMETER QuarantinePath     Optional folder to move failing files into.

.EXAMPLE
    .\Test-ScanBatch.ps1 -BatchPath ..\sample-batch\incoming -MetadataCsv ..\sample-batch\metadata.csv `
        -EmployeeMasterCsv ..\sample-batch\employee-master.csv -DocTypeCsv ..\standards\document-types.csv

.EXAMPLE
    .\Test-ScanBatch.ps1 -BatchPath .\incoming -MetadataCsv .\metadata.csv -EmployeeMasterCsv .\emp.csv `
        -DocTypeCsv .\types.csv -QuarantinePath .\quarantine -WhatIf
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [Parameter(Mandatory)][ValidateScript({ Test-Path $_ -PathType Container })][string]$BatchPath,
    [Parameter(Mandatory)][ValidateScript({ Test-Path $_ -PathType Leaf })][string]$MetadataCsv,
    [Parameter(Mandatory)][ValidateScript({ Test-Path $_ -PathType Leaf })][string]$EmployeeMasterCsv,
    [Parameter(Mandatory)][ValidateScript({ Test-Path $_ -PathType Leaf })][string]$DocTypeCsv,
    [string]$ReportPath = (Join-Path (Get-Location) 'scan-validation-report.csv'),
    [string]$QuarantinePath,
    [int]$MinDpi = 300,
    [int]$MinQuality = 70,
    [int]$MaxSizeMB = 25
)

$allowedExtensions = @('.pdf', '.tif', '.tiff')
$namePattern = '^(?<emp>E\d{6})_(?<type>[A-Z0-9]+)_(?<date>\d{8})_(?<seq>\d{2})\.(?<ext>[A-Za-z0-9]+)$'

$metadata  = @{}
Import-Csv -Path $MetadataCsv | ForEach-Object { $metadata[$_.FileName] = $_ }
$employees = @{}
Import-Csv -Path $EmployeeMasterCsv | ForEach-Object { $employees[$_.EmployeeID] = $true }
$docTypes  = @{}
Import-Csv -Path $DocTypeCsv | ForEach-Object { $docTypes[$_.DocTypeCode] = $true }

$seenKeys   = @{}   # employee|type|date  -> first file seen
$seenHashes = @{}   # sha256              -> first file seen
$results    = New-Object System.Collections.Generic.List[object]

$files = Get-ChildItem -Path $BatchPath -File | Sort-Object Name
foreach ($file in $files) {
    $reasons = New-Object System.Collections.Generic.List[string]

    # --- filename convention (BRL-07)
    $m = [regex]::Match($file.Name, $namePattern)
    if (-not $m.Success) { $reasons.Add('INVALID_FILENAME') }

    # --- extension and size (BRL-06)
    if ($allowedExtensions -notcontains $file.Extension.ToLower()) { $reasons.Add('INVALID_EXTENSION') }
    if (($file.Length / 1MB) -gt $MaxSizeMB) { $reasons.Add('FILE_TOO_LARGE') }

    # --- metadata row (BRL-04)
    $row = $metadata[$file.Name]
    if ($null -eq $row) {
        $reasons.Add('MISSING_METADATA')
    }
    else {
        if ([string]::IsNullOrWhiteSpace($row.EmployeeID) -or [string]::IsNullOrWhiteSpace($row.DocType) -or [string]::IsNullOrWhiteSpace($row.ReceivedDate)) {
            $reasons.Add('MISSING_METADATA')
        }
        else {
            if (-not $employees.ContainsKey($row.EmployeeID)) { $reasons.Add('UNKNOWN_EMPLOYEE') }
            if (-not $docTypes.ContainsKey($row.DocType))     { $reasons.Add('INVALID_DOCTYPE') }
        }
        # --- scan quality (BRL-06)
        $dpi = 0; $quality = 0
        if (-not [int]::TryParse($row.DPI, [ref]$dpi) -or $dpi -lt $MinDpi) { $reasons.Add('LOW_QUALITY') }
        elseif (-not [int]::TryParse($row.QualityScore, [ref]$quality) -or $quality -lt $MinQuality) { $reasons.Add('LOW_QUALITY') }
    }

    # --- duplicates (BRL-08): first file seen is kept, later ones are flagged
    $keySource = if ($m.Success) { '{0}|{1}|{2}' -f $m.Groups['emp'].Value, $m.Groups['type'].Value, $m.Groups['date'].Value } else { $null }
    if ($keySource) {
        if ($seenKeys.ContainsKey($keySource)) { $reasons.Add('POSSIBLE_DUPLICATE') } else { $seenKeys[$keySource] = $file.Name }
    }
    $hash = (Get-FileHash -Path $file.FullName -Algorithm SHA256).Hash
    if ($seenHashes.ContainsKey($hash)) {
        if (-not $reasons.Contains('POSSIBLE_DUPLICATE')) { $reasons.Add('POSSIBLE_DUPLICATE') }
    }
    else { $seenHashes[$hash] = $file.Name }

    $results.Add([pscustomobject]@{
        FileName = $file.Name
        SizeKB   = [math]::Round($file.Length / 1KB, 1)
        Result   = if ($reasons.Count -eq 0) { 'PASS' } else { 'FAIL' }
        Reasons  = ($reasons -join ';')
        Sha256   = $hash
    })
}

$results | Export-Csv -Path $ReportPath -NoTypeInformation -Encoding UTF8

$failed = @($results | Where-Object Result -eq 'FAIL')
$passed = @($results | Where-Object Result -eq 'PASS')
Write-Host ('Checked {0} file(s): {1} PASS, {2} FAIL' -f $results.Count, $passed.Count, $failed.Count)
if ($results.Count -gt 0) {
    Write-Host ('First-pass yield: {0:P1}' -f ($passed.Count / $results.Count))
}
$failed | Group-Object { ($_.Reasons -split ';')[0] } | Sort-Object Count -Descending |
    ForEach-Object { Write-Host ('  {0,-20} {1}' -f $_.Name, $_.Count) }
Write-Host "Report written to $ReportPath"

# --- optional quarantine
if ($QuarantinePath -and $failed.Count -gt 0) {
    if (-not (Test-Path $QuarantinePath)) { New-Item -ItemType Directory -Path $QuarantinePath -WhatIf:$false | Out-Null }
    foreach ($f in $failed) {
        $source = Join-Path $BatchPath $f.FileName
        if ($PSCmdlet.ShouldProcess($source, "Move to $QuarantinePath")) {
            Move-Item -Path $source -Destination $QuarantinePath
        }
    }
}

if ($failed.Count -gt 0) { exit 1 } else { exit 0 }
