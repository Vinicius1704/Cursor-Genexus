param(
    [Parameter(Mandatory = $true)]
    [string]$KbPath,

    [Parameter(Mandatory = $true)]
    [ValidateSet("SpecifyAll", "GenerateOnly", "SpecifyAndGenerate")]
    [string]$Mode,

    [Parameter(Mandatory = $true)]
    [string]$LogPath,

    [switch]$Preview,
    [switch]$ConfirmExternalExecution,
    [switch]$ConfirmPostImportBuild,
    [string]$AfterImportLog,
    [switch]$ExternalImportConfirmed,
    [switch]$ConfirmReorgRisk
)

$plan = [ordered]@{
    operation = "Invoke-GeneXusKbSpecifyGenerate.ps1"
    kb_path = $KbPath
    mode = $Mode
    log_path = $LogPath
    preview = [bool]$Preview
    confirm_external_execution = [bool]$ConfirmExternalExecution
    confirm_post_import_build = [bool]$ConfirmPostImportBuild
    after_import_log = $AfterImportLog
    external_import_confirmed = [bool]$ExternalImportConfirmed
    confirm_reorg_risk = [bool]$ConfirmReorgRisk
    will_execute = $false
    permission_cards = @(
        [ordered]@{
            id = "confirm-post-import-build"
            default_response = "deny"
            confirmed = [bool]$ConfirmPostImportBuild
            required_flag = "--confirm-post-import-build"
            never_infer_from_context = $true
            prompt_pt = "Pergunta obrigatoria: o usuario deseja executar specify/generate apos import concluido?"
        }
    )
    notes = @(
        "Specify/generate e handoff externo controlado.",
        "Specify/generate pos-import exige pergunta separada; permissao de import nao autoriza build.",
        "Reorg ou prompts de consistencia devem bloquear automacao silenciosa.",
        "exitCode 0 nao prova sucesso funcional sem leitura dos logs."
    )
}

if (-not $ConfirmExternalExecution -or -not $ConfirmPostImportBuild -or (-not $AfterImportLog -and -not $ExternalImportConfirmed) -or -not $ConfirmReorgRisk) {
    $plan.blocked_reason = "Aprovacao externa, permissao separada de build, evidencia de import e ciencia de reorg nao informadas."
}

$plan | ConvertTo-Json -Depth 5
