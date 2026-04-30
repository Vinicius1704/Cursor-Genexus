#requires -version 5.1
<#
.SYNOPSIS
Sanitized local wrapper example for metadata wrapper validation.
#>

[CmdletBinding()]
param(
    [string]$KbRoot,

    [string]$MetadataWrapperPath,

    [string]$SharedSkillsRoot = "C:\CAMINHO\PARA\GeneXus-XPZ-Skills"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not $KbRoot) {
    $KbRoot = Split-Path -Parent $PSScriptRoot
}

if (-not $MetadataWrapperPath) {
    $MetadataWrapperPath = Join-Path $PSScriptRoot "Get-KbMetadata.ps1"
}

$enginePath = Join-Path $SharedSkillsRoot "scripts\Test-XpzKbMetadataWrapper.ps1"
if (-not (Test-Path -LiteralPath $enginePath -PathType Leaf)) {
    throw "Shared metadata wrapper engine not found: $enginePath"
}

& $enginePath -KbRoot $KbRoot -MetadataWrapperPath $MetadataWrapperPath
