<#
Sanitized template for syncing an exported XPZ into a parallel XML area.
This is not an official workspace command. Review and adapt locally before use.
#>

param(
    [Parameter(Mandatory = $true)]
    [string] $XpzPath,

    [Parameter(Mandatory = $true)]
    [string] $ParallelRoot,

    [string] $ObjectsRoot,

    [string] $KbSourceMetadataPath,

    [string] $IndexPath,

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

$resolvedObjectsRoot = if ($ObjectsRoot) { $ObjectsRoot } else { Join-Path -Path $root.Path -ChildPath "ObjetosDaKbEmXml" }
$resolvedMetadataPath = if ($KbSourceMetadataPath) { $KbSourceMetadataPath } else { Join-Path -Path $root.Path -ChildPath "kb-source-metadata.md" }
$resolvedIndexPath = if ($IndexPath) { $IndexPath } else { Join-Path -Path $root.Path -ChildPath "KbIntelligence\kb-intelligence.sqlite" }

if (-not $Apply) {
    Write-Output "PREVIEW_ONLY"
    Write-Output "Would read XPZ: $($xpz.Path)"
    Write-Output "Would materialize XML objects under: $resolvedObjectsRoot"
    Write-Output "Would update explicit source metadata: $resolvedMetadataPath"
    Write-Output "Would rebuild derived index with:"
    Write-Output "python utilities/genexus_kb_intelligence.py build --input `"$resolvedObjectsRoot`" --input-kind source-root --output-path `"$resolvedIndexPath`" --source-metadata-path `"$resolvedMetadataPath`""
    return
}

throw "Template guard: implement and review the local XPZ materialization step before enabling Apply."
