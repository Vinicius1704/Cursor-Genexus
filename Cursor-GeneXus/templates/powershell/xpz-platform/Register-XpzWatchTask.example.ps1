<#
Sanitized template for planning a local XPZ watch task.
This is not an official workspace command yet and does not register a task unless Apply is passed
after local review.
#>

param(
    [Parameter(Mandatory = $true)]
    [string] $TaskName,

    [Parameter(Mandatory = $true)]
    [string] $WatchFolder,

    [Parameter(Mandatory = $true)]
    [string] $ScriptPath,

    [switch] $Apply
)

$folder = Resolve-Path -LiteralPath $WatchFolder -ErrorAction SilentlyContinue
if (-not $folder) {
    throw "Watch folder not found."
}

$script = Resolve-Path -LiteralPath $ScriptPath -ErrorAction SilentlyContinue
if (-not $script) {
    throw "Script path not found."
}

if (-not $Apply) {
    Write-Output "PREVIEW_ONLY"
    Write-Output "TaskName: $TaskName"
    Write-Output "WatchFolder: $($folder.Path)"
    Write-Output "ScriptPath: $($script.Path)"
    return
}

throw "Template guard: define trigger, principal, action, and approval flow before registering a task."
