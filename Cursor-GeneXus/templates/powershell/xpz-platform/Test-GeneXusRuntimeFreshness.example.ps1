param(
    [Parameter(Mandatory = $true)]
    [string]$KbPath,

    [Parameter(Mandatory = $true)]
    [string]$GeneratedArtifactsRoot,

    [Parameter(Mandatory = $true)]
    [string]$ReportPath,

    [switch]$Preview
)

$plan = [ordered]@{
    operation = "Test-GeneXusRuntimeFreshness.ps1"
    kb_path = $KbPath
    generated_artifacts_root = $GeneratedArtifactsRoot
    report_path = $ReportPath
    preview = [bool]$Preview
    will_execute = $false
    diagnostic_only = $true
    notes = @(
        "Runtime freshness compara evidencias explicitas; nao executa build.",
        "Nao inferir frescor por data isolada de arquivo.",
        "Resultado orienta handoff, nao prova runtime funcional."
    )
}

$plan | ConvertTo-Json -Depth 5
