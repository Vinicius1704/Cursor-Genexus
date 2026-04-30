#requires -version 5.1
<#
.SYNOPSIS
Sanitized local wrapper example for package collision checks.
#>

[CmdletBinding()]
param(
    [string]$PackageDirectory,

    [Parameter(Mandatory = $true)]
    [string]$FrontPrefix,

    [Parameter(Mandatory = $true)]
    [ValidatePattern('^\d{2}$')]
    [string]$Round,

    [string]$SharedSkillsRoot = "C:\CAMINHO\PARA\GeneXus-XPZ-Skills"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not $PackageDirectory) {
    $PackageDirectory = Join-Path (Split-Path -Parent $PSScriptRoot) "PacotesGeradosParaImportacaoNaKbNoGenexus"
}

$enginePath = Join-Path $SharedSkillsRoot "scripts\Test-XpzPackageCollision.ps1"
if (-not (Test-Path -LiteralPath $enginePath -PathType Leaf)) {
    throw "Shared package collision engine not found: $enginePath"
}

& $enginePath -PackageDirectory $PackageDirectory -FrontPrefix $FrontPrefix -Round $Round
