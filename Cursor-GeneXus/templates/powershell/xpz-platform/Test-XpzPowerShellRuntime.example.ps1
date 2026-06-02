<#
Sanitized template for checking the PowerShell runtime expected by XPZ gates.
Requires pwsh 7.4+; Windows PowerShell 5.1 is not a valid runtime for this surface.
#>

[CmdletBinding()]
param(
    [version] $MinimumVersion = [version] "7.4"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

$pwsh = Get-Command pwsh -ErrorAction SilentlyContinue
if ($null -eq $pwsh) {
    Write-Output "BLOCK: pwsh was not found on PATH."
    exit 1
}

$versionText = (& $pwsh.Source -NoProfile -Command '$PSVersionTable.PSVersion.ToString()')
$actualVersion = [version] $versionText
if ($actualVersion -lt $MinimumVersion) {
    Write-Output "BLOCK: pwsh $MinimumVersion or newer is required; found $actualVersion."
    exit 1
}

Write-Output "POWERSHELL_RUNTIME_OK: pwsh $actualVersion"
exit 0
