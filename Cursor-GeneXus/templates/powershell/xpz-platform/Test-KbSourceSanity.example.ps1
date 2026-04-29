<#
.SYNOPSIS
Sanitized local wrapper for Source sanity checks in a parallel KB folder.

.DESCRIPTION
Runs a shared Source sanity script over one XML file or over all XML files in
a front folder. This is an operational template only; keep real paths in the
local environment, not in the versioned workspace.

.PARAMETER InputPath
XML file or folder containing candidate XML files.

.PARAMETER SharedSkillsRoot
Folder that contains the shared GeneXus XPZ skills scripts.
#>

param(
    [Parameter(Mandatory = $true)]
    [string]$InputPath,

    [Parameter(Mandatory = $true)]
    [string]$SharedSkillsRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$enginePath = Join-Path $SharedSkillsRoot "scripts\Test-GeneXusSourceSanity.ps1"
if (-not (Test-Path -LiteralPath $enginePath -PathType Leaf)) {
    throw "Source sanity engine not found: $enginePath"
}

$resolvedInput = Resolve-Path -LiteralPath $InputPath
$targetPath = $resolvedInput.Path

if (Test-Path -LiteralPath $targetPath -PathType Leaf) {
    $files = @($targetPath)
} elseif (Test-Path -LiteralPath $targetPath -PathType Container) {
    $files = @(Get-ChildItem -LiteralPath $targetPath -Filter *.xml -File | Select-Object -ExpandProperty FullName)
} else {
    throw "InputPath is neither file nor folder: $targetPath"
}

if ($files.Count -eq 0) {
    throw "No XML files found: $targetPath"
}

$results = @()
foreach ($file in $files) {
    $json = & $enginePath -InputPath $file -AsJson
    $results += ($json | ConvertFrom-Json)
}

$hasXmlError = @($results | Where-Object { -not $_.xmlWellFormed }).Count -gt 0
$hasFail = @($results | Where-Object { $_.sourceSanityStatus -eq "fail" }).Count -gt 0
$hasWarn = @($results | Where-Object { $_.sourceSanityStatus -eq "warn" }).Count -gt 0

$summary = [pscustomobject]@{
    inputPath          = $targetPath
    fileCount          = $files.Count
    xmlWellFormed      = (-not $hasXmlError)
    sourceSanityStatus = if ($hasFail) { "fail" } elseif ($hasWarn) { "warn" } else { "pass" }
    probablyImportable = (-not $hasXmlError) -and (-not $hasFail)
    results            = $results
}

$summary | ConvertTo-Json -Depth 8

if ($hasXmlError -or $hasFail) {
    exit 1
}
