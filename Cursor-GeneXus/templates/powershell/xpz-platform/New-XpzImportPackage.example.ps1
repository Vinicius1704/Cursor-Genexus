<#
Sanitized package-planning template.
It emits a dry-run delta-only plan with ObjectList, IncludeItems, ExcludeItems, IndexPath and ParallelKbRoot.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string] $XpzPath,

    [string[]] $ObjectList = @(),
    [string[]] $IncludeItems = @(),
    [string[]] $ExcludeItems = @(),
    [string] $IndexPath,
    [string] $ParallelKbRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$blockingReasons = @()
if (-not $ObjectList -or $ObjectList.Count -eq 0) {
    $blockingReasons += "delta-only package requires ObjectList with created or changed objects"
}
if ($IncludeItems.Count -eq 0) {
    $IncludeItems = $ObjectList
}

[ordered]@{
    kind = "xpz-import-package-plan"
    xpzPath = $XpzPath
    packageScope = "delta-only"
    objectList = $ObjectList
    includeItems = $IncludeItems
    excludeItems = $ExcludeItems
    indexPath = $IndexPath
    parallelKbRoot = $ParallelKbRoot
    importKBInformation = $false
    dependencyType = "ReferencesTo"
    referenceType = "Minimal"
    blocked_reason = $blockingReasons
    willExecute = $false
    handoff = "Validate package inventory and GeneXus import externally before claiming runtime success; never include global KB, Version, Environment or full Attributes metadata in the package."
} | ConvertTo-Json -Depth 6
