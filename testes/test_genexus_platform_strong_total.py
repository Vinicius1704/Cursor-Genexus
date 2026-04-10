"""Extended tests for proof classes, real certification harness, natural language planning,
schema version alignment, and strong evidence packs.

Base deterministic tests live in test_genexus_platform.py.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import textwrap
import unittest
import zipfile
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
WORKSPACE_TEMP_ROOT = ROOT / "artefatos" / "temporarios"


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-genexus-platform-strong-{uuid4().hex}"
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


def write_phase1_xpz(
    path: Path,
    *,
    procedure_source: str = "msg('old');",
    wwp_menu_source: str = "call(GAMWWAppMenus); call(LoadMenu_GAMMenu);",
) -> None:
    xml_text = textwrap.dedent(
        f"""\
        <?xml version="1.0" encoding="utf-8"?>
        <Export>
          <KMW>
            <MajorVersion>18</MajorVersion>
            <MinorVersion>0</MinorVersion>
            <Build>1</Build>
          </KMW>
          <Source kb="kb-guid" username="tester" UNCPath="C:\\KBs\\ExternalProject">
            <Version guid="version-guid" name="ExternalProject" />
          </Source>
          <Dependencies>
            <Reference Package="" Type="Object" Id="PROCTYPE"><Properties Name="Procedure" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="TRNTYPE"><Properties Name="Transaction" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="APITYPE"><Properties Name="API" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="WPTYPE"><Properties Name="Web Panel" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTSOURCE"><Properties Name="Source" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTRULES"><Properties Name="Rules" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTEVENTS"><Properties Name="Events" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTLAYOUT"><Properties Name="Layout" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTSERVICE"><Properties Name="Service Source" PackageName="" /></Reference>
          </Dependencies>
          <ObjectsIdentityMapping />
          <Objects>
            <Object name="GenericLoadRoutine" description="Startup procedure" guid="proc-guid" type="PROCTYPE" fullyQualifiedName="GenericLoadRoutine" lastUpdate="2026-04-08T00:00:00">
              <Properties>
                <Property><Name>MainProgram</Name><Value>1</Value></Property>
              </Properties>
              <Part type="PARTSOURCE"><Source><![CDATA[{procedure_source}]]></Source></Part>
            </Object>
            <Object name="Pedido" description="Pedido transaction" guid="trn-guid" type="TRNTYPE" fullyQualifiedName="Pedido" lastUpdate="2026-04-08T00:00:00">
              <Properties>
                <Property><Name>Business Component</Name><Value>True</Value></Property>
                <Property><Name>IntegratedSecurityPermissionPrefix</Name><Value>Pedido</Value></Property>
              </Properties>
              <Part type="PARTRULES"><Source><![CDATA[parm(in:&Mode);]]></Source></Part>
            </Object>
            <Object name="APICustomers" description="Customers API" guid="api-guid" type="APITYPE" fullyQualifiedName="APICustomers" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSERVICE"><Source><![CDATA[Customer{{ ListCustomers(out:&SDTCustomers) => Pedido; }}]]></Source></Part>
              <Part type="PARTEVENTS"><Source><![CDATA[Event ListCustomers.Before EndEvent]]></Source></Part>
            </Object>
            <Object name="WWPBaseObjects.LoadMenu_GAMMenu" description="Loads menu from GAM" guid="wwp-gam-menu-guid" type="WPTYPE" fullyQualifiedName="WWPBaseObjects.LoadMenu_GAMMenu" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[{wwp_menu_source}]]></Source></Part>
              <Part type="PARTLAYOUT"><Source><![CDATA[Grid]]></Source></Part>
            </Object>
          </Objects>
        </Export>
        """
    ).lstrip()
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(f"{path.stem}.xml", xml_text.encode("utf-8"))


def write_real_cert_helper(path: Path) -> None:
    path.write_text(
        textwrap.dedent(
            """\
            import argparse
            from pathlib import Path

            parser = argparse.ArgumentParser()
            parser.add_argument("--step", required=True)
            parser.add_argument("--after", required=True)
            parser.add_argument("--bundle-dir", required=True)
            parser.add_argument("--mode", choices=("success", "fail"), default="success")
            args = parser.parse_args()

            bundle_dir = Path(args.bundle_dir)
            bundle_dir.mkdir(parents=True, exist_ok=True)
            (bundle_dir / f"real-cert-{args.step}.txt").write_text(
                f"{args.step}:{Path(args.after).name}:{args.mode}",
                encoding="utf-8",
            )

            print(f"REAL CERT {args.step.upper()} {args.mode.upper()}")
            raise SystemExit(0 if args.mode == "success" else 3)
            """
        ),
        encoding="utf-8",
    )


class GeneXusPlatformStrongTotalCliTests(unittest.TestCase):
    def test_snapshot_genexus_input_cli_emits_strong_kb_evidence_pack(self) -> None:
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
                ],
            )

            result = subprocess.run(
                [PYTHON, str(ROOT / "utilitarios" / "snapshot_genexus_input.py"), str(kb_dir), "--json"],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["input_kind"], "kb")
        self.assertIn("evidence", payload["metadata"])
        self.assertIn("candidate_targets", payload["metadata"])
        self.assertIn("support_limits", payload["metadata"])
        self.assertIn("compatibility", payload["metadata"])
        self.assertGreaterEqual(len(payload["metadata"]["candidate_targets"]), 1)
        self.assertTrue(any("read-only" in item.lower() for item in payload["metadata"]["support_limits"]))

    def test_snapshot_genexus_input_cli_keeps_kb_evidence_contract_consistent(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-missing-iar"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="AriesCustom",
                k2b_status="Active",
                navigation_objects=[("K2BFSG.FastStartGAMMenu", r"GXSPC002\GEN41\NVG\K2BFSG\FastStartGAMMenu.xml")],
            )
            (kb_dir / "iar_objs.xml").unlink()

            result = subprocess.run(
                [PYTHON, str(ROOT / "utilitarios" / "snapshot_genexus_input.py"), str(kb_dir), "--json"],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        evidence_pack = payload["metadata"]["evidence_pack"]
        self.assertFalse(evidence_pack["indexes_detected"]["iar_objs"])
        self.assertEqual(evidence_pack["compatibility_targets"], payload["metadata"]["compatibility_targets"])
        self.assertIn("source_coverage", evidence_pack)
        self.assertTrue(evidence_pack["source_coverage"]["nav_objs.xml"])
        self.assertFalse(evidence_pack["source_coverage"]["iar_objs.xml"])
        first_candidate = evidence_pack["candidate_targets"][0]
        self.assertIn("hotspot", first_candidate)
        self.assertIn("xpz_handoff", first_candidate)
        self.assertIn("reference_doc_ids", first_candidate)

    def test_planejar_mudanca_genexus_cli_accepts_natural_language_request(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada.xpz"
            write_phase1_xpz(xpz_path)

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "planejar_mudanca_genexus.py"),
                    str(xpz_path),
                    "--request-text",
                    "Troque o source de GenericLoadRoutine para msg('novo');",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertTrue(payload["supported"])
        self.assertEqual(payload["ambiguity_status"], "resolved")
        self.assertEqual(payload["resolved_intent"]["target"], "GenericLoadRoutine")
        self.assertEqual(payload["resolved_intent"]["operations"][0]["kind"], "replace_source")
        self.assertIn("request_id", payload)
        self.assertIn("target_selectors", payload)
        self.assertIn("reference_doc_ids", payload)
        self.assertIn("evidence_refs", payload)

    def test_planejar_mudanca_genexus_cli_blocks_ambiguous_natural_language_request(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada.xpz"
            write_phase1_xpz(xpz_path)

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "planejar_mudanca_genexus.py"),
                    str(xpz_path),
                    "--request-text",
                    "Troque o source para msg('novo');",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertFalse(payload["supported"])
        self.assertEqual(payload["ambiguity_status"], "ambiguous")
        self.assertTrue(any("ambiguous" in error.lower() for error in payload["errors"]))

    def test_aplicar_mudanca_xpz_cli_generates_complete_bundle_with_certification(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada.xpz"
            plan_path = temp_dir / "plan.json"
            output_path = temp_dir / "saida.xpz"
            rollback_path = temp_dir / "rollback.xpz"
            bundle_dir = temp_dir / "bundle"
            write_phase1_xpz(xpz_path)
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "input_path": xpz_path.name,
                        "request_id": "req-123",
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "operations": [
                                {"kind": "replace_source", "source_text": "msg('novo');"},
                            ],
                        },
                        "target_object": {"name": "GenericLoadRoutine"},
                        "target_selectors": {"name": "GenericLoadRoutine"},
                        "operations": [
                            {
                                "kind": "replace_source",
                                "target": "GenericLoadRoutine",
                                "source_text": "msg('novo');",
                            }
                        ],
                        "postconditions": ["object source updated"],
                        "reference_doc_ids": ["genexus-procedure-source"],
                        "evidence_refs": ["snapshot:GenericLoadRoutine"],
                        "ambiguity_status": "resolved",
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "aplicar_mudanca_xpz.py"),
                    str(xpz_path),
                    "--plan-file",
                    str(plan_path),
                    "--out",
                    str(output_path),
                    "--rollback-out",
                    str(rollback_path),
                    "--bundle-dir",
                    str(bundle_dir),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

            resolved_plan_path = bundle_dir / "resolved-plan.json"
            diff_path = bundle_dir / "diff.json"
            validation_report_path = bundle_dir / "validation-report.json"
            certification_report_path = bundle_dir / "certification-report.json"
            bundle_manifest_path = bundle_dir / "bundle-manifest.json"
            resolved_plan_exists = resolved_plan_path.exists()
            diff_exists = diff_path.exists()
            validation_report_exists = validation_report_path.exists()
            certification_report_exists = certification_report_path.exists()
            bundle_manifest_exists = bundle_manifest_path.exists()
            certification_report = (
                json.loads(certification_report_path.read_text(encoding="utf-8"))
                if certification_report_exists
                else {}
            )
            bundle_manifest = (
                json.loads(bundle_manifest_path.read_text(encoding="utf-8"))
                if bundle_manifest_exists
                else {}
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["proof_class"], "structural_verified")
        self.assertTrue(resolved_plan_exists)
        self.assertTrue(diff_exists)
        self.assertTrue(validation_report_exists)
        self.assertTrue(certification_report_exists)
        self.assertTrue(bundle_manifest_exists)
        self.assertEqual(certification_report["proof_class"], "structural_verified")
        self.assertTrue(certification_report["invariants"]["xml_valid"])
        self.assertTrue(certification_report["invariants"]["roundtrip_stable"])
        self.assertIn("artifacts", bundle_manifest)
        self.assertIn("output_xpz", bundle_manifest["artifacts"])
        self.assertEqual(bundle_manifest["proof_class"], "structural_verified")

    def test_aplicar_mudanca_xpz_cli_returns_nonzero_when_validation_fails(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada.xpz"
            plan_path = temp_dir / "plan.json"
            bundle_dir = temp_dir / "bundle"
            write_phase1_xpz(xpz_path)
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "input_path": xpz_path.name,
                        "request_id": "req-unsupported-postcondition",
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "operations": [
                                {"kind": "replace_source", "source_text": "msg('novo');"},
                            ],
                        },
                        "target_object": {"name": "GenericLoadRoutine"},
                        "target_selectors": {"name": "GenericLoadRoutine"},
                        "operations": [
                            {
                                "kind": "replace_source",
                                "target": "GenericLoadRoutine",
                                "source_text": "msg('novo');",
                            }
                        ],
                        "postconditions": ["custom impossible postcondition"],
                        "ambiguity_status": "resolved",
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "aplicar_mudanca_xpz.py"),
                    str(xpz_path),
                    "--plan-file",
                    str(plan_path),
                    "--bundle-dir",
                    str(bundle_dir),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

            validation_report = json.loads((bundle_dir / "validation-report.json").read_text(encoding="utf-8"))

        self.assertNotEqual(result.returncode, 0)
        payload = json.loads(result.stdout)
        self.assertFalse(payload["ok"])
        self.assertEqual(payload["proof_class"], "structural_failed")
        self.assertFalse(validation_report["ok"])
        self.assertEqual(validation_report["proof_class"], "structural_failed")

    def test_aplicar_mudanca_xpz_cli_can_reach_certified_real_build(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada-real-build.xpz"
            plan_path = temp_dir / "plan-real-build.json"
            config_path = temp_dir / "real-cert.json"
            helper_path = temp_dir / "real_cert_helper.py"
            bundle_dir = temp_dir / "bundle-real-build"
            write_phase1_xpz(xpz_path)
            write_real_cert_helper(helper_path)
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "input_path": xpz_path.name,
                        "request_id": "req-real-build",
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "operations": [{"kind": "replace_source", "source_text": "msg('novo');"}],
                        },
                        "target_object": {"name": "GenericLoadRoutine"},
                        "target_selectors": {"name": "GenericLoadRoutine"},
                        "operations": [{"kind": "replace_source", "target": "GenericLoadRoutine", "source_text": "msg('novo');"}],
                        "postconditions": ["object source updated"],
                        "reference_doc_ids": ["genexus-procedure-source"],
                        "ambiguity_status": "resolved",
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )
            config_path.write_text(
                json.dumps(
                    {
                        "policy": "critical_only",
                        "import": {
                            "command": [PYTHON, str(helper_path), "--step", "import", "--after", "{after_path}", "--bundle-dir", "{bundle_dir}"],
                            "timeout_seconds": 30,
                        },
                        "build": {
                            "command": [PYTHON, str(helper_path), "--step", "build", "--after", "{after_path}", "--bundle-dir", "{bundle_dir}"],
                            "timeout_seconds": 30,
                        },
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "aplicar_mudanca_xpz.py"),
                    str(xpz_path),
                    "--plan-file",
                    str(plan_path),
                    "--bundle-dir",
                    str(bundle_dir),
                    "--real-cert-config",
                    str(config_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

            payload = json.loads(result.stdout)
            certification_report = json.loads((bundle_dir / "certification-report.json").read_text(encoding="utf-8"))

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["proof_class"], "certified_real_build")
            self.assertTrue(certification_report["real_certification"]["attempted"])
            self.assertEqual(certification_report["real_certification"]["status"], "passed")
            self.assertTrue((bundle_dir / "real-cert-import.txt").exists())
            self.assertTrue((bundle_dir / "real-cert-build.txt").exists())

    def test_validar_mudanca_genexus_cli_can_reach_certified_real_import(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes-real-import.xpz"
            after_path = temp_dir / "depois-real-import.xpz"
            plan_path = temp_dir / "plan-real-import.json"
            config_path = temp_dir / "real-cert-import.json"
            helper_path = temp_dir / "real_cert_helper.py"
            bundle_dir = temp_dir / "bundle-real-import"
            write_phase1_xpz(before_path, procedure_source="msg('old');")
            write_phase1_xpz(after_path, procedure_source="msg('novo');")
            write_real_cert_helper(helper_path)
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "target_object": {"name": "GenericLoadRoutine"},
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "operations": [{"kind": "replace_source", "source_text": "msg('novo');"}],
                        },
                        "operations": [{"kind": "replace_source", "target": "GenericLoadRoutine", "source_text": "msg('novo');"}],
                        "postconditions": ["object source updated"],
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )
            config_path.write_text(
                json.dumps(
                    {
                        "policy": "critical_only",
                        "import": {
                            "command": [PYTHON, str(helper_path), "--step", "import", "--after", "{after_path}", "--bundle-dir", "{bundle_dir}"],
                            "timeout_seconds": 30,
                        },
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "validar_mudanca_genexus.py"),
                    str(before_path),
                    str(after_path),
                    "--plan-file",
                    str(plan_path),
                    "--real-cert-config",
                    str(config_path),
                    "--bundle-dir",
                    str(bundle_dir),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            payload = json.loads(result.stdout)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["proof_class"], "certified_real_import")
            self.assertTrue(payload["certification"]["real_certification"]["attempted"])
            self.assertEqual(payload["certification"]["real_certification"]["status"], "passed")
            self.assertTrue((bundle_dir / "real-cert-import.txt").exists())

    def test_validar_mudanca_genexus_cli_uses_env_real_cert_config(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes-real-env.xpz"
            after_path = temp_dir / "depois-real-env.xpz"
            plan_path = temp_dir / "plan-real-env.json"
            config_path = temp_dir / "real-cert-env.json"
            helper_path = temp_dir / "real_cert_helper.py"
            bundle_dir = temp_dir / "bundle-real-env"
            write_phase1_xpz(before_path, procedure_source="msg('old');")
            write_phase1_xpz(after_path, procedure_source="msg('novo');")
            write_real_cert_helper(helper_path)
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "target_object": {"name": "GenericLoadRoutine"},
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "operations": [{"kind": "replace_source", "source_text": "msg('novo');"}],
                        },
                        "operations": [{"kind": "replace_source", "target": "GenericLoadRoutine", "source_text": "msg('novo');"}],
                        "postconditions": ["object source updated"],
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )
            config_path.write_text(
                json.dumps(
                    {
                        "policy": "critical_only",
                        "import": {
                            "command": [PYTHON, str(helper_path), "--step", "import", "--after", "{after_path}", "--bundle-dir", "{bundle_dir}"],
                            "timeout_seconds": 30,
                        },
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )

            env = dict(os.environ)
            env["CURSOR_GENEXUS_REAL_CERT_CONFIG"] = str(config_path)
            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "validar_mudanca_genexus.py"),
                    str(before_path),
                    str(after_path),
                    "--plan-file",
                    str(plan_path),
                    "--bundle-dir",
                    str(bundle_dir),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
                env=env,
            )

            self.assertEqual(result.returncode, 0, msg=result.stderr)
            payload = json.loads(result.stdout)
            self.assertTrue(payload["ok"])
            self.assertEqual(payload["proof_class"], "certified_real_import")
            self.assertEqual(payload["certification"]["real_certification"]["config_source"], str(config_path))
            self.assertTrue((bundle_dir / "real-cert-import.txt").exists())

    def test_aplicar_mudanca_xpz_cli_fails_when_real_certification_required_and_command_fails(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada-real-fail.xpz"
            plan_path = temp_dir / "plan-real-fail.json"
            config_path = temp_dir / "real-cert-fail.json"
            helper_path = temp_dir / "real_cert_helper.py"
            bundle_dir = temp_dir / "bundle-real-fail"
            write_phase1_xpz(xpz_path)
            write_real_cert_helper(helper_path)
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "input_path": xpz_path.name,
                        "request_id": "req-real-fail",
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "operations": [{"kind": "replace_source", "source_text": "msg('novo');"}],
                        },
                        "target_object": {"name": "GenericLoadRoutine"},
                        "operations": [{"kind": "replace_source", "target": "GenericLoadRoutine", "source_text": "msg('novo');"}],
                        "postconditions": ["object source updated"],
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )
            config_path.write_text(
                json.dumps(
                    {
                        "policy": "critical_only",
                        "import": {
                            "command": [PYTHON, str(helper_path), "--step", "import", "--after", "{after_path}", "--bundle-dir", "{bundle_dir}", "--mode", "fail"],
                            "timeout_seconds": 30,
                        },
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "aplicar_mudanca_xpz.py"),
                    str(xpz_path),
                    "--plan-file",
                    str(plan_path),
                    "--bundle-dir",
                    str(bundle_dir),
                    "--real-cert-config",
                    str(config_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertNotEqual(result.returncode, 0)
        payload = json.loads(result.stdout)
        self.assertFalse(payload["ok"])
        self.assertEqual(payload["proof_class"], "structural_failed")
        self.assertEqual(payload["certification"]["real_certification"]["status"], "failed")
        self.assertTrue(payload["certification"]["real_certification"]["attempted"])

    def test_comparar_snapshots_genexus_cli_reports_semantic_and_framework_role_diff(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes.xpz"
            after_path = temp_dir / "depois.xpz"
            write_phase1_xpz(
                before_path,
                procedure_source="msg('old');",
                wwp_menu_source="call(GAMWWAppMenus); call(LoadMenu_GAMMenu);",
            )
            write_phase1_xpz(
                after_path,
                procedure_source="parm(in:&Mode); for each Customer endfor",
                wwp_menu_source="call(LoadMenuInterno);",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "comparar_snapshots_genexus.py"),
                    str(before_path),
                    str(after_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["compare_schema_version"], "3.0")
        proc_diff = payload["diff"]["changed_details"]["GenericLoadRoutine"]
        wwp_diff = payload["diff"]["changed_details"]["WWPBaseObjects.LoadMenu_GAMMenu"]
        self.assertIn("semantic_diff", proc_diff)
        self.assertTrue(proc_diff["semantic_diff"]["summary_changed"])
        self.assertIn("framework_role_changes", wwp_diff["semantic_diff"])
        self.assertIn("removed", wwp_diff["semantic_diff"]["framework_role_changes"])

    def test_plan_validate_and_compare_emit_schema_versions(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes.xpz"
            after_path = temp_dir / "depois.xpz"
            plan_path = temp_dir / "plan.json"
            write_phase1_xpz(before_path, procedure_source="msg('old');")
            write_phase1_xpz(after_path, procedure_source="msg('novo');")
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "target_object": {"name": "GenericLoadRoutine"},
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "operations": [{"kind": "replace_source", "source_text": "msg('novo');"}],
                        },
                        "operations": [{"kind": "replace_source", "target": "GenericLoadRoutine", "source_text": "msg('novo');"}],
                        "postconditions": ["object source updated"],
                    },
                    ensure_ascii=True,
                ),
                encoding="utf-8",
            )

            plan_result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "planejar_mudanca_genexus.py"),
                    str(before_path),
                    "--request-text",
                    "Troque o source de GenericLoadRoutine para msg('novo');",
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )
            validate_result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "validar_mudanca_genexus.py"),
                    str(before_path),
                    str(after_path),
                    "--plan-file",
                    str(plan_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )
            compare_result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "comparar_snapshots_genexus.py"),
                    str(before_path),
                    str(after_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(plan_result.returncode, 0, msg=plan_result.stderr)
        self.assertEqual(validate_result.returncode, 0, msg=validate_result.stderr)
        self.assertEqual(compare_result.returncode, 0, msg=compare_result.stderr)
        self.assertEqual(json.loads(plan_result.stdout)["plan_schema_version"], "3.0")
        self.assertEqual(json.loads(validate_result.stdout)["validation_schema_version"], "3.0")
        self.assertEqual(json.loads(compare_result.stdout)["compare_schema_version"], "3.0")

    def test_buscar_docs_oficiais_cli_filters_by_framework_role_and_compatibility(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilitarios" / "buscar_docs_oficiais.py"),
                "--query",
                "menu",
                "--framework-role",
                "menu_gam_bridge",
                "--compatibility",
                "gam",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
            cwd=ROOT,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertGreaterEqual(payload["match_count"], 1)
        doc_ids = {entry["doc_id"] for entry in payload["matches"]}
        self.assertIn("k2btools-application-menus-gam-integration", doc_ids)


if __name__ == "__main__":
    unittest.main()
