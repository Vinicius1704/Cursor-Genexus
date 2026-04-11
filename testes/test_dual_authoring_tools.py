from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import textwrap
import unittest
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
WORKSPACE_TEMP_ROOT = ROOT / "artefatos" / "temporarios"
PORTAL_ROOT = ROOT / "documentacao" / "portal-genexus"
SKILLS_ROOT = ROOT / "habilidades-em-preparacao"

from utilitarios.genexus_kb_readonly import resolve_documented_kb_alias
from utilitarios.genexus_authoring_profiles import K2B_INSTALL_PATH, WWP_INSTALL_PATH
from utilitarios.front_matter import front_matter_scalar, parse_front_matter_file

REAL_AURORA_KB = resolve_documented_kb_alias("external-project")
REAL_BOREAL_KB = resolve_documented_kb_alias("externalproject")
SKILL_REQUIRED_FIELDS = {
    "id",
    "titulo",
    "stack_profile",
    "skill_type",
    "kb_scope",
    "frameworks",
    "fontes_principais",
    "relacionados",
    "maturidade",
    "tags",
}
SKILL_REQUIRED_SECTIONS = {
    "## Purpose",
    "## When to use",
    "## Primary references",
    "## Workflow",
    "## Guardrails",
    "## Outputs",
    "## Handoff",
}
SKILL_ALLOWED_STACKS = {"generic", "k2b", "wwp"}
SKILL_ALLOWED_TYPES = {"triage", "analysis", "adapter", "authoring", "validation", "orchestration"}
SKILL_ALLOWED_SCOPES = {"generic", "external-project", "externalproject", "xpz"}
SKILL_ALLOWED_FRAMEWORKS = {"genexus", "gam", "k2btools", "workwithplus"}
SKILL_ALLOWED_MATURITY = {"seed", "operational", "audited"}
PORTAL_REQUIRED_FIELDS = {
    "id",
    "titulo",
    "tipo",
    "stack_profile",
    "frameworks",
    "confianca_maxima",
    "fontes_principais",
    "relacionados",
    "tags",
}
PORTAL_ALLOWED_TYPES = {"portal", "volume", "capitulo", "apendice"}
PORTAL_ALLOWED_CONFIDENCE = {"confirmado", "sinal forte", "sinal fraco", "desconhecido"}


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-dual-authoring-{uuid4().hex}"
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
            {k2b_status_line}IntegratedSecurityLoginWeb=GAMExampleLogin
            """
        ),
        encoding="utf-8",
    )
    (kb_dir / "knowledgebase.connection").write_text(
        "<Connection><DBName>FakeDB</DBName><ServerInstance>FakeServer</ServerInstance><IntegratedSecurity>true</IntegratedSecurity><Directory>Data001</Directory></Connection>",
        encoding="utf-8",
    )
    (kb_dir / "fake.gxw").write_text(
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


class DualAuthoringProfilesTests(unittest.TestCase):
    def test_resolve_documented_kb_alias_prefers_stack_signals_without_real_names(self) -> None:
        from utilitarios.genexus_kb_readonly import resolve_documented_kb_alias

        with make_workspace_tempdir() as temp_dir:
            kb_root = temp_dir / "KBs"
            kb_root.mkdir()
            k2b_kb = kb_root / "ProjetoK2B"
            wwp_kb = kb_root / "ProjetoWWP"
            k2b_kb.mkdir()
            wwp_kb.mkdir()
            write_fake_kb(
                k2b_kb,
                theme="AriesCustom",
                k2b_status="Active",
                installation_path=r"C:\Program Files (x86)\Genexus U14 K2B Tools",
                navigation_objects=[("K2BFSG.FastStartGAMMenu", r"GXSPC002\GEN41\NVG\K2BFSG\FastStartGAMMenu.xml")],
            )
            write_fake_kb(
                wwp_kb,
                theme="WorkWithPlusDS",
                k2b_status=None,
                installation_path=r"C:\Program Files (x86)\GeneXus\GeneXus18",
                navigation_objects=[("PessoaWW", r"GXSPC034\GEN41\NVG\PessoaWW.xml")],
            )

            resolved = resolve_documented_kb_alias("external-project", kb_root=kb_root)

        self.assertEqual(resolved, k2b_kb.resolve())

    def test_validate_workspace_output_path_rejects_prefix_escape(self) -> None:
        from utilitarios.genexus_authoring_profiles import validate_workspace_output_path

        escape_path = ROOT / "artefatos" / "relatorios-escape" / "fora.json"

        with self.assertRaises(ValueError):
            validate_workspace_output_path(escape_path)

    def test_detect_installation_profiles_reports_both_known_stacks(self) -> None:
        from utilitarios.genexus_authoring_profiles import detect_installation_profiles

        with make_workspace_tempdir() as temp_k2b, make_workspace_tempdir() as temp_wwp:
            (temp_k2b / "GeneXus.exe").write_bytes(b"")
            (temp_wwp / "GeneXus.exe").write_bytes(b"")

            profiles = detect_installation_profiles(k2b_path=temp_k2b, wwp_path=temp_wwp)

        self.assertIn("k2b", profiles["ready_profiles"])
        self.assertIn("wwp", profiles["ready_profiles"])
        self.assertTrue(profiles["k2b_installation"]["geneXus_exe_present"])
        self.assertTrue(profiles["wwp_installation"]["geneXus_exe_present"])

    def test_catalog_authoring_objects_classifies_k2b_candidates(self) -> None:
        from utilitarios.genexus_authoring_profiles import catalog_authoring_objects

        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-k2b"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="AriesCustom",
                k2b_status="Active",
                installation_path=r"C:\Program Files (x86)\Genexus U14 K2B Tools",
                navigation_objects=[
                    ("K2BFSG.FastStartGAMMenu", r"GXSPC002\GEN41\NVG\K2BFSG\FastStartGAMMenu.xml"),
                    ("WWPedido", r"GXSPC002\GEN41\NVG\WWPedido.xml"),
                    ("prAPIClienteEmpresaCRUD", r"GXSPC002\GEN41\NVG\prAPIClienteEmpresaCRUD.xml"),
                ],
            )

            payload = catalog_authoring_objects(kb_dir, stack_profile="k2b")

        self.assertEqual(payload["stack_profile"], "k2b")
        self.assertIn("pattern", payload["object_families"])
        exemplar_names = {item["name"] for item in payload["candidate_exemplars"]}
        self.assertIn("K2BFSG.FastStartGAMMenu", exemplar_names)
        self.assertIn("WWPedido", exemplar_names)

    def test_catalog_authoring_objects_rejects_mixed_stack_usage(self) -> None:
        from utilitarios.genexus_authoring_profiles import catalog_authoring_objects

        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-k2b"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="AriesCustom",
                k2b_status="Active",
                installation_path=r"C:\Program Files (x86)\Genexus U14 K2B Tools",
                navigation_objects=[
                    ("K2BListAllStaticMenus", r"GXSPC002\GEN41\NVG\K2BListAllStaticMenus.xml"),
                ],
            )

            with self.assertRaises(ValueError):
                catalog_authoring_objects(kb_dir, stack_profile="wwp")

    def test_catalog_authoring_objects_marks_suffix_ww_entries_as_workwithplus(self) -> None:
        from utilitarios.genexus_authoring_profiles import catalog_authoring_objects

        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-wwp"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="WorkWithPlusDS",
                k2b_status=None,
                installation_path=r"C:\Program Files (x86)\GeneXus\GeneXus18",
                navigation_objects=[
                    ("PessoaWW", r"GXSPC034\GEN41\NVG\PessoaWW.xml"),
                    ("SolicitacaoServicoWW", r"GXSPC034\GEN41\NVG\SolicitacaoServicoWW.xml"),
                ],
            )

            payload = catalog_authoring_objects(kb_dir, stack_profile="wwp")

        frameworks = {item["name"]: item["framework"] for item in payload["candidate_exemplars"]}
        self.assertEqual(frameworks["PessoaWW"], "workwithplus")
        self.assertEqual(frameworks["SolicitacaoServicoWW"], "workwithplus")

    def test_catalog_authoring_objects_keeps_wwp_catalog_curated(self) -> None:
        from utilitarios.genexus_authoring_profiles import catalog_authoring_objects

        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-wwp-focused"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="WorkWithPlusDS",
                k2b_status=None,
                installation_path=r"C:\Program Files (x86)\GeneXus\GeneXus18",
                navigation_objects=[
                    ("WWPBaseObjects.WWP_SelectImportEasyCollector", r"GXSPC034\GEN41\NVG\WWPBaseObjects\WWP_SelectImportEasyCollector.xml"),
                    ("WWPBaseObjects.LoadMenu_GAMMenu", r"GXSPC034\GEN41\NVG\WWPBaseObjects\LoadMenu_GAMMenu.xml"),
                    ("WWPBaseObjects.WorkWithPlusMasterPage", r"GXSPC034\GEN41\NVG\WWPBaseObjects\WorkWithPlusMasterPage.xml"),
                    ("WorkWithPlus.DynamicForms.WWP_FormWW", r"GXSPC034\GEN41\NVG\WorkWithPlus\DynamicForms\WWP_FormWW.xml"),
                    ("WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC", r"GXSPC034\GEN41\NVG\WorkWithPlus\DynamicForms\WWP_DF_Wizard_WC.xml"),
                    ("WorkWithPlus.DynamicForms.WWP_DF_Text_WC", r"GXSPC034\GEN41\NVG\WorkWithPlus\DynamicForms\WWP_DF_Text_WC.xml"),
                    ("GAMWWUsers", r"GXSPC034\GEN41\NVG\GAMWWUsers.xml"),
                    ("GAMWWRoles", r"GXSPC034\GEN41\NVG\GAMWWRoles.xml"),
                    ("PessoaWW", r"GXSPC034\GEN41\NVG\PessoaWW.xml"),
                    ("SolicitacaoServicoWW", r"GXSPC034\GEN41\NVG\SolicitacaoServicoWW.xml"),
                ],
            )

            payload = catalog_authoring_objects(kb_dir, stack_profile="wwp")

        exemplar_names = [item["name"] for item in payload["candidate_exemplars"]]
        self.assertEqual(
            exemplar_names,
            [
                "PessoaWW",
                "SolicitacaoServicoWW",
                "WWPBaseObjects.LoadMenu_GAMMenu",
                "WWPBaseObjects.WorkWithPlusMasterPage",
                "WorkWithPlus.DynamicForms.WWP_FormWW",
                "WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC",
                "GAMWWUsers",
                "GAMWWRoles",
            ],
        )

        route_entries = {route["route_id"]: route["entry_objects"] for route in payload["training_routes"]}
        self.assertEqual(
            route_entries["wwp-dynamic-forms"],
            [
                "WorkWithPlus.DynamicForms.WWP_FormWW",
                "WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC",
            ],
        )
        self.assertEqual(
            route_entries["wwp-masterpage-menu-gam"],
            [
                "WWPBaseObjects.LoadMenu_GAMMenu",
                "GAMWWUsers",
                "GAMWWRoles",
            ],
        )
        self.assertEqual(
            route_entries["wwp-workwith-custom"],
            [
                "PessoaWW",
                "SolicitacaoServicoWW",
                "WorkWithPlus.DynamicForms.WWP_FormWW",
            ],
        )

    def test_build_confidence_matrix_returns_stable_structure(self) -> None:
        from utilitarios.genexus_authoring_profiles import build_confidence_matrix

        payload = build_confidence_matrix(stack_profile="generic")

        self.assertEqual(payload["stack_profile"], "generic")
        self.assertGreaterEqual(len(payload["topics"]), 4)
        self.assertIn("coverage_summary", payload)
        self.assertIn("missing_evidence", payload)
        self.assertIn("warnings", payload)

    def test_render_confidence_matrix_markdown_humanizes_status_and_explains_gaps(self) -> None:
        from utilitarios.genexus_authoring_profiles import build_confidence_matrix, render_confidence_matrix_markdown

        payload = build_confidence_matrix(stack_profile="generic")
        markdown = render_confidence_matrix_markdown(payload)

        self.assertIn("status=`sinal forte`", markdown)
        self.assertIn("status=`sinal fraco`", markdown)
        self.assertNotIn("status=`strong_signal`", markdown)
        self.assertIn("## Lacunas residuais", markdown)
        self.assertIn("motivo:", markdown)
        self.assertIn("criterio de saida:", markdown)

    def test_export_training_corpus_records_include_stack_profile(self) -> None:
        from utilitarios.genexus_authoring_profiles import export_training_corpus_records

        records = export_training_corpus_records(stack_profile="all")

        self.assertGreater(len(records), 0)
        self.assertTrue(all("stack_profile" in record for record in records))
        self.assertTrue(any(record["stack_profile"] == "k2b" for record in records))
        self.assertTrue(any(record["stack_profile"] == "wwp" for record in records))
        skill_records = [record for record in records if record["fonte_tipo"] == "skill"]
        self.assertGreater(len(skill_records), 0)
        self.assertTrue(all("skill_type" in record for record in skill_records))
        self.assertTrue(all("kb_scope" in record for record in skill_records))
        self.assertTrue(all("maturidade" in record for record in skill_records))


class DualAuthoringCliTests(unittest.TestCase):
    def test_inspect_genexus_kb_cli_accepts_documented_alias_via_env_override(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "cliente-real-k2b"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="AriesCustom",
                k2b_status="Active",
                installation_path=r"C:\Program Files (x86)\Genexus U14 K2B Tools",
                navigation_objects=[("K2BFSG.FastStartGAMMenu", r"GXSPC002\GEN41\NVG\K2BFSG\FastStartGAMMenu.xml")],
            )

            result = subprocess.run(
                [PYTHON, str(ROOT / "utilitarios" / "inspect_genexus_kb.py"), r"C:\KBs\ExternalProject"],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
                env={**os.environ, "CURSOR_GENEXUS_AURORA_ERP_KB_DIR": str(kb_dir)},
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn(r"KB: C:\KBs\ExternalProject", result.stdout)
        self.assertNotIn(str(kb_dir), result.stdout)

    def test_search_nav_objects_cli_accepts_documented_alias_via_env_override(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "cliente-real-k2b"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="AriesCustom",
                k2b_status="Active",
                installation_path=r"C:\Program Files (x86)\Genexus U14 K2B Tools",
                navigation_objects=[("WWPedido", r"GXSPC002\GEN41\NVG\WWPedido.xml")],
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "search_nav_objects.py"),
                    r"C:\KBs\ExternalProject",
                    "--query",
                    "WWPedido",
                    "--kind",
                    "wwp",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
                env={**os.environ, "CURSOR_GENEXUS_AURORA_ERP_KB_DIR": str(kb_dir)},
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["kb_directory"], r"C:\KBs\ExternalProject")
        self.assertEqual(payload["match_count"], 1)
        self.assertNotIn(str(kb_dir), result.stdout)

    def test_catalogar_objetos_autoria_cli_accepts_documented_alias_via_env_override(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "cliente-real-wwp"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="WorkWithPlusDS",
                k2b_status=None,
                installation_path=r"C:\Program Files (x86)\GeneXus\GeneXus18",
                navigation_objects=[
                    ("PessoaWW", r"GXSPC034\GEN41\NVG\PessoaWW.xml"),
                    ("GAMWWUsers", r"GXSPC034\GEN41\NVG\GAMWWUsers.xml"),
                ],
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "catalogar_objetos_autoria.py"),
                    "--kb-dir",
                    r"C:\KBs\ExternalProject",
                    "--stack",
                    "wwp",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
                env={**os.environ, "CURSOR_GENEXUS_BOREAL_KB_DIR": str(kb_dir)},
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["kb_directory"], r"C:\KBs\ExternalProject")
        self.assertTrue(payload["genexus_version"]["file"].startswith(r"C:\KBs\ExternalProject"))
        self.assertNotIn(str(kb_dir), result.stdout)

    def test_analyze_externalproject_kb_wrapper_hides_real_local_path(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "cliente-real-externalproject"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="WorkWithPlusDS",
                k2b_status=None,
                installation_path=r"C:\Program Files (x86)\GeneXus\GeneXus18",
                navigation_objects=[
                    ("PessoaWW", r"GXSPC034\GEN41\NVG\PessoaWW.xml"),
                    ("SolicitacaoServicoWW", r"GXSPC034\GEN41\NVG\SolicitacaoServicoWW.xml"),
                ],
            )

            result = subprocess.run(
                [PYTHON, str(ROOT / "utilitarios" / "analyze_externalproject_kb.py")],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
                env={**os.environ, "CURSOR_GENEXUS_BOREAL_KB_DIR": str(kb_dir)},
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["kb_directory"], r"C:\KBs\ExternalProject")
        self.assertNotIn(str(kb_dir), result.stdout)

    def test_verificar_perfis_genexus_cli_emits_json(self) -> None:
        result = subprocess.run(
            [PYTHON, str(ROOT / "utilitarios" / "verificar_perfis_genexus.py"), "--json"],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertIn("ready_profiles", payload)
        self.assertIn("k2b_installation", payload)
        self.assertIn("wwp_installation", payload)

    def test_validar_contratos_workspace_cli_emits_json(self) -> None:
        result = subprocess.run(
            [PYTHON, str(ROOT / "utilitarios" / "validar_contratos_workspace.py"), "--json"],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["error_count"], 0, msg=json.dumps(payload, ensure_ascii=True, indent=2))
        self.assertIn("skill_documents", payload["counts"])
        self.assertIn("portal_documents", payload["counts"])

    def test_exportar_catalogo_workspace_cli_emits_json(self) -> None:
        result = subprocess.run(
            [PYTHON, str(ROOT / "utilitarios" / "exportar_catalogo_workspace.py"), "--stack", "all", "--json"],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["stack_profile"], "all")
        self.assertGreater(payload["record_count"], 0)
        self.assertIn("records", payload)


class DualAuthoringStructureTests(unittest.TestCase):
    def test_workspace_contract_validator_reports_no_errors(self) -> None:
        from utilitarios.workspace_contracts import validate_workspace_contracts

        payload = validate_workspace_contracts()

        self.assertEqual(payload["error_count"], 0, msg=json.dumps(payload, ensure_ascii=True, indent=2))
        self.assertEqual(payload["errors"], [])

    def test_workspace_contract_validator_flags_forbidden_non_anonymized_tokens(self) -> None:
        from utilitarios.workspace_contracts import validate_forbidden_workspace_tokens

        with make_workspace_tempdir() as tmp_dir:
            forbidden_name = "".join(chr(value) for value in (116, 101, 111, 99, 111, 109, 112))
            forbidden_path = Path(tmp_dir) / f"{forbidden_name}-fixture.txt"
            forbidden_path.write_text(f"Projeto {forbidden_name} precisa ser anonimizado.", encoding="utf-8")

            errors = validate_forbidden_workspace_tokens([forbidden_path])

        self.assertGreater(len(errors), 0)
        self.assertTrue(any("forbidden non-anonymized identifier" in error["message"] for error in errors))

    def test_workspace_catalog_export_includes_portal_skills_and_matrices(self) -> None:
        from utilitarios.workspace_contracts import export_workspace_catalog

        payload = export_workspace_catalog("all")

        self.assertEqual(payload["stack_profile"], "all")
        self.assertGreater(payload["record_count"], 0)
        source_types = {record["fonte_tipo"] for record in payload["records"]}
        self.assertTrue({"portal", "skill", "matrix"}.issubset(source_types))

        skill_records = [record for record in payload["records"] if record["fonte_tipo"] == "skill"]
        self.assertGreater(len(skill_records), 0)
        self.assertTrue(all(record["skill_type"] in SKILL_ALLOWED_TYPES for record in skill_records))
        self.assertTrue(all(record["maturidade"] in SKILL_ALLOWED_MATURITY for record in skill_records))
        self.assertTrue(all(record["kb_scope"] in SKILL_ALLOWED_SCOPES for record in skill_records))

    def test_owned_portal_documents_match_volume_stack_profile(self) -> None:
        expectations = {
            PORTAL_ROOT / "v01-fundamentos": "generic",
            PORTAL_ROOT / "v02-atlas-external-project": "generic",
            PORTAL_ROOT / "v03-frameworks-e-padroes": "generic",
            PORTAL_ROOT / "v04-operacao-e-diagnostico": "generic",
            PORTAL_ROOT / "v05-casos-guiados": "generic",
            PORTAL_ROOT / "v06-referencias-e-apendices": "generic",
            PORTAL_ROOT / "v07-fundamentos-de-autoria": "generic",
            PORTAL_ROOT / "v08-trilha-k2btools": "k2b",
            PORTAL_ROOT / "v09-trilha-workwithplus": "wwp",
        }

        for folder, expected_stack_profile in expectations.items():
            for path in sorted(folder.rglob("*.md")):
                with self.subTest(path=path):
                    front_matter, _ = parse_front_matter_file(path)
                    stack_profile = front_matter_scalar(front_matter, "stack_profile")
                    self.assertEqual(
                        stack_profile,
                        expected_stack_profile,
                        msg=f"{path} should declare stack_profile {expected_stack_profile}.",
                    )

    def test_all_portal_documents_follow_contract_schema(self) -> None:
        for path in sorted(PORTAL_ROOT.rglob("*.md")):
            with self.subTest(path=path):
                front_matter, _ = parse_front_matter_file(path)
                self.assertTrue(PORTAL_REQUIRED_FIELDS.issubset(front_matter.keys()), msg=f"{path} is missing portal fields.")
                self.assertIn(front_matter["tipo"], PORTAL_ALLOWED_TYPES, msg=f"{path} has invalid tipo.")
                self.assertIn(front_matter["stack_profile"], SKILL_ALLOWED_STACKS, msg=f"{path} has invalid stack_profile.")
                self.assertIn(
                    front_matter["confianca_maxima"],
                    PORTAL_ALLOWED_CONFIDENCE,
                    msg=f"{path} has invalid confianca_maxima.",
                )
                frameworks = front_matter["frameworks"]
                self.assertIsInstance(frameworks, list, msg=f"{path} frameworks must be a list.")
                self.assertTrue(set(frameworks).issubset(SKILL_ALLOWED_FRAMEWORKS), msg=f"{path} has invalid frameworks.")

    def test_all_skills_follow_contract_schema(self) -> None:
        for path in sorted(SKILLS_ROOT.glob("*/SKILL.md")):
            with self.subTest(path=path):
                front_matter, _ = parse_front_matter_file(path)
                text = path.read_text(encoding="utf-8-sig")
                self.assertTrue(SKILL_REQUIRED_FIELDS.issubset(front_matter.keys()), msg=f"{path} is missing skill fields.")
                self.assertIn(front_matter["stack_profile"], SKILL_ALLOWED_STACKS, msg=f"{path} has invalid stack_profile.")
                self.assertIn(front_matter["skill_type"], SKILL_ALLOWED_TYPES, msg=f"{path} has invalid skill_type.")
                self.assertIn(front_matter["kb_scope"], SKILL_ALLOWED_SCOPES, msg=f"{path} has invalid kb_scope.")
                self.assertIn(front_matter["maturidade"], SKILL_ALLOWED_MATURITY, msg=f"{path} has invalid maturidade.")
                frameworks = front_matter["frameworks"]
                self.assertIsInstance(frameworks, list, msg=f"{path} frameworks must be a list.")
                self.assertTrue(set(frameworks).issubset(SKILL_ALLOWED_FRAMEWORKS), msg=f"{path} has invalid frameworks.")
                for section in SKILL_REQUIRED_SECTIONS:
                    self.assertIn(section, text, msg=f"{path} is missing section {section}.")

    def test_legacy_skills_follow_contract_schema(self) -> None:
        legacy_paths = [
            SKILLS_ROOT / "genexus-framework-triage" / "SKILL.md",
            SKILLS_ROOT / "genexus-kb-readonly" / "SKILL.md",
            SKILLS_ROOT / "genexus-menu-security" / "SKILL.md",
            SKILLS_ROOT / "genexus-xpz-dadoscarga" / "SKILL.md",
            SKILLS_ROOT / "external-project-analise" / "SKILL.md",
            SKILLS_ROOT / "external-project-kb-adapter" / "SKILL.md",
        ]

        for path in legacy_paths:
            with self.subTest(path=path):
                front_matter, _ = parse_front_matter_file(path)
                text = path.read_text(encoding="utf-8-sig")
                self.assertTrue(SKILL_REQUIRED_FIELDS.issubset(front_matter.keys()), msg=f"{path} is missing skill fields.")
                for section in SKILL_REQUIRED_SECTIONS:
                    self.assertIn(section, text, msg=f"{path} is missing section {section}.")

    def test_generic_and_k2b_laboratory_chapters_stay_isolated(self) -> None:
        generic_lab = (
            PORTAL_ROOT / "v07-fundamentos-de-autoria" / "06-laboratorios-generic-e-segregacao.md"
        )
        k2b_lab = PORTAL_ROOT / "v08-trilha-k2btools" / "03-laboratorio-k2b-e-segregacao.md"
        wwp_lab = PORTAL_ROOT / "v09-trilha-workwithplus" / "08-laboratorio-wwp-e-segregacao.md"

        generic_text = generic_lab.read_text(encoding="utf-8-sig")
        k2b_text = k2b_lab.read_text(encoding="utf-8-sig")
        wwp_text = wwp_lab.read_text(encoding="utf-8-sig")

        self.assertIn("stack_profile: generic", generic_text)
        self.assertIn("stack_profile: k2b", k2b_text)
        self.assertIn("stack_profile: wwp", wwp_text)

        for forbidden in [
            "K2BTools",
            "K2BToolsStatus",
            "K2BListAll",
            "K2BFSG",
            "Genexus U14 K2B Tools",
            "GeneXus18",
            "WorkWithPlus",
            "DynamicForms",
        ]:
            self.assertNotIn(forbidden, generic_text, msg=f"Generic lab should not mention {forbidden}.")

        for forbidden in [
            "GeneXus18",
            "WorkWithPlus",
            "DynamicForms",
            "WWPBaseObjects",
            "WorkWithPlusDS",
            "GeneXus U14 K2B Tools",
        ]:
            self.assertNotIn(forbidden, k2b_text, msg=f"K2B lab should not mention {forbidden}.")

        for expected in ["K2BTools", "K2BToolsStatus", "K2BListAll", "K2BFSG", "GAM"]:
            self.assertIn(expected, k2b_text, msg=f"K2B lab should mention {expected}.")

        for forbidden in [
            "Genexus U14 K2B Tools",
            "AriesCustom",
            "K2BToolsStatus",
        ]:
            self.assertNotIn(forbidden, wwp_text, msg=f"WWP lab should not mention {forbidden}.")

        for expected in ["WorkWithPlus", "WWPBaseObjects", "GAMWW", "PessoaWW", "Dynamic Forms"]:
            self.assertIn(expected, wwp_text, msg=f"WWP lab should mention {expected}.")


class DualAuthoringSmokeChecks(unittest.TestCase):
    @unittest.skipUnless(
        K2B_INSTALL_PATH.exists() and WWP_INSTALL_PATH.exists(),
        "Real GeneXus installations not available",
    )
    def test_real_installation_profiles_smoke(self) -> None:
        from utilitarios.genexus_authoring_profiles import detect_installation_profiles

        profiles = detect_installation_profiles()
        self.assertIn("k2b", profiles["ready_profiles"])
        self.assertIn("wwp", profiles["ready_profiles"])

    @unittest.skipUnless(REAL_AURORA_KB is not None, "ExternalProject KB alias could not be resolved locally")
    def test_real_aurora_erp_catalog_smoke(self) -> None:
        from utilitarios.genexus_authoring_profiles import catalog_authoring_objects

        assert REAL_AURORA_KB is not None
        payload = catalog_authoring_objects(REAL_AURORA_KB, stack_profile="k2b")

        self.assertEqual(payload["stack_profile"], "k2b")
        self.assertTrue(payload["candidate_exemplars"])
        self.assertEqual(payload["pattern_signals"]["inferred_kb_profile"], "k2b")
        route_ids = {item["route_id"] for item in payload["training_routes"]}
        self.assertTrue({"k2b-menu-security", "k2b-authoring-hybrid-workwith", "k2b-procedure-api"}.issubset(route_ids))
        self.assertTrue(any(item["framework"] == "k2btools" for item in payload["candidate_exemplars"]))
        self.assertTrue(any(item["name"].lower().startswith("pr") or "api" in item["name"].lower() for item in payload["candidate_exemplars"]))

    @unittest.skipUnless(REAL_BOREAL_KB is not None, "ExternalProject KB alias could not be resolved locally")
    def test_real_externalproject_catalog_smoke(self) -> None:
        from utilitarios.genexus_authoring_profiles import catalog_authoring_objects

        assert REAL_BOREAL_KB is not None
        payload = catalog_authoring_objects(REAL_BOREAL_KB, stack_profile="wwp")

        self.assertEqual(payload["stack_profile"], "wwp")
        self.assertTrue(payload["candidate_exemplars"])
        self.assertEqual(payload["pattern_signals"]["inferred_kb_profile"], "wwp")
        route_ids = {item["route_id"] for item in payload["training_routes"]}
        self.assertTrue({"wwp-dynamic-forms", "wwp-masterpage-menu-gam", "wwp-workwith-custom"}.issubset(route_ids))
        self.assertTrue(any(item["framework"] == "workwithplus" for item in payload["candidate_exemplars"]))
        self.assertTrue(any(item["name"].lower().endswith("ww") for item in payload["candidate_exemplars"]))


if __name__ == "__main__":
    unittest.main()
