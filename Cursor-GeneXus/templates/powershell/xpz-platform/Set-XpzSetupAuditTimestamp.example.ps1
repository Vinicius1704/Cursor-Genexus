<#
Sanitized setup-wrapper timestamp template.
It emits the intended metadata update; do not write private KB paths into versioned docs.
#>

[CmdletBinding()]
param(
    [string] $ParallelKbRoot,
    [string] $Status = "observed"
)

Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

[ordered]@{
    kind = "xpz-setup-audit-timestamp"
    parallelKbRoot = $ParallelKbRoot
    status = $Status
    timestampUtc = (Get-Date).ToUniversalTime().ToString("o")
    willWriteVersionedMemory = $false
} | ConvertTo-Json -Depth 4
