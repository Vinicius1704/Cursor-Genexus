"""Synthetic tests for the local GeneXus KB Intelligence engine."""

from __future__ import annotations

import json
import shutil
import sqlite3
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
ENGINE = ROOT / "utilities" / "genexus_kb_intelligence.py"
WORKSPACE_TEMP_ROOT = ROOT / "artifacts" / "temporary"

PROCEDURE_GUID = "84a12160-f59b-4ad7-a683-ea4481ac23e9"
WEBPANEL_GUID = "c9584656-94b6-4ccd-890f-332d11fc2c25"
DATAPROVIDER_GUID = "2a9e9aba-d2de-4801-ae7f-5e3819222daf"
TRANSACTION_GUID = "1db606f2-af09-4cf9-a3b5-b481519d28f6"
SDT_GUID = "447527b5-9210-4523-898b-5dccb17be60a"
DOMAIN_GUID = "00972a17-9975-449e-aab1-d26165d51393"
TABLE_GUID = "857ca50e-7905-0000-0007-c5d9ff2975ec"
ATTRIBUTE_GUID = "00000000-0000-0000-0000-000000000000"
WORKWITH_GUID = "78cecefe-be7d-4980-86ce-8d6e91fba04b"


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-kb-intelligence-{uuid4().hex}"
    temp_dir.mkdir(parents=True, exist_ok=False)
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def run_engine(*args: str, expect_ok: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        [PYTHON, str(ENGINE), *args],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    if expect_ok and result.returncode != 0:
        raise AssertionError(f"Command failed with {result.returncode}\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}")
    return result


def write_object_xml(root: Path, folder: str, name: str, type_guid: str, source: str = "") -> None:
    folder_path = root / folder
    folder_path.mkdir(parents=True, exist_ok=True)
    source_part = ""
    if source:
        source_part = f"""
        <Part type="Source">
          <Source><![CDATA[{source}]]></Source>
        </Part>
        """
    (folder_path / f"{name}.xml").write_text(
        textwrap.dedent(
            f"""\
            <?xml version="1.0" encoding="utf-8"?>
            <Object name="{name}" guid="{name}-guid" type="{type_guid}" fullyQualifiedName="{name}" lastUpdate="2026-04-01T00:00:00">
              {source_part}
            </Object>
            """
        ),
        encoding="utf-8",
    )


def write_raw_xml(root: Path, folder: str, name: str, xml_text: str) -> None:
    folder_path = root / folder
    folder_path.mkdir(parents=True, exist_ok=True)
    (folder_path / f"{name}.xml").write_text(textwrap.dedent(xml_text), encoding="utf-8")


def write_source_root(path: Path) -> None:
    write_object_xml(
        path,
        "Procedure",
        "procCaller",
        PROCEDURE_GUID,
        "Event Start\n  procTarget.Call()\n  dpCustomer()\nEndEvent",
    )
    write_object_xml(path, "Procedure", "procTarget", PROCEDURE_GUID, "msg('target')")
    write_object_xml(path, "DataProvider", "dpCustomer", DATAPROVIDER_GUID, "Customers { CustomerId = CustomerId }")
    write_object_xml(path, "WebPanel", "wpHome", WEBPANEL_GUID, "Event Start\n  procCaller.Call()\nEndEvent")


def write_export_xpz(path: Path) -> None:
    xml_text = textwrap.dedent(
        """\
        <?xml version="1.0" encoding="utf-8"?>
        <ExportFile>
          <Dependencies>
            <Reference Package="" Type="Object" Id="PROCTYPE"><Properties Name="Procedure" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="WPTYPE"><Properties Name="Web Panel" PackageName="" /></Reference>
            <Reference Package="" Type="Object" Id="DPTYPE"><Properties Name="Data Provider" PackageName="" /></Reference>
            <Reference Package="" Type="Part" Id="PARTSOURCE"><Properties Name="Source" PackageName="" /></Reference>
          </Dependencies>
          <Objects>
            <Object name="procPackageCaller" guid="pkg-caller-guid" type="PROCTYPE" fullyQualifiedName="procPackageCaller" lastUpdate="2026-04-02T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[Event Start
  procPackageTarget.Call()
  wpPackageHome.Link()
EndEvent]]></Source></Part>
            </Object>
            <Object name="procPackageTarget" guid="pkg-target-guid" type="PROCTYPE" fullyQualifiedName="procPackageTarget" lastUpdate="2026-04-02T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[msg('target')]]></Source></Part>
            </Object>
            <Object name="wpPackageHome" guid="pkg-home-guid" type="WPTYPE" fullyQualifiedName="wpPackageHome" lastUpdate="2026-04-02T00:00:00">
              <Part type="PARTSOURCE"><Source><![CDATA[Event Start
  procPackageCaller.Call()
EndEvent]]></Source></Part>
            </Object>
          </Objects>
        </ExportFile>
        """
    )
    with zipfile.ZipFile(path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("import_file.xml", xml_text.encode("utf-8"))


class GeneXusKbIntelligenceTests(unittest.TestCase):
    def test_builds_source_root_and_answers_core_queries(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            source_root = temp_dir / "ObjetosDaKbEmXml"
            write_source_root(source_root)
            metadata = temp_dir / "kb-source-metadata.md"
            metadata.write_text(
                "---\nlast_xpz_materialization_run_at: 2026-04-02T00:00:00Z\n---\n",
                encoding="utf-8",
            )
            index_path = temp_dir / "KbIntelligence" / "kb-intelligence.sqlite"
            validation_cases = temp_dir / "cases.json"
            validation_cases.write_text(
                json.dumps(
                    {
                        "cases": [
                            {
                                "query": "impact-basic",
                                "object": "Procedure:procTarget",
                                "should_exist": True,
                                "expected_dependents": ["Procedure:procCaller"],
                            },
                            {
                                "query": "functional-trace-basic",
                                "object": "Procedure:procCaller",
                                "should_exist": True,
                                "expected_trace_targets": ["Procedure:procTarget", "DataProvider:dpCustomer"],
                                "expected_reading_plan_files": ["Procedure/procCaller.xml"],
                            },
                        ]
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )

            build = run_engine(
                "build",
                "--input",
                str(source_root),
                "--output-path",
                str(index_path),
                "--source-metadata-path",
                str(metadata),
                "--validation-cases-path",
                str(validation_cases),
                "--fail-on-validation-failure",
            )
            build_report = json.loads(build.stdout)
            self.assertEqual("source-root", build_report["input_kind"])
            self.assertEqual("2026-04-02T00:00:00Z", build_report["last_xpz_materialization_run_at"])
            self.assertGreaterEqual(build_report["relations_written"], 3)
            self.assertEqual(["passed", "passed"], [case["status"] for case in build_report["cases"]])

            metadata_query = json.loads(
                run_engine("query", "--index-path", str(index_path), "--query", "index-metadata").stdout
            )
            self.assertEqual("2", metadata_query["metadata"]["schema_version"])
            self.assertEqual("source-root", metadata_query["metadata"]["input_kind"])
            self.assertEqual("2026-04-02T00:00:00Z", metadata_query["metadata"]["last_xpz_materialization_run_at"])
            self.assertIn("extractor_signature", metadata_query["metadata"])
            self.assertEqual("not_provided", metadata_query["metadata"]["inventory_validation_status"])

            search = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "search-objects",
                    "--object-name",
                    "*target*",
                ).stdout
            )
            self.assertEqual(["procTarget"], [row["name"] for row in search["results"]])

            info = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "object-info",
                    "--object-type",
                    "Procedure",
                    "--object-name",
                    "procTarget",
                ).stdout
            )
            self.assertTrue(info["found"])
            self.assertEqual(1, info["incoming_relations"])

            who_uses = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "who-uses",
                    "--object-type",
                    "Procedure",
                    "--object-name",
                    "procTarget",
                ).stdout
            )
            self.assertEqual(["procCaller"], [row["source_name"] for row in who_uses["results"]])

            what_uses = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "what-uses",
                    "--object-type",
                    "Procedure",
                    "--object-name",
                    "procCaller",
                ).stdout
            )
            self.assertEqual({"Procedure:procTarget", "DataProvider:dpCustomer"}, {f"{row['target_type']}:{row['target_name']}" for row in what_uses["results"]})

            evidence = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "show-evidence",
                    "--source-type",
                    "Procedure",
                    "--source-name",
                    "procCaller",
                    "--target-type",
                    "Procedure",
                    "--target-name",
                    "procTarget",
                ).stdout
            )
            self.assertEqual(1, evidence["total"])
            self.assertIn("procTarget.Call", evidence["results"][0]["snippet"])

            functional = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "functional-trace-basic",
                    "--object-type",
                    "Procedure",
                    "--object-name",
                    "procCaller",
                    "--limit",
                    "10",
                ).stdout
            )
            self.assertEqual(
                ["Evidencia direta", "Leitura adicional do XML", "Inferencia forte", "Hipotese"],
                functional["response_contract"],
            )
            self.assertIn("Procedure/procCaller.xml", {row["file_path"] for row in functional["xml_reading_plan"]})

            validation_report = temp_dir / "validation-report.json"
            validate = json.loads(
                run_engine(
                    "validate-queries",
                    "--index-path",
                    str(index_path),
                    "--validation-cases-path",
                    str(validation_cases),
                    "--validation-report-path",
                    str(validation_report),
                    "--fail-on-validation-failure",
                ).stdout
            )
            self.assertTrue(validation_report.exists())
            self.assertEqual(["passed", "passed"], [case["status"] for case in validate["cases"]])

    def test_builds_xpz_without_materializing_xml_files(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "package.xpz"
            write_export_xpz(xpz_path)
            index_path = temp_dir / "kb-intelligence.sqlite"

            build = json.loads(
                run_engine(
                    "build",
                    "--input",
                    str(xpz_path),
                    "--input-kind",
                    "xpz",
                    "--output-path",
                    str(index_path),
                ).stdout
            )
            self.assertEqual("xpz", build["input_kind"])
            self.assertEqual(3, build["objects_written"])

            impact_text = run_engine(
                "query",
                "--index-path",
                str(index_path),
                "--query",
                "impact-basic",
                "--object-type",
                "Procedure",
                "--object-name",
                "procPackageTarget",
                "--format",
                "text",
            ).stdout
            self.assertIn("impact-basic: Procedure:procPackageTarget", impact_text)
            self.assertIn("Procedure:procPackageCaller -> Procedure:procPackageTarget", impact_text)

    def test_indexes_advanced_relations_and_lists_by_type(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            source_root = temp_dir / "ObjetosDaKbEmXml"
            write_raw_xml(
                source_root,
                "Transaction",
                "trnCustomer",
                f"""
                <Object name="trnCustomer" guid="trn-guid" type="{TRANSACTION_GUID}">
                  <Structure>
                    <Level name="trnCustomer">
                      <Table>Customer</Table>
                      <Attribute>CustomerId</Attribute>
                    </Level>
                  </Structure>
                </Object>
                """,
            )
            write_raw_xml(
                source_root,
                "Attribute",
                "CustomerId",
                """
                <Attribute name="CustomerId">
                  <Properties>
                    <Property><Name>BasedOn</Name><Value>CustomerIdDomain</Value></Property>
                  </Properties>
                </Attribute>
                """,
            )
            write_object_xml(source_root, "Domain", "CustomerIdDomain", DOMAIN_GUID)
            write_object_xml(source_root, "Table", "Customer", TABLE_GUID)
            write_raw_xml(
                source_root,
                "SDT",
                "CustomerSummary",
                f"""
                <Object name="CustomerSummary" guid="sdt-guid" type="{SDT_GUID}">
                  <Item name="Customer">
                    <Properties>
                      <Property><Name>ATTCUSTOMTYPE</Name><Value>BC:trnCustomer</Value></Property>
                    </Properties>
                  </Item>
                </Object>
                """,
            )
            write_object_xml(
                source_root,
                "Procedure",
                "procCustomer",
                PROCEDURE_GUID,
                "For each Customer\n  &customer.Load(CustomerId)\nEndFor",
            )
            write_raw_xml(
                source_root,
                "WorkWithForWeb",
                "wwCustomer",
                f"""
                <Object name="wwCustomer" guid="ww-guid" type="{WORKWITH_GUID}">
                  <patterns>
                    <transaction transaction="trnCustomer" />
                    <link webpanel="wpHome" />
                    <action name="callProc" object="procCustomer" />
                  </patterns>
                </Object>
                """,
            )
            write_object_xml(source_root, "WebPanel", "wpHome", WEBPANEL_GUID)
            index_path = temp_dir / "advanced.sqlite"

            build = json.loads(
                run_engine(
                    "build",
                    "--input",
                    str(source_root),
                    "--output-path",
                    str(index_path),
                ).stdout
            )
            self.assertGreaterEqual(build["relations_written"], 7)

            listed = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "list-by-type",
                    "--object-type",
                    "Transaction",
                ).stdout
            )
            self.assertEqual(["trnCustomer"], [row["name"] for row in listed["results"]])

            attribute = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "attribute-info",
                    "--object-name",
                    "CustomerId",
                ).stdout
            )
            self.assertTrue(attribute["found"])
            self.assertEqual("CustomerIdDomain", attribute["domain"]["name"])
            self.assertEqual(["trnCustomer"], [row["transaction_name"] for row in attribute["writable_transactions"]])

            writable = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "transaction-writable-attributes",
                    "--object-type",
                    "Transaction",
                    "--object-name",
                    "trnCustomer",
                ).stdout
            )
            self.assertEqual(["CustomerId"], [row["attribute_name"] for row in writable["results"]])

            impact = json.loads(
                run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    "impact-basic",
                    "--object-type",
                    "Transaction",
                    "--object-name",
                    "trnCustomer",
                    "--limit",
                    "20",
                ).stdout
            )
            dependents = {f"{row['source_type']}:{row['source_name']}" for row in impact["dependents"]}
            self.assertIn("Procedure:procCustomer", dependents)
            self.assertIn("SDT:CustomerSummary", dependents)
            self.assertIn("WorkWithForWeb:wwCustomer", dependents)

    def test_blocks_unknown_guid_in_source_root(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            source_root = temp_dir / "ObjetosDaKbEmXml"
            write_object_xml(source_root, "Mystery", "mysteryObject", "00000000-1111-2222-3333-444444444444")
            result = run_engine(
                "build",
                "--input",
                str(source_root),
                "--output-path",
                str(temp_dir / "index.sqlite"),
                expect_ok=False,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("Unknown GeneXus object type GUID", result.stderr + result.stdout)

    def test_blocks_schema_one_before_querying(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            index_path = temp_dir / "legacy.sqlite"
            conn = sqlite3.connect(index_path)
            try:
                conn.execute("CREATE TABLE metadata(key TEXT PRIMARY KEY, value TEXT NOT NULL)")
                conn.execute("INSERT INTO metadata(key, value) VALUES ('schema_version', '1')")
                conn.commit()
            finally:
                conn.close()

            result = run_engine(
                "query",
                "--index-path",
                str(index_path),
                "--query",
                "index-metadata",
                expect_ok=False,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("schema version mismatch", (result.stderr + result.stdout).lower())

    def test_blocks_semantic_queries_for_non_queryable_catalog_type(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            source_root = temp_dir / "ObjetosDaKbEmXml"
            write_object_xml(
                source_root,
                "ColorPalette",
                "PaletteInternal",
                "3affc0b3-494b-4d84-9ec1-3a6ab8349cda",
            )
            index_path = temp_dir / "index.sqlite"
            run_engine("build", "--input", str(source_root), "--output-path", str(index_path))

            for query in ("who-uses", "what-uses", "impact-basic", "functional-trace-basic"):
                result = run_engine(
                    "query",
                    "--index-path",
                    str(index_path),
                    "--query",
                    query,
                    "--object-type",
                    "ColorPalette",
                    "--object-name",
                    "PaletteInternal",
                    expect_ok=False,
                )
                self.assertEqual(11, result.returncode, query)
                payload = json.loads(result.stdout)
                self.assertTrue(payload["blocked"], query)
                self.assertEqual("QUERY_NOT_SEMANTIC_FOR_TYPE", payload["reason"], query)

    def test_catalog_override_path_controls_queryability(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            source_root = temp_dir / "ObjetosDaKbEmXml"
            write_object_xml(source_root, "WebPanel", "wpHome", WEBPANEL_GUID)
            index_path = temp_dir / "KbIntelligence" / "index.sqlite"
            override_path = temp_dir / "catalog.override.json"
            override_path.write_text(
                json.dumps(
                    {
                        "version": 1,
                        "types": {
                            "WebPanel": {
                                "objectTypeGuid": WEBPANEL_GUID,
                                "folderName": "WebPanel",
                                "queryableByKbIntelligence": False,
                            }
                        },
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )
            run_engine("build", "--input", str(source_root), "--output-path", str(index_path))

            result = run_engine(
                "query",
                "--index-path",
                str(index_path),
                "--query",
                "impact-basic",
                "--object-type",
                "WebPanel",
                "--object-name",
                "wpHome",
                "--catalog-override-path",
                str(override_path),
                expect_ok=False,
            )
            self.assertEqual(11, result.returncode)
            payload = json.loads(result.stdout)
            self.assertTrue(payload["blocked"])
            self.assertEqual(str(override_path.resolve()), payload["catalog_override_path"])

    def test_parallel_kb_catalog_override_is_used_when_present(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            source_root = temp_dir / "ObjetosDaKbEmXml"
            write_object_xml(source_root, "WebPanel", "wpHome", WEBPANEL_GUID)
            scripts_dir = temp_dir / "scripts"
            scripts_dir.mkdir(parents=True)
            override_path = scripts_dir / "gx-object-type-catalog.override.json"
            override_path.write_text(
                json.dumps(
                    {
                        "version": 1,
                        "types": {
                            "WebPanel": {
                                "objectTypeGuid": WEBPANEL_GUID,
                                "folderName": "WebPanel",
                                "queryableByKbIntelligence": False,
                            }
                        },
                    },
                    indent=2,
                ),
                encoding="utf-8",
            )
            index_path = temp_dir / "KbIntelligence" / "index.sqlite"
            build = json.loads(
                run_engine(
                    "build",
                    "--input",
                    str(source_root),
                    "--output-path",
                    str(index_path),
                    "--parallel-kb-root",
                    str(temp_dir),
                ).stdout
            )
            self.assertEqual(str(override_path.resolve()), build["catalog_override_path"])

            result = run_engine(
                "query",
                "--index-path",
                str(index_path),
                "--query",
                "who-uses",
                "--object-type",
                "WebPanel",
                "--object-name",
                "wpHome",
                "--parallel-kb-root",
                str(temp_dir),
                expect_ok=False,
            )
            self.assertEqual(11, result.returncode)

    def test_blocks_case_ambiguous_names_in_xpz(self) -> None:
        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "ambiguous.xpz"
            xml_text = textwrap.dedent(
                """\
                <ExportFile>
                  <Dependencies>
                    <Reference Package="" Type="Object" Id="PROCTYPE"><Properties Name="Procedure" PackageName="" /></Reference>
                  </Dependencies>
                  <Objects>
                    <Object name="procAmbiguous" guid="a-guid" type="PROCTYPE" fullyQualifiedName="procAmbiguous" />
                    <Object name="procambiguous" guid="b-guid" type="PROCTYPE" fullyQualifiedName="procambiguous" />
                  </Objects>
                </ExportFile>
                """
            )
            with zipfile.ZipFile(xpz_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
                archive.writestr("export.xml", xml_text.encode("utf-8"))

            result = run_engine(
                "build",
                "--input",
                str(xpz_path),
                "--output-path",
                str(temp_dir / "index.sqlite"),
                expect_ok=False,
            )
            self.assertNotEqual(0, result.returncode)
            self.assertIn("Ambiguous Procedure names differing only by case", result.stderr + result.stdout)


if __name__ == "__main__":
    unittest.main()
