#!/usr/bin/env python3
"""Compose new GeneXus XPZ files from a reference XPZ and individual object XML files."""

from __future__ import annotations

import argparse
import copy
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

try:
    from edit_xpz import read_export_xml, serialize_xml_with_cdata
except ImportError:
    from utilities.edit_xpz import read_export_xml, serialize_xml_with_cdata


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compose GeneXus XPZ files from reference headers and object XML fragments.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    from_ref = subparsers.add_parser(
        "from-reference",
        help="Create an empty XPZ with the header extracted from a reference XPZ.",
    )
    from_ref.add_argument("reference_xpz", help="Path to the reference .xpz file")
    from_ref.add_argument("--out", required=True, help="Output .xpz path")

    add_obj = subparsers.add_parser(
        "add-object",
        help="Add an object XML file into an existing XPZ.",
    )
    add_obj.add_argument("xpz_path", help="Path to the base .xpz file")
    add_obj.add_argument("object_xml", help="Path to the object XML fragment file")
    add_obj.add_argument("--out", required=True, help="Output .xpz path")

    from_objs = subparsers.add_parser(
        "from-objects",
        help="Compose an XPZ from a reference header and multiple object XML files.",
    )
    from_objs.add_argument("reference_xpz", help="Path to the reference .xpz file for header extraction")
    from_objs.add_argument("object_xmls", nargs="+", help="Paths to object XML fragment files")
    from_objs.add_argument("--out", required=True, help="Output .xpz path")

    return parser.parse_args()


def extract_header(root: ET.Element) -> ET.Element:
    """Build a minimal ExportFile root containing only KMW, Source, and Dependencies from a reference."""
    new_root = ET.Element("ExportFile")

    kmw = root.find("./KMW")
    if kmw is not None:
        new_root.append(copy.deepcopy(kmw))
    else:
        raise ValueError("Reference XPZ does not contain a KMW element.")

    source = root.find("./Source")
    if source is not None:
        new_root.append(copy.deepcopy(source))

    deps = root.find("./Dependencies")
    if deps is not None:
        new_root.append(copy.deepcopy(deps))

    objects = ET.SubElement(new_root, "Objects")  # noqa: F841
    ET.SubElement(new_root, "ObjectsIdentityMapping")

    return new_root


def validate_header(root: ET.Element) -> list[str]:
    """Check that the header has the minimum required elements."""
    errors: list[str] = []

    kmw = root.find("./KMW")
    if kmw is None:
        errors.append("Missing <KMW> element")
    else:
        if not (kmw.findtext("MajorVersion") or "").strip():
            errors.append("Missing <MajorVersion> inside <KMW>")
        if not (kmw.findtext("MinorVersion") or "").strip():
            errors.append("Missing <MinorVersion> inside <KMW>")

    source = root.find("./Source")
    if source is None:
        errors.append("Missing <Source> element")
    elif not source.attrib.get("kb"):
        errors.append("Missing 'kb' attribute on <Source>")

    return errors


def parse_object_xml(path: Path) -> ET.Element:
    """Parse an individual object XML fragment file."""
    text = path.read_text(encoding="utf-8")
    obj = ET.fromstring(text)
    if obj.tag != "Object":
        for candidate in obj.findall(".//Object"):
            return candidate
        raise ValueError(f"File {path.name} does not contain an <Object> element.")
    return obj


def merge_dependencies(target_deps: ET.Element | None, obj_root: ET.Element, new_root: ET.Element) -> None:
    """Merge any Dependencies from an object XML fragment into the target."""
    obj_deps = obj_root.find("./Dependencies") if obj_root.tag != "Object" else None
    if obj_deps is None:
        return

    if target_deps is None:
        target_deps = ET.SubElement(new_root, "Dependencies")

    existing_ids = {ref.attrib.get("Id", "") for ref in target_deps.findall("./Reference")}
    for ref in obj_deps.findall("./Reference"):
        ref_id = ref.attrib.get("Id", "")
        if ref_id and ref_id not in existing_ids:
            target_deps.append(copy.deepcopy(ref))
            existing_ids.add(ref_id)


def add_object_to_root(root: ET.Element, obj: ET.Element) -> None:
    """Add an Object element to the Objects section and update ObjectsIdentityMapping."""
    objects_section = root.find("./Objects")
    if objects_section is None:
        objects_section = ET.SubElement(root, "Objects")

    objects_section.append(copy.deepcopy(obj))

    obj_name = obj.attrib.get("name", "")
    obj_guid = obj.attrib.get("guid", "")
    obj_type = obj.attrib.get("type", "")

    if obj_guid:
        mapping = root.find("./ObjectsIdentityMapping")
        if mapping is None:
            mapping = ET.SubElement(root, "ObjectsIdentityMapping")

        identity = ET.SubElement(mapping, "ObjectIdentity", Type=obj_type, Name=obj_name)
        guid_elem = ET.SubElement(identity, "Guid")
        guid_elem.text = obj_guid


def write_xpz_output(root: ET.Element, output_path: Path) -> None:
    """Serialize the XML tree and write to a ZIP-based XPZ file."""
    xml_bytes = serialize_xml_with_cdata(root)
    xml_name = output_path.stem + ".xml"

    with zipfile.ZipFile(output_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(xml_name, xml_bytes)


def command_from_reference(args: argparse.Namespace) -> int:
    ref_path = Path(args.reference_xpz)
    _, xml_text = read_export_xml(ref_path)
    ref_root = ET.fromstring(xml_text)

    new_root = extract_header(ref_root)

    errors = validate_header(new_root)
    if errors:
        for error in errors:
            print(f"Header validation error: {error}", file=sys.stderr)
        return 1

    output_path = Path(args.out)
    write_xpz_output(new_root, output_path)
    print(f"Empty XPZ with reference header written to: {output_path}")
    return 0


def command_add_object(args: argparse.Namespace) -> int:
    xpz_path = Path(args.xpz_path)
    _, xml_text = read_export_xml(xpz_path)
    root = ET.fromstring(xml_text)

    obj_path = Path(args.object_xml)
    obj_full = ET.parse(obj_path).getroot()
    obj = parse_object_xml(obj_path)

    merge_dependencies(root.find("./Dependencies"), obj_full, root)
    add_object_to_root(root, obj)

    errors = validate_header(root)
    if errors:
        for error in errors:
            print(f"Validation error: {error}", file=sys.stderr)
        return 1

    output_path = Path(args.out)
    write_xpz_output(root, output_path)
    obj_name = obj.attrib.get("name", "<unnamed>")
    print(f"Added object '{obj_name}' -> {output_path}")
    return 0


def command_from_objects(args: argparse.Namespace) -> int:
    ref_path = Path(args.reference_xpz)
    _, xml_text = read_export_xml(ref_path)
    ref_root = ET.fromstring(xml_text)

    new_root = extract_header(ref_root)

    errors = validate_header(new_root)
    if errors:
        for error in errors:
            print(f"Header validation error: {error}", file=sys.stderr)
        return 1

    added_names: list[str] = []
    for obj_file in args.object_xmls:
        obj_path = Path(obj_file)
        obj_full = ET.parse(obj_path).getroot()
        obj = parse_object_xml(obj_path)
        merge_dependencies(new_root.find("./Dependencies"), obj_full, new_root)
        add_object_to_root(new_root, obj)
        added_names.append(obj.attrib.get("name", obj_path.name))

    output_path = Path(args.out)
    write_xpz_output(new_root, output_path)
    print(f"Composed XPZ with {len(added_names)} object(s): {', '.join(added_names)}")
    print(f"Written to: {output_path}")
    return 0


def main() -> int:
    args = parse_args()

    try:
        if args.command == "from-reference":
            return command_from_reference(args)
        if args.command == "add-object":
            return command_add_object(args)
        if args.command == "from-objects":
            return command_from_objects(args)
        raise ValueError(f"Unsupported command: {args.command}")
    except Exception as exc:
        print(f"Failed to compose XPZ: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
