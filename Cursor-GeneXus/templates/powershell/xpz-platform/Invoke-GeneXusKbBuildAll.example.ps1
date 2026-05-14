param(
    [Parameter(Mandatory = $true)]
    [string]$KbPath,

    [Parameter(Mandatory = $true)]
    [string]$LogPath,

    [switch]$Preview,
    [switch]$ConfirmExternalExecution,
    [switch]$AllowReorg
)

$plan = [ordered]@{
    operation = "Invoke-GeneXusKbBuildAll.ps1"
    kb_path = $KbPath
    log_path = $LogPath
    preview = [bool]$Preview
    confirm_external_execution = [bool]$ConfirmExternalExecution
    allow_reorg = [bool]$AllowReorg
    will_execute = $false
    requires_explicit_reorg_approval = $true
    notes = @(
        "Template revisavel: nao executa GeneXus por padrao.",
        "BuildAll pos-import deve produzir log completo e watcher separado.",
        "Reorg precisa de aprovacao explicita; ausencia de aprovacao bloqueia handoff."
    )
}

if (-not $ConfirmExternalExecution -or -not $AllowReorg) {
    $plan.blocked_reason = "Preview/diagnostico apenas; falta aprovacao externa ou gate de reorg."
}

$plan | ConvertTo-Json -Depth 5
