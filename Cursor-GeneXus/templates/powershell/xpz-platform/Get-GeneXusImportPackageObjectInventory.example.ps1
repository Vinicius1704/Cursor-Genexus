<#
Sanitized inventory template for import packages.
Reads only local XML/package metadata chosen by the operator; do not version raw KB inventories.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string] $PackageRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$items = Get-ChildItem -LiteralPath $PackageRoot -Recurse -File -Filter "*.xml" |
    ForEach-Object {
        [ordered]@{
            file = $_.FullName
            name = $_.BaseName
            type = "unknown"
        }
    }

[ordered]@{
    kind = "geneXus-import-package-object-inventory"
    packageRoot = $PackageRoot
    items = @($items)
    note = "Summarize only; keep raw package inventory out of versioned memory."
} | ConvertTo-Json -Depth 6
