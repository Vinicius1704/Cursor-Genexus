<#
.SYNOPSIS
Sanitized example for a lightweight GeneXus Source sanity gate.

.DESCRIPTION
Checks whether an XML file is well formed and performs a conservative textual
scan of Source blocks for common structural pairs. This template is not an
official command; adapt it into a local wrapper before operational use.

.PARAMETER InputPath
XML file to inspect.

.PARAMETER AsJson
Emit a JSON payload.
#>

param(
    [Parameter(Mandatory = $true)]
    [string]$InputPath,

    [switch]$AsJson
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $InputPath -PathType Leaf)) {
    throw "InputPath not found: $InputPath"
}

function New-Finding {
    param(
        [string]$Severity,
        [string]$Code,
        [string]$Message
    )

    [pscustomobject]@{
        severity = $Severity
        code     = $Code
        message  = $Message
    }
}

function Test-SourcePairs {
    param([string]$SourceText)

    $checks = @(
        @{ Open = '(?i)\bsub\b'; Close = '(?i)\bendsub\b'; Name = 'Sub' },
        @{ Open = '(?i)\bfor\s+each\b'; Close = '(?i)\bendfor\b'; Name = 'ForEach' },
        @{ Open = '(?i)\bdo\s+case\b'; Close = '(?i)\bendcase\b'; Name = 'DoCase' },
        @{ Open = '(?i)\bif\b'; Close = '(?i)\bendif\b'; Name = 'If' }
    )

    $findings = @()
    foreach ($check in $checks) {
        $openCount = ([regex]::Matches($SourceText, $check.Open)).Count
        $closeCount = ([regex]::Matches($SourceText, $check.Close)).Count
        if ($openCount -ne $closeCount) {
            $findings += New-Finding -Severity "fail" -Code "unbalanced-$($check.Name)" -Message "$($check.Name) open/close count differs."
        }
    }

    if ($SourceText -match '(?i)\biif\s*\(') {
        $findings += New-Finding -Severity "warn" -Code "iif" -Message "Review iif(...) conservatively before packaging."
    }
    if ($SourceText -match '(?i)\belseif\b') {
        $findings += New-Finding -Severity "warn" -Code "elseif" -Message "Review elseif style against the local object pattern."
    }

    return $findings
}

$rawXml = Get-Content -LiteralPath $InputPath -Raw -Encoding UTF8
$result = [ordered]@{
    inputPath          = (Resolve-Path -LiteralPath $InputPath).Path
    xmlWellFormed      = $false
    sourceSanityStatus = "not-applicable"
    probablyImportable = $false
    findings           = @()
}

try {
    $xml = New-Object System.Xml.XmlDocument
    $xml.PreserveWhitespace = $true
    $xml.LoadXml($rawXml)
    $result.xmlWellFormed = $true
} catch {
    $result.findings = @(New-Finding -Severity "fail" -Code "xml-parse" -Message $_.Exception.Message)
}

if ($result.xmlWellFormed) {
    $sourceNodes = @($xml.SelectNodes("//Source"))
    $findings = @()
    foreach ($node in $sourceNodes) {
        $findings += Test-SourcePairs -SourceText $node.InnerText
    }
    $result.findings = $findings
    $hasFail = @($findings | Where-Object { $_.severity -eq "fail" }).Count -gt 0
    $hasWarn = @($findings | Where-Object { $_.severity -eq "warn" }).Count -gt 0
    $result.sourceSanityStatus = if ($hasFail) { "fail" } elseif ($hasWarn) { "warn" } else { "pass" }
    $result.probablyImportable = (-not $hasFail)
}

if ($AsJson) {
    $result | ConvertTo-Json -Depth 6
} else {
    [pscustomobject]$result | Format-List
}

if (-not $result.xmlWellFormed -or $result.sourceSanityStatus -eq "fail") {
    exit 1
}
