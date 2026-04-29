<#
Sanitized template for syncing an exported XPZ into a parallel XML area.
This is not an official workspace command yet. Review and adapt locally before use.
#>

param(
    [Parameter(Mandatory = $true)]
    [string] $XpzPath,

    [Parameter(Mandatory = $true)]
    [string] $ParallelRoot,

    [Parameter(Mandatory = $true)]
    [string] $OutputXmlPath,

    [switch] $Apply
)

$xpz = Resolve-Path -LiteralPath $XpzPath -ErrorAction SilentlyContinue
if (-not $xpz) {
    throw "XPZ path not found."
}

$root = Resolve-Path -LiteralPath $ParallelRoot -ErrorAction SilentlyContinue
if (-not $root) {
    throw "Parallel root not found."
}

if (-not $Apply) {
    Write-Output "PREVIEW_ONLY"
    Write-Output "Would read XPZ: $($xpz.Path)"
    Write-Output "Would write XML: $OutputXmlPath"
    return
}

throw "Template guard: implement the local extraction/sync step before enabling Apply."
