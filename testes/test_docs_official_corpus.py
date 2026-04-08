from __future__ import annotations

import json
import importlib
import shutil
import subprocess
import sys
import unittest
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
WORKSPACE_TEMP_ROOT = ROOT / "artefatos" / "temporarios"


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-docs-corpus-{uuid4().hex}"
    temp_dir.mkdir(parents=True, exist_ok=False)
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def write_docs_manifest(path: Path) -> None:
    payload = {
        "manifest_schema_version": "1.0",
        "topics": [
            {
                "topic_id": "genexus:business_component_property",
                "name": "Business Component property",
                "product": "genexus",
                "frameworks": ["genexus"],
                "aliases": ["business component", "bc property"],
                "object_families": ["transaction"],
                "framework_roles": [],
                "documents": ["genexus-business-component-property"],
            },
            {
                "topic_id": "workwithplus:filter_prompt",
                "name": "Filter Prompt",
                "product": "workwithplus",
                "frameworks": ["workwithplus"],
                "aliases": ["prompt filter", "filter prompt"],
                "object_families": ["web_panel"],
                "framework_roles": ["prompt_or_filter"],
                "documents": ["workwithplus-filter-prompt"],
            },
        ],
        "documents": [
            {
                "doc_id": "genexus-business-component-property",
                "product": "genexus",
                "frameworks": ["genexus"],
                "title": "Business Component property",
                "url": "https://wiki.genexus.com/commwiki/wiki?9548,Business+Component+property=",
                "source_kind": "official",
                "compatibility": ["gx16", "gx17", "gx18"],
                "reference_topics": ["genexus:business_component_property"],
                "object_families": ["transaction"],
                "framework_roles": [],
                "aliases": ["business component", "bc property"],
                "summary": "Explains how the Business Component property turns a transaction into a business component.",
                "query_terms": ["business component", "transaction bc", "bc property"],
                "notes": [
                    "Useful when interpreting transactions consumed as business components.",
                    "Supports strong XPZ catalog reasoning for transaction metadata.",
                ],
                "last_reviewed_at": "2026-04-08",
            },
            {
                "doc_id": "workwithplus-filter-prompt",
                "product": "workwithplus",
                "frameworks": ["workwithplus"],
                "title": "Filter Prompt",
                "url": "https://docs.workwithplus.com/com.wiki.wiki?646,,=",
                "source_kind": "official",
                "compatibility": ["wwp-web"],
                "reference_topics": ["workwithplus:filter_prompt"],
                "object_families": ["web_panel"],
                "framework_roles": ["prompt_or_filter"],
                "aliases": ["filter prompt", "prompt"],
                "summary": "Describes the WorkWithPlus prompt/filter surface for selection dialogs.",
                "query_terms": ["filter prompt", "selection dialog", "prompt filter"],
                "notes": [
                    "Important to distinguish framework prompts from handcrafted panels.",
                ],
                "last_reviewed_at": "2026-04-08",
            },
        ],
    }
    path.write_text(json.dumps(payload, ensure_ascii=True, indent=2), encoding="utf-8")


def write_human_projection(path: Path, urls: list[str]) -> None:
    lines = ["# Human projection", ""]
    for url in urls:
        lines.append(f"- Reference: {url}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


class DocsOfficialCorpusTests(unittest.TestCase):
    def test_ingestar_docs_oficiais_cli_builds_strong_corpus_from_manifest(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest.json"
            out_path = temp_dir / "corpus.json"
            write_docs_manifest(manifest_path)

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "ingestar_docs_oficiais.py"),
                    "--source",
                    str(manifest_path),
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

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["corpus_schema_version"], "1.0")
        self.assertEqual(len(payload["documents"]), 2)
        self.assertEqual(len(payload["topics"]), 2)
        self.assertGreaterEqual(len(payload["chunks"]), 2)
        self.assertIn("genexus", payload["indexes"]["products"])
        self.assertIn("workwithplus", payload["indexes"]["products"])
        self.assertIn("genexus:business_component_property", payload["indexes"]["topics"])
        self.assertEqual(payload["coverage"]["document_count"], 2)
        self.assertEqual(payload["coverage"]["topic_count"], 2)
        self.assertTrue(out_exists)

    def test_buscar_docs_oficiais_cli_ranks_matches_and_filters(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest.json"
            write_docs_manifest(manifest_path)

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "buscar_docs_oficiais.py"),
                    "--manifest",
                    str(manifest_path),
                    "--query",
                    "Business Component transaction",
                    "--framework",
                    "genexus",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["match_count"], 1)
        top_match = payload["matches"][0]
        self.assertEqual(top_match["doc_id"], "genexus-business-component-property")
        self.assertIn("genexus:business_component_property", top_match["reference_topics"])
        self.assertTrue(top_match["why"])

    def test_buscar_docs_oficiais_cli_filters_by_framework_role_and_compatibility(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest.json"
            write_docs_manifest(manifest_path)

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "buscar_docs_oficiais.py"),
                    "--manifest",
                    str(manifest_path),
                    "--query",
                    "prompt",
                    "--framework-role",
                    "prompt_or_filter",
                    "--compatibility",
                    "wwp-web",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["match_count"], 1)
        self.assertEqual(payload["matches"][0]["doc_id"], "workwithplus-filter-prompt")

    def test_ingestar_docs_oficiais_cli_rejects_manifest_with_duplicate_doc_and_unknown_topic(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest-invalid.json"
            payload = {
                "manifest_schema_version": "1.0",
                "topics": [
                    {
                        "topic_id": "genexus:transaction_object",
                        "name": "Transaction object",
                        "product": "genexus",
                        "frameworks": ["genexus"],
                        "aliases": [],
                        "object_families": ["transaction"],
                        "framework_roles": [],
                        "documents": [],
                    }
                ],
                "documents": [
                    {
                        "doc_id": "duplicate-doc",
                        "product": "genexus",
                        "frameworks": ["genexus"],
                        "title": "Transaction object",
                        "url": "https://wiki.genexus.com/commwiki/wiki?48636,Category:Transaction+object+(GeneXus+16+or+prior)=",
                        "source_kind": "official",
                        "compatibility": ["gx16"],
                        "reference_topics": ["genexus:missing_topic"],
                        "object_families": ["transaction"],
                        "framework_roles": [],
                        "aliases": ["transaction"],
                        "summary": "",
                        "query_terms": ["transaction"],
                        "notes": [],
                        "last_reviewed_at": "2026-04-08",
                    },
                    {
                        "doc_id": "duplicate-doc",
                        "product": "genexus",
                        "frameworks": ["genexus"],
                        "title": "Transaction object duplicate",
                        "url": "https://wiki.genexus.com/commwiki/wiki?48636,Category:Transaction+object+(GeneXus+16+or+prior)=",
                        "source_kind": "official",
                        "compatibility": ["gx16"],
                        "reference_topics": ["genexus:transaction_object"],
                        "object_families": ["transaction"],
                        "framework_roles": [],
                        "aliases": ["transaction"],
                        "summary": "Duplicate entry.",
                        "query_terms": ["transaction"],
                        "notes": [],
                        "last_reviewed_at": "2026-04-08",
                    },
                ],
            }
            manifest_path.write_text(json.dumps(payload, ensure_ascii=True, indent=2), encoding="utf-8")

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "ingestar_docs_oficiais.py"),
                    "--source",
                    str(manifest_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate doc_id", result.stderr.lower())
        self.assertIn("unknown reference topic", result.stderr.lower())
        self.assertIn("summary", result.stderr.lower())

    def test_ingestar_docs_oficiais_cli_accepts_utf8_bom_manifest(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest-bom.json"
            out_path = temp_dir / "corpus.json"
            write_docs_manifest(manifest_path)
            payload = manifest_path.read_text(encoding="utf-8")
            manifest_path.write_text(payload, encoding="utf-8-sig")

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "ingestar_docs_oficiais.py"),
                    "--source",
                    str(manifest_path),
                    "--out",
                    str(out_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["coverage"]["document_count"], 2)

    def test_buscar_docs_oficiais_cli_reports_semantic_errors_even_with_utf8_bom_manifest(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest-invalid-bom.json"
            payload = {
                "manifest_schema_version": "1.0",
                "topics": [
                    {
                        "topic_id": "genexus:transaction_object",
                        "name": "Transaction object",
                        "product": "genexus",
                        "frameworks": ["genexus"],
                        "aliases": [],
                        "object_families": ["transaction"],
                        "framework_roles": [],
                        "documents": [],
                    }
                ],
                "documents": [
                    {
                        "doc_id": "duplicate-doc",
                        "product": "genexus",
                        "frameworks": ["genexus"],
                        "title": "Transaction object",
                        "url": "https://wiki.genexus.com/commwiki/wiki?48636,Category:Transaction+object+(GeneXus+16+or+prior)=",
                        "source_kind": "official",
                        "compatibility": ["gx16"],
                        "reference_topics": ["genexus:missing_topic"],
                        "object_families": ["transaction"],
                        "framework_roles": [],
                        "aliases": ["transaction"],
                        "summary": "Broken entry.",
                        "query_terms": ["transaction"],
                        "notes": [],
                        "last_reviewed_at": "2026-04-08",
                    },
                    {
                        "doc_id": "duplicate-doc",
                        "product": "genexus",
                        "frameworks": ["genexus"],
                        "title": "Transaction object duplicate",
                        "url": "https://wiki.genexus.com/commwiki/wiki?48636,Category:Transaction+object+(GeneXus+16+or+prior)=",
                        "source_kind": "official",
                        "compatibility": ["gx16"],
                        "reference_topics": ["genexus:transaction_object"],
                        "object_families": ["transaction"],
                        "framework_roles": [],
                        "aliases": ["transaction"],
                        "summary": "Duplicate entry.",
                        "query_terms": ["transaction"],
                        "notes": [],
                        "last_reviewed_at": "2026-04-08",
                    },
                ],
            }
            manifest_path.write_text(json.dumps(payload, ensure_ascii=True, indent=2), encoding="utf-8-sig")

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "buscar_docs_oficiais.py"),
                    "--manifest",
                    str(manifest_path),
                    "--query",
                    "transaction",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate doc_id", result.stderr.lower())
        self.assertIn("unknown reference topic", result.stderr.lower())
        self.assertNotIn("utf-8 bom", result.stderr.lower())

    def test_catalog_reference_topics_resolve_to_real_manifest_topics(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            from testes.test_genexus_platform import write_strong_catalog_xpz

            xpz_path = temp_dir / "catalogo.xpz"
            write_strong_catalog_xpz(xpz_path)

            result = subprocess.run(
                [PYTHON, str(ROOT / "utilitarios" / "catalogar_objetos_genexus.py"), str(xpz_path), "--json"],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        objects = {item["name"]: item for item in payload["objects"]}
        api = objects["APICustomers"]
        self.assertIn("genexus:api_object", api["semantic_profile"]["reference_topics"])
        self.assertTrue(api["semantic_profile"]["reference_doc_ids"])
        self.assertIn("genexus-api-object", api["semantic_profile"]["reference_doc_ids"])

    def test_ingestar_docs_oficiais_cli_emits_knowledge_packs(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest.json"
            write_docs_manifest(manifest_path)

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "ingestar_docs_oficiais.py"),
                    "--source",
                    str(manifest_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertIn("knowledge_packs", payload)
        self.assertIn("transaction", payload["knowledge_packs"])
        self.assertIn("web_panel", payload["knowledge_packs"])

    def test_validate_human_projection_flags_missing_manifest_document(self) -> None:
        from utilitarios.docs_official_corpus import validate_human_docs_projection

        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest.json"
            projection_path = temp_dir / "catalogo-fontes.md"
            write_docs_manifest(manifest_path)
            write_human_projection(
                projection_path,
                ["https://wiki.genexus.com/commwiki/wiki?9548,Business+Component+property="],
            )

            report = validate_human_docs_projection(
                manifest_path,
                human_doc_paths=[projection_path],
            )

        self.assertEqual(report["error_count"], 1)
        self.assertIn("workwithplus-filter-prompt", report["missing_by_path"][str(projection_path.resolve())][0]["doc_id"])

    def test_validate_workspace_contracts_reports_human_projection_drift(self) -> None:
        from utilitarios import workspace_contracts

        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest.json"
            projection_path = temp_dir / "catalogo-fontes.md"
            write_docs_manifest(manifest_path)
            write_human_projection(
                projection_path,
                ["https://wiki.genexus.com/commwiki/wiki?9548,Business+Component+property="],
            )

            report = workspace_contracts.validate_workspace_contracts_with_docs(
                manifest_path,
                human_projection_paths=[projection_path],
            )

        self.assertGreater(report["error_count"], 0)
        self.assertTrue(any(error["path"].endswith("catalogo-fontes.md") for error in report["errors"]))
        self.assertTrue(any("workwithplus-filter-prompt" in error["message"] for error in report["errors"]))

    def test_docs_cli_wrappers_do_not_import_genexus_platform_at_module_import_time(self) -> None:
        for module_name in [
            "utilitarios.buscar_docs_oficiais",
            "utilitarios.ingestar_docs_oficiais",
            "utilitarios.genexus_platform",
            "genexus_platform",
        ]:
            sys.modules.pop(module_name, None)

        importlib.import_module("utilitarios.buscar_docs_oficiais")
        importlib.import_module("utilitarios.ingestar_docs_oficiais")

        self.assertNotIn("utilitarios.genexus_platform", sys.modules)
        self.assertNotIn("genexus_platform", sys.modules)

    def test_validate_workspace_contracts_reports_docs_manifest_errors(self) -> None:
        from utilitarios import workspace_contracts

        with make_workspace_tempdir() as temp_dir:
            manifest_path = temp_dir / "docs-manifest-invalid.json"
            payload = {
                "manifest_schema_version": "1.0",
                "topics": [],
                "documents": [
                    {
                        "doc_id": "doc-without-summary",
                        "product": "genexus",
                        "frameworks": ["genexus"],
                        "title": "Procedure Source",
                        "url": "https://wiki.genexus.com/commwiki/wiki?6664,Procedure+Source=",
                        "source_kind": "official",
                        "compatibility": ["gx18"],
                        "reference_topics": ["genexus:procedure_source"],
                        "object_families": ["procedure"],
                        "framework_roles": [],
                        "aliases": ["procedure source"],
                        "summary": "",
                        "query_terms": ["procedure source"],
                        "notes": [],
                        "last_reviewed_at": "2026-04-08",
                    }
                ],
            }
            manifest_path.write_text(json.dumps(payload, ensure_ascii=True, indent=2), encoding="utf-8")

            report = workspace_contracts.validate_workspace_contracts(docs_manifest_path=manifest_path)

        self.assertGreater(report["error_count"], 0)
        self.assertTrue(any(error["path"].endswith("docs-manifest-invalid.json") for error in report["errors"]))
        self.assertTrue(any("summary" in error["message"].lower() for error in report["errors"]))


if __name__ == "__main__":
    unittest.main()
