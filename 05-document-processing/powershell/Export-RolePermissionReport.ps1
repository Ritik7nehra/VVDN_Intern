#Requires -Version 5.1
<#
.SYNOPSIS
    Produces an HTML access-review report from the roles-and-permissions matrix and flags rule breaches.

.DESCRIPTION
    Reads roles-permissions.csv (first column Object, then one column per role) and checks the design rules:
      R1  Only the Platform Administrator (PADM) may hold X (configure) or D (delete).
      R2  Only HRS, HRL and AUD may read 'Restricted HR document' (BRL-09).
      R3  No role may both create and approve on 'Requisition' (BRL-02).
      R4  Nobody except PADM may update 'Audit log'.
    Writes a colour-coded HTML matrix plus a findings table, and returns the findings as objects.

.EXAMPLE
    .\Export-RolePermissionReport.ps1 -MatrixCsv ..\..\03-low-code-platform\roles-permissions.csv -OutputPath .\access-review.html
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateScript({ Test-Path $_ -PathType Leaf })][string]$MatrixCsv,
    [string]$OutputPath = (Join-Path (Get-Location) 'access-review.html')
)

$matrix  = Import-Csv -Path $MatrixCsv
$roles   = ($matrix[0].PSObject.Properties.Name | Where-Object { $_ -ne 'Object' })
$findings = New-Object System.Collections.Generic.List[object]

function Add-Finding($rule, $role, $object, $detail) {
    $findings.Add([pscustomobject]@{ Rule = $rule; Role = $role; Object = $object; Detail = $detail })
}

foreach ($row in $matrix) {
    foreach ($role in $roles) {
        $perm = $row.$role
        if ($role -ne 'PADM' -and ($perm -match 'X' -or $perm -match 'D')) {
            Add-Finding 'R1' $role $row.Object "Holds '$perm' (configure/delete reserved for PADM)"
        }
        if ($row.Object -eq 'Restricted HR document' -and $perm -match 'R' -and @('HRS', 'HRL', 'AUD') -notcontains $role) {
            Add-Finding 'R2' $role $row.Object "Can read restricted documents ('$perm')"
        }
        if ($row.Object -eq 'Requisition' -and $perm -match 'C' -and $perm -match 'A') {
            Add-Finding 'R3' $role $row.Object "Can create and approve ('$perm')"
        }
        if ($row.Object -eq 'Audit log' -and $role -ne 'PADM' -and $perm -match '[CUD]') {
            Add-Finding 'R4' $role $row.Object "Can modify audit log ('$perm')"
        }
    }
}

# --- HTML
$cell = {
    param($p)
    if ($p -eq '-') { 'none' } elseif ($p -match '[CUDX]') { 'write' } else { 'read' }
}
$sb = New-Object System.Text.StringBuilder
[void]$sb.AppendLine('<!DOCTYPE html><html><head><meta charset="utf-8"><title>Access review</title><style>')
[void]$sb.AppendLine('body{font-family:Segoe UI,Arial,sans-serif;margin:24px;color:#0B2545}table{border-collapse:collapse;margin-bottom:24px}')
[void]$sb.AppendLine('th,td{border:1px solid #cbd2dc;padding:6px 10px;text-align:center}th{background:#0B2545;color:#fff}td:first-child{text-align:left;font-weight:600}')
[void]$sb.AppendLine('.none{color:#aab2c0}.read{background:#E6F6F4}.write{background:#FFF4DE}.bad{background:#FDECEC;color:#D1495B;font-weight:600}</style></head><body>')
[void]$sb.AppendLine(('<h1>Access review</h1><p>Generated {0:yyyy-MM-dd HH:mm} from {1}</p>' -f (Get-Date), [System.Net.WebUtility]::HtmlEncode((Split-Path $MatrixCsv -Leaf))))
[void]$sb.AppendLine('<h2>Permission matrix</h2><table><tr><th>Object</th>' + (($roles | ForEach-Object { "<th>$_</th>" }) -join '') + '</tr>')
foreach ($row in $matrix) {
    [void]$sb.Append('<tr><td>' + [System.Net.WebUtility]::HtmlEncode($row.Object) + '</td>')
    foreach ($role in $roles) {
        $p = $row.$role
        [void]$sb.Append(('<td class="{0}">{1}</td>' -f (& $cell $p), [System.Net.WebUtility]::HtmlEncode($p)))
    }
    [void]$sb.AppendLine('</tr>')
}
[void]$sb.AppendLine('</table>')
if ($findings.Count -eq 0) {
    [void]$sb.AppendLine('<h2>Findings</h2><p>No rule breaches found.</p>')
}
else {
    [void]$sb.AppendLine('<h2>Findings</h2><table><tr><th>Rule</th><th>Role</th><th>Object</th><th>Detail</th></tr>')
    foreach ($f in $findings) {
        [void]$sb.AppendLine(('<tr class="bad"><td>{0}</td><td>{1}</td><td>{2}</td><td>{3}</td></tr>' -f $f.Rule, $f.Role, [System.Net.WebUtility]::HtmlEncode($f.Object), [System.Net.WebUtility]::HtmlEncode($f.Detail)))
    }
    [void]$sb.AppendLine('</table>')
}
[void]$sb.AppendLine('</body></html>')
Set-Content -Path $OutputPath -Value $sb.ToString() -Encoding UTF8

Write-Host ('Report written to {0} ({1} finding(s))' -f $OutputPath, $findings.Count)
$findings
