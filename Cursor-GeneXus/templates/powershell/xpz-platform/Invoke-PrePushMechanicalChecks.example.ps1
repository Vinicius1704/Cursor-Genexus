<#
Sanitized pre-push checklist template for XPZ platform work.
This template records mechanical checks only; it does not produce the semantic verdict.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string] $WorkspaceRoot,

    [string] $ReportPath = "artifacts/temporary/pre-push-mechanical.json"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$checks = @(
    @{ name = "pwsh-runtime"; command = "pwsh -NoProfile -Command `$PSVersionTable.PSVersion" },
    @{ name = "workspace-contracts"; command = "python utilities/workspace_contracts.py" },
    @{ name = "unit-tests"; command = "python -m unittest discover -s tests" }
)

$payload = [ordered]@{
    kind = "pre-push-mechanical-checks"
    workspaceRoot = $WorkspaceRoot
    reportPath = $ReportPath
    checks = $checks
    semanticVerdictRequired = $true
    note = "Do not auto-edit files from this report alone; review and write VEREDICTO separately."
}

$payload | ConvertTo-Json -Depth 6
