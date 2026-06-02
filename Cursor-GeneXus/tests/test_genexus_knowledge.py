from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4

from tests.test_dual_authoring_tools import REMOTE_XPZ_MARKDOWN_PATHS


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
WORKSPACE_TEMP_ROOT = ROOT / "artifacts" / "temporary"
REPORTS_ROOT = ROOT / "artifacts" / "reports"
MANIFEST_PATH = ROOT / "documentation" / "references" / "genexus-knowledge-manifest.json"
KNOWLEDGE_ROOT = ROOT / "documentation" / "genexus-knowledge"
CURRENT_REMOTE_COMMIT = "b00e213f09710cdd2ad5799adc95b3b4a0fb82b6"


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-genexus-knowledge-{uuid4().hex}"
    temp_dir.mkdir(parents=True, exist_ok=False)
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


class GenexusKnowledgeLayerTests(unittest.TestCase):
    def test_manifest_validates_and_covers_all_remote_markdowns(self) -> None:
        from utilities.genexus_knowledge import validate_knowledge_manifest

        report = validate_knowledge_manifest(MANIFEST_PATH)

        self.assertEqual(report["error_count"], 0, msg=json.dumps(report, ensure_ascii=True, indent=2))
        self.assertEqual(report["manifest"]["source_snapshot"]["commit"], CURRENT_REMOTE_COMMIT)
        self.assertEqual(report["coverage"]["remote_markdown_count"], len(REMOTE_XPZ_MARKDOWN_PATHS))
        self.assertEqual(report["coverage"]["missing_remote_markdown_sources"], [])
        self.assertEqual(report["coverage"]["missing_remote_markdown_cards"], [])

    def test_incremental_remote_commit_cards_are_available(self) -> None:
        from utilities.genexus_knowledge import load_knowledge_manifest

        manifest = load_knowledge_manifest(MANIFEST_PATH)
        cards = {card["card_id"]: card for card in manifest["cards"]}

        for card_id in [
            "xpz-source-sanity-gate",
            "xpz-package-round-collision",
            "xpz-functional-block-review",
            "xpz-metadata-drift-gate",
            "xpz-wwp-import-order",
            "xpz-delta-only-import-package",
            "xpz-explicit-import-build-permission",
        ]:
            with self.subTest(card_id=card_id):
                self.assertIn(card_id, cards)
                self.assertTrue((ROOT / cards[card_id]["card_path"]).exists())

        self.assertIn("Test-GeneXusSourceSanity.ps1", cards["xpz-source-sanity-gate"]["query_terms"])
        self.assertIn("import_file", cards["xpz-package-round-collision"]["query_terms"])
        self.assertIn("bloco primario", cards["xpz-functional-block-review"]["query_terms"])
        self.assertIn("index-metadata", cards["xpz-metadata-drift-gate"]["query_terms"])
        self.assertIn("WorkWithPlus", cards["xpz-wwp-import-order"]["query_terms"])
        self.assertIn("ImportKBInformation=false", cards["xpz-delta-only-import-package"]["query_terms"])
        self.assertIn("confirm-post-import-build", cards["xpz-explicit-import-build-permission"]["query_terms"])

    def test_latest_remote_delta_cards_are_available(self) -> None:
        from utilities.genexus_knowledge import load_knowledge_manifest

        manifest = load_knowledge_manifest(MANIFEST_PATH)
        cards = {card["card_id"]: card for card in manifest["cards"]}

        for card_id in [
            "xpz-metadata-wrapper-contract",
            "xpz-kb-setup-audit-gate",
            "xpz-report-procedure-packaging-gate",
            "xpz-workwithweb-cdata-anchor",
            "xpz-ucw-gxcontroltype-reference",
            "xpz-kb-intelligence-methodology",
            "xpz-msbuild-build",
            "xpz-skills-setup",
        ]:
            with self.subTest(card_id=card_id):
                self.assertIn(card_id, cards)
                self.assertTrue((ROOT / cards[card_id]["card_path"]).exists())

        self.assertIn("Test-XpzKbMetadataWrapper.ps1", cards["xpz-metadata-wrapper-contract"]["query_terms"])
        self.assertIn("Test-XpzSetupAudit.ps1", cards["xpz-kb-setup-audit-gate"]["query_terms"])
        self.assertIn("RPT_INTERNAL_NAME", cards["xpz-report-procedure-packaging-gate"]["query_terms"])
        self.assertIn("Test-XpzPackageCollision.ps1", cards["xpz-package-round-collision"]["query_terms"])
        self.assertIn("WorkWithForWeb", cards["xpz-workwithweb-cdata-anchor"]["query_terms"])
        self.assertIn("gxControlType", cards["xpz-ucw-gxcontroltype-reference"]["query_terms"])
        self.assertIn("functional-trace-basic", cards["xpz-kb-intelligence-methodology"]["query_terms"])
        self.assertIn("Invoke-GeneXusKbBuildAll.ps1", cards["xpz-msbuild-build"]["query_terms"])
        self.assertIn("xpz-skills-setup", cards["xpz-skills-setup"]["query_terms"])

    def test_manifest_rejects_duplicate_card_ids(self) -> None:
        from utilities.genexus_knowledge import validate_knowledge_manifest

        with make_workspace_tempdir() as temp_dir:
            concept_card = temp_dir / "xpz-header-structure.md"
            concept_card.write_text(
                "\n".join(
                    [
                        "---",
                        "id: xpz-header-structure",
                        "card_type: concept",
                        "kb_scope: xpz",
                        "confidence: strong_signal",
                        "topics:",
                        "  - xpz",
                        "skills:",
                        "  - genexus-xpz-reader",
                        "source_paths:",
                        "  - 00-indice-da-base-genexus-xpz-xml.md",
                        "---",
                        "",
                        "# XPZ Header Structure",
                    ]
                )
                + "\n",
                encoding="utf-8",
            )
            payload = {
                "genexus_knowledge_schema_version": "1.0",
                "cards": [
                    {
                        "card_id": "xpz-header-structure",
                        "card_type": "concept",
                        "title": "XPZ Header Structure",
                        "summary": "Read structural XPZ header blocks.",
                        "topics": ["xpz"],
                        "frameworks": ["genexus"],
                        "kb_scope": "xpz",
                        "confidence": "strong_signal",
                        "source_paths": ["00-indice-da-base-genexus-xpz-xml.md"],
                        "skills": ["genexus-xpz-reader"],
                        "portal_refs": ["documentation/genexus-portal/v10-xpz-platform-track/01-structural-reading.md"],
                        "query_terms": ["xpz header"],
                        "guardrails": ["nao inventar GUIDs"],
                        "agent_actions": ["ler header estrutural"],
                        "card_path": str(concept_card.relative_to(ROOT).as_posix()) if concept_card.is_relative_to(ROOT) else str(concept_card),
                    },
                    {
                        "card_id": "xpz-header-structure",
                        "card_type": "concept",
                        "title": "Duplicate",
                        "summary": "Duplicate card.",
                        "topics": ["xpz"],
                        "frameworks": ["genexus"],
                        "kb_scope": "xpz",
                        "confidence": "strong_signal",
                        "source_paths": ["01-base-empirica-geral.md"],
                        "skills": ["genexus-xpz-reader"],
                        "portal_refs": ["documentation/genexus-portal/v10-xpz-platform-track/01-structural-reading.md"],
                        "query_terms": ["duplicate"],
                        "guardrails": ["nao duplicar cards"],
                        "agent_actions": ["falhar validacao"],
                        "card_path": str(concept_card.relative_to(ROOT).as_posix()) if concept_card.is_relative_to(ROOT) else str(concept_card),
                    },
                ],
                "remote_markdown_sources": [],
            }
            manifest_path = temp_dir / "manifest.json"
            manifest_path.write_text(json.dumps(payload, ensure_ascii=True, indent=2), encoding="utf-8")

            report = validate_knowledge_manifest(manifest_path)

        self.assertGreater(report["error_count"], 0)
        self.assertTrue(any("duplicate card_id" in error.lower() for error in report["errors"]))

    def test_all_remote_markdowns_have_short_local_cards(self) -> None:
        from utilities.genexus_knowledge import load_knowledge_manifest

        manifest = load_knowledge_manifest(MANIFEST_PATH)
        remote_entries = {entry["remote_path"]: entry for entry in manifest["remote_markdown_sources"]}

        self.assertEqual(set(remote_entries), set(REMOTE_XPZ_MARKDOWN_PATHS))
        for remote_path in REMOTE_XPZ_MARKDOWN_PATHS:
            with self.subTest(remote_path=remote_path):
                card_path = ROOT / remote_entries[remote_path]["card_path"]
                self.assertTrue(card_path.exists(), f"missing card for {remote_path}")
                text = card_path.read_text(encoding="utf-8-sig")
                self.assertIn(remote_path, text)
                self.assertIn("## Agent use", text)

    def test_search_ranks_cards_by_query_terms_topics_and_guardrails(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "search",
                "--query",
                "criar XPZ de transaction sem inventar GUID",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertGreater(payload["match_count"], 0)
        card_ids = [match["card_id"] for match in payload["matches"][:5]]
        self.assertIn("xpz-conservative-builder", card_ids)
        self.assertTrue(any("nao inventar GUIDs" in guardrail for match in payload["matches"] for guardrail in match["guardrails"]))

    def test_preflight_for_xpz_build_returns_cards_skills_risks_and_validation(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "criar XPZ de transaction a partir de referencia da mesma KB",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "xpz_builder")
        self.assertIn("genexus-xpz-workflow", payload["recommended_skills"])
        self.assertIn("genexus-xpz-builder", payload["recommended_skills"])
        self.assertIn("xpz-header-structure", payload["required_cards"])
        self.assertIn("xpz-conservative-builder", payload["required_cards"])
        self.assertTrue(payload["guardrails"])
        self.assertTrue(payload["risks"])
        self.assertIn("python utilities/workspace_contracts.py", payload["validation_commands"])

    def test_preflight_for_import_file_source_packaging_requires_new_gates(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "empacotar import_file.xml de Procedure com Source e verificar colisao nn",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "xpz_builder")
        self.assertIn("xpz-source-sanity-gate", payload["required_cards"])
        self.assertIn("xpz-package-round-collision", payload["required_cards"])
        self.assertIn("xpz-functional-block-review", payload["required_cards"])
        self.assertIn("xpz-report-procedure-packaging-gate", payload["required_cards"])
        self.assertIn("xpz-delta-only-import-package", payload["required_cards"])
        self.assertTrue(any("XML bem-formado" in guardrail for guardrail in payload["guardrails"]))
        self.assertTrue(any("delta-only" in guardrail.lower() for guardrail in payload["guardrails"]))
        self.assertTrue(any("nao sobrescrever" in guardrail for guardrail in payload["guardrails"]))
        self.assertTrue(any("CDATA" in guardrail for guardrail in payload["guardrails"]))

    def test_preflight_for_parallel_setup_audit_requires_new_audit_cards(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "auditar setup da pasta paralela com Test-KbSetupAudit e Test-KbMetadataWrapper",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "kb_parallel_setup")
        self.assertIn("xpz-kb-setup-audit-gate", payload["required_cards"])
        self.assertIn("xpz-metadata-wrapper-contract", payload["required_cards"])
        self.assertIn("genexus-xpz-kb-parallel-setup", payload["recommended_skills"])
        self.assertTrue(any("setup audit" in action.lower() for action in payload["agent_actions"]))

    def test_search_finds_source_sanity_and_package_collision_rules(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "search",
                "--query",
                "Test-GeneXusSourceSanity import_file colisao nn",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        card_ids = [match["card_id"] for match in payload["matches"][:5]]
        self.assertIn("xpz-source-sanity-gate", card_ids)
        self.assertIn("xpz-package-round-collision", card_ids)

    def test_preflight_for_xpz_reader_is_not_promoted_to_builder_by_exported_origin(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "ler estrutura de um XPZ exportado",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "xpz_reader")
        self.assertIn("genexus-xpz-reader", payload["recommended_skills"])
        self.assertIn("xpz-part-types-dependencies", payload["required_cards"])
        self.assertNotIn("genexus-xpz-builder", payload["recommended_skills"])

    def test_preflight_for_msbuild_marks_external_controlled_flow(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "importar XPZ via MSBuild headless",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "msbuild")
        self.assertIn("genexus-xpz-msbuild-import-export", payload["recommended_skills"])
        self.assertIn("xpz-msbuild-headless", payload["required_cards"])
        self.assertIn("externo", " ".join(payload["risks"]).lower())
        self.assertIn("controlled_external", payload["confidence"])

    def test_preflight_for_msbuild_build_requires_reorg_and_runtime_cards(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "validar build pos-import com BuildAll, watcher, reorg e runtime freshness",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "msbuild_build")
        self.assertIn("genexus-xpz-msbuild-build", payload["recommended_skills"])
        self.assertIn("xpz-msbuild-build", payload["required_cards"])
        self.assertIn("xpz-runtime-freshness-gate", payload["required_cards"])
        self.assertTrue(any("reorg" in guardrail.lower() for guardrail in payload["guardrails"]))

    def test_preflight_for_import_and_build_requires_explicit_permission_card(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "importar XPZ automaticamente e depois buildar pos-import",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertIn("xpz-explicit-import-build-permission", payload["required_cards"])
        self.assertTrue(any("permissao de import" in guardrail.lower() for guardrail in payload["guardrails"]))
        self.assertTrue(any("perguntar se deseja buildar" in action.lower() for action in payload["agent_actions"]))

    def test_preflight_for_workwithweb_cdata_and_ucw_includes_surgical_cards(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "editar WorkWithForWeb CDATA e adicionar FileUpload UCW gxControlType em WebPanel",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "xpz_builder")
        self.assertIn("xpz-workwithweb-cdata-anchor", payload["required_cards"])
        self.assertIn("xpz-ucw-gxcontroltype-reference", payload["required_cards"])
        self.assertTrue(any("CDATA" in guardrail for guardrail in payload["guardrails"]))

    def test_preflight_for_xpz_skills_setup_uses_setup_card_without_installing_tools(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "auditar xpz-skills-setup apos git pull nas skills globais Codex",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "xpz_skills_setup")
        self.assertIn("xpz-skills-setup", payload["required_cards"])
        self.assertTrue(any("nao instalar ferramentas" in guardrail.lower() for guardrail in payload["guardrails"]))

    def test_preflight_for_kb_intelligence_includes_metadata_drift_gate(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "genexus_knowledge.py"),
                "preflight",
                "--task",
                "consultar indice com kb-source-metadata possivelmente defasado",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["intent_profile"], "kb_intelligence")
        self.assertIn("xpz-metadata-drift-gate", payload["required_cards"])
        self.assertTrue(any("drift documental" in guardrail for guardrail in payload["guardrails"]))

    def test_build_writes_corpus_only_under_artifacts_reports(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            out_path = REPORTS_ROOT / f"genexus-knowledge-corpus-{uuid4().hex}.json"
            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilities" / "genexus_knowledge.py"),
                    "build",
                    "--out",
                    str(out_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )
            out_exists = out_path.exists()
            payload = json.loads(result.stdout) if result.stdout.strip() else {}
            if out_path.exists():
                out_path.unlink()

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertTrue(out_exists)
        self.assertEqual(payload["corpus_schema_version"], "1.0")
        self.assertGreaterEqual(payload["coverage"]["card_count"], 90)
        self.assertEqual(payload["coverage"]["remote_markdown_count"], len(REMOTE_XPZ_MARKDOWN_PATHS))

    def test_incremental_remote_script_templates_are_sanitized(self) -> None:
        template_root = ROOT / "templates" / "powershell" / "xpz-platform"
        for template_name in [
            "Test-GeneXusSourceSanity.example.ps1",
            "Test-KbSourceSanity.example.ps1",
            "Test-XpzKbMetadataWrapper.example.ps1",
            "Test-XpzPackageCollision.example.ps1",
            "Test-XpzSetupAudit.example.ps1",
            "Get-KbMetadata.example.ps1",
            "Test-KbMetadataWrapper.example.ps1",
            "Test-KbPackageCollision.example.ps1",
            "Test-KbSetupAudit.example.ps1",
            "Invoke-GeneXusKbBuildAll.example.ps1",
            "Invoke-GeneXusKbSpecifyGenerate.example.ps1",
            "Test-GeneXusKbConsistency.example.ps1",
            "Test-GeneXusRuntimeFreshness.example.ps1",
            "Test-GeneXusTransactionCoherence.example.ps1",
            "Build-GeneXusImportFileEnvelope.example.ps1",
            "Test-GeneXusImportFileEnvelope.example.ps1",
            "Test-XpzWrapperInventory.example.ps1",
            "Watch-GeneXusMsBuildLog.example.ps1",
        ]:
            with self.subTest(template_name=template_name):
                template_path = template_root / template_name
                self.assertTrue(template_path.exists())
                text = template_path.read_text(encoding="utf-8-sig")
                self.assertIn("param(", text)
                self.assertNotIn("C:\\Users", text)
                self.assertNotIn("AppData", text)

        self.assertIn(
            "Test-XpzPackageCollision.ps1",
            (template_root / "Test-KbPackageCollision.example.ps1").read_text(encoding="utf-8-sig"),
        )
        self.assertIn(
            "Test-XpzSetupAudit.ps1",
            (template_root / "Test-KbSetupAudit.example.ps1").read_text(encoding="utf-8-sig"),
        )
        export_template = (template_root / "Invoke-GeneXusXpzExport.example.ps1").read_text(encoding="utf-8-sig")
        import_template = (template_root / "Invoke-GeneXusXpzImport.example.ps1").read_text(encoding="utf-8-sig")
        package_template = (template_root / "New-XpzImportPackage.example.ps1").read_text(encoding="utf-8-sig")
        self.assertIn("ObjectList", export_template)
        self.assertIn("ReferenceType=Minimal", export_template)
        self.assertNotIn("ExportAll", export_template)
        self.assertIn("IncludeItems", import_template)
        self.assertIn("ImportKBInformation=false", import_template)
        self.assertIn("confirm-automatic-import", import_template)
        self.assertIn("permission_cards[0].default_response=deny", import_template)
        self.assertIn("next_permission_card=confirm-post-import-build", import_template)
        self.assertIn("Import permission never authorizes post-import build.", import_template)
        self.assertIn("delta-only", package_template)
        self.assertIn("blocked_reason", package_template)

    def test_explicit_import_build_permission_is_detailed_across_surfaces(self) -> None:
        expected_by_path = {
            "documentation/genexus-knowledge/cards/concepts/xpz-explicit-import-build-permission.md": [
                "## Permission cards",
                "## Matriz de decisao de permissao",
                "permission_cards",
                "next_permission_card",
                "--confirm-automatic-import",
                "--confirm-post-import-build",
                "--after-import-log",
                "--external-import-confirmed",
                "never_infer_from_context",
            ],
            "documentation/guides/xpz-end-to-end-operational-playbook.md": [
                "### Matriz de decisao de permissao",
                "permission_cards",
                "next_permission_card",
                "--confirm-automatic-import",
                "--confirm-post-import-build",
                "--after-import-log",
                "--external-import-confirmed",
            ],
            "documentation/genexus-portal/v10-xpz-platform-track/10-agent-knowledge-preflight.md": [
                "## Fluxo de pergunta obrigatoria",
                "xpz-explicit-import-build-permission",
                "permission_cards",
                "next_permission_card",
            ],
            "documentation/genexus-knowledge/README.md": [
                "Matriz de decisao de permissao",
                "permission_cards",
                "next_permission_card",
            ],
            "README.md": [
                "Matriz de decisao de permissao",
                "--confirm-automatic-import",
                "--confirm-post-import-build",
                "--after-import-log",
                "--external-import-confirmed",
            ],
            "AGENTS.md": [
                "Explicit Import/Build Permission Matrix",
                "permission_cards",
                "next_permission_card",
                "Never infer",
            ],
            "skills-in-preparation/genexus-xpz-msbuild-import-export/SKILL.md": [
                "## Matriz de decisao de permissao",
                "permission_cards",
                "next_permission_card",
                "--confirm-automatic-import",
                "--confirm-post-import-build",
            ],
            "skills-in-preparation/genexus-xpz-msbuild-build/SKILL.md": [
                "## Matriz de decisao de permissao",
                "permission_cards",
                "--confirm-post-import-build",
                "--after-import-log",
                "--external-import-confirmed",
            ],
            "templates/README.md": [
                "Matriz de decisao de permissao",
                "permission_cards",
                "next_permission_card",
            ],
        }

        for relative_path, expected_terms in expected_by_path.items():
            with self.subTest(relative_path=relative_path):
                text = (ROOT / relative_path).read_text(encoding="utf-8-sig")
                for expected_term in expected_terms:
                    self.assertIn(expected_term, text)

    def test_post_import_build_templates_describe_required_permission_metadata(self) -> None:
        template_root = ROOT / "templates" / "powershell" / "xpz-platform"
        for template_name in [
            "Invoke-GeneXusKbBuildAll.example.ps1",
            "Invoke-GeneXusKbSpecifyGenerate.example.ps1",
        ]:
            with self.subTest(template_name=template_name):
                text = (template_root / template_name).read_text(encoding="utf-8-sig")
                self.assertIn("confirm-post-import-build", text)
                self.assertIn("default_response = \"deny\"", text)
                self.assertIn("never_infer_from_context = $true", text)
                self.assertIn("required_flag = \"--confirm-post-import-build\"", text)
                self.assertIn("AfterImportLog", text)
                self.assertIn("ExternalImportConfirmed", text)

    def test_agents_guide_requires_genexus_knowledge_preflight(self) -> None:
        text = (ROOT / "AGENTS.md").read_text(encoding="utf-8-sig")

        self.assertIn("Mandatory GeneXus Knowledge Preflight", text)
        self.assertIn("genexus_knowledge.py preflight", text)
        self.assertIn("required_cards", text)


if __name__ == "__main__":
    unittest.main()
