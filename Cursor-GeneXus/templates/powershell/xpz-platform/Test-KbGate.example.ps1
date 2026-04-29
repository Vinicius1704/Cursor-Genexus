<#
Sanitized template for checking an XPZ platform parallel folder.
This is not an official workspace command yet.
#>

param(
    [Parameter(Mandatory = $true)]
    [string] $ParallelRoot,

    [string[]] $RequiredChildren = @("xpz", "xml", "logs", "KbIntelligence")
)

$resolvedRoot = Resolve-Path -LiteralPath $ParallelRoot -ErrorAction SilentlyContinue
if (-not $resolvedRoot) {
    Write-Output "GATE_BLOCKED: parallel root does not exist"
    exit 2
}

$missing = @()
foreach ($child in $RequiredChildren) {
    $candidate = Join-Path -Path $resolvedRoot.Path -ChildPath $child
    if (-not (Test-Path -LiteralPath $candidate)) {
        $missing += $child
    }
}

if ($missing.Count -gt 0) {
    Write-Output ("GATE_BLOCKED: missing children: " + ($missing -join ", "))
    exit 2
}

Write-Output "GATE_OK"
