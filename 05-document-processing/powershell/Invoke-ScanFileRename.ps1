#Requires -Version 5.1
<#
.SYNOPSIS
    Renames raw scanner output to the standard naming convention (BRL-07).

.DESCRIPTION
    Reads a mapping CSV (SourceFile, EmployeeID, DocType, ReceivedDate as yyyy-MM-dd) and renames each
    file to {EmployeeID}_{DocType}_{YYYYMMDD}_{Seq}.{ext}. Seq increments when the same employee/type/date
    already exists. Never overwrites. Supports -WhatIf and writes an audit log CSV of every rename.

.EXAMPLE
    .\Invoke-ScanFileRename.ps1 -FolderPath .\raw -MappingCsv .\mapping.csv -WhatIf
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [Parameter(Mandatory)][ValidateScript({ Test-Path $_ -PathType Container })][string]$FolderPath,
    [Parameter(Mandatory)][ValidateScript({ Test-Path $_ -PathType Leaf })][string]$MappingCsv,
    [string]$LogPath = (Join-Path (Get-Location) 'rename-log.csv')
)

$log = New-Object System.Collections.Generic.List[object]
$counters = @{}

foreach ($row in Import-Csv -Path $MappingCsv) {
    $source = Join-Path $FolderPath $row.SourceFile
    if (-not (Test-Path $source -PathType Leaf)) {
        $log.Add([pscustomobject]@{ Source = $row.SourceFile; Target = ''; Status = 'SKIPPED: source not found' })
        continue
    }
    $parsedDate = [datetime]::MinValue
    if (-not [datetime]::TryParseExact($row.ReceivedDate, 'yyyy-MM-dd', [Globalization.CultureInfo]::InvariantCulture, 'None', [ref]$parsedDate)) {
        $log.Add([pscustomobject]@{ Source = $row.SourceFile; Target = ''; Status = 'SKIPPED: invalid ReceivedDate' })
        continue
    }
    $ext  = [IO.Path]::GetExtension($source).ToLower()
    $stem = '{0}_{1}_{2}' -f $row.EmployeeID.Trim(), $row.DocType.Trim().ToUpper(), $parsedDate.ToString('yyyyMMdd')
    if (-not $counters.ContainsKey($stem)) { $counters[$stem] = 0 }

    do {
        $counters[$stem]++
        $target = '{0}_{1:D2}{2}' -f $stem, $counters[$stem], $ext
    } while (Test-Path (Join-Path $FolderPath $target))

    if ($PSCmdlet.ShouldProcess($row.SourceFile, "Rename to $target")) {
        Rename-Item -Path $source -NewName $target
        $status = 'RENAMED'
    }
    else { $status = 'WHATIF' }
    $log.Add([pscustomobject]@{ Source = $row.SourceFile; Target = $target; Status = $status })
}

$log | Export-Csv -Path $LogPath -NoTypeInformation -Encoding UTF8
$log | Format-Table -AutoSize
Write-Host "Log written to $LogPath"
