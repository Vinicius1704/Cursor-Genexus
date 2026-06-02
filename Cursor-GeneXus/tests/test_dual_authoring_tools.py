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

from utilities.front_matter import front_matter_list, front_matter_scalar, parse_front_matter_file
from utilities.workspace_contracts import FORBIDDEN_MEMORY_TOKENS


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
WORKSPACE_TEMP_ROOT = ROOT / "artifacts" / "temporary"
PORTAL_ROOT = ROOT / "documentation" / "genexus-portal"
SKILLS_ROOT = ROOT / "skills-in-preparation"
SKILL_ALLOWED_SCOPES = {"generic", "k2b", "wwp", "xpz"}
XPZ_PLATFORM_SKILL_IDS = [
    "genexus-xpz-workflow",
    "genexus-xpz-reader",
    "genexus-xpz-builder",
    "genexus-xpz-sync",
    "genexus-xpz-doc-builder",
    "genexus-xpz-kb-parallel-setup",
    "genexus-xpz-index-triage",
    "genexus-xpz-msbuild-import-export",
    "genexus-xpz-msbuild-build",
    "genexus-xpz-daemon",
]
REMOTE_XPZ_MARKDOWN_PATHS = [
    "00-indice-da-base-genexus-xpz-xml.md",
    "01-base-empirica-geral.md",
    "01a-catalogo-e-padroes-empiricos.md",
    "01b-matriz-part-types-por-tipo.md",
    "01c-campos-estaveis-vs-variaveis.md",
    "01d-diffs-estruturais-por-tipo.md",
    "01e-moldes-sanitizados-core.md",
    "01f-moldes-sanitizados-dados-e-design.md",
    "01g-moldes-sanitizados-componentes-e-fisico.md",
    "01h-moldes-sanitizados-metadados-e-artefatos.md",
    "01j-workwithweb-cdata-padroes.md",
    "02-regras-operacionais-e-runtime.md",
    "03-risco-e-decisao-por-tipo.md",
    "04-webpanel-familias-e-templates.md",
    "04b-ucw-gxcontroltype-reference.md",
    "05-transaction-familias-e-templates.md",
    "05b-procedure-relatorio-familias-e-templates.md",
    "06-padroes-de-objeto-e-nomenclatura.md",
    "07-open-points-e-checklist.md",
    "08-guia-para-agente-gpt.md",
    "09-inventario-e-rastreabilidade-publica.md",
    "10-base-operacional-msbuild-headless.md",
    "10-matriz-part-types-por-tipo.md",
    "10a-gx-export-task-labels.md",
    "11-campos-estaveis-vs-variaveis.md",
    "12-diffs-estruturais-por-tipo.md",
    "13-revisao-pre-push.md",
    "998-ideias-descartadas-e-porque.md",
    "999-ideias-pendentes.md",
    "AGENTS.md",
    "historico/AGENTS.md",
    "README.md",
    "historico/README.md",
    "historico/base-geral/2026-03-validacoes-e-reclassificacoes.md",
    "historico/base-geral/2026-05-14-import-wrapper-join-cssproperties.md",
    "historico/export-task-label-matrix-20260530/README.md",
    "historico/handoff-export-task-label-dataview-sdp-colega-20260530.md",
    "historico/IdeiasImplementadas_202605.md",
    "historico/kb-intelligence/11-plano-kb-intelligence-incremental.md",
    "historico/kb-intelligence/12-kb-intelligence-fase-1-contrato.md",
    "historico/kb-intelligence/13-kb-intelligence-fase-2-contrato.md",
    "historico/kb-intelligence/14-kb-intelligence-fase-3-contrato.md",
    "historico/kb-intelligence/15-kb-intelligence-fase-4-contrato.md",
    "historico/kb-intelligence/16-kb-intelligence-fase-5-contrato.md",
    "historico/kb-intelligence/17-kb-intelligence-fase-6-contrato.md",
    "historico/kb-intelligence/18-kb-intelligence-fase-6-roteiro-investigacao-funcional.md",
    "historico/kb-intelligence/19-kb-intelligence-fase-6-exemplos-investigacao-funcional.md",
    "historico/kb-intelligence/20-kb-intelligence-fase-6-piloto-investigacao-funcional.md",
    "historico/kb-intelligence/21-kb-intelligence-fase-6-checklist-operacional-agente.md",
    "historico/kb-intelligence/22-kb-intelligence-fase-6-contrato-functional-trace-basic.md",
    "historico/kb-intelligence/23-kb-intelligence-fase-6-exemplos-functional-trace-basic.md",
    "historico/kb-intelligence/24-kb-intelligence-fase-6-status-operacional.md",
    "historico/kb-intelligence/25-kb-intelligence-fase-6-estabilizacao-curta.md",
    "historico/kb-intelligence/26-kb-intelligence-fase-6-verificacao-pos-filtro.md",
    "historico/kb-intelligence/27-kb-intelligence-fase-6-primeira-resposta-funcional.md",
    "historico/kb-intelligence/28-kb-intelligence-fase-6-encerramento.md",
    "historico/kb-intelligence/29-kb-intelligence-estudo-update-incremental.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-1-validacao-kbexemplo.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-2-dataprovider-validacao-kbexemplo.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-2-encerramento.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-3-encerramento.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-4-encerramento.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-1.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-10.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-11.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-12.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-13.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-14.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-15.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-16.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-17.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-18.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-2.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-3.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-4.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-5.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-6.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-7.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-8.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-incremento-9.md",
    "historico/kb-intelligence/2026-04-kb-intelligence-fase-5-triagem-pos-inc18.md",
    "historico/kb-intelligence/PROMPT-retomada-kb-intelligence-fase-6.md",
    "historico/sugestoes-externas/2026-04-plano-genexus-kb-intelligence-v1-sugestao-externa.md",
    "kb-intelligence-guia-metodologico-agente.md",
    "scripts/README-kb-intelligence.md",
    "scripts-maintenance/README.md",
    "xpz-builder/quality-checklist.md",
    "xpz-builder/responsibilities-by-type/api.md",
    "xpz-builder/responsibilities-by-type/dataprovider.md",
    "xpz-builder/responsibilities-by-type/panel.md",
    "xpz-builder/responsibilities-by-type/procedure.md",
    "xpz-builder/responsibilities-by-type/transaction.md",
    "xpz-builder/responsibilities-by-type/webpanel.md",
    "xpz-builder/responsibilities-by-type/workwithforweb.md",
    "xpz-builder/SKILL.md",
    "xpz-builder/wwp-packaging.md",
    "xpz-daemon/SKILL.md",
    "xpz-doc-builder/SKILL.md",
    "xpz-index-triage/SKILL.md",
    "xpz-kb-parallel-setup/SKILL.md",
    "xpz-msbuild-build/SKILL.md",
    "xpz-msbuild-import-export/SKILL.md",
    "xpz-reader/SKILL.md",
    "xpz-skills-setup/SKILL.md",
    "xpz-sync/SKILL.md",
]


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

    def test_xpz_end_to_end_operational_playbook_promotes_local_flow_skills(self) -> None:
        playbook_path = ROOT / "documentation" / "guides" / "xpz-end-to-end-operational-playbook.md"
        self.assertTrue(playbook_path.exists())
        playbook_text = playbook_path.read_text(encoding="utf-8-sig")

        for required_phrase in [
            "genexus_knowledge.py preflight",
            "Test-*KbSetupAudit.ps1",
            "Test-*KbMetadataWrapper.ps1",
            "genexus_kb_intelligence.py build",
            "index-metadata",
            "Test-*KbSourceSanity.ps1",
            "Test-*KbPackageCollision.ps1",
            "RPT_INTERNAL_NAME",
            "Invoke-*KbBuildAll",
            "Test-*RuntimeFreshness",
            "Test-*KbConsistency",
            "validacao externa real no GeneXus",
        ]:
            with self.subTest(required_phrase=required_phrase):
                self.assertIn(required_phrase, playbook_text)

        promoted_skills = [
            "genexus-xpz-workflow",
            "genexus-xpz-reader",
            "genexus-xpz-builder",
            "genexus-xpz-kb-parallel-setup",
            "genexus-xpz-sync",
            "genexus-xpz-index-triage",
            "genexus-xpz-doc-builder",
            "genexus-xpz-msbuild-import-export",
            "genexus-xpz-msbuild-build",
            "genexus-xpz-daemon",
        ]
        for skill_id in promoted_skills:
            with self.subTest(skill_id=skill_id):
                front_matter, _ = parse_front_matter_file(SKILLS_ROOT / skill_id / "SKILL.md")
                self.assertEqual(front_matter["maturidade"], "audited")
                self.assertIn("../../documentation/guides/xpz-end-to-end-operational-playbook.md", front_matter["fontes_principais"])

        for external_skill in ["genexus-xpz-msbuild-import-export", "genexus-xpz-msbuild-build", "genexus-xpz-daemon"]:
            with self.subTest(external_skill=external_skill):
                _, body = parse_front_matter_file(SKILLS_ROOT / external_skill / "SKILL.md")
                self.assertIn("xpz_external_automation.py", body)
                self.assertIn("approval", body.lower())

    def test_xpz_operational_audit_is_consumed_by_validator_and_catalog(self) -> None:
        from utilities.workspace_contracts import audit_xpz_operational_surface, export_workspace_catalog, validate_workspace_contracts

        expected_audited_skills = [
            "genexus-xpz-workflow",
            "genexus-xpz-reader",
            "genexus-xpz-builder",
            "genexus-xpz-sync",
            "genexus-xpz-doc-builder",
            "genexus-xpz-kb-parallel-setup",
            "genexus-xpz-index-triage",
            "genexus-xpz-msbuild-import-export",
            "genexus-xpz-msbuild-build",
            "genexus-xpz-daemon",
        ]
        expected_seed_skills = []
        expected_external_execution_skills = [
            "genexus-xpz-msbuild-import-export",
            "genexus-xpz-msbuild-build",
            "genexus-xpz-daemon",
        ]

        audit = audit_xpz_operational_surface()

        self.assertEqual(audit["error_count"], 0, msg=json.dumps(audit, ensure_ascii=True, indent=2))
        self.assertEqual(audit["audited_skill_ids"], expected_audited_skills)
        self.assertEqual(audit["seed_skill_ids"], expected_seed_skills)
        self.assertEqual(audit["external_execution_skill_ids"], expected_external_execution_skills)
        self.assertEqual(audit["playbook"], "documentation/guides/xpz-end-to-end-operational-playbook.md")

        audited_records = {record["id"]: record for record in audit["skills"] if record["id"] in expected_audited_skills}
        self.assertEqual(set(audited_records), set(expected_audited_skills))
        for skill_id in expected_audited_skills:
            with self.subTest(skill_id=skill_id):
                record = audited_records[skill_id]
                self.assertEqual(record["maturidade"], "audited")
                self.assertEqual(record["audit_status"], "pass")
                self.assertTrue(record["catalog_exported"])

        workspace_report = validate_workspace_contracts()
        self.assertEqual(workspace_report["xpz_operational_audit"]["error_count"], 0)
        self.assertEqual(workspace_report["xpz_operational_audit"]["audited_skill_ids"], expected_audited_skills)
        self.assertEqual(workspace_report["xpz_operational_audit"]["external_execution_skill_ids"], expected_external_execution_skills)

        catalog = export_workspace_catalog("all")
        catalog_records = {record["id"]: record for record in catalog["records"] if record["fonte_tipo"] == "skill"}
        for skill_id in expected_audited_skills:
            with self.subTest(skill_id=skill_id):
                self.assertEqual(catalog_records[skill_id]["maturidade"], "audited")
                self.assertEqual(catalog_records[skill_id]["xpz_audit_status"], "pass")

        self.assertEqual(catalog["xpz_operational_audit"]["error_count"], 0)
        self.assertGreaterEqual(catalog["maturity_counts"]["audited"], len(expected_audited_skills))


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

    def test_xpz_platform_skill_family_is_complete(self) -> None:
        expected_subskills = set(XPZ_PLATFORM_SKILL_IDS) - {"genexus-xpz-workflow"}
        router_path = SKILLS_ROOT / "genexus-xpz-workflow" / "SKILL.md"
        router_front_matter, _ = parse_front_matter_file(router_path)
        router_related = set(front_matter_list(router_front_matter, "relacionados"))

        for skill_id in XPZ_PLATFORM_SKILL_IDS:
            with self.subTest(skill_id=skill_id):
                skill_path = SKILLS_ROOT / skill_id / "SKILL.md"
                self.assertTrue(skill_path.exists(), f"missing XPZ platform skill: {skill_id}")

                front_matter, _ = parse_front_matter_file(skill_path)
                self.assertEqual(front_matter_scalar(front_matter, "id"), skill_id)
                self.assertEqual(front_matter_scalar(front_matter, "stack_profile"), "generic")
                self.assertEqual(front_matter_scalar(front_matter, "kb_scope"), "xpz")
                self.assertIn("genexus", front_matter_list(front_matter, "frameworks"))
                self.assertIn(front_matter_scalar(front_matter, "maturidade"), {"seed", "operational", "audited"})

                if skill_id in expected_subskills:
                    self.assertIn(f"../{skill_id}/SKILL.md", router_related)

    def test_xpz_platform_skill_relationships_are_explicit(self) -> None:
        expected_relationships = {
            "genexus-xpz-builder": "../genexus-xpz-reader/SKILL.md",
            "genexus-xpz-sync": "../genexus-xpz-kb-parallel-setup/SKILL.md",
            "genexus-xpz-doc-builder": "../genexus-xpz-sync/SKILL.md",
            "genexus-xpz-index-triage": "../genexus-xpz-kb-parallel-setup/SKILL.md",
            "genexus-xpz-msbuild-import-export": "../genexus-validation-and-gxtest/SKILL.md",
            "genexus-xpz-msbuild-build": "../genexus-xpz-msbuild-import-export/SKILL.md",
            "genexus-xpz-daemon": "../genexus-xpz-sync/SKILL.md",
        }

        for skill_id, expected_related_path in expected_relationships.items():
            with self.subTest(skill_id=skill_id):
                front_matter, body = parse_front_matter_file(SKILLS_ROOT / skill_id / "SKILL.md")
                self.assertIn(expected_related_path, front_matter_list(front_matter, "relacionados"))
                if skill_id in {"genexus-xpz-msbuild-import-export", "genexus-xpz-msbuild-build", "genexus-xpz-daemon"}:
                    self.assertEqual(front_matter_scalar(front_matter, "maturidade"), "audited")
                    self.assertIn("xpz_external_automation.py", body)

    def test_xpz_platform_portal_volume_exists_and_links_skills(self) -> None:
        volume_path = PORTAL_ROOT / "v10-xpz-platform-track" / "README.md"
        self.assertTrue(volume_path.exists())

        front_matter, body = parse_front_matter_file(volume_path)
        self.assertEqual(front_matter_scalar(front_matter, "id"), "v10-xpz-platform-track")
        self.assertEqual(front_matter_scalar(front_matter, "stack_profile"), "generic")
        self.assertIn("genexus", front_matter_list(front_matter, "frameworks"))

        body_and_links = body + "\n" + "\n".join(front_matter_list(front_matter, "relacionados"))
        for skill_id in XPZ_PLATFORM_SKILL_IDS:
            with self.subTest(skill_id=skill_id):
                self.assertIn(skill_id, body_and_links)

    def test_xpz_platform_remote_markdown_coverage_is_curated(self) -> None:
        coverage_path = PORTAL_ROOT / "v10-xpz-platform-track" / "04-remote-markdown-coverage.md"
        self.assertTrue(coverage_path.exists())

        front_matter, body = parse_front_matter_file(coverage_path)
        self.assertEqual(front_matter_scalar(front_matter, "id"), "v10-xpz-remote-markdown-coverage")
        self.assertEqual(front_matter_scalar(front_matter, "stack_profile"), "generic")
        for remote_path in REMOTE_XPZ_MARKDOWN_PATHS:
            with self.subTest(remote_path=remote_path):
                self.assertIn(remote_path, body)


if __name__ == "__main__":
    unittest.main()
