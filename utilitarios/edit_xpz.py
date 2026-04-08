#!/usr/bin/env python3
"""Edit GeneXus XPZ exports without touching the XML manually."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path
from xml.dom import minidom
from xml.etree import ElementTree as ET


XML_ENCODING_PATTERN = re.compile(br"<\?xml[^>]*encoding=[\"']([A-Za-z0-9._-]+)[\"']", re.IGNORECASE)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract or edit objects inside a GeneXus XPZ file.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    extract = subparsers.add_parser(
        "extract-source",
        help="Extract the Source part from an object.",
    )
    extract.add_argument("xpz_path", help="Path to the .xpz file")
    extract.add_argument("object_name", help="Exact object name inside the XPZ")
    extract.add_argument("--out", help="Optional file to save the source into")

    replace = subparsers.add_parser(
        "replace-source",
        help="Replace the Source part of an object and write a new XPZ.",
    )
    replace.add_argument("xpz_path", help="Path to the .xpz file")
    replace.add_argument("object_name", help="Exact object name inside the XPZ")
    replace.add_argument("--source-file", required=True, help="Text file with the new GeneXus source")
    replace.add_argument("--out", required=True, help="Output .xpz path")

    prop = subparsers.add_parser(
        "set-property",
        help="Set a top-level object property and write a new XPZ.",
    )
    prop.add_argument("xpz_path", help="Path to the .xpz file")
    prop.add_argument("object_name", help="Exact object name inside the XPZ")
    prop.add_argument("property_name", help="Property name to change")
    prop.add_argument("property_value", help="New property value")
    prop.add_argument("--out", required=True, help="Output .xpz path")

    return parser.parse_args()


def decode_xml_bytes(xml_bytes: bytes) -> str:
    encodings: list[str] = []
    declaration_match = XML_ENCODING_PATTERN.search(xml_bytes[:256])
    if declaration_match is not None:
        encodings.append(declaration_match.group(1).decode("ascii", errors="ignore"))

    encodings.extend(
        [
            "utf-8",
            "utf-8-sig",
            "utf-16",
            "utf-16-le",
            "utf-16-be",
            "iso-8859-1",
            "latin-1",
            "cp1252",
        ]
    )

    tried: set[str] = set()
    for encoding in encodings:
        normalized = encoding.lower()
        if not encoding or normalized in tried:
            continue
        tried.add(normalized)
        try:
            return xml_bytes.decode(encoding)
        except (LookupError, UnicodeDecodeError):
            continue

    raise UnicodeDecodeError("utf-8", xml_bytes, 0, 1, "Unable to decode XPZ XML with declared or fallback encodings.")


def read_export_xml(path: Path) -> tuple[str, str]:
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            xml_entries = [info.filename for info in archive.infolist() if info.filename.lower().endswith(".xml")]
            if not xml_entries:
                raise ValueError("The XPZ archive does not contain any XML entry.")

            preferred_name = f"{path.stem}.xml"
            xml_name = preferred_name if preferred_name in xml_entries else xml_entries[0]
            xml_text = decode_xml_bytes(archive.read(xml_name))
            return xml_name, xml_text

    return path.name, decode_xml_bytes(path.read_bytes())


def dependency_maps(root: ET.Element) -> tuple[dict[str, str], dict[str, str]]:
    object_types: dict[str, str] = {}
    part_types: dict[str, str] = {}

    for ref in root.findall("./Dependencies/Reference"):
        ref_kind = ref.attrib.get("Type", "")
        ref_id = ref.attrib.get("Id", "")
        props = ref.find("Properties")
        ref_name = props.attrib.get("Name", "") if props is not None else ""

        if ref_kind == "Object" and ref_id:
            object_types[ref_id] = ref_name
        elif ref_kind == "Part" and ref_id:
            part_types[ref_id] = ref_name

    return object_types, part_types


def find_object(root: ET.Element, object_name: str) -> ET.Element:
    matches = [
        obj
        for obj in root.findall("./Objects/Object")
        if obj.attrib.get("name") == object_name or obj.attrib.get("fullyQualifiedName") == object_name
    ]
    if not matches:
        raise ValueError(f"Object '{object_name}' was not found in the XPZ.")
    if len(matches) > 1:
        raise ValueError(f"Object '{object_name}' matched multiple entries in the XPZ.")
    return matches[0]


def find_source_part(obj: ET.Element, part_type_names: dict[str, str]) -> ET.Element:
    matches = []
    for part in obj.findall("./Part"):
        if part.find("Source") is None:
            continue

        part_name = part_type_names.get(part.attrib.get("type", ""), "")
        if part_name == "Source":
            matches.append(part)

    if not matches:
        matches = [part for part in obj.findall("./Part") if (part.findtext("Source", default="").strip())]

    if not matches:
        raise ValueError(f"Object '{obj.attrib.get('name', '')}' does not contain a Source part.")
    if len(matches) > 1:
        raise ValueError(f"Object '{obj.attrib.get('name', '')}' contains multiple Source parts.")
    return matches[0]


def get_source_text(obj: ET.Element, part_type_names: dict[str, str]) -> str:
    part = find_source_part(obj, part_type_names)
    return part.findtext("Source", default="")


def set_source_text(obj: ET.Element, part_type_names: dict[str, str], source_text: str) -> None:
    part = find_source_part(obj, part_type_names)
    source_node = part.find("Source")
    if source_node is None:
        raise ValueError(f"Object '{obj.attrib.get('name', '')}' does not contain a Source node.")
    source_node.text = source_text


def set_property(obj: ET.Element, property_name: str, property_value: str) -> None:
    if property_name == "Description":
        obj.attrib["description"] = property_value
        properties = obj.find("Properties")
        if properties is not None:
            for prop in list(properties.findall("./Property")):
                name_node = prop.find("Name")
                if name_node is not None and (name_node.text or "").strip() == property_name:
                    properties.remove(prop)
        return

    properties = obj.find("Properties")
    if properties is None:
        properties = ET.SubElement(obj, "Properties")

    for prop in properties.findall("./Property"):
        name_node = prop.find("Name")
        if name_node is not None and (name_node.text or "").strip() == property_name:
            value_node = prop.find("Value")
            if value_node is None:
                value_node = ET.SubElement(prop, "Value")
            value_node.text = property_value
            return

    prop = ET.SubElement(properties, "Property")
    name_node = ET.SubElement(prop, "Name")
    name_node.text = property_name
    value_node = ET.SubElement(prop, "Value")
    value_node.text = property_value


def serialize_xml_with_cdata(root: ET.Element) -> bytes:
    ET.indent(root, space="  ")
    rough_xml = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    dom = minidom.parseString(rough_xml)

    for source_node in dom.getElementsByTagName("Source"):
        if source_node.parentNode is None or source_node.parentNode.nodeName != "Part":
            continue

        text_content = ""
        for child in list(source_node.childNodes):
            if child.nodeType in (child.TEXT_NODE, child.CDATA_SECTION_NODE):
                text_content += child.data
            source_node.removeChild(child)

        source_node.appendChild(dom.createCDATASection(text_content))

    return dom.toxml(encoding="utf-8")


def write_xpz(original_path: Path, xml_name: str, root: ET.Element, output_path: Path) -> None:
    xml_bytes = serialize_xml_with_cdata(root)

    if zipfile.is_zipfile(original_path):
        with zipfile.ZipFile(original_path) as src, zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as dst:
            for info in src.infolist():
                data = xml_bytes if info.filename == xml_name else src.read(info.filename)
                dst.writestr(info.filename, data)
        return

    output_path.write_bytes(xml_bytes)


def command_extract_source(args: argparse.Namespace) -> int:
    _, xml_text = read_export_xml(Path(args.xpz_path))
    root = ET.fromstring(xml_text)
    _, part_type_names = dependency_maps(root)
    obj = find_object(root, args.object_name)
    source_text = get_source_text(obj, part_type_names)

    if args.out:
        Path(args.out).write_text(source_text, encoding="utf-8")
    else:
        print(source_text)

    return 0


def command_replace_source(args: argparse.Namespace) -> int:
    xpz_path = Path(args.xpz_path)
    xml_name, xml_text = read_export_xml(xpz_path)
    root = ET.fromstring(xml_text)
    _, part_type_names = dependency_maps(root)
    obj = find_object(root, args.object_name)
    source_text = Path(args.source_file).read_text(encoding="utf-8")
    set_source_text(obj, part_type_names, source_text)
    write_xpz(xpz_path, xml_name, root, Path(args.out))
    return 0


def command_set_property(args: argparse.Namespace) -> int:
    xpz_path = Path(args.xpz_path)
    xml_name, xml_text = read_export_xml(xpz_path)
    root = ET.fromstring(xml_text)
    obj = find_object(root, args.object_name)
    set_property(obj, args.property_name, args.property_value)
    write_xpz(xpz_path, xml_name, root, Path(args.out))
    return 0


def main() -> int:
    args = parse_args()

    try:
        if args.command == "extract-source":
            return command_extract_source(args)
        if args.command == "replace-source":
            return command_replace_source(args)
        if args.command == "set-property":
            return command_set_property(args)
        raise ValueError(f"Unsupported command: {args.command}")
    except Exception as exc:  # pragma: no cover - command-line error handling
        print(f"Failed to edit XPZ: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
