param(
    [Parameter(Mandatory = $true)]
    [string]$CandidateObjectsRoot,

    [Parameter(Mandatory = $true)]
    [string]$OutputImportFilePath,

    [Parameter(Mandatory = $true)]
    [string]$ReportPath,

    [switch]$Preview,
    [switch]$ConfirmWrite
)

$plan = [ordered]@{
    operation = "Build-GeneXusImportFileEnvelope.ps1"
    candidate_objects_root = $CandidateObjectsRoot
    output_import_file_path = $OutputImportFilePath
    report_path = $ReportPath
    preview = [bool]$Preview
    confirm_write = [bool]$ConfirmWrite
    will_write = $false
    notes = @(
        "Envelope import_file.xml e candidato revisavel.",
        "Antes de escrever, rode SourceSanity e gate de colisao.",
        "Nao incluir dados reais de KB em templates versionados."
    )
}

if (-not $ConfirmWrite) {
    $plan.blocked_reason = "Sem ConfirmWrite, o template permanece em preview."
}

$plan | ConvertTo-Json -Depth 5
