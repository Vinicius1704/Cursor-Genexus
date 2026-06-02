<#
Sanitized surgical XML edit template.
It plans a bounded edit and leaves real mutation to a reviewed local implementation.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string] $XmlPath,

    [Parameter(Mandatory = $true)]
    [string] $TargetXPath,

    [Parameter(Mandatory = $true)]
    [string] $ReplacementSummary
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

[ordered]@{
    kind = "geneXus-xml-surgical-edit-plan"
    xmlPath = $XmlPath
    targetXPath = $TargetXPath
    replacementSummary = $ReplacementSummary
    willMutate = $false
    requiredChecks = @("parse XML before edit", "minimal target scope", "diff after edit", "external GeneXus validation")
} | ConvertTo-Json -Depth 5
