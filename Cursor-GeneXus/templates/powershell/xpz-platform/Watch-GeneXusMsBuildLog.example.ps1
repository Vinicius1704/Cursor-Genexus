param(
    [Parameter(Mandatory = $true)]
    [string]$LogPath,

    [Parameter(Mandatory = $true)]
    [string]$MonitorReportPath,

    [int]$PollSeconds = 5,

    [switch]$Preview,
    [switch]$ConfirmExternalExecution
)

$plan = [ordered]@{
    operation = "Watch-GeneXusMsBuildLog.ps1"
    log_path = $LogPath
    monitor_report_path = $MonitorReportPath
    poll_seconds = $PollSeconds
    preview = [bool]$Preview
    confirm_external_execution = [bool]$ConfirmExternalExecution
    will_execute = $false
    notes = @(
        "Watcher acompanha log externo; nao inicia MSBuild.",
        "Use para separar pmm00xx, reorg, erro de especificacao e erro de geracao.",
        "Sem aprovacao, retorna apenas plano diagnostico."
    )
}

$plan | ConvertTo-Json -Depth 5
