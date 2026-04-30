#requires -version 5.1
<#
.SYNOPSIS
Sanitized local wrapper example for reading kb-source-metadata.md.
#>

[CmdletBinding()]
param(
    [string]$KbRoot
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not $KbRoot) {
    $KbRoot = Split-Path -Parent $PSScriptRoot
}

$metadataPath = Join-Path $KbRoot "kb-source-metadata.md"
if (-not (Test-Path -LiteralPath $metadataPath -PathType Leaf)) {
    throw "kb-source-metadata.md not found: $metadataPath"
}

$lines = [System.IO.File]::ReadAllLines($metadataPath)

function Get-Field {
    param([string]$Name)

    $pattern = '^\s*{0}\s*[:=]\s*(?<value>.+?)\s*$' -f [regex]::Escape($Name)
    foreach ($line in $lines) {
        $match = [regex]::Match($line, $pattern)
        if ($match.Success) {
            return $match.Groups['value'].Value.Trim()
        }
    }

    return $null
}

$lastMaterialization = Get-Field "last_xpz_materialization_run_at"
$kbName = Get-Field "kb_name"
$sourceGuid = Get-Field "source_guid"

if (-not $kbName) {
    $kbName = Get-Field "name"
}

if (-not $sourceGuid) {
    foreach ($line in $lines) {
        $match = [regex]::Match($line, '(?i)\bkb\s*\(guid\)\s*[:|]\s*(?<value>[A-Za-z0-9{}-]+)')
        if ($match.Success) {
            $sourceGuid = $match.Groups['value'].Value.Trim()
            break
        }
    }
}

"last_xpz_materialization_run_at: {0}" -f $(if ($lastMaterialization) { $lastMaterialization } else { "(ausente)" })
"kb_name: {0}" -f $(if ($kbName) { $kbName } else { "(ausente)" })
"source_guid: {0}" -f $(if ($sourceGuid) { $sourceGuid } else { "(ausente)" })
