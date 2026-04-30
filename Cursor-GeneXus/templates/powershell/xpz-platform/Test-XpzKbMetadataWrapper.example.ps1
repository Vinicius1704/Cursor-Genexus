#requires -version 5.1
<#
.SYNOPSIS
Shared sanitized engine for validating a local Get-*KbMetadata.ps1 wrapper.

.DESCRIPTION
Compares the fields exposed by a local metadata wrapper with values present in
kb-source-metadata.md. The script is intentionally conservative: it reports
PENDENTE_DE_DADOS when metadata is genuinely absent and BLOCK when the local
wrapper misses values that exist in documented metadata.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$KbRoot,

    [Parameter(Mandatory = $true)]
    [string]$MetadataWrapperPath
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

function Get-FieldFromLines {
    param(
        [string[]]$Lines,
        [string]$FieldName
    )

    $pattern = '^\s*{0}\s*[:=]\s*(?<value>.+?)\s*$' -f [regex]::Escape($FieldName)
    foreach ($line in $Lines) {
        $match = [regex]::Match($line, $pattern)
        if ($match.Success) {
            return $match.Groups['value'].Value.Trim()
        }
    }

    return $null
}

function Normalize-FieldValue {
    param([AllowNull()][string]$Value)

    if ($null -eq $Value) {
        return $null
    }

    $trimmed = $Value.Trim()
    if ($trimmed.Length -eq 0 -or $trimmed -eq "(ausente)") {
        return $null
    }

    return $trimmed
}

function Convert-WrapperOutput {
    param([string[]]$Lines)

    $result = @{}
    foreach ($line in $Lines) {
        $match = [regex]::Match($line, '^\s*(?<key>[A-Za-z0-9_.-]+)\s*[:=]\s*(?<value>.*?)\s*$')
        if ($match.Success) {
            $result[$match.Groups['key'].Value] = Normalize-FieldValue $match.Groups['value'].Value
        }
    }

    return $result
}

$metadataPath = Join-Path $KbRoot "kb-source-metadata.md"
if (-not (Test-Path -LiteralPath $metadataPath -PathType Leaf)) {
    throw "BLOCK: kb-source-metadata.md nao encontrado: $metadataPath"
}

if (-not (Test-Path -LiteralPath $MetadataWrapperPath -PathType Leaf)) {
    throw "BLOCK: wrapper ausente: $MetadataWrapperPath"
}

$metadataLines = [System.IO.File]::ReadAllLines($metadataPath)
$expectedMaterialization = Normalize-FieldValue (Get-FieldFromLines -Lines $metadataLines -FieldName "last_xpz_materialization_run_at")
$expectedKbName = Normalize-FieldValue (Get-FieldFromLines -Lines $metadataLines -FieldName "kb_name")
$expectedSourceGuid = Normalize-FieldValue (Get-FieldFromLines -Lines $metadataLines -FieldName "source_guid")

if (-not $expectedKbName) {
    $expectedKbName = Normalize-FieldValue (Get-FieldFromLines -Lines $metadataLines -FieldName "name")
}

if (-not $expectedSourceGuid) {
    foreach ($line in $metadataLines) {
        $match = [regex]::Match($line, '(?i)\bkb\s*\(guid\)\s*[:|]\s*(?<value>[A-Za-z0-9{}-]+)')
        if ($match.Success) {
            $expectedSourceGuid = Normalize-FieldValue $match.Groups['value'].Value
            break
        }
    }
}

$wrapperOutput = & $MetadataWrapperPath 2>&1
if (-not $?) {
    $text = (($wrapperOutput | ForEach-Object { $_.ToString() }) -join [Environment]::NewLine).Trim()
    throw "BLOCK: metadata wrapper falhou: $text"
}

$wrapperFields = Convert-WrapperOutput -Lines @($wrapperOutput | ForEach-Object { $_.ToString() })

$checks = @(
    @{ name = "last_xpz_materialization_run_at"; expected = $expectedMaterialization },
    @{ name = "kb_name"; expected = $expectedKbName },
    @{ name = "source_guid"; expected = $expectedSourceGuid }
)

$pending = New-Object System.Collections.Generic.List[string]
$blocked = New-Object System.Collections.Generic.List[string]

foreach ($check in $checks) {
    $expected = Normalize-FieldValue $check.expected
    $actual = $null
    if ($wrapperFields.ContainsKey($check.name)) {
        $actual = Normalize-FieldValue $wrapperFields[$check.name]
    }

    if (-not $expected) {
        $pending.Add($check.name) | Out-Null
    } elseif (-not $actual) {
        $blocked.Add($check.name) | Out-Null
    } elseif ($actual -ne $expected) {
        $blocked.Add($check.name) | Out-Null
    }
}

if ($blocked.Count -gt 0) {
    throw ("BLOCK: metadata wrapper defasado: {0}" -f ($blocked -join ", "))
}

if ($pending.Count -gt 0) {
    Write-Output ("PENDENTE_DE_DADOS: {0}" -f ($pending -join ", "))
    exit 1
}

Write-Output "METADATA_WRAPPER_OK"
