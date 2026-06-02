<#
Sanitized template for planning a real GeneXus XPZ import through MSBuild.
This is not an official workspace command and does not execute MSBuild.
#>

param(
    [Parameter(Mandatory = $true)]
    [string] $KbPath,

    [Parameter(Mandatory = $true)]
    [string] $XpzPath,

    [Parameter(Mandatory = $true)]
    [string] $WorkingDirectory,

    [string] $GeneXusDir,

    [string] $MsBuildPath,

    [string] $UpdateFilePath,

    [Parameter(Mandatory = $true)]
    [string[]] $IncludeItems,

    [string[]] $ExcludeItems = @(),

    [switch] $AutomaticBackup,

    [switch] $ConfirmAutomaticImport,

    [switch] $Execute
)

$kb = Resolve-Path -LiteralPath $KbPath -ErrorAction SilentlyContinue
if (-not $kb) {
    throw "KbPath not found."
}

$xpz = Resolve-Path -LiteralPath $XpzPath -ErrorAction SilentlyContinue
if (-not $xpz) {
    throw "XpzPath not found."
}

$work = Resolve-Path -LiteralPath $WorkingDirectory -ErrorAction SilentlyContinue
if (-not $work) {
    throw "WorkingDirectory not found."
}

if ($work.Path.StartsWith("C:\Program Files (x86)", [System.StringComparison]::OrdinalIgnoreCase)) {
    throw "WorkingDirectory must not be under Program Files (x86)."
}

if (-not $IncludeItems -or $IncludeItems.Count -eq 0) {
    throw "Delta-only import preview requires IncludeItems for created or changed objects."
}

Write-Output "PREVIEW_ONLY"
Write-Output "Would open KB: $($kb.Path)"
Write-Output "Would import XPZ: $($xpz.Path)"
Write-Output "Would use WorkingDirectory: $($work.Path)"
Write-Output "Would use GeneXusDir: $GeneXusDir"
Write-Output "Would use MsBuildPath: $MsBuildPath"
Write-Output "Would request UpdateFilePath: $UpdateFilePath"
Write-Output "Would request AutomaticBackup: $([bool]$AutomaticBackup)"
Write-Output "Would use ImportType=DifferentObject"
Write-Output "Would use ImportKBInformation=false"
Write-Output "Would use IncludeItems: $($IncludeItems -join ';')"
Write-Output "Would use ExcludeItems: $($ExcludeItems -join ';')"
Write-Output "Permission card confirm-automatic-import default=deny confirmed=$([bool]$ConfirmAutomaticImport)"
Write-Output "permission_cards[0].id=confirm-automatic-import"
Write-Output "permission_cards[0].default_response=deny"
Write-Output "permission_cards[0].required_flag=--confirm-automatic-import"
Write-Output "permission_cards[0].never_infer_from_context=true"
Write-Output "next_permission_card=confirm-post-import-build after operation=import will_execute=true status=completed"
Write-Output "Import permission never authorizes post-import build."

if ($Execute -and -not $ConfirmAutomaticImport) {
    throw "Template guard: real import requires the separate ConfirmAutomaticImport permission, verified backup, JSON logs, and task support checks."
}

if ($Execute -and $ConfirmAutomaticImport) {
    throw "Template guard: this example still does not execute; after successful import, ask separately whether the user wants post-import build."
}
