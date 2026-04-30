#requires -version 5.1
<#
.SYNOPSIS
Sanitized local wrapper example for consolidated setup audit.
#>

[CmdletBinding()]
param(
    [string]$KbRoot,

    [string]$GateWrapperPath,

    [string]$MetadataWrapperTestPath,

    [string]$SourceSanityWrapperPath,

    [string]$PackageCollisionWrapperPath,

    [string]$SharedSkillsRoot = "C:\CAMINHO\PARA\GeneXus-XPZ-Skills"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not $KbRoot) {
    $KbRoot = Split-Path -Parent $PSScriptRoot
}

if (-not $GateWrapperPath) {
    $GateWrapperPath = Join-Path $PSScriptRoot "Test-KbGate.ps1"
}

if (-not $MetadataWrapperTestPath) {
    $MetadataWrapperTestPath = Join-Path $PSScriptRoot "Test-KbMetadataWrapper.ps1"
}

if (-not $SourceSanityWrapperPath) {
    $candidate = Join-Path $PSScriptRoot "Test-KbSourceSanity.ps1"
    if (Test-Path -LiteralPath $candidate -PathType Leaf) {
        $SourceSanityWrapperPath = $candidate
    }
}

if (-not $PackageCollisionWrapperPath) {
    $candidate = Join-Path $PSScriptRoot "Test-KbPackageCollision.ps1"
    if (Test-Path -LiteralPath $candidate -PathType Leaf) {
        $PackageCollisionWrapperPath = $candidate
    }
}

$enginePath = Join-Path $SharedSkillsRoot "scripts\Test-XpzSetupAudit.ps1"
if (-not (Test-Path -LiteralPath $enginePath -PathType Leaf)) {
    throw "Shared setup audit engine not found: $enginePath"
}

& $enginePath `
    -KbRoot $KbRoot `
    -GateWrapperPath $GateWrapperPath `
    -MetadataWrapperTestPath $MetadataWrapperTestPath `
    -SourceSanityWrapperPath $SourceSanityWrapperPath `
    -PackageCollisionWrapperPath $PackageCollisionWrapperPath
