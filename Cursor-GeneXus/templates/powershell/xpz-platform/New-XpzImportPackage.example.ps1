<#
Sanitized package-planning template.
It emits a dry-run plan with ObjectList, IncludeItems, ExcludeItems, IndexPath and ParallelKbRoot.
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

[ordered]@{
    kind = "xpz-import-package-plan"
    xpzPath = $XpzPath
    objectList = $ObjectList
    includeItems = $IncludeItems
    excludeItems = $ExcludeItems
    indexPath = $IndexPath
    parallelKbRoot = $ParallelKbRoot
    willExecute = $false
    handoff = "Validate package inventory and GeneXus import externally before claiming runtime success."
} | ConvertTo-Json -Depth 6
