param(
    [Parameter(Mandatory = $true)]
    [string]$ImportFilePath,

    [Parameter(Mandatory = $true)]
    [string]$ReportPath,

    [switch]$Preview
)

$plan = [ordered]@{
    operation = "Test-GeneXusImportFileEnvelope.ps1"
    import_file_path = $ImportFilePath
    report_path = $ReportPath
    preview = [bool]$Preview
    will_execute = $false
    diagnostic_only = $true
    checks = @("well_formed_xml", "object_identity_mapping", "duplicate_object_names")
    notes = @(
        "Teste estrutural do envelope nao importa XPZ.",
        "Ausencia de erro local nao prova sucesso no GeneXus.",
        "Relatorio com dados reais deve ficar fora do repositorio."
    )
}

$plan | ConvertTo-Json -Depth 5
