<#
.SYNOPSIS
    Removes lines containing a specified string from a text file.

.DESCRIPTION
    Reads a text file and removes any line that contains the given string.
    By default matching is case-insensitive. The file is updated in place unless
    -OutputPath is provided.

.PARAMETER Path
    Path to the text file to filter.

.PARAMETER Contains
    String to match. Lines containing this text are removed.

.PARAMETER OutputPath
    Optional path for the filtered output. If omitted, the input file is overwritten.

.PARAMETER CaseSensitive
    When set, matching is case-sensitive.

.EXAMPLE
    .\Remove-LinesContaining.ps1 -Path "C:\data\tags.txt" -Contains "monochrome"

.EXAMPLE
    .\Remove-LinesContaining.ps1 -Path "C:\data\tags.txt" -Contains "monochrome" -OutputPath "C:\data\tags-filtered.txt"
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true, Position = 0)]
    [ValidateNotNullOrEmpty()]
    [string]$Path,

    [Parameter(Mandatory = $true, Position = 1)]
    [ValidateNotNullOrEmpty()]
    [string]$Contains,

    [Parameter(Mandatory = $false)]
    [string]$OutputPath,

    [Parameter(Mandatory = $false)]
    [switch]$CaseSensitive
)

if (-not (Test-Path -LiteralPath $Path -PathType Leaf)) {
    Write-Error "File not found: $Path"
    exit 1
}

$lines = Get-Content -LiteralPath $Path
$originalLineCount = @($lines).Count

$comparison = if ($CaseSensitive) {
    [StringComparison]::Ordinal
} else {
    [StringComparison]::OrdinalIgnoreCase
}

$filteredLines = $lines | Where-Object { $_.IndexOf($Contains, $comparison) -lt 0 }

$keptLineCount = @($filteredLines).Count
$removedLineCount = $originalLineCount - $keptLineCount

$destination = if ($OutputPath) { $OutputPath } else { $Path }

$filteredLines | Set-Content -LiteralPath $destination -Encoding utf8

Write-Host "Done. Kept $keptLineCount line(s), removed $removedLineCount line(s)."
Write-Host "Output: $destination"
