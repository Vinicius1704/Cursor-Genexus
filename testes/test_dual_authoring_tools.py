from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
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
REAL_TEOCOMP_KB = Path(r"C:\KBs\ExternalProject")
REAL_KARPAT_KB = Path(r"C:\KBs\ExternalProject")


def parse_front_matter_scalar(path: Path, field_name: str) -> str | None:
    text = path.read_text(encoding="utf-8-sig")
    if not text.startswith("---\n"):
        raise AssertionError(f"{path} is missing YAML front matter.")

    _, front_matter, _ = text.split("---", 2)
    lines = front_matter.splitlines()
    for line in lines:
        if line.startswith(f"{field_name}:"):
            return line.split(":", 1)[1].strip().strip('"')
    return None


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
    def test_validate_workspace_output_path_rejects_prefix_escape(self) -> None:
        from utilitarios.genexus_authoring_profiles import validate_workspace_output_path

        escape_path = ROOT / "artefatos" / "relatorios-escape" / "fora.json"

        with self.assertRaises(ValueError):
            validate_workspace_output_path(escape_path)

    def test_detect_installation_profiles_reports_both_known_stacks(self) -> None:
        from utilitarios.genexus_authoring_profiles import detect_installation_profiles

        profiles = detect_installation_profiles()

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

    def test_export_training_corpus_records_include_stack_profile(self) -> None:
        from utilitarios.genexus_authoring_profiles import export_training_corpus_records

        records = export_training_corpus_records(stack_profile="all")

        self.assertGreater(len(records), 0)
        self.assertTrue(all("stack_profile" in record for record in records))
        self.assertTrue(any(record["stack_profile"] == "k2b" for record in records))
        self.assertTrue(any(record["stack_profile"] == "wwp" for record in records))


class DualAuthoringCliTests(unittest.TestCase):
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


class DualAuthoringStructureTests(unittest.TestCase):
    def test_new_portal_volumes_exist_and_declare_stack_profile(self) -> None:
        paths = [
            PORTAL_ROOT / "v07-fundamentos-de-autoria" / "README.md",
            PORTAL_ROOT / "v08-trilha-k2btools" / "README.md",
            PORTAL_ROOT / "v09-trilha-workwithplus" / "README.md",
        ]

        for path in paths:
            self.assertTrue(path.exists(), msg=f"Missing portal volume: {path}")
            stack_profile = parse_front_matter_scalar(path, "stack_profile")
            self.assertIn(stack_profile, {"generic", "k2b", "wwp"})

    def test_owned_portal_documents_match_volume_stack_profile(self) -> None:
        expectations = {
            PORTAL_ROOT / "v07-fundamentos-de-autoria": "generic",
            PORTAL_ROOT / "v08-trilha-k2btools": "k2b",
            PORTAL_ROOT / "v09-trilha-workwithplus": "wwp",
        }

        for folder, expected_stack_profile in expectations.items():
            for path in sorted(folder.rglob("*.md")):
                with self.subTest(path=path):
                    stack_profile = parse_front_matter_scalar(path, "stack_profile")
                    self.assertEqual(
                        stack_profile,
                        expected_stack_profile,
                        msg=f"{path} should declare stack_profile {expected_stack_profile}.",
                    )

    def test_new_skills_exist_and_declare_stack_target(self) -> None:
        paths = [
            SKILLS_ROOT / "genexus-authoring-foundations" / "SKILL.md",
            SKILLS_ROOT / "genexus-transaction-and-bc" / "SKILL.md",
            SKILLS_ROOT / "genexus-procedure-and-api" / "SKILL.md",
            SKILLS_ROOT / "genexus-data-provider-and-sdt" / "SKILL.md",
            SKILLS_ROOT / "genexus-screen-authoring" / "SKILL.md",
            SKILLS_ROOT / "genexus-validation-and-gxtest" / "SKILL.md",
            SKILLS_ROOT / "genexus-k2b-authoring" / "SKILL.md",
            SKILLS_ROOT / "genexus-k2b-menu-and-security" / "SKILL.md",
            SKILLS_ROOT / "genexus-wwp-authoring" / "SKILL.md",
            SKILLS_ROOT / "genexus-wwp-prompts-and-dynamic-forms" / "SKILL.md",
            SKILLS_ROOT / "genexus-stack-selector" / "SKILL.md",
            SKILLS_ROOT / "externalproject-kb-adapter" / "SKILL.md",
        ]

        for path in paths:
            self.assertTrue(path.exists(), msg=f"Missing skill file: {path}")
            text = path.read_text(encoding="utf-8-sig")
            self.assertIn("Stack target:", text, msg=f"{path} should declare the stack target explicitly.")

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
    @unittest.skipUnless(REAL_TEOCOMP_KB.exists(), "ExternalProject KB not available")
    def test_real_externalproject_erp_catalog_smoke(self) -> None:
        from utilitarios.genexus_authoring_profiles import catalog_authoring_objects

        payload = catalog_authoring_objects(REAL_TEOCOMP_KB, stack_profile="k2b")

        self.assertEqual(payload["stack_profile"], "k2b")
        exemplar_names = {item["name"] for item in payload["candidate_exemplars"]}
        self.assertIn("WWPedido", exemplar_names)
        self.assertIn("prAPIClienteEmpresaCRUD", exemplar_names)

    @unittest.skipUnless(REAL_KARPAT_KB.exists(), "ExternalProject KB not available")
    def test_real_externalproject_catalog_smoke(self) -> None:
        from utilitarios.genexus_authoring_profiles import catalog_authoring_objects

        payload = catalog_authoring_objects(REAL_KARPAT_KB, stack_profile="wwp")

        self.assertEqual(payload["stack_profile"], "wwp")
        exemplar_names = {item["name"] for item in payload["candidate_exemplars"]}
        self.assertIn("PessoaWW", exemplar_names)
        self.assertIn("SolicitacaoServicoWW", exemplar_names)


if __name__ == "__main__":
    unittest.main()
