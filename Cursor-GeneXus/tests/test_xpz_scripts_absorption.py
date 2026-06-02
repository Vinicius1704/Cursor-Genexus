from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "documentation" / "references" / "genexus-xpz-scripts-manifest.json"


LEGACY_REMOTE_SCRIPTS = {
    "scripts/append-procedure-dp-molds.ps1",
    "scripts/append-transaction-molds.ps1",
    "scripts/Build-GeneXusImportFileEnvelope.ps1",
    "scripts/Build-KbIntelligenceIndex.ps1",
    "scripts/Build-KbIntelligenceIndex.py",
    "scripts/generate-kb-advanced-docs.ps1",
    "scripts/generate-kb-inventory.ps1",
    "scripts/GeneXusMsBuildPathContract.ps1",
    "scripts/Get-GeneXusKbProperty.ps1",
    "scripts/gx-object-type-catalog.json",
    "scripts/Invoke-GeneXusKbBuildAll.ps1",
    "scripts/Invoke-GeneXusKbSpecifyGenerate.ps1",
    "scripts/Invoke-GeneXusXpzExport.ps1",
    "scripts/Invoke-GeneXusXpzImport.ps1",
    "scripts/kb-intelligence-kbexemplo.validation-extraction-basic.json",
    "scripts/kb-intelligence-kbexemplo.validation-extraction-extended.json",
    "scripts/kb-intelligence-kbexemplo.validation-extraction-semantic.json",
    "scripts/kb-intelligence-kbexemplo.validation-inventory-extended.json",
    "scripts/kb-intelligence-kbexemplo.validation-queries-functional-trace.json",
    "scripts/kb-intelligence-kbexemplo.validation-queries-impact.json",
    "scripts/Open-GeneXusKbHeadless.ps1",
    "scripts/Query-KbIntelligenceIndex.ps1",
    "scripts/Query-KbIntelligenceIndex.py",
    "scripts/README-kb-intelligence.md",
    "scripts/Sync-GeneXusXpzToXml.ps1",
    "scripts/Test-GeneXusImportFileEnvelope.ps1",
    "scripts/Test-GeneXusKbConsistency.ps1",
    "scripts/Test-GeneXusMsBuildSetup.ps1",
    "scripts/Test-GeneXusRuntimeFreshness.ps1",
    "scripts/Test-GeneXusSourceSanity.ps1",
    "scripts/Test-GeneXusTransactionCoherence.ps1",
    "scripts/Test-GeneXusXpzImportPreview.ps1",
    "scripts/Test-KbIntelligenceQueries.ps1",
    "scripts/Test-KbIntelligenceQueries.py",
    "scripts/Test-XpzKbMetadataWrapper.ps1",
    "scripts/Test-XpzPackageCollision.ps1",
    "scripts/Test-XpzSetupAudit.ps1",
    "scripts/Test-XpzSetupFreshness.ps1",
    "scripts/Test-XpzWrapperInventory.ps1",
    "scripts/Update-XpzDocSection.ps1",
    "scripts/Watch-GeneXusMsBuildLog.ps1",
}

REPRESENTATIVE_B00E213_SCRIPTS = {
    "scripts/GeneXusObjectTypeCatalogCore.py",
    "scripts/GeneXusTransactionWritabilityCore.py",
    "scripts/Get-GeneXusImportPackageObjectInventory.ps1",
    "scripts/Invoke-PrePushMechanicalChecks.ps1",
    "scripts/kb-intelligence-kbexemplo.validation-queries-writability.json",
    "scripts/msbuild-exit-codes.catalog.json",
    "scripts/New-XpzImportPackage.py",
    "scripts/New-XpzImportPackage.ps1",
    "scripts/Register-GeneXusObjectTypeCatalogOverride.ps1",
    "scripts/Test-GeneXusImportPackageObjectInventorySelfTest.ps1",
    "scripts/Test-GeneXusUnexpectedCharacter.ps1",
    "scripts/Test-KbIntelligenceQueryableGuardSelfTest.ps1",
    "scripts/Test-MsBuildExitCodesCatalog.ps1",
    "scripts/Test-NewXpzImportPackage.py",
    "scripts/Test-PrePushTraceabilityCoverage.ps1",
    "scripts/Test-XpzPowerShellRuntime.ps1",
    "scripts-maintenance/GeneXusExportTaskLabelSupport.ps1",
    "scripts-maintenance/README.md",
}


class XpzScriptsAbsorptionManifestTests(unittest.TestCase):
    def test_manifest_covers_every_remote_script_with_absorption_mode(self) -> None:
        payload = json.loads(MANIFEST.read_text(encoding="utf-8"))

        self.assertEqual("b00e213f09710cdd2ad5799adc95b3b4a0fb82b6", payload["source_snapshot"]["commit"])
        self.assertEqual(132, payload["source_snapshot"]["remote_script_count"])
        self.assertEqual(6, payload["source_snapshot"]["maintenance_script_count"])

        records = payload["scripts"]
        by_path = {record["remote_path"]: record for record in records}
        self.assertEqual(138, len(by_path))
        self.assertLessEqual(LEGACY_REMOTE_SCRIPTS, set(by_path))
        self.assertLessEqual(REPRESENTATIVE_B00E213_SCRIPTS, set(by_path))
        self.assertEqual(132, sum(1 for path in by_path if path.startswith("scripts/")))
        self.assertEqual(6, sum(1 for path in by_path if path.startswith("scripts-maintenance/")))

        allowed_modes = {
            "python_engine",
            "local_xml_gate",
            "real_msbuild_gate",
            "doc_generation",
            "template_only",
            "maintenance_reference",
            "synthetic_fixture_only",
        }
        for remote_path, record in by_path.items():
            self.assertIn(record["absorption_mode"], allowed_modes, remote_path)
            self.assertEqual("absorbed", record["status"], remote_path)
            self.assertTrue(record["local_surface"], remote_path)
            self.assertTrue(record["tests"], remote_path)

    def test_kbexemplo_json_is_never_promoted_to_real_fixture(self) -> None:
        payload = json.loads(MANIFEST.read_text(encoding="utf-8"))
        kbexemplo_records = [
            record
            for record in payload["scripts"]
            if "kbexemplo" in record["remote_path"].lower()
        ]

        self.assertEqual(7, len(kbexemplo_records))
        for record in kbexemplo_records:
            self.assertEqual("synthetic_fixture_only", record["absorption_mode"])
            self.assertIn("synthetic", " ".join(record["tests"]).lower())


if __name__ == "__main__":
    unittest.main()
