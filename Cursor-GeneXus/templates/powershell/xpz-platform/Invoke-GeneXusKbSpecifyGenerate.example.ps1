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
    [switch]$ConfirmReorgRisk
)

$plan = [ordered]@{
    operation = "Invoke-GeneXusKbSpecifyGenerate.ps1"
    kb_path = $KbPath
    mode = $Mode
    log_path = $LogPath
    preview = [bool]$Preview
    confirm_external_execution = [bool]$ConfirmExternalExecution
    confirm_reorg_risk = [bool]$ConfirmReorgRisk
    will_execute = $false
    notes = @(
        "Specify/generate e handoff externo controlado.",
        "Reorg ou prompts de consistencia devem bloquear automacao silenciosa.",
        "exitCode 0 nao prova sucesso funcional sem leitura dos logs."
    )
}

if (-not $ConfirmExternalExecution -or -not $ConfirmReorgRisk) {
    $plan.blocked_reason = "Aprovacao externa e ciencia de reorg nao informadas."
}

$plan | ConvertTo-Json -Depth 5
