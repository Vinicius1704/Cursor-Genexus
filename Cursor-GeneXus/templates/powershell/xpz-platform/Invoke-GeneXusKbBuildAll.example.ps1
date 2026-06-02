param(
    [Parameter(Mandatory = $true)]
    [string]$KbPath,

    [Parameter(Mandatory = $true)]
    [string]$LogPath,

    [switch]$Preview,
    [switch]$ConfirmExternalExecution,
    [switch]$ConfirmPostImportBuild,
    [string]$AfterImportLog,
    [switch]$ExternalImportConfirmed,
    [switch]$AllowReorg
)

$plan = [ordered]@{
    operation = "Invoke-GeneXusKbBuildAll.ps1"
    kb_path = $KbPath
    log_path = $LogPath
    preview = [bool]$Preview
    confirm_external_execution = [bool]$ConfirmExternalExecution
    confirm_post_import_build = [bool]$ConfirmPostImportBuild
    after_import_log = $AfterImportLog
    external_import_confirmed = [bool]$ExternalImportConfirmed
    allow_reorg = [bool]$AllowReorg
    will_execute = $false
    requires_explicit_reorg_approval = $true
    permission_cards = @(
        [ordered]@{
            id = "confirm-post-import-build"
            default_response = "deny"
            confirmed = [bool]$ConfirmPostImportBuild
            required_flag = "--confirm-post-import-build"
            never_infer_from_context = $true
            prompt_pt = "Pergunta obrigatoria: o usuario deseja buildar apos import concluido?"
        }
    )
    notes = @(
        "Template revisavel: nao executa GeneXus por padrao.",
        "BuildAll pos-import deve produzir log completo e watcher separado.",
        "BuildAll pos-import exige pergunta separada; permissao de import nao autoriza build.",
        "Reorg precisa de aprovacao explicita; ausencia de aprovacao bloqueia handoff."
    )
}

if (-not $ConfirmExternalExecution -or -not $ConfirmPostImportBuild -or (-not $AfterImportLog -and -not $ExternalImportConfirmed) -or -not $AllowReorg) {
    $plan.blocked_reason = "Preview/diagnostico apenas; falta aprovacao externa, permissao separada de build, evidencia de import ou gate de reorg."
}

$plan | ConvertTo-Json -Depth 5
