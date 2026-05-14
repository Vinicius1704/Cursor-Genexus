param(
    [Parameter(Mandatory = $true)]
    [string]$KbPath,

    [Parameter(Mandatory = $true)]
    [string]$ReportPath,

    [switch]$Preview,
    [switch]$Fix,
    [switch]$ConfirmExternalExecution
)

$plan = [ordered]@{
    operation = "Test-GeneXusKbConsistency.ps1"
    kb_path = $KbPath
    report_path = $ReportPath
    preview = [bool]$Preview
    fix_requested = [bool]$Fix
    confirm_external_execution = [bool]$ConfirmExternalExecution
    will_execute = $false
    notes = @(
        "CheckKnowledgeBase e diagnostico externo revisavel.",
        "Modo Fix altera KB e exige aprovacao humana explicita.",
        "Relatorio deve ficar fora da memoria versionada se contiver dados reais."
    )
}

if ($Fix -and -not $ConfirmExternalExecution) {
    $plan.blocked_reason = "Fix solicitado sem aprovacao externa explicita."
}

$plan | ConvertTo-Json -Depth 5
