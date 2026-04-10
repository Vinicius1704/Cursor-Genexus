"""Base deterministic tests for the GeneXus universal platform (snapshot, catalog, plan, apply, validate, compare).

For extended tests covering real certification, proof classes, natural language planning,
and schema version alignment, see test_genexus_platform_strong_total.py.
"""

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


def write_strong_catalog_xpz(path: Path) -> None:
    xml_text = textwrap.dedent(
        """\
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
            <Reference Package="" Type="Object" Id="DPTYPE"><Properties Name="Data Provider" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="APITYPE"><Properties Name="API" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="WPTYPE"><Properties Name="Web Panel" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="WMPTYPE"><Properties Name="Web Master Panel" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="SDTTYPE"><Properties Name="Structured Data Type" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="DOMTYPE"><Properties Name="Domain" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="MENUTYPE"><Properties Name="Pattern Settings" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTSOURCE"><Properties Name="Source" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTRULES"><Properties Name="Rules" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTSTRUCT"><Properties Name="Structure" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTEVENTS"><Properties Name="Events" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTLAYOUT"><Properties Name="Layout" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTSERVICE"><Properties Name="Service Source" PackageName="" /></Reference>
          </Dependencies>
          <ObjectsIdentityMapping />
          <Objects>
            <Object name="GenericLoadRoutine" description="Main startup procedure" guid="proc-guid" type="PROCTYPE" fullyQualifiedName="GenericLoadRoutine" lastUpdate="2026-04-08T00:00:00">
              <Properties>
                <Property><Name>MainProgram</Name><Value>1</Value></Property>
              </Properties>
              <Part type="PARTSOURCE"><Source><![CDATA[parm(in:&Mode); for each Customer call(SubProcess); endfor]]></Source></Part>
            </Object>
            <Object name="K2BFSG.FastStartGAMMenuLoader" description="K2B menu bridge" guid="k2b-menu-guid" type="PROCTYPE" fullyQualifiedName="K2BFSG.FastStartGAMMenuLoader" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[call(K2BFSG.GAMApplicationMenuToK2BMultiLevelMenu); call(K2BListAllMenusInitializations);]]></Source></Part>
            </Object>
            <Object name="K2BEntityServicesPedido" description="K2B entity services" guid="k2b-entity-guid" type="PROCTYPE" fullyQualifiedName="K2BEntityServicesPedido" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[call(K2BEntityServices.Load);]]></Source></Part>
            </Object>
            <Object name="APIFacadeFake" description="Procedure with API-like name only" guid="fake-api-guid" type="PROCTYPE" fullyQualifiedName="APIFacadeFake" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[msg('not really an api');]]></Source></Part>
            </Object>
            <Object name="Pedido" description="Pedido transaction" guid="trn-guid" type="TRNTYPE" fullyQualifiedName="Pedido" lastUpdate="2026-04-08T00:00:00">
              <Properties>
                <Property><Name>Business Component</Name><Value>True</Value></Property>
                <Property><Name>IntegratedSecurityPermissionPrefix</Name><Value>Pedido</Value></Property>
              </Properties>
              <Part type="PARTRULES"><Source><![CDATA[parm(in:&Mode);]]></Source></Part>
              <Part type="PARTSTRUCT"><Source><![CDATA[Pedido { PedidoId* PedidoName }]]></Source></Part>
            </Object>
            <Object name="ClienteListDataProvider" description="Declarative customer output" guid="dp-guid" type="DPTYPE" fullyQualifiedName="ClienteListDataProvider" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[Customers { CustomerId = CustomerId CustomerName = CustomerName }]]></Source></Part>
            </Object>
            <Object name="APICustomers" description="Customers API" guid="api-guid" type="APITYPE" fullyQualifiedName="APICustomers" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSERVICE"><Source><![CDATA[Customer{ ListCustomers(out:&SDTCustomers) => ClienteListDataProvider(&SDTCustomers); }]]></Source></Part>
              <Part type="PARTEVENTS"><Source><![CDATA[Event ListCustomers.Before EndEvent]]></Source></Part>
            </Object>
            <Object name="WWPedido" description="WorkWithPlus business surface" guid="ww-guid" type="WPTYPE" fullyQualifiedName="WWPedido" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[Event Start call(PromptCliente); EndEvent]]></Source></Part>
              <Part type="PARTEVENTS"><Source><![CDATA[Event Grid.Load EndEvent]]></Source></Part>
              <Part type="PARTLAYOUT"><Source><![CDATA[Grid]]></Source></Part>
            </Object>
            <Object name="WWPBaseObjects.WorkWithPlusMasterPage" description="WorkWithPlus master page" guid="wwp-master-guid" type="WMPTYPE" fullyQualifiedName="WWPBaseObjects.WorkWithPlusMasterPage" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[Event Start &Context = LoadWWPContext() EndEvent]]></Source></Part>
              <Part type="PARTLAYOUT"><Source><![CDATA[MasterPage]]></Source></Part>
            </Object>
            <Object name="WorkWithPlus.DynamicForms.WWP_FormWW" description="Dynamic forms work with panel" guid="wwp-form-guid" type="WPTYPE" fullyQualifiedName="WorkWithPlus.DynamicForms.WWP_FormWW" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[Event Start call(WorkWithPlus.DynamicForms.WWP_DF_LoadFormDefinition); EndEvent]]></Source></Part>
              <Part type="PARTLAYOUT"><Source><![CDATA[DynamicForm]]></Source></Part>
            </Object>
            <Object name="WWPBaseObjects.LoadMenu_GAMMenu" description="Loads menu from GAM" guid="wwp-gam-menu-guid" type="WPTYPE" fullyQualifiedName="WWPBaseObjects.LoadMenu_GAMMenu" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[call(GAMWWAppMenus); call(LoadMenu_GAMMenu);]]></Source></Part>
            </Object>
            <Object name="K2BMenu.PatternSettings" description="Pattern settings for application menu" guid="menu-guid" type="MENUTYPE" fullyQualifiedName="K2BMenu.PatternSettings" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[MenuItem('Orders'); MenuItem('Customers');]]></Source></Part>
              <Part type="PARTLAYOUT"><Source><![CDATA[MenuLayout]]></Source></Part>
            </Object>
            <Object name="GAMApplicationOrders" description="GAM application manager" guid="gam-app-guid" type="PROCTYPE" fullyQualifiedName="GAMApplicationOrders" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[// GAM Application and permissions bootstrap]]></Source></Part>
            </Object>
            <Object name="GAMPermissionUsers" description="GAM permissions surface" guid="gam-perm-guid" type="PROCTYPE" fullyQualifiedName="GAMPermissionUsers" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[// GAM Role Permission assignment]]></Source></Part>
            </Object>
            <Object name="GAMRepositoryAdmin" description="GAM repository backend support" guid="gam-repo-guid" type="PROCTYPE" fullyQualifiedName="GAMRepositoryAdmin" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[// GAM Backend repository connection]]></Source></Part>
            </Object>
            <Object name="SDTMenu" description="Menu SDT" guid="sdt-guid" type="SDTTYPE" fullyQualifiedName="SDTMenu" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSTRUCT"><Source><![CDATA[SDTMenu { ItemId ItemTitle }]]></Source></Part>
            </Object>
            <Object name="DomStatus" description="Status domain" guid="dom-guid" type="DOMTYPE" fullyQualifiedName="DomStatus" lastUpdate="2026-04-08T00:00:00">
              <Part type="PARTSTRUCT"><Source><![CDATA[Pending = 1, Approved = 2]]></Source></Part>
            </Object>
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

    def test_snapshot_genexus_input_cli_emits_kb_evidence_pack(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            kb_dir = temp_dir / "kb-evidence"
            kb_dir.mkdir()
            write_fake_kb(
                kb_dir,
                theme="AriesCustom",
                k2b_status="Active",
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
        evidence_pack = payload["metadata"]["evidence_pack"]
        self.assertEqual(evidence_pack["support_model"], "kb_read_only_support")
        self.assertTrue(evidence_pack["indexes_detected"]["nav_objs"])
        self.assertTrue(evidence_pack["candidate_targets"])
        self.assertTrue(evidence_pack["support_limits"])
        self.assertTrue(all(item in evidence_pack["compatibility_targets"] for item in ["gx16", "gx17", "gx18"]))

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

    def test_catalogar_objetos_genexus_cli_emits_strong_catalog_contract_for_xpz(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "catalogo-forte.xpz"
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
        self.assertEqual(payload["catalog_schema_version"], "2.0")
        self.assertIn("confidence_counts", payload["semantic_coverage"])
        self.assertIn("framework_role_counts", payload["semantic_coverage"])
        self.assertIn("object_role_counts", payload["semantic_coverage"])

        entries = {item["name"]: item for item in payload["objects"]}
        proc = entries["GenericLoadRoutine"]
        self.assertEqual(proc["semantic_family"], "procedure")
        self.assertEqual(proc["classification"]["declared_type_name"], "Procedure")
        self.assertEqual(proc["classification"]["declared_type_source"], "dependency_graph")
        self.assertEqual(proc["classification"]["confidence"], "high")
        self.assertEqual(proc["classification"]["status"], "semantic")
        self.assertEqual(proc["classification"]["object_role"], "main_program_procedure")
        self.assertEqual(proc["semantic_profile"]["extractor_id"], "procedure")
        self.assertIn("Source", proc["semantic_profile"]["observed_parts"])
        self.assertIn("MainProgram", proc["semantic_profile"]["observed_properties"])
        self.assertTrue(proc["semantic_profile"]["summary"])
        self.assertIn("genexus:procedure_source", proc["semantic_profile"]["reference_topics"])
        self.assertIn("part_count", proc["structure_profile"])
        self.assertIn("fully_qualified_name", proc["selectors"])

        trx = entries["Pedido"]
        self.assertEqual(trx["classification"]["semantic_family"], "transaction")
        self.assertEqual(trx["classification"]["confidence"], "high")
        self.assertIn("genexus:transaction_object", trx["semantic_profile"]["reference_topics"])
        self.assertIn("genexus:business_component_property", trx["semantic_profile"]["reference_topics"])

        api = entries["APICustomers"]
        self.assertEqual(api["classification"]["semantic_family"], "api")
        self.assertEqual(api["classification"]["confidence"], "high")
        self.assertEqual(api["semantic_profile"]["extractor_id"], "api")
        self.assertIn("genexus:api_object", api["semantic_profile"]["reference_topics"])

    def test_catalogar_objetos_genexus_cli_detects_framework_roles_for_xpz(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "catalogo-frameworks.xpz"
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
        entries = {item["name"]: item for item in payload["objects"]}

        self.assertEqual(entries["K2BFSG.FastStartGAMMenuLoader"]["framework_profile"]["primary_framework"], "k2btools")
        self.assertIn("menu_gam_bridge", entries["K2BFSG.FastStartGAMMenuLoader"]["framework_profile"]["framework_roles"])
        self.assertIn("menu_initializer", entries["K2BFSG.FastStartGAMMenuLoader"]["framework_profile"]["framework_roles"])

        self.assertEqual(entries["K2BEntityServicesPedido"]["framework_profile"]["primary_framework"], "k2btools")
        self.assertIn("entity_services", entries["K2BEntityServicesPedido"]["framework_profile"]["framework_roles"])

        self.assertEqual(entries["WWPBaseObjects.WorkWithPlusMasterPage"]["framework_profile"]["primary_framework"], "workwithplus")
        self.assertIn("master_page", entries["WWPBaseObjects.WorkWithPlusMasterPage"]["framework_profile"]["framework_roles"])
        self.assertIn("base_objects_infrastructure", entries["WWPBaseObjects.WorkWithPlusMasterPage"]["framework_profile"]["framework_roles"])

        self.assertEqual(entries["WorkWithPlus.DynamicForms.WWP_FormWW"]["framework_profile"]["primary_framework"], "workwithplus")
        self.assertIn("dynamic_forms", entries["WorkWithPlus.DynamicForms.WWP_FormWW"]["framework_profile"]["framework_roles"])

        self.assertIn("gam_menu_surface", entries["WWPBaseObjects.LoadMenu_GAMMenu"]["framework_profile"]["framework_roles"])
        self.assertIn("application", entries["GAMApplicationOrders"]["framework_profile"]["framework_roles"])
        self.assertIn("role_or_permission_surface", entries["GAMPermissionUsers"]["framework_profile"]["framework_roles"])
        self.assertIn("repository_or_backend_support", entries["GAMRepositoryAdmin"]["framework_profile"]["framework_roles"])
        self.assertGreaterEqual(payload["semantic_coverage"]["framework_role_counts"]["menu_gam_bridge"], 1)

    def test_catalogar_objetos_genexus_cli_emits_menu_or_pattern_semantics(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "catalogo-menu-pattern.xpz"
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
        entries = {item["name"]: item for item in payload["objects"]}
        menu = entries["K2BMenu.PatternSettings"]
        self.assertEqual(menu["semantic_family"], "menu_or_pattern")
        self.assertEqual(menu["semantic_status"], "semantic")
        self.assertEqual(menu["classification"]["confidence"], "high")
        self.assertEqual(menu["semantic_profile"]["extractor_id"], "menu_or_pattern")
        self.assertIn("k2btools:patterns", menu["semantic_profile"]["reference_topics"])

    def test_catalogar_objetos_genexus_cli_does_not_promote_name_only_api_to_high_semantics(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "catalogo-regressao.xpz"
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
        entries = {item["name"]: item for item in payload["objects"]}
        fake_api = entries["APIFacadeFake"]
        self.assertEqual(fake_api["classification"]["declared_type_name"], "Procedure")
        self.assertEqual(fake_api["classification"]["semantic_family"], "procedure")
        self.assertEqual(fake_api["semantic_profile"]["extractor_id"], "procedure")
        self.assertNotIn("genexus:api_object", fake_api["semantic_profile"]["reference_topics"])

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

    def test_planejar_mudanca_genexus_cli_accepts_natural_language_request(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "planejar-nl.xpz"
            write_sample_xpz(xpz_path, procedure_source="msg('old');")

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "planejar_mudanca_genexus.py"),
                    str(xpz_path),
                    "--request",
                    "No objeto GenericLoadRoutine, substitua o source por msg('new');",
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
        self.assertEqual(payload["operations"][0]["kind"], "replace_source")
        self.assertTrue(payload["request_id"])
        self.assertTrue(payload["input_snapshot_ref"])
        self.assertIn("genexus-procedure-source", payload["reference_doc_ids"])
        self.assertTrue(payload["evidence_refs"])

    def test_planejar_mudanca_genexus_cli_blocks_ambiguous_natural_language_request(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "planejar-menu.xpz"
            write_strong_catalog_xpz(xpz_path)

            result = subprocess.run(
                [
                    PYTHON,
                    str(ROOT / "utilitarios" / "planejar_mudanca_genexus.py"),
                    str(xpz_path),
                    "--request",
                    "Atualize o source do menu para call(LoadMenu);",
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

    def test_aplicar_mudanca_xpz_cli_generates_complete_bundle_with_certification(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada-bundle.xpz"
            plan_path = temp_dir / "plan-bundle.json"
            bundle_dir = temp_dir / "bundle"
            write_sample_xpz(xpz_path, procedure_source="msg('old');")
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "input_kind": "xpz",
                        "request_id": "req-bundle",
                        "input_snapshot_ref": "xpz:entrada-bundle.xpz",
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "source_kind": "structured_intent",
                        },
                        "target_object": {"name": "GenericLoadRoutine"},
                        "operations": [
                            {
                                "kind": "replace_source",
                                "target": "GenericLoadRoutine",
                                "source_text": "parm(in:&Mode); for each Customer call(SubProcess); endfor",
                            }
                        ],
                        "postconditions": ["object source updated"],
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
                    "--bundle-dir",
                    str(bundle_dir),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )
            bundle_exists = bundle_dir.exists()
            payload = json.loads(result.stdout) if result.stdout else {}
            bundle_file_exists = {
                key: Path(path).exists()
                for key, path in (payload.get("bundle_files") or {}).items()
            }

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["certification"]["proof_class"], "structural_verified")
        self.assertTrue(bundle_exists)
        for key in [
            "output_xpz",
            "rollback_xpz",
            "resolved_plan",
            "diff",
            "validation_report",
            "certification_report",
        ]:
            self.assertTrue(bundle_file_exists.get(key, False), msg=key)

    def test_aplicar_mudanca_xpz_cli_rejects_output_collision_with_input(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada-colisao.xpz"
            plan_path = temp_dir / "plan-colisao.json"
            rollback_path = temp_dir / "rollback-colisao.xpz"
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
                            }
                        ],
                        "postconditions": ["object source updated"],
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
                    str(xpz_path),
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

            _, xml_text = read_export_xml(xpz_path)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must differ from the input XPZ path", result.stderr)
        self.assertIn("msg('old');", xml_text)
        self.assertNotIn("msg('new');", xml_text)

    def test_aplicar_mudanca_xpz_cli_rejects_output_outside_workspace(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "entrada-fora-workspace.xpz"
            plan_path = temp_dir / "plan-fora-workspace.json"
            rollback_path = temp_dir / "rollback-fora-workspace.xpz"
            outside_output = Path(r"C:\fora-workspace\saida.xpz")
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
                            }
                        ],
                        "postconditions": ["object source updated"],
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
                    str(outside_output),
                    "--rollback-out",
                    str(rollback_path),
                    "--json",
                ],
                capture_output=True,
                text=True,
                check=False,
                cwd=ROOT,
            )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must stay inside the workspace", result.stderr)

    def test_default_bundle_dir_stays_inside_workspace_exports(self) -> None:
        from utilitarios.genexus_platform import WORKSPACE_ROOT, default_bundle_dir

        input_xpz = Path(r"C:\qualquer-lugar\fora-do-workspace\entrada.xpz")
        bundle_dir = default_bundle_dir(input_xpz)

        self.assertTrue(str(bundle_dir).startswith(str(WORKSPACE_ROOT / "artefatos" / "exportacoes")))
        self.assertEqual(bundle_dir.name.endswith("-bundle"), True)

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

    def test_validar_mudanca_genexus_cli_reports_request_consistency_and_proof(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes-consistencia.xpz"
            after_path = temp_dir / "depois-consistencia.xpz"
            plan_path = temp_dir / "plan-consistencia.json"
            write_sample_xpz(before_path, procedure_source="msg('old');")
            write_sample_xpz(after_path, procedure_source="parm(in:&Mode); for each Customer call(SubProcess); endfor")
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "request_id": "req-consistency",
                        "request_text": "No objeto GenericLoadRoutine, substitua o source por um loop com call.",
                        "resolved_intent": {
                            "target": "GenericLoadRoutine",
                            "source_kind": "natural_language",
                        },
                        "target_object": {"name": "GenericLoadRoutine"},
                        "operations": [
                            {"kind": "replace_source", "target": "GenericLoadRoutine"},
                        ],
                        "postconditions": ["object source updated"],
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
        self.assertEqual(payload["certification"]["proof_class"], "structural_verified")
        self.assertTrue(payload["request_consistency"]["target_resolved"])
        self.assertTrue(payload["request_consistency"]["operations_backed_by_diff"])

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

    def test_validar_mudanca_genexus_cli_marks_unresolved_target_as_request_consistency_failure(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes-alvo-inexistente.xpz"
            after_path = temp_dir / "depois-alvo-inexistente.xpz"
            plan_path = temp_dir / "plan-alvo-inexistente.json"
            write_sample_xpz(before_path, procedure_source="msg('old');")
            write_sample_xpz(after_path, procedure_source="msg('new');")
            plan_path.write_text(
                json.dumps(
                    {
                        "supported": True,
                        "target_object": {"name": "ObjetoInexistente"},
                        "operations": [
                            {"kind": "replace_source", "target": "ObjetoInexistente"},
                        ],
                        "postconditions": ["object source updated"],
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
        self.assertFalse(payload["request_consistency"]["target_resolved"])
        self.assertFalse(payload["request_consistency"]["operations_backed_by_diff"])
        request_consistency_steps = [step for step in payload["certification"]["trail"] if step["name"] == "request_consistency"]
        self.assertEqual(len(request_consistency_steps), 1)
        self.assertEqual(request_consistency_steps[0]["status"], "failed")
        self.assertFalse(any("idempotent" in error.lower() for error in payload["errors"]))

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

    def test_comparar_snapshots_genexus_cli_reports_semantic_diff_by_family(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            before_path = temp_dir / "antes-semantico.xpz"
            after_path = temp_dir / "depois-semantico.xpz"
            write_sample_xpz(before_path, procedure_source="msg('old');")
            write_sample_xpz(after_path, procedure_source="parm(in:&Mode); for each Customer call(SubProcess); endfor")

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
        semantic_diff = payload["diff"]["changed_details"]["GenericLoadRoutine"]["semantic_diff"]
        self.assertEqual(semantic_diff["family"], "procedure")
        self.assertTrue(semantic_diff["before_summary"])
        self.assertTrue(semantic_diff["after_summary"])
        self.assertIn("for each", semantic_diff["markers_added"])

    def test_ingestar_docs_oficiais_cli_builds_local_corpus(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            source_path = temp_dir / "docs-manifest.json"
            out_path = temp_dir / "corpus.json"
            source_path.write_text(
                json.dumps(
                    {
                        "manifest_schema_version": "1.0",
                        "topics": [
                            {
                                "topic_id": "genexus:kb_preferences",
                                "name": "GeneXus KB Preferences",
                                "product": "genexus",
                                "frameworks": ["genexus"],
                                "aliases": ["kb preferences"],
                                "object_families": [],
                                "framework_roles": [],
                                "documents": ["genexus-kb-preferences"],
                            },
                            {
                                "topic_id": "workwithplus:filter_prompt",
                                "name": "Filter Prompt",
                                "product": "workwithplus",
                                "frameworks": ["genexus", "workwithplus"],
                                "aliases": ["filter prompt"],
                                "object_families": ["web_panel"],
                                "framework_roles": ["prompt_or_filter"],
                                "documents": ["workwithplus-filter-prompt"],
                            },
                        ],
                        "documents": [
                            {
                                "doc_id": "genexus-kb-preferences",
                                "product": "genexus",
                                "frameworks": ["genexus"],
                                "title": "GeneXus KB Preferences",
                                "url": "https://wiki.genexus.com/commwiki/wiki?54588",
                                "source_kind": "official",
                                "compatibility": ["gx18"],
                                "reference_topics": ["genexus:kb_preferences"],
                                "object_families": [],
                                "framework_roles": [],
                                "aliases": ["kb preferences"],
                                "summary": "Entender preferencias da KB.",
                                "query_terms": ["kb preferences"],
                                "notes": ["Preferencias da KB."],
                                "last_reviewed_at": "2026-04-08",
                            },
                            {
                                "doc_id": "workwithplus-filter-prompt",
                                "product": "workwithplus",
                                "frameworks": ["genexus", "workwithplus"],
                                "title": "Filter Prompt",
                                "url": "https://docs.workwithplus.com/com.wiki.wiki?646",
                                "source_kind": "official",
                                "compatibility": ["wwp-web"],
                                "reference_topics": ["workwithplus:filter_prompt"],
                                "object_families": ["web_panel"],
                                "framework_roles": ["prompt_or_filter"],
                                "aliases": ["filter prompt"],
                                "summary": "Entender prompts.",
                                "query_terms": ["filter prompt"],
                                "notes": ["Prompts oficiais."],
                                "last_reviewed_at": "2026-04-08",
                            },
                        ],
                    },
                    ensure_ascii=True,
                    indent=2,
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
        self.assertEqual(payload["corpus_schema_version"], "1.0")
        self.assertEqual(payload["coverage"]["document_count"], 2)
        self.assertEqual(sorted(payload["indexes"]["products"]), ["genexus", "workwithplus"])
        self.assertIn("workwithplus:filter_prompt", payload["indexes"]["topics"])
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
