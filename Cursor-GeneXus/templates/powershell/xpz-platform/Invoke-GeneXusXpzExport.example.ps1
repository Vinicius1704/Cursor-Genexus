<#
Sanitized template for planning a GeneXus XPZ export through MSBuild.
This is not an official workspace command and does not execute MSBuild.
#>

param(
    [Parameter(Mandatory = $true)]
    [string] $KbPath,

    [Parameter(Mandatory = $true)]
    [string] $XpzPath,

    [Parameter(Mandatory = $true)]
    [string] $WorkingDirectory,

    [string] $GeneXusDir,

    [string] $MsBuildPath,

    [Parameter(Mandatory = $true)]
    [string] $ObjectList,

    [switch] $Execute
)

$kb = Resolve-Path -LiteralPath $KbPath -ErrorAction SilentlyContinue
if (-not $kb) {
    throw "KbPath not found."
}

$work = Resolve-Path -LiteralPath $WorkingDirectory -ErrorAction SilentlyContinue
if (-not $work) {
    throw "WorkingDirectory not found."
}

if ($work.Path.StartsWith("C:\Program Files (x86)", [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "WorkingDirectory must not be under Program Files (x86)."
}

if ([string]::IsNullOrWhiteSpace($ObjectList)) {
    throw "Delta-only export preview requires ObjectList with the created or changed objects."
}

Write-Output "PREVIEW_ONLY"
Write-Output "Would open KB: $($kb.Path)"
Write-Output "Would write XPZ: $XpzPath"
Write-Output "Would use WorkingDirectory: $($work.Path)"
Write-Output "Would use GeneXusDir: $GeneXusDir"
Write-Output "Would use MsBuildPath: $MsBuildPath"
Write-Output "Would export ObjectList: $ObjectList"
Write-Output "Would use DependencyType=ReferencesTo"
Write-Output "Would use ReferenceType=Minimal"
Write-Output "Would use ExportKBInfo=false"
Write-Output "Broad KB export is outside this template."

if ($Execute) {
    throw "Template guard: review, add JSON logging, backup policy, and explicit MSBuild task support checks before enabling execution."
}
