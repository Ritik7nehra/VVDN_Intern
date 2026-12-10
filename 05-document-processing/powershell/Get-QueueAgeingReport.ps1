#Requires -Version 5.1
<#
.SYNOPSIS
    Summarises open and quarantined documents by queue and age band (feeds KPI-03).

.DESCRIPTION
    Reads FactDocument.csv (see 04-power-bi\data), keeps items with Status 'Open' or 'Quarantined', computes age
    in days at -AsOfDate (default: latest ReceivedDate in the file) and counts items per Queue in the bands
    0-1, 2-3 and 4+ days. Writes a CSV and prints the table.

.EXAMPLE
    .\Get-QueueAgeingReport.ps1 -DocumentCsv ..\..\04-power-bi\data\FactDocument.csv
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory)][ValidateScript({ Test-Path $_ -PathType Leaf })][string]$DocumentCsv,
    [datetime]$AsOfDate,
    [string]$OutputPath = (Join-Path (Get-Location) 'queue-ageing.csv')
)

$docs = Import-Csv -Path $DocumentCsv
if (-not $PSBoundParameters.ContainsKey('AsOfDate')) {
    $AsOfDate = ($docs | ForEach-Object { [datetime]::ParseExact($_.ReceivedDate, 'yyyy-MM-dd', [Globalization.CultureInfo]::InvariantCulture) } | Measure-Object -Maximum).Maximum
}

$open = $docs | Where-Object { $_.Status -in 'Open', 'Quarantined' } | ForEach-Object {
    $age = ($AsOfDate - [datetime]::ParseExact($_.ReceivedDate, 'yyyy-MM-dd', [Globalization.CultureInfo]::InvariantCulture)).Days
    [pscustomobject]@{
        Queue = $_.Queue
        Age   = $age
        Band  = if ($age -le 1) { '0-1 days' } elseif ($age -le 3) { '2-3 days' } else { '4+ days' }
    }
}

$report = $open | Group-Object Queue | ForEach-Object {
    $g = $_.Group
    [pscustomobject]@{
        Queue      = $_.Name
        '0-1 days' = @($g | Where-Object Band -eq '0-1 days').Count
        '2-3 days' = @($g | Where-Object Band -eq '2-3 days').Count
        '4+ days'  = @($g | Where-Object Band -eq '4+ days').Count
        Total      = $g.Count
    }
} | Sort-Object Total -Descending

$report | Export-Csv -Path $OutputPath -NoTypeInformation -Encoding UTF8
Write-Host ("Open items as of {0:yyyy-MM-dd}: {1}" -f $AsOfDate, @($open).Count)
$report | Format-Table -AutoSize
Write-Host "Report written to $OutputPath"
