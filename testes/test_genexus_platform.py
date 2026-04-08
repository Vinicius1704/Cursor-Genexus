from __future__ import annotations

import json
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
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-genexus-platform-{uuid4().hex}"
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


def write_sample_xpz(path: Path, *, procedure_source: str = "msg('hello');", procedure_description: str = "Procedure sample") -> None:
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
            <Reference Package="" Type="Object" Id="PROCTYPE">
              <Properties Name="Procedure" PackageName="" />
            </Reference>
            <Reference Package="" Type="Object" Id="TRNTYPE">
              <Properties Name="Transaction" PackageName="" />
            </Reference>
            <Reference Package="" Type="Object" Id="DOMTYPE">
              <Properties Name="Domain" PackageName="" />
            </Reference>
            <Reference Package="" Type="Part" Id="PARTSOURCE">
              <Properties Name="Source" PackageName="" />
            </Reference>
            <Reference Package="" Type="Part" Id="PARTRULES">
              <Properties Name="Rules" PackageName="" />
            </Reference>
          </Dependencies>
          <ObjectsIdentityMapping />
          <Objects>
            <Object
              name="GenericLoadRoutine"
              description="{procedure_description}"
              guid="proc-guid"
              type="PROCTYPE"
              fullyQualifiedName="GenericLoadRoutine"
              lastUpdate="2026-04-08T00:00:00">
              <Properties>
                <Property>
                  <Name>MainProgram</Name>
                  <Value>1</Value>
                </Property>
              </Properties>
              <Part type="PARTSOURCE">
                <Source><![CDATA[{procedure_source}]]></Source>
              </Part>
            </Object>
            <Object
              name="Pedido"
              description="Pedido"
              guid="trn-guid"
              type="TRNTYPE"
              fullyQualifiedName="Pedido"
              lastUpdate="2026-04-08T00:00:00">
              <Properties>
                <Property>
                  <Name>IntegratedSecurityPermissionPrefix</Name>
                  <Value>Pedido</Value>
                </Property>
              </Properties>
              <Part type="PARTRULES">
                <Source><![CDATA[parm(in:&amp;Mode);]]></Source>
              </Part>
            </Object>
            <Object
              name="DomStatus"
              description="Status"
              guid="dom-guid"
              type="DOMTYPE"
              fullyQualifiedName="DomStatus"
              lastUpdate="2026-04-08T00:00:00" />
          </Objects>
        </Export>
        """
    ).lstrip()
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(f"{path.stem}.xml", xml_text.encode("utf-8"))


class GeneXusPlatformCliTests(unittest.TestCase):
    def test_snapshot_genexus_input_cli_detects_kb(self) -> None:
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
        self.assertEqual(payload["object_count"], 2)
        self.assertIn("k2btools", payload["frameworks_detected"])
        self.assertIn("gam", payload["frameworks_detected"])

    def test_snapshot_genexus_input_cli_reports_kb_semantics_as_structural_only(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-generic"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="Carmine",
                k2b_status=None,
                navigation_objects=[("Product", r"GXSPC002\GEN41\NVG\Product.xml")],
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
        self.assertEqual(payload["semantic_coverage"]["supported_families"], [])
        self.assertEqual(payload["semantic_coverage"]["structural_only_families"], ["procedure"])
        self.assertEqual(payload["semantic_coverage"]["objects_with_semantic_support"], 0)

    def test_snapshot_genexus_input_cli_detects_xpz(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "amostra.xpz"
            write_sample_xpz(xpz_path)

            result = subprocess.run(
                [PYTHON, str(ROOT / "utilitarios" / "snapshot_genexus_input.py"), str(xpz_path), "--json"],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["input_kind"], "xpz")
        self.assertEqual(payload["object_count"], 3)
        self.assertIn("procedure", payload["semantic_coverage"]["supported_families"])
        self.assertIn("GenericLoadRoutine", {item["name"] for item in payload["objects"]})

    def test_catalogar_objetos_genexus_cli_emits_semantic_catalog(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "catalogo.xpz"
            write_sample_xpz(xpz_path)

            result = subprocess.run(
                [PYTHON, str(ROOT / "utilitarios" / "catalogar_objetos_genexus.py"), str(xpz_path), "--json"],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["input_kind"], "xpz")
        entries = {item["name"]: item for item in payload["objects"]}
        self.assertEqual(entries["GenericLoadRoutine"]["semantic_family"], "procedure")
        self.assertTrue(entries["GenericLoadRoutine"]["mutation_support"]["supports_source"])
        self.assertEqual(entries["Pedido"]["semantic_family"], "transaction")

    def test_planejar_mudanca_genexus_cli_emits_supported_plan(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "planejar.xpz"
            intent_path = temp_dir / "intent.json"
            write_sample_xpz(xpz_path, procedure_source="msg('old');")
            intent_path.write_text(
                json.dumps(
                    {
                        "target": "GenericLoadRoutine",
                        "operations": [
                            {
                                "kind": "replace_source",
                                "source_text": "msg('new');",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "planejar_mudanca_genexus.py"),
                    str(xpz_path),
                    "--intent-file",
                    str(intent_path),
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
        self.assertEqual(payload["target_object"]["name"], "GenericLoadRoutine")
        self.assertEqual(payload["operations"][0]["kind"], "replace_source")

    def test_planejar_mudanca_genexus_cli_treats_kb_as_readonly_support(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-readonly"
            kb_dir.mkdir()
            intent_path = temp_dir / "intent.json"
            write_fake_kb(
                kb_dir,
                theme="Carmine",
                k2b_status=None,
                navigation_objects=[("PedidoWW", r"GXSPC002\GEN41\NVG\PedidoWW.xml")],
            )
            intent_path.write_text(
                json.dumps(
                    {
                        "target": "PedidoWW",
                        "operations": [
                            {
                                "kind": "replace_source",
                                "source_text": "msg('new');",
                            }
                        ],
                    }
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "planejar_mudanca_genexus.py"),
                    str(kb_dir),
                    "--intent-file",
                    str(intent_path),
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
        self.assertEqual(payload["input_kind"], "kb")
        self.assertEqual(payload["target_object"]["name"], "PedidoWW")
        self.assertTrue(any("read-only support" in error for error in payload["errors"]))
        self.assertTrue(any("create or export an XPZ" in error for error in payload["errors"]))

    def test_aplicar_mudanca_xpz_cli_generates_output_and_rollback(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada.xpz"
            plan_path = temp_dir / "plan.json"
            output_path = temp_dir / "saida.xpz"
            rollback_path = temp_dir / "rollback.xpz"
            write_sample_xpz(xpz_path, procedure_source="msg('old');")
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "target_object": {"name": "GenericLoadRoutine"},
                        "operations": [
                            {
                                "kind": "replace_source",
                                "target": "GenericLoadRoutine",
                                "source_text": "msg('new');",
                            },
                            {
                                "kind": "set_property",
                                "target": "GenericLoadRoutine",
                                "property_name": "Description",
                                "property_value": "Atualizado",
                            },
                        ],
                    }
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
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

            from utilitarios.edit_xpz import read_export_xml

            _, xml_text = read_export_xml(output_path)
            output_exists = output_path.exists()
            rollback_exists = rollback_path.exists()

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertTrue(payload["ok"])
        self.assertTrue(output_exists)
        self.assertTrue(rollback_exists)
        self.assertIn("msg('new');", xml_text)
        self.assertIn('description="Atualizado"', xml_text)
        self.assertNotIn("<Name>Description</Name>", xml_text)
        self.assertEqual(payload["changed_objects"], ["GenericLoadRoutine"])

    def test_validar_mudanca_genexus_cli_reports_postconditions(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes.xpz"
            after_path = temp_dir / "depois.xpz"
            plan_path = temp_dir / "plan.json"
            write_sample_xpz(before_path, procedure_source="msg('old');")
            write_sample_xpz(after_path, procedure_source="msg('new');", procedure_description="Atualizado")
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "target_object": {"name": "GenericLoadRoutine"},
                        "operations": [
                            {"kind": "replace_source", "target": "GenericLoadRoutine"},
                            {"kind": "set_property", "target": "GenericLoadRoutine", "property_name": "Description"},
                        ],
                        "postconditions": [
                            "object source updated",
                            "target property updated",
                        ],
                    }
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
        self.assertIn("GenericLoadRoutine", payload["changed_objects"])
        self.assertGreaterEqual(payload["diff"]["changed_object_count"], 1)

    def test_validar_mudanca_genexus_cli_rejects_unverifiable_postconditions(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes.xpz"
            after_path = temp_dir / "depois.xpz"
            plan_path = temp_dir / "plan.json"
            write_sample_xpz(before_path, procedure_source="msg('old');")
            write_sample_xpz(after_path, procedure_source="msg('new');")
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "target_object": {"name": "GenericLoadRoutine"},
                        "operations": [],
                        "postconditions": ["custom impossible postcondition"],
                    }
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
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 1, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertFalse(payload["ok"])
        self.assertTrue(any("Unsupported postcondition" in error for error in payload["errors"]))

    def test_comparar_snapshots_genexus_cli_reports_structural_diff(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes.xpz"
            after_path = temp_dir / "depois.xpz"
            write_sample_xpz(before_path, procedure_source="msg('old');")
            write_sample_xpz(after_path, procedure_source="msg('new');")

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
        self.assertEqual(payload["before"]["input_kind"], "xpz")
        self.assertEqual(payload["after"]["input_kind"], "xpz")
        self.assertIn("GenericLoadRoutine", payload["diff"]["changed_objects"])

    def test_ingestar_docs_oficiais_cli_builds_local_corpus(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            source_path = temp_dir / "fontes.md"
            out_path = temp_dir / "corpus.json"
            source_path.write_text(
                textwrap.dedent(
                    """\
                    # Fontes de referencia

                    ## GeneXus

                    - KB Preferences: https://wiki.genexus.com/commwiki/wiki?54588
                      - Entender preferencias da KB.

                    ## WorkWithPlus

                    - Filter Prompt: https://docs.workwithplus.com/com.wiki.wiki?646
                      - Entender prompts.
                    """
                ),
                encoding="utf-8",
            )

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "ingestar_docs_oficiais.py"),
                    "--source",
                    str(source_path),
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
        self.assertEqual(payload["entry_count"], 2)
        self.assertEqual(payload["products"], ["genexus", "workwithplus"])
        self.assertTrue(out_exists)

    def test_planejar_mudanca_genexus_cli_reports_user_friendly_error_for_missing_intent(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "planejar.xpz"
            write_sample_xpz(xpz_path)
            missing_intent = temp_dir / "missing-intent.json"

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "planejar_mudanca_genexus.py"),
                    str(xpz_path),
                    "--intent-file",
                    str(missing_intent),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertEqual(result.returncode, 1)
        self.assertIn("Failed to plan change:", result.stderr)
        self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
