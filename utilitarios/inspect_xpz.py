#!/usr/bin/env python3
"""Inspect a GeneXus XPZ export and print a readable summary."""

from __future__ import annotations

import argparse
import json
import re
import sys
import textwrap
import zipfile
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Open a GeneXus XPZ file and summarize its contents.",
    )
    parser.add_argument("xpz_path", help="Path to the .xpz file")
    parser.add_argument(
        "--show-source",
        action="store_true",
        help="Include source code snippets for parts that contain a <Source> block.",
    )
    parser.add_argument(
        "--source-lines",
        type=int,
        default=20,
        help="Maximum number of source lines to print per part when --show-source is used.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit the parsed summary as JSON.",
    )
    return parser.parse_args()


def read_export_xml(path: Path) -> tuple[str, str, list[str]]:
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            xml_entries = [info.filename for info in archive.infolist() if info.filename.lower().endswith(".xml")]
            if not xml_entries:
                raise ValueError("The XPZ archive does not contain any XML entry.")

            preferred_name = f"{path.stem}.xml"
            xml_name = preferred_name if preferred_name in xml_entries else xml_entries[0]
            xml_text = archive.read(xml_name).decode("utf-8")
            return xml_name, xml_text, xml_entries

    xml_text = path.read_text(encoding="utf-8")
    return path.name, xml_text, [path.name]


def normalize_space(value: str) -> str:
    return " ".join(value.split())


def short_text(value: str, max_lines: int) -> str:
    lines = [line.rstrip() for line in value.strip().splitlines()]
    if not lines:
        return ""

    clipped = lines[:max_lines]
    result = "\n".join(clipped)
    if len(lines) > max_lines:
        result += f"\n... ({len(lines) - max_lines} more lines)"
    return result


GUID_PREFIX_PATTERN = re.compile(
    r"^([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})(?:-(.+))?$"
)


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


def object_identity_maps(root: ET.Element) -> tuple[dict[str, dict[str, str]], dict[str, dict[str, str]]]:
    by_guid: dict[str, dict[str, str]] = {}
    by_type_and_name: dict[str, dict[str, str]] = {}

    for entry in root.findall("./ObjectsIdentityMapping/ObjectIdentity"):
        guid_elem = entry.find("Guid")
        guid_text = guid_elem.text.strip() if guid_elem is not None and guid_elem.text else ""
        if not guid_text:
            continue

        identity = {
            "guid": guid_text,
            "type": entry.attrib.get("Type", ""),
            "name": entry.attrib.get("Name", ""),
            "parent": entry.attrib.get("parent", ""),
        }
        by_guid[guid_text] = identity
        by_type_and_name[f"{identity['type']}|{identity['name']}"] = identity

    return by_guid, by_type_and_name


def resolve_identity(
    value: str,
    identities_by_guid: dict[str, dict[str, str]],
    identities_by_type_and_name: dict[str, dict[str, str]],
) -> dict[str, str] | None:
    if value in identities_by_guid:
        return identities_by_guid[value]

    match = GUID_PREFIX_PATTERN.match(value)
    if not match:
        return None

    guid_prefix, suffix = match.groups()
    if guid_prefix in identities_by_guid:
        return identities_by_guid[guid_prefix]

    if suffix:
        return identities_by_type_and_name.get(f"{guid_prefix}|{suffix}")

    return None


def parse_properties(
    node: ET.Element | None,
    identities_by_guid: dict[str, dict[str, str]],
    identities_by_type_and_name: dict[str, dict[str, str]],
) -> dict[str, Any]:
    result: dict[str, Any] = {}
    if node is None:
        return result

    for prop in node.findall("./Property"):
        name_elem = prop.find("Name")
        value_elem = prop.find("Value")
        name = name_elem.text.strip() if name_elem is not None and name_elem.text else ""
        value = value_elem.text.strip() if value_elem is not None and value_elem.text else ""
        if not name:
            continue

        resolved = resolve_identity(value, identities_by_guid, identities_by_type_and_name)

        result[name] = {
            "value": value,
            "resolved_identity": resolved,
        }

    return result


def parse_variables(part: ET.Element) -> list[dict[str, Any]]:
    variables: list[dict[str, Any]] = []
    for var in part.findall("./Variable"):
        variables.append(
            {
                "name": var.attrib.get("Name", ""),
                "properties": {
                    prop.findtext("Name", default=""): prop.findtext("Value", default="")
                    for prop in var.findall("./Properties/Property")
                    if prop.findtext("Name", default="")
                },
            }
        )
    return variables


def parse_help(
    part: ET.Element,
    identities_by_guid: dict[str, dict[str, str]],
    identities_by_type_and_name: dict[str, dict[str, str]],
) -> list[dict[str, Any]]:
    items: list[dict[str, str]] = []
    for help_item in part.findall("./Help/HelpItem"):
        language = help_item.findtext("Language", default="").strip()
        items.append(
            {
                "language": language,
                "resolved_language": resolve_identity(language, identities_by_guid, identities_by_type_and_name),
                "content": help_item.findtext("Content", default="").strip(),
            }
        )
    return items


def parse_parts(
    obj: ET.Element,
    part_type_names: dict[str, str],
    identities_by_guid: dict[str, dict[str, str]],
    identities_by_type_and_name: dict[str, dict[str, str]],
    *,
    include_source: bool,
    source_lines: int,
) -> list[dict[str, Any]]:
    parts: list[dict[str, Any]] = []

    for part in obj.findall("./Part"):
        part_type = part.attrib.get("type", "")
        source_text = part.findtext("Source", default="")
        source_text = source_text.strip()

        entry: dict[str, Any] = {
            "type_guid": part_type,
            "type_name": part_type_names.get(part_type, ""),
            "properties": parse_properties(
                part.find("Properties"),
                identities_by_guid,
                identities_by_type_and_name,
            ),
            "variables": parse_variables(part),
            "help": parse_help(part, identities_by_guid, identities_by_type_and_name),
            "has_source": bool(source_text),
            "source_line_count": len(source_text.splitlines()) if source_text else 0,
        }

        if include_source and source_text:
            entry["source_preview"] = short_text(source_text, source_lines)

        parts.append(entry)

    return parts


def parse_objects(
    root: ET.Element,
    object_type_names: dict[str, str],
    part_type_names: dict[str, str],
    identities_by_guid: dict[str, dict[str, str]],
    identities_by_type_and_name: dict[str, dict[str, str]],
    *,
    include_source: bool,
    source_lines: int,
) -> list[dict[str, Any]]:
    objects: list[dict[str, Any]] = []

    for obj in root.findall("./Objects/Object"):
        type_guid = obj.attrib.get("type", "")
        objects.append(
            {
                "name": obj.attrib.get("name", ""),
                "description": obj.attrib.get("description", ""),
                "guid": obj.attrib.get("guid", ""),
                "type_guid": type_guid,
                "type_name": object_type_names.get(type_guid, ""),
                "parent": obj.attrib.get("parent", ""),
                "parent_type_guid": obj.attrib.get("parentType", ""),
                "parent_guid": obj.attrib.get("parentGuid", ""),
                "module_guid": obj.attrib.get("moduleGuid", ""),
                "checksum": obj.attrib.get("checksum", ""),
                "fully_qualified_name": obj.attrib.get("fullyQualifiedName", ""),
                "user": obj.attrib.get("user", ""),
                "version_date": obj.attrib.get("versionDate", ""),
                "last_update": obj.attrib.get("lastUpdate", ""),
                "properties": parse_properties(
                    obj.find("Properties"),
                    identities_by_guid,
                    identities_by_type_and_name,
                ),
                "parts": parse_parts(
                    obj,
                    part_type_names,
                    identities_by_guid,
                    identities_by_type_and_name,
                    include_source=include_source,
                    source_lines=source_lines,
                ),
            }
        )

    return objects


def build_summary(root: ET.Element, xml_name: str, archive_entries: list[str], *, include_source: bool, source_lines: int) -> dict[str, Any]:
    object_type_names, part_type_names = dependency_maps(root)
    identities_by_guid, identities_by_type_and_name = object_identity_maps(root)

    kmw = root.find("./KMW")
    source = root.find("./Source")
    version = source.find("./Version") if source is not None else None

    dependencies = []
    for ref in root.findall("./Dependencies/Reference"):
        props = ref.find("Properties")
        dependencies.append(
            {
                "package": ref.attrib.get("Package", ""),
                "type": ref.attrib.get("Type", ""),
                "id": ref.attrib.get("Id", ""),
                "name": props.attrib.get("Name", "") if props is not None else "",
                "package_name": props.attrib.get("PackageName", "") if props is not None else "",
            }
        )

    summary = {
        "xml_entry": xml_name,
        "archive_entries": archive_entries,
        "kmw": {
            "major_version": kmw.findtext("MajorVersion", default="").strip() if kmw is not None else "",
            "minor_version": kmw.findtext("MinorVersion", default="").strip() if kmw is not None else "",
            "build": kmw.findtext("Build", default="").strip() if kmw is not None else "",
        },
        "source": {
            "kb_guid": source.attrib.get("kb", "") if source is not None else "",
            "username": source.attrib.get("username", "") if source is not None else "",
            "unc_path": source.attrib.get("UNCPath", "") if source is not None else "",
            "version_guid": version.attrib.get("guid", "") if version is not None else "",
            "version_name": version.attrib.get("name", "") if version is not None else "",
        },
        "objects": parse_objects(
            root,
            object_type_names,
            part_type_names,
            identities_by_guid,
            identities_by_type_and_name,
            include_source=include_source,
            source_lines=source_lines,
        ),
        "dependencies": dependencies,
        "object_identity_mapping": list(identities_by_guid.values()),
    }

    return summary


def format_property_value(prop: dict[str, Any]) -> str:
    value = prop.get("value", "")
    resolved = prop.get("resolved_identity")
    if not resolved:
        return value

    name = resolved.get("name", "")
    parent = resolved.get("parent", "")
    if parent:
        return f"{value} -> {parent}.{name}"
    return f"{value} -> {name}"


def render_summary(summary: dict[str, Any]) -> str:
    lines: list[str] = []

    lines.append(f"XPZ XML entry: {summary['xml_entry']}")
    lines.append(f"Archive entries: {', '.join(summary['archive_entries'])}")

    kmw = summary["kmw"]
    lines.append(
        "KMW version: "
        f"{kmw['major_version']}.{kmw['minor_version']} "
        f"(build {kmw['build']})"
    )

    source = summary["source"]
    lines.append(
        "Source KB: "
        f"{source['version_name']} | user={source['username']} | kb={source['kb_guid']}"
    )
    if source["unc_path"]:
        lines.append(f"Source UNC path: {source['unc_path']}")

    objects = summary["objects"]
    lines.append(f"Objects: {len(objects)}")

    for obj in objects:
        header = f"- {obj['name']}"
        if obj["type_name"]:
            header += f" [{obj['type_name']}]"
        lines.append(header)

        meta = [
            f"guid={obj['guid']}",
            f"last_update={obj['last_update']}",
        ]
        if obj["description"]:
            meta.append(f"description={obj['description']}")
        lines.append(f"  {' | '.join(meta)}")

        if obj["properties"]:
            lines.append("  Properties:")
            for name, prop in obj["properties"].items():
                lines.append(f"    - {name}: {format_property_value(prop)}")

        if obj["parts"]:
            lines.append(f"  Parts: {len(obj['parts'])}")
            for part in obj["parts"]:
                label = part["type_name"] or part["type_guid"]
                extra: list[str] = []
                if part["has_source"]:
                    extra.append(f"source_lines={part['source_line_count']}")
                if part["variables"]:
                    extra.append(f"variables={len(part['variables'])}")
                if part["help"]:
                    extra.append(f"help_items={len(part['help'])}")
                suffix = f" ({', '.join(extra)})" if extra else ""
                lines.append(f"    - {label}{suffix}")

                for variable in part["variables"]:
                    lines.append(f"      variable: {variable['name']}")
                    for prop_name, prop_value in variable["properties"].items():
                        lines.append(f"        {prop_name}={prop_value}")

                for help_item in part["help"]:
                    language = help_item["language"] or "<no language>"
                    content_state = "with content" if help_item["content"] else "empty"
                    lines.append(f"      help: {language} ({content_state})")

                if part.get("source_preview"):
                    lines.append("      Source preview:")
                    preview = textwrap.indent(part["source_preview"], "        ")
                    lines.append(preview)

    if summary["dependencies"]:
        lines.append(f"Dependencies: {len(summary['dependencies'])}")
        for dep in summary["dependencies"]:
            label = dep["name"] or dep["id"]
            lines.append(f"  - {dep['type']}: {label}")

    if summary["object_identity_mapping"]:
        lines.append(f"Identity mappings: {len(summary['object_identity_mapping'])}")
        for identity in summary["object_identity_mapping"]:
            label = identity["name"]
            if identity["parent"]:
                label = f"{identity['parent']}.{label}"
            lines.append(f"  - {label} [{identity['guid']}]")

    return "\n".join(lines)


def main() -> int:
    args = parse_args()
    path = Path(args.xpz_path)

    try:
        xml_name, xml_text, archive_entries = read_export_xml(path)
        root = ET.fromstring(xml_text)
        summary = build_summary(
            root,
            xml_name,
            archive_entries,
            include_source=args.show_source,
            source_lines=args.source_lines,
        )
    except Exception as exc:  # pragma: no cover - command-line error handling
        print(f"Failed to inspect XPZ: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=True))
    else:
        print(render_summary(summary))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
