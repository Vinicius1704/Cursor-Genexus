param(
    [Parameter(Mandatory = $true)]
    [string]$ParallelRoot,

    [Parameter(Mandatory = $true)]
    [string]$ReportPath,

    [switch]$Preview
)

$plan = [ordered]@{
    operation = "Test-XpzWrapperInventory.ps1"
    parallel_root = $ParallelRoot
    report_path = $ReportPath
    preview = [bool]$Preview
    will_execute = $false
    diagnostic_only = $true
    expected_wrappers = @(
        "Get-KbMetadata.ps1",
        "Test-KbGate.ps1",
        "Test-KbMetadataWrapper.ps1",
        "Test-KbPackageCollision.ps1",
        "Test-KbSetupAudit.ps1"
    )
    notes = @(
        "Inventario nao corrige, copia ou remove wrappers.",
        "Classifique ausente, orfao e link quebrado antes de qualquer mutacao.",
        "Setup global de skills tambem exige confirmacao explicita."
    )
}

$plan | ConvertTo-Json -Depth 5
