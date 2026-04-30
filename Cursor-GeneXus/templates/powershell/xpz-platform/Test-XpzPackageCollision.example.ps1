#requires -version 5.1
<#
.SYNOPSIS
Shared sanitized engine for package-round collision checks.

.DESCRIPTION
Checks whether a package named FrontPrefix_nn.import_file.xml already exists
inside PacotesGeradosParaImportacaoNaKbNoGenexus. The engine never writes a
package and never auto-increments the round.
#>

[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$PackageDirectory,

    [Parameter(Mandatory = $true)]
    [string]$FrontPrefix,

    [Parameter(Mandatory = $true)]
    [ValidatePattern('^\d{2}$')]
    [string]$Round
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath $PackageDirectory -PathType Container)) {
    throw "BLOCK: package directory not found: $PackageDirectory"
}

$candidateName = "{0}_{1}.import_file.xml" -f $FrontPrefix, $Round
$candidatePath = Join-Path $PackageDirectory $candidateName
if (-not (Test-Path -LiteralPath $candidatePath -PathType Leaf)) {
    Write-Output ("COLLISION_OK: {0}" -f $candidateName)
    return
}

$existingRounds = New-Object System.Collections.Generic.HashSet[string]
$pattern = '^{0}_(?<round>\d{{2}})\.import_file\.xml$' -f [regex]::Escape($FrontPrefix)
Get-ChildItem -LiteralPath $PackageDirectory -File -Filter "*.import_file.xml" | ForEach-Object {
    $match = [regex]::Match($_.Name, $pattern)
    if ($match.Success) {
        [void]$existingRounds.Add($match.Groups['round'].Value)
    }
}

$nextFree = $null
for ($index = 1; $index -le 99; $index++) {
    $roundText = "{0:D2}" -f $index
    if (-not $existingRounds.Contains($roundText)) {
        $nextFree = $roundText
        break
    }
}

if (-not $nextFree) {
    throw ("BLOCK: {0} ja existe para o front {1}; nao ha rodada livre 01-99" -f $Round, $FrontPrefix)
}

throw ("BLOCK: _{0} ja existe para o front {1}, proximo livre: _{2}" -f $Round, $FrontPrefix, $nextFree)
