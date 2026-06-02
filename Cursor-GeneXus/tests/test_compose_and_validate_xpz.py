"""Tests for compose_xpz.py and validate_genexus_source.py utilities."""

from __future__ import annotations

import json
import shutil
import sys
import textwrap
import unittest
import zipfile
from contextlib import contextmanager
from pathlib import Path
from xml.etree import ElementTree as ET
from uuid import uuid4

UTILITIES_DIR = Path(__file__).resolve().parent.parent / "utilities"
TEMPLATES_DIR = Path(__file__).resolve().parent.parent / "templates"
WORKSPACE_TEMP_ROOT = Path(__file__).resolve().parent.parent / "artifacts" / "temporary"
sys.path.insert(0, str(UTILITIES_DIR))

from compose_xpz import (
    add_object_to_root,
    extract_header,
    merge_dependencies,
    validate_header,
    write_xpz_output,
)
from edit_xpz import read_export_xml
from validate_genexus_source import (
    check_syntax_patterns,
    check_undeclared_variables,
    extract_declared_variables,
    extract_used_variables,
    ValidationResult,
)


MINIMAL_XPZ_XML = """\
<?xml version="1.0" encoding="utf-8"?>
<ExportFile>
      <KMW>
        <MajorVersion>18</MajorVersion>
        <MinorVersion>0</MinorVersion>
        <Build>14</Build>
      </KMW>
      <Source kb="00000000-0000-0000-0000-000000000000" username="test" UNCPath="\\\\test\\path">
        <Version guid="11111111-1111-1111-1111-111111111111" name="TestVersion"/>
      </Source>
      <Dependencies>
        <Reference Package="GeneXus" Type="Object" Id="aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa">
          <Properties Name="Procedure" PackageName="GeneXus"/>
        </Reference>
        <Reference Package="GeneXus" Type="Part" Id="bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb">
          <Properties Name="Source" PackageName="GeneXus"/>
        </Reference>
      </Dependencies>
      <Objects>
        <Object name="prTest" type="aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa"
                guid="cccccccc-cccc-cccc-cccc-cccccccccccc"
                fullyQualifiedName="prTest" description="Test procedure"
                lastUpdate="2026-01-01" user="test">
          <Part type="bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb">
            <Variable Name="Param1">
              <Properties>
                <Property><Name>DataType</Name><Value>Character</Value></Property>
                <Property><Name>Length</Name><Value>40</Value></Property>
              </Properties>
            </Variable>
            <Source><![CDATA[&Param1 = "hello"
&UndeclaredVar = 123
]]></Source>
          </Part>
        </Object>
      </Objects>
      <ObjectsIdentityMapping>
        <ObjectIdentity Type="aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa" Name="prTest">
          <Guid>cccccccc-cccc-cccc-cccc-cccccccccccc</Guid>
        </ObjectIdentity>
      </ObjectsIdentityMapping>
</ExportFile>
"""


REFERENCE_WITH_GLOBAL_METADATA_XML = """\
<?xml version="1.0" encoding="utf-8"?>
<ExportFile>
      <KMW>
        <MajorVersion>18</MajorVersion>
        <MinorVersion>0</MinorVersion>
      </KMW>
      <Source kb="00000000-0000-0000-0000-000000000000" username="test">
        <Version guid="11111111-1111-1111-1111-111111111111" name="TestVersion"/>
        <Environment name="CSharpModel">
          <Properties>
            <Property><Name>DBMS</Name><Value>SQLServer</Value></Property>
          </Properties>
        </Environment>
      </Source>
      <KnowledgeBase>
        <Properties>
          <Property><Name>DefaultTheme</Name><Value>ProductionTheme</Value></Property>
        </Properties>
      </KnowledgeBase>
      <Attributes>
        <Attribute name="CustomerId" guid="aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa"/>
        <Attribute name="CustomerName" guid="bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb"/>
      </Attributes>
      <Dependencies>
        <Reference Package="GeneXus" Type="Object" Id="old-procedure-type">
          <Properties Name="Procedure" PackageName="GeneXus"/>
        </Reference>
      </Dependencies>
      <Objects/>
      <ObjectsIdentityMapping/>
</ExportFile>
"""


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-compose-xpz-{uuid4().hex}"
    temp_dir.mkdir(parents=True, exist_ok=False)
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


class ComposeXpzTests(unittest.TestCase):

    def test_extract_header_preserves_kmw_and_source(self):
        root = ET.fromstring(MINIMAL_XPZ_XML)
        header = extract_header(root)
        self.assertIsNotNone(header.find("./KMW"))
        self.assertEqual(header.find("./KMW/MajorVersion").text, "18")
        self.assertIsNotNone(header.find("./Source"))
        self.assertEqual(header.find("./Source").attrib["kb"], "00000000-0000-0000-0000-000000000000")
        self.assertEqual(set(header.find("./Source").attrib), {"kb"})

    def test_extract_header_creates_empty_objects_section(self):
        root = ET.fromstring(MINIMAL_XPZ_XML)
        header = extract_header(root)
        objects = header.find("./Objects")
        self.assertIsNotNone(objects)
        self.assertEqual(len(objects.findall("./Object")), 0)

    def test_extract_header_keeps_import_package_delta_only(self):
        root = ET.fromstring(REFERENCE_WITH_GLOBAL_METADATA_XML)
        header = extract_header(root)

        self.assertIsNone(header.find("./KnowledgeBase"))
        self.assertIsNone(header.find("./Attributes"))
        self.assertIsNone(header.find("./Source/Version"))
        self.assertIsNone(header.find("./Source/Environment"))
        self.assertEqual(set(header.find("./Source").attrib), {"kb"})
        self.assertEqual(header.findall("./Dependencies/Reference"), [])

    def test_merge_dependencies_adds_only_candidate_object_dependencies(self):
        root = ET.fromstring(REFERENCE_WITH_GLOBAL_METADATA_XML)
        header = extract_header(root)
        object_xml = ET.fromstring(
            textwrap.dedent("""\
                <ExportFile>
                  <Dependencies>
                    <Reference Package="GeneXus" Type="Object" Id="new-procedure-type">
                      <Properties Name="Procedure" PackageName="GeneXus"/>
                    </Reference>
                  </Dependencies>
                  <Objects>
                    <Object name="prNew" type="new-procedure-type" guid="new-guid"/>
                  </Objects>
                </ExportFile>
            """)
        )

        merge_dependencies(header.find("./Dependencies"), object_xml, header)

        references = header.findall("./Dependencies/Reference")
        self.assertEqual([ref.attrib["Id"] for ref in references], ["new-procedure-type"])

    def test_validate_header_passes_for_valid_header(self):
        root = ET.fromstring(MINIMAL_XPZ_XML)
        header = extract_header(root)
        errors = validate_header(header)
        self.assertEqual(errors, [])

    def test_validate_header_fails_without_kmw(self):
        root = ET.Element("ExportFile")
        errors = validate_header(root)
        self.assertTrue(any("KMW" in e for e in errors))

    def test_validate_header_fails_without_major_version(self):
        root = ET.Element("ExportFile")
        kmw = ET.SubElement(root, "KMW")
        ET.SubElement(kmw, "MinorVersion").text = "0"
        errors = validate_header(root)
        self.assertTrue(any("MajorVersion" in e for e in errors))

    def test_add_object_to_root(self):
        root = ET.fromstring(MINIMAL_XPZ_XML)
        header = extract_header(root)

        obj = ET.Element("Object", name="prNew", type="test-type", guid="test-guid")
        add_object_to_root(header, obj)

        objects = header.findall("./Objects/Object")
        self.assertEqual(len(objects), 1)
        self.assertEqual(objects[0].attrib["name"], "prNew")

        identity = header.find("./ObjectsIdentityMapping/ObjectIdentity")
        self.assertIsNotNone(identity)
        self.assertEqual(identity.attrib["Name"], "prNew")

    def test_roundtrip_write_and_read_xpz(self):
        root = ET.fromstring(MINIMAL_XPZ_XML)

        with make_workspace_tempdir() as tmpdir:
            output_path = tmpdir / "test_output.xpz"
            write_xpz_output(root, output_path)

            self.assertTrue(output_path.exists())
            self.assertTrue(zipfile.is_zipfile(output_path))

            xml_name, xml_text = read_export_xml(output_path)
            self.assertTrue(xml_name.endswith(".xml"))

            reloaded = ET.fromstring(xml_text)
            self.assertEqual(
                reloaded.find("./KMW/MajorVersion").text.strip(),
                "18",
            )
            objects = reloaded.findall("./Objects/Object")
            self.assertEqual(len(objects), 1)
            self.assertEqual(objects[0].attrib["name"], "prTest")


class ValidateGeneXusSourceTests(unittest.TestCase):

    def test_extract_used_variables(self):
        source = "&ClienteGUID = GetCookie(!'id')\n&isOk = true"
        used = extract_used_variables(source)
        self.assertIn("clienteguid", used)
        self.assertIn("isok", used)

    def test_extract_declared_variables(self):
        part_xml = textwrap.dedent("""\
            <Part>
              <Variable Name="ClienteGUID">
                <Properties>
                  <Property><Name>DataType</Name><Value>Character</Value></Property>
                </Properties>
              </Variable>
              <Variable Name="isOk">
                <Properties>
                  <Property><Name>DataType</Name><Value>Boolean</Value></Property>
                </Properties>
              </Variable>
            </Part>
        """)
        part = ET.fromstring(part_xml)
        declared = extract_declared_variables(part)
        self.assertIn("clienteguid", declared)
        self.assertIn("isok", declared)

    def test_check_undeclared_variables_reports_missing(self):
        source = "&DeclaredVar = 1\n&UndeclaredVar = 2"
        declared = {"declaredvar"}
        result = ValidationResult("TestObj", "Source")
        check_undeclared_variables(source, declared, result)
        self.assertTrue(any("undeclaredvar" in w.lower() for w in result.warnings))

    def test_check_undeclared_ignores_builtins(self):
        source = "&WebSession.Set(!'key', &Return)"
        declared: set[str] = set()
        result = ValidationResult("TestObj", "Source")
        check_undeclared_variables(source, declared, result)
        self.assertFalse(any("websession" in w.lower() for w in result.warnings))

    def test_check_syntax_detects_call_function_pattern(self):
        source = "Call(MyObject, &param)"
        result = ValidationResult("TestObj", "Source")
        check_syntax_patterns(source, result)
        self.assertTrue(any("Call(" in w for w in result.warnings))

    def test_check_syntax_detects_event_with_parens(self):
        source = "Event Start()\n    // code\nEndEvent"
        result = ValidationResult("TestObj", "Events")
        check_syntax_patterns(source, result)
        self.assertTrue(any("parentheses" in w for w in result.warnings))

    def test_check_syntax_clean_source_no_warnings(self):
        source = textwrap.dedent("""\
            Event Start
                &user = GAMUser.Get()
                MyProc.Call(&param)
            EndEvent
        """)
        result = ValidationResult("TestObj", "Events")
        check_syntax_patterns(source, result)
        self.assertEqual(result.warnings, [])


class TemplateFilesTests(unittest.TestCase):

    def test_all_templates_are_valid_xml(self):
        template_files = list(TEMPLATES_DIR.glob("*.xml"))
        self.assertGreater(len(template_files), 0, "No template files found")
        for template_path in template_files:
            with self.subTest(template=template_path.name):
                content = template_path.read_text(encoding="utf-8")
                ET.fromstring(content)

    def test_all_templates_have_placeholder_markers(self):
        template_files = list(TEMPLATES_DIR.glob("*.xml"))
        for template_path in template_files:
            with self.subTest(template=template_path.name):
                content = template_path.read_text(encoding="utf-8")
                self.assertIn("{{", content, f"{template_path.name} should contain placeholders")

    def test_templates_readme_exists(self):
        readme = TEMPLATES_DIR / "README.md"
        self.assertTrue(readme.exists(), "templates/README.md should exist")


if __name__ == "__main__":
    unittest.main()
