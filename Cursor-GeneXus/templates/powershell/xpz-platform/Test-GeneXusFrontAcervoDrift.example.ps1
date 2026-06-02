<#
Sanitized drift template for comparing front package files with a local acervo snapshot.
It is a dry-run helper and does not copy or delete files.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string] $FrontRoot,

    [Parameter(Mandatory = $true)]
    [string] $AcervoRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$frontFiles = Get-ChildItem -LiteralPath $FrontRoot -Recurse -File | Select-Object -ExpandProperty FullName
$acervoFiles = Get-ChildItem -LiteralPath $AcervoRoot -Recurse -File | Select-Object -ExpandProperty FullName

[ordered]@{
    kind = "geneXus-front-acervo-drift"
    frontRoot = $FrontRoot
    acervoRoot = $AcervoRoot
    frontFileCount = @($frontFiles).Count
    acervoFileCount = @($acervoFiles).Count
    willMutate = $false
} | ConvertTo-Json -Depth 4
