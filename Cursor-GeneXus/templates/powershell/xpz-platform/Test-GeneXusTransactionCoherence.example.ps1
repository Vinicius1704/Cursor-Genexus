param(
    [Parameter(Mandatory = $true)]
    [string]$TransactionXmlPath,

    [Parameter(Mandatory = $true)]
    [string]$ReportPath,

    [switch]$Preview
)

$plan = [ordered]@{
    operation = "Test-GeneXusTransactionCoherence.ps1"
    transaction_xml_path = $TransactionXmlPath
    report_path = $ReportPath
    preview = [bool]$Preview
    will_execute = $false
    diagnostic_only = $true
    checks = @("Structure", "Rules", "Events", "BusinessComponentHints")
    notes = @(
        "Coerencia local nao prova importacao nem build.",
        "Use XML oficial para fechar semantica antes de empacotar.",
        "Bloqueie pacote se Structure, Rules e Events ficarem incoerentes."
    )
}

$plan | ConvertTo-Json -Depth 5
