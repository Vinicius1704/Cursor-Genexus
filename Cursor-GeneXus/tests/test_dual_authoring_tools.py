from __future__ import annotations

import json
import shutil
import subprocess
import sys
import textwrap
import unittest
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4

from utilities.front_matter import front_matter_scalar, parse_front_matter_file
from utilities.workspace_contracts import FORBIDDEN_MEMORY_TOKENS


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
WORKSPACE_TEMP_ROOT = ROOT / "artifacts" / "temporary"
PORTAL_ROOT = ROOT / "documentation" / "genexus-portal"
SKILLS_ROOT = ROOT / "skills-in-preparation"
SKILL_ALLOWED_SCOPES = {"generic", "k2b", "wwp", "xpz"}


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-authoring-generic-{uuid4().hex}"
    temp_dir.mkdir(parents=True, exist_ok=False)
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def write_fake_kb(
    kb_dir: Path,
    *,
    theme: str,
    k2b_status: str | None,
    navigation_objects: list[tuple[str, str]],
    installation_path: str = r"C:\Program Files (x86)\GeneXus\GeneXus18",
) -> None:
    k2b_status_line = f"K2BToolsStatus={k2b_status}\n" if k2b_status else ""
    (kb_dir / "model.ini").write_text(
        textwrap.dedent(
            f"""\
            [DataStores0002]
            DataStore0001=Default 1
            DataStore0002=GAM 0
            LastDS=2
            [MODEL 002]
            Name=Design
            ModelType=Design
            Theme={theme}
            IntegratedSecurityLevel=SecurityHigh
            {k2b_status_line}IntegratedSecurityLoginWeb=LoginExample
            """
        ),
        encoding="utf-8",
    )
    (kb_dir / "knowledgebase.connection").write_text(
        "<Connection><DBName>FakeDB</DBName><ServerInstance>FakeServer</ServerInstance><IntegratedSecurity>true</IntegratedSecurity><Directory>Data001</Directory></Connection>",
        encoding="utf-8",
    )
    (kb_dir / "fixture.gxw").write_text(
        (
            "<GX>"
            "<FriendlyName>GeneXus</FriendlyName>"
            "<FriendlyVersion>18.0.187794 U14</FriendlyVersion>"
            "<ProductVersion>18</ProductVersion>"
            "<VersionNumber>18.0</VersionNumber>"
            f"<InstallationPath>{installation_path}</InstallationPath>"
            "</GX>"
        ),
        encoding="utf-8",
    )
    nav_entries = "".join(
        f"<Object><ObjName>{name}</ObjName><ObjNavig>{navigation_path}</ObjNavig></Object>"
        for name, navigation_path in navigation_objects
    )
    (kb_dir / "nav_objs.xml").write_text(f"<Root>{nav_entries}</Root>", encoding="utf-8")
    (kb_dir / "iar_objs.xml").write_text("<Root />", encoding="utf-8")


class GenericAuthoringProfilesTests(unittest.TestCase):
    def test_resolve_kb_target_requires_explicit_existing_directory(self) -> None:
        from utilities.genexus_kb_readonly import resolve_kb_target

        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-explicita"
            kb_dir.mkdir()

            resolved = resolve_kb_target(kb_dir)

            self.assertEqual(resolved.actual_path, kb_dir.resolve())
            self.assertEqual(resolved.display_path, str(kb_dir.resolve()))

            with self.assertRaises(FileNotFoundError):
                resolve_kb_target(Path(r"C:\KBs\ProjetoExterno"))

    def test_catalog_authoring_objects_uses_generic_heuristics_for_k2b(self) -> None:
        from utilities.genexus_authoring_profiles import catalog_authoring_objects

        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-k2b"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="AriesCustom",
                k2b_status="Active",
                installation_path=r"C:\Program Files (x86)\Genexus U14 K2B Tools",
                navigation_objects=[
                    ("K2BEntityServicesSalesOrder", r"GXSPC002\GEN41\NVG\K2BEntityServicesSalesOrder.xml"),
                    ("K2BFSG.MenuBridge", r"GXSPC002\GEN41\NVG\K2BFSG\MenuBridge.xml"),
                    ("WWSalesOrder", r"GXSPC002\GEN41\NVG\WWSalesOrder.xml"),
                    ("prAPISalesOrderCrud", r"GXSPC002\GEN41\NVG\prAPISalesOrderCrud.xml"),
                ],
            )

            payload = catalog_authoring_objects(kb_dir, stack_profile="k2b")

        exemplar_names = {item["name"] for item in payload["candidate_exemplars"]}
        self.assertEqual(payload["stack_profile"], "k2b")
        self.assertIn("K2BEntityServicesSalesOrder", exemplar_names)
        self.assertIn("WWSalesOrder", exemplar_names)
        normalized_payload = json.dumps(payload, ensure_ascii=True).lower()
        for token in FORBIDDEN_MEMORY_TOKENS:
            self.assertNotIn(token, normalized_payload)

    def test_catalog_authoring_objects_uses_generic_heuristics_for_wwp(self) -> None:
        from utilities.genexus_authoring_profiles import catalog_authoring_objects

        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-wwp"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="WorkWithPlusDS",
                k2b_status=None,
                navigation_objects=[
                    ("WWContact", r"GXSPC034\GEN41\NVG\WWContact.xml"),
                    ("WWServiceRequest", r"GXSPC034\GEN41\NVG\WWServiceRequest.xml"),
                    ("WWPBaseObjects.LoadMenu_GAMMenu", r"GXSPC034\GEN41\NVG\WWPBaseObjects\LoadMenu_GAMMenu.xml"),
                    ("WorkWithPlus.DynamicForms.FormWizard", r"GXSPC034\GEN41\NVG\WorkWithPlus\DynamicForms\FormWizard.xml"),
                ],
            )

            payload = catalog_authoring_objects(kb_dir, stack_profile="wwp")

        exemplar_names = {item["name"] for item in payload["candidate_exemplars"]}
        self.assertEqual(payload["stack_profile"], "wwp")
        self.assertIn("WWContact", exemplar_names)
        self.assertIn("WorkWithPlus.DynamicForms.FormWizard", exemplar_names)
        normalized_payload = json.dumps(payload, ensure_ascii=True).lower()
        for token in FORBIDDEN_MEMORY_TOKENS:
            self.assertNotIn(token, normalized_payload)

    def test_export_workspace_catalog_exposes_only_generic_scopes(self) -> None:
        from utilities.workspace_contracts import export_workspace_catalog

        payload = export_workspace_catalog("all")

        skill_records = [record for record in payload["records"] if record["fonte_tipo"] == "skill"]
        self.assertGreater(len(skill_records), 0)
        self.assertTrue(all(record["kb_scope"] in SKILL_ALLOWED_SCOPES for record in skill_records))


class GenericCliTests(unittest.TestCase):
    def test_catalogar_objetos_autoria_cli_requires_explicit_kb_dir(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-wwp"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="WorkWithPlusDS",
                k2b_status=None,
                navigation_objects=[("WWContact", r"GXSPC034\GEN41\NVG\WWContact.xml")],
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilities" / "catalogar_objetos_autoria.py"),
                    "--kb-dir",
                    str(kb_dir),
                    "--stack",
                    "wwp",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["kb_directory"], str(kb_dir.resolve()))

    def test_removed_case_specific_clis_are_absent(self) -> None:
        self.assertFalse(any((ROOT / "utilities").glob("analyze_*.py")))


class GenericDocumentationStructureTests(unittest.TestCase):
    def test_workspace_contract_validator_reports_no_errors(self) -> None:
        from utilities.workspace_contracts import validate_workspace_contracts

        payload = validate_workspace_contracts()

        self.assertEqual(payload["error_count"], 0, msg=json.dumps(payload, ensure_ascii=True, indent=2))

    def test_workspace_contract_validator_flags_pseudonymized_third_party_memory(self) -> None:
        from utilities.workspace_contracts import validate_forbidden_workspace_tokens

        with make_workspace_tempdir() as temp_dir:
            forbidden_path = temp_dir / f"{FORBIDDEN_MEMORY_TOKENS[4]}-dossie.md"
            forbidden_path.write_text(f"{FORBIDDEN_MEMORY_TOKENS[5]} e um identificador proibido.", encoding="utf-8")

            errors = validate_forbidden_workspace_tokens([forbidden_path])

        self.assertGreater(len(errors), 0)
        self.assertTrue(any("forbidden" in error["message"].lower() for error in errors))

    def test_workspace_contract_validator_flags_portuguese_directory_names(self) -> None:
        from utilities.workspace_contracts import validate_directory_names_are_english

        with make_workspace_tempdir() as temp_dir:
            forbidden_dir = temp_dir / "documentacao" / "analises"
            forbidden_dir.mkdir(parents=True, exist_ok=True)
            forbidden_path = forbidden_dir / "exemplo.md"
            forbidden_path.write_text("conteudo generico", encoding="utf-8")

            errors = validate_directory_names_are_english([forbidden_path])

        self.assertGreater(len(errors), 0)
        self.assertTrue(any("portuguese directory names" in error["message"].lower() for error in errors))

    def test_workspace_contract_validator_flags_hybrid_editorial_terms(self) -> None:
        from utilities.workspace_contracts import validate_core_editorial_language

        with make_workspace_tempdir() as temp_dir:
            hybrid_doc = temp_dir / "readme.md"
            hybrid_doc.write_text("Esta documentation generica ainda mistura idiomas.", encoding="utf-8")

            errors = validate_core_editorial_language([hybrid_doc])

        self.assertGreater(len(errors), 0)
        self.assertTrue(any("hybrid editorial term" in error["message"].lower() for error in errors))

    def test_skill_validator_flags_duplicate_front_matter_items(self) -> None:
        from utilities.workspace_contracts import validate_skill_document

        with make_workspace_tempdir() as temp_dir:
            skill_path = temp_dir / "SKILL.md"
            skill_path.write_text(
                textwrap.dedent(
                    """\
                    ---
                    id: exemplo
                    titulo: Exemplo
                    stack_profile: generic
                    skill_type: analysis
                    kb_scope: generic
                    frameworks:
                      - genexus
                    fontes_principais:
                      - ./referencia.md
                    relacionados: []
                    maturidade: operational
                    tags:
                      - exemplo
                      - exemplo
                    ---

                    ## Purpose
                    texto

                    ## When to use
                    texto

                    ## Primary references
                    texto

                    ## Workflow
                    texto

                    ## Guardrails
                    texto

                    ## Outputs
                    texto

                    ## Handoff
                    texto
                    """
                ),
                encoding="utf-8",
            )
            (temp_dir / "referencia.md").write_text("ref", encoding="utf-8")

            errors = validate_skill_document(skill_path)

        self.assertGreater(len(errors), 0)
        self.assertTrue(any("contains duplicates" in error["message"].lower() for error in errors))

    def test_portal_documents_do_not_reference_case_specific_volumes(self) -> None:
        portal_readme = PORTAL_ROOT / "README.md"
        text = portal_readme.read_text(encoding="utf-8-sig").lower()

        for token in FORBIDDEN_MEMORY_TOKENS:
            self.assertNotIn(token, text)

    def test_all_skills_use_generic_contract_scopes(self) -> None:
        for path in sorted(SKILLS_ROOT.glob("*/SKILL.md")):
            with self.subTest(path=path):
                front_matter, _ = parse_front_matter_file(path)
                self.assertIn(front_matter_scalar(front_matter, "kb_scope"), SKILL_ALLOWED_SCOPES)


if __name__ == "__main__":
    unittest.main()
