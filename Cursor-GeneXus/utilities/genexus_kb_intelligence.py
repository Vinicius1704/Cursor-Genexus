#!/usr/bin/env python3
"""Build and query a derived GeneXus KB Intelligence SQLite index."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import sqlite3
import sys
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable
from xml.etree import ElementTree as ET

try:
    from .edit_xpz import read_export_xml
    from .genexus_object_type_catalog import (
        guid_index,
        label_index,
        queryable_by_type,
        resolve_effective_catalog,
        resolve_effective_catalog_for_query,
    )
except ImportError:
    from edit_xpz import read_export_xml
    from genexus_object_type_catalog import (
        guid_index,
        label_index,
        queryable_by_type,
        resolve_effective_catalog,
        resolve_effective_catalog_for_query,
    )


EXPECTED_SCHEMA_VERSION = "2"
EXTRACTOR_SIGNATURE = "genexus_kb_intelligence.py:schema2:catalog-queryability-writability"

SOURCE_RE = re.compile(r"<Source(?:\s[^>]*)?>(?P<body>.*?)</Source>", re.IGNORECASE | re.DOTALL)
CDATA_RE = re.compile(r"^\s*<!\[CDATA\[(?P<body>.*)\]\]>\s*$", re.DOTALL)
PROCEDURE_DOT_CALL_RE = re.compile(r"\b(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*\.\s*Call\s*\(", re.IGNORECASE)
WEBPANEL_DOT_LINK_RE = re.compile(r"\b(?P<name>[A-Za-z_][A-Za-z0-9_]*)\s*\.\s*Link\s*\(", re.IGNORECASE)
OBJECT_TYPE_GUID_RE = re.compile(r'<Object\b[^>]*\btype="([^"]+)"', re.IGNORECASE)
ATTRIBUTE_ROOT_RE = re.compile(r"^\s*<Attribute\b", re.IGNORECASE)
FRONT_MATTER_TIMESTAMP_RE = re.compile(r"^last_xpz_materialization_run_at:\s*(?P<value>\S+)\s*$", re.MULTILINE)
FOR_EACH_TABLE_RE = re.compile(r"\bfor\s+each\s+(?P<name>[A-Za-z_][A-Za-z0-9_]*)\b", re.IGNORECASE)
BC_LOAD_RE = re.compile(r"(?P<receiver>&?[A-Za-z_][A-Za-z0-9_]*)\s*\.\s*Load\s*\(", re.IGNORECASE)


GX_TYPE_BY_GUID: dict[str, str] = {
    "36e32e2d-023e-4188-95df-d13573bac2e0": "API",
    "3affc0b3-494b-4d84-9ec1-3a6ab8349cda": "ColorPalette",
    "526aba9f-a725-4bc7-b1db-0b9f92ac9550": "Dashboard",
    "2a9e9aba-d2de-4801-ae7f-5e3819222daf": "DataProvider",
    "ffd44be7-3bb4-4d01-9e7e-d1c1a3c095af": "DataSelector",
    "dcdcdcdc-dfe0-4a57-ae8f-c6e31b0dcbc0": "DataStore",
    "bf08dfb1-361c-4e7e-ad54-391e56e60b49": "DeploymentUnit",
    "78b3fa0e-174c-4b2b-8716-718167a428b5": "DesignSystem",
    "faeb588c-dcce-4dad-9af3-cdd11b961a32": "Document",
    "00972a17-9975-449e-aab1-d26165d51393": "Domain",
    "c163e562-42c6-4158-ad83-5b21a14cf30e": "ExternalObject",
    "1132ac08-290f-4fd1-bd18-64777b7329d1": "File",
    "ecececec-dfe0-4a57-ae8f-c6e31b0dcbc0": "Generator",
    "9fb193d9-64a4-4d30-b129-ff7c76830f7e": "Image",
    "88313f43-5eb2-0000-0028-e8d9f5bf9588": "Language",
    "d82625fd-5892-40b0-99c9-5c8559c197fc": "Panel",
    "83476c1e-fa72-4229-9930-f51b954fca2d": "PatternSettings",
    "84a12160-f59b-4ad7-a683-ea4481ac23e9": "Procedure",
    "447527b5-9210-4523-898b-5dccb17be60a": "SDT",
    "624a8b31-36f0-4292-adba-2d270d1e3537": "Stencil",
    "87313f43-5eb2-41d7-9b8c-e8d9f5bf9588": "SubTypeGroup",
    "857ca50e-7905-0000-0007-c5d9ff2975ec": "Table",
    "c804fdbd-7c0b-440d-8527-4316c92649a6": "Theme",
    "d4876646-98dd-419b-8c1c-896f83c48368": "ThemeClass",
    "5592de59-d30a-499d-9100-a7006d3674f2": "ThemeColor",
    "1db606f2-af09-4cf9-a3b5-b481519d28f6": "Transaction",
    "562f4793-aabe-449f-8821-fc77e550698e": "UserControl",
    "c9584656-94b6-4ccd-890f-332d11fc2c25": "WebPanel",
    "78cecefe-be7d-4980-86ce-8d6e91fba04b": "WorkWithForWeb",
    "00000000-0000-0000-0000-000000000008": "Folder",
    "00000000-0000-0000-0000-000000000006": "Module",
    "c88fffcd-b6f8-0000-8fec-00b5497e2117": "PackagedModule",
}

CANONICAL_TYPE_BY_LABEL = {
    "api": "API",
    "colorpalette": "ColorPalette",
    "color palette": "ColorPalette",
    "dashboard": "Dashboard",
    "data provider": "DataProvider",
    "dataprovider": "DataProvider",
    "data selector": "DataSelector",
    "dataselector": "DataSelector",
    "data store": "DataStore",
    "datastore": "DataStore",
    "deployment unit": "DeploymentUnit",
    "deploymentunit": "DeploymentUnit",
    "design system": "DesignSystem",
    "designsystem": "DesignSystem",
    "document": "Document",
    "domain": "Domain",
    "external object": "ExternalObject",
    "externalobject": "ExternalObject",
    "file": "File",
    "folder": "Folder",
    "generator": "Generator",
    "image": "Image",
    "language": "Language",
    "module": "Module",
    "packaged module": "PackagedModule",
    "packagedmodule": "PackagedModule",
    "panel": "Panel",
    "pattern settings": "PatternSettings",
    "patternsettings": "PatternSettings",
    "procedure": "Procedure",
    "sdt": "SDT",
    "structured data type": "SDT",
    "stencil": "Stencil",
    "subtypegroup": "SubTypeGroup",
    "subtype group": "SubTypeGroup",
    "table": "Table",
    "theme": "Theme",
    "theme class": "ThemeClass",
    "themeclass": "ThemeClass",
    "theme color": "ThemeColor",
    "themecolor": "ThemeColor",
    "transaction": "Transaction",
    "user control": "UserControl",
    "usercontrol": "UserControl",
    "web panel": "WebPanel",
    "webpanel": "WebPanel",
    "workwithforweb": "WorkWithForWeb",
    "work with for web": "WorkWithForWeb",
}

INDEXED_SOURCE_TYPES = {"Procedure", "WebPanel", "DataProvider"}
SEMANTIC_QUERIES = {"who-uses", "what-uses", "impact-basic", "functional-trace-basic"}
STATIC_GX_TYPE_BY_GUID = dict(GX_TYPE_BY_GUID)
STATIC_CANONICAL_TYPE_BY_LABEL = dict(CANONICAL_TYPE_BY_LABEL)
ACTIVE_TYPE_CATALOG: dict[str, Any] | None = None


@dataclass(frozen=True)
class SourceBlock:
    text: str
    start_line: int


@dataclass(frozen=True)
class ObjectInfo:
    object_type: str
    name: str
    guid: str | None
    file_path: str
    last_update: str | None
    file_hash: str
    source_blocks: tuple[SourceBlock, ...] = field(default_factory=tuple)
    xml_text: str = ""


@dataclass(frozen=True)
class Evidence:
    source_type: str
    source_name: str
    target_type: str
    target_name: str
    relation_kind: str
    source_file: str
    line: int
    column: int
    snippet: str
    evidence_role: str
    extractor_rule: str
    confidence: str = "direct"


@dataclass(frozen=True)
class XmlFinding:
    value: str
    snippet: str
    line: int
    column: int


def now_utc() -> str:
    return datetime.now(timezone.utc).isoformat()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig", errors="replace")


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8", errors="replace")).hexdigest()


def line_number_at(text: str, index: int) -> int:
    return text.count("\n", 0, index) + 1


def compact_snippet(text: str, limit: int = 220) -> str:
    snippet = " ".join(text.strip().split())
    if len(snippet) <= limit:
        return snippet
    return snippet[: limit - 3].rstrip() + "..."


def local_tag_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def line_column_for_needle(text: str, needle: str) -> tuple[int, int]:
    if not text:
        return (1, 1)
    index = text.lower().find(needle.lower()) if needle else -1
    if index < 0:
        return (1, 1)
    line = line_number_at(text, index)
    previous_line = text.rfind("\n", 0, index)
    return (line, index - previous_line)


def apply_effective_catalog(catalog: dict[str, Any]) -> None:
    global ACTIVE_TYPE_CATALOG, GX_TYPE_BY_GUID, CANONICAL_TYPE_BY_LABEL
    ACTIVE_TYPE_CATALOG = catalog
    GX_TYPE_BY_GUID = {**STATIC_GX_TYPE_BY_GUID, **guid_index(catalog)}
    CANONICAL_TYPE_BY_LABEL = label_index(catalog, STATIC_CANONICAL_TYPE_BY_LABEL)


def object_type_is_queryable(catalog: dict[str, Any] | None, object_type: str) -> bool:
    canonical_type = normalize_type_label(object_type) or object_type
    return queryable_by_type(catalog or ACTIVE_TYPE_CATALOG or {"types": {}}, canonical_type)


def semantic_query_block_payload(
    query: str,
    object_type: str,
    object_name: str,
    catalog_override_path: Path | None,
) -> dict[str, Any]:
    return {
        "query": query,
        "blocked": True,
        "reason": "QUERY_NOT_SEMANTIC_FOR_TYPE",
        "object": {"type": object_type, "name": object_name},
        "catalog_override_path": str(catalog_override_path.resolve()) if catalog_override_path else None,
        "notice": "This object type is marked queryableByKbIntelligence=false in the effective catalog.",
    }


def normalize_type_label(value: str | None) -> str | None:
    if not value:
        return None
    stripped = value.strip()
    if not stripped:
        return None
    by_guid = GX_TYPE_BY_GUID.get(stripped.lower())
    if by_guid:
        return by_guid
    return CANONICAL_TYPE_BY_LABEL.get(stripped.lower())


def unwrap_source_body(raw_body: str) -> str:
    cdata_match = CDATA_RE.match(raw_body)
    if cdata_match:
        return cdata_match.group("body")
    return html.unescape(raw_body)


def source_blocks_from_xml_text(xml_text: str) -> tuple[SourceBlock, ...]:
    blocks: list[SourceBlock] = []
    for match in SOURCE_RE.finditer(xml_text):
        raw_body = match.group("body")
        body_start = match.start("body")
        cdata_prefix = re.match(r"\s*<!\[CDATA\[", raw_body, re.DOTALL)
        if cdata_prefix:
            body_start += cdata_prefix.end()
        body = unwrap_source_body(raw_body)
        if body.strip():
            blocks.append(SourceBlock(text=body, start_line=line_number_at(xml_text, body_start)))
    return tuple(blocks)


def parse_xml_text(xml_text: str, source_label: str) -> ET.Element:
    try:
        return ET.fromstring(xml_text.lstrip())
    except ET.ParseError as exc:
        raise ValueError(f"Invalid XML in {source_label}: {exc}") from exc


def parse_optional_xml_text(xml_text: str) -> ET.Element | None:
    if not xml_text.strip():
        return None
    try:
        return ET.fromstring(xml_text.lstrip())
    except ET.ParseError:
        return None


def active_line(line: str) -> str:
    stripped = line.lstrip()
    if stripped.startswith("//"):
        return ""
    return line.split("//", 1)[0]


def object_name_from_xml(root: ET.Element, fallback: str) -> str:
    return root.attrib.get("name") or root.attrib.get("fullyQualifiedName") or fallback


def resolve_source_root_type(xml_text: str, root: ET.Element, rel_path: str) -> str:
    if ATTRIBUTE_ROOT_RE.search(xml_text[:1024]) or root.tag == "Attribute":
        return "Attribute"
    type_token = root.attrib.get("type")
    object_type = normalize_type_label(type_token)
    if object_type is None:
        raise ValueError(f"Unknown GeneXus object type GUID '{type_token or '(missing)'}' in {rel_path}")
    return object_type


def collect_source_root_objects(source_root: Path) -> list[ObjectInfo]:
    if not source_root.exists() or not source_root.is_dir():
        raise ValueError(f"Input source root not found: {source_root}")

    objects: list[ObjectInfo] = []
    for folder in sorted(source_root.iterdir(), key=lambda item: item.name.lower()):
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob("*.xml"), key=lambda item: item.name.lower()):
            xml_text = read_text(path)
            rel_path = path.relative_to(source_root).as_posix()
            root = parse_xml_text(xml_text, rel_path)
            object_type = resolve_source_root_type(xml_text, root, rel_path)
            objects.append(
                ObjectInfo(
                    object_type=object_type,
                    name=object_name_from_xml(root, path.stem),
                    guid=root.attrib.get("guid"),
                    file_path=rel_path,
                    last_update=root.attrib.get("lastUpdate"),
                    file_hash=sha256_text(xml_text),
                    source_blocks=source_blocks_from_xml_text(xml_text),
                    xml_text=xml_text,
                )
            )
    validate_case_unique(objects)
    return objects


def dependency_type_map(root: ET.Element) -> dict[str, str]:
    mapping: dict[str, str] = {}
    for ref in root.findall("./Dependencies/Reference"):
        if ref.attrib.get("Type") != "Object":
            continue
        ref_id = ref.attrib.get("Id")
        props = ref.find("Properties")
        ref_name = props.attrib.get("Name", "") if props is not None else ""
        object_type = normalize_type_label(ref_name)
        if ref_id and object_type:
            mapping[ref_id] = object_type
    return mapping


def resolve_export_object_type(type_token: str | None, type_map: dict[str, str], object_name: str) -> str:
    if not type_token:
        raise ValueError(f"Object '{object_name}' has no type token.")
    if type_token in type_map:
        return type_map[type_token]
    object_type = normalize_type_label(type_token)
    if object_type:
        return object_type
    raise ValueError(f"Unknown GeneXus object type token '{type_token}' for object '{object_name}'.")


def object_xml_text(node: ET.Element) -> str:
    return ET.tostring(node, encoding="unicode")


def collect_export_xml_objects(xml_text: str, source_label: str) -> list[ObjectInfo]:
    root = parse_xml_text(xml_text, source_label)

    if root.tag in {"Object", "Attribute"}:
        object_type = resolve_source_root_type(xml_text, root, source_label)
        name = object_name_from_xml(root, Path(source_label).stem)
        return [
            ObjectInfo(
                object_type=object_type,
                name=name,
                guid=root.attrib.get("guid"),
                file_path=f"{object_type}/{name}.xml",
                last_update=root.attrib.get("lastUpdate"),
                file_hash=sha256_text(xml_text),
                source_blocks=source_blocks_from_xml_text(xml_text),
                xml_text=xml_text,
            )
        ]

    type_map = dependency_type_map(root)
    objects: list[ObjectInfo] = []
    for node in root.findall("./Objects/Object"):
        name = object_name_from_xml(node, "object")
        object_type = resolve_export_object_type(node.attrib.get("type"), type_map, name)
        xml_fragment = object_xml_text(node)
        objects.append(
            ObjectInfo(
                object_type=object_type,
                name=name,
                guid=node.attrib.get("guid"),
                file_path=f"{object_type}/{name}.xml",
                last_update=node.attrib.get("lastUpdate"),
                file_hash=sha256_text(xml_fragment),
                source_blocks=source_blocks_from_xml_text(xml_fragment),
                xml_text=xml_fragment,
            )
        )

    attributes = root.find("./Attributes")
    if attributes is not None:
        for node in attributes.findall("./Attribute"):
            name = object_name_from_xml(node, "attribute")
            xml_fragment = object_xml_text(node)
            objects.append(
                ObjectInfo(
                    object_type="Attribute",
                    name=name,
                    guid=node.attrib.get("guid"),
                    file_path=f"Attribute/{name}.xml",
                    last_update=node.attrib.get("lastUpdate"),
                    file_hash=sha256_text(xml_fragment),
                    source_blocks=source_blocks_from_xml_text(xml_fragment),
                    xml_text=xml_fragment,
                )
            )

    validate_case_unique(objects)
    return objects


def collect_xpz_objects(path: Path) -> list[ObjectInfo]:
    _, xml_text = read_export_xml(path)
    return collect_export_xml_objects(xml_text, str(path))


def detect_input_kind(path: Path, explicit_kind: str) -> str:
    if explicit_kind != "auto":
        return explicit_kind
    if path.is_dir():
        return "source-root"
    suffix = path.suffix.lower()
    if suffix == ".xpz":
        return "xpz"
    if suffix == ".xml":
        return "xml"
    raise ValueError(f"Unable to infer input kind for: {path}")


def collect_objects(input_path: Path, input_kind: str) -> list[ObjectInfo]:
    if input_kind == "source-root":
        return collect_source_root_objects(input_path)
    if input_kind == "xpz":
        return collect_xpz_objects(input_path)
    if input_kind == "xml":
        return collect_export_xml_objects(read_text(input_path), str(input_path))
    raise ValueError(f"Unsupported input kind: {input_kind}")


def validate_case_unique(objects: Iterable[ObjectInfo]) -> None:
    by_type: dict[str, dict[str, list[str]]] = {}
    for obj in objects:
        by_type.setdefault(obj.object_type, {}).setdefault(obj.name.lower(), []).append(obj.name)
    for object_type, grouped in by_type.items():
        collisions = {key: sorted(set(values)) for key, values in grouped.items() if len(set(values)) > 1}
        if collisions:
            details = "; ".join(f"{key}: {', '.join(values)}" for key, values in sorted(collisions.items()))
            raise ValueError(f"Ambiguous {object_type} names differing only by case: {details}")


def case_insensitive_lookup(objects: Iterable[ObjectInfo], object_type: str) -> dict[str, str]:
    names = [obj.name for obj in objects if obj.object_type == object_type]
    grouped: dict[str, list[str]] = {}
    for name in names:
        grouped.setdefault(name.lower(), []).append(name)
    collisions = {key: sorted(set(values)) for key, values in grouped.items() if len(set(values)) > 1}
    if collisions:
        details = "; ".join(f"{key}: {', '.join(values)}" for key, values in sorted(collisions.items()))
        raise ValueError(f"Ambiguous {object_type} names differing only by case: {details}")
    return {key: values[0] for key, values in grouped.items()}


def direct_call_pattern(names: Iterable[str]) -> re.Pattern[str] | None:
    ordered = sorted(set(names), key=len, reverse=True)
    if not ordered:
        return None
    alternatives = "|".join(re.escape(name) for name in ordered)
    return re.compile(rf"(?<!\.)\b(?P<name>{alternatives})\s*\(", re.IGNORECASE)


def add_evidence(
    evidences: list[Evidence],
    *,
    source: ObjectInfo,
    target_type: str,
    target_name: str,
    relation_kind: str,
    line: int,
    column: int,
    snippet: str,
    extractor_rule: str,
    evidence_role: str = "Source efetivo",
    confidence: str = "direct",
) -> None:
    evidences.append(
        Evidence(
            source_type=source.object_type,
            source_name=source.name,
            target_type=target_type,
            target_name=target_name,
            relation_kind=relation_kind,
            source_file=source.file_path,
            line=line,
            column=column,
            snippet=compact_snippet(snippet),
            evidence_role=evidence_role,
            extractor_rule=extractor_rule,
            confidence=confidence,
        )
    )


def add_structural_evidence(
    evidences: list[Evidence],
    *,
    source: ObjectInfo,
    target_type: str,
    target_name: str,
    relation_kind: str,
    finding: XmlFinding,
    extractor_rule: str,
    evidence_role: str = "XML estrutural",
    confidence: str = "direct",
) -> None:
    evidences.append(
        Evidence(
            source_type=source.object_type,
            source_name=source.name,
            target_type=target_type,
            target_name=target_name,
            relation_kind=relation_kind,
            source_file=source.file_path,
            line=finding.line,
            column=finding.column,
            snippet=compact_snippet(finding.snippet),
            evidence_role=evidence_role,
            extractor_rule=extractor_rule,
            confidence=confidence,
        )
    )


def dedupe_evidences(evidences: Iterable[Evidence]) -> list[Evidence]:
    unique: dict[tuple[str, str, str, str, str, int, str, str], Evidence] = {}
    for evidence in evidences:
        key = (
            evidence.source_type,
            evidence.source_name,
            evidence.target_type,
            evidence.target_name,
            evidence.relation_kind,
            evidence.line,
            evidence.extractor_rule,
            evidence.snippet,
        )
        unique[key] = evidence
    return list(unique.values())


def xml_attribute_findings(
    source: ObjectInfo,
    attr_names: Iterable[str],
    tag_names: Iterable[str] | None = None,
) -> list[XmlFinding]:
    root = parse_optional_xml_text(source.xml_text)
    if root is None:
        return []
    attrs = {name.lower() for name in attr_names}
    tags = {name.lower() for name in tag_names} if tag_names is not None else None
    findings: list[XmlFinding] = []
    for node in root.iter():
        tag = local_tag_name(node.tag)
        if tags is not None and tag not in tags:
            continue
        for attr_name, raw_value in node.attrib.items():
            value = html.unescape(raw_value).strip()
            if attr_name.lower() in attrs and value:
                line, column = line_column_for_needle(source.xml_text, raw_value)
                findings.append(XmlFinding(value=value, snippet=f"<{tag} {attr_name}=\"{raw_value}\">", line=line, column=column))
    return findings


def xml_tag_findings(source: ObjectInfo, tag_names: Iterable[str]) -> list[XmlFinding]:
    root = parse_optional_xml_text(source.xml_text)
    if root is None:
        return []
    tags = {name.lower() for name in tag_names}
    findings: list[XmlFinding] = []
    for node in root.iter():
        tag = local_tag_name(node.tag)
        if tag not in tags:
            continue
        value = html.unescape("".join(node.itertext())).strip()
        if not value:
            continue
        line, column = line_column_for_needle(source.xml_text, value)
        findings.append(XmlFinding(value=value, snippet=f"<{tag}>{value}</{tag}>", line=line, column=column))
    return findings


def xml_property_findings(source: ObjectInfo, property_names: Iterable[str]) -> list[XmlFinding]:
    root = parse_optional_xml_text(source.xml_text)
    if root is None:
        return []
    expected = {name.lower() for name in property_names}
    findings: list[XmlFinding] = []
    for node in root.iter():
        attr_name = node.attrib.get("name") or node.attrib.get("Name")
        attr_value = node.attrib.get("value") or node.attrib.get("Value")
        if attr_name and attr_value and attr_name.strip().lower() in expected:
            value = html.unescape(attr_value).strip()
            if value:
                line, column = line_column_for_needle(source.xml_text, attr_value)
                findings.append(XmlFinding(value=value, snippet=f"{attr_name}={attr_value}", line=line, column=column))

        children = {local_tag_name(child.tag): "".join(child.itertext()).strip() for child in list(node)}
        child_name = children.get("name")
        child_value = children.get("value")
        if child_name and child_value and child_name.strip().lower() in expected:
            value = html.unescape(child_value).strip()
            if value:
                line, column = line_column_for_needle(source.xml_text, child_value)
                findings.append(XmlFinding(value=value, snippet=f"{child_name}={child_value}", line=line, column=column))
    return findings


def extract_source_relations(objects: list[ObjectInfo]) -> list[Evidence]:
    evidences: list[Evidence] = []
    procedure_lookup = case_insensitive_lookup(objects, "Procedure")
    webpanel_lookup = case_insensitive_lookup(objects, "WebPanel")
    data_provider_lookup = case_insensitive_lookup(objects, "DataProvider")
    procedure_direct_re = direct_call_pattern(procedure_lookup.values())
    data_provider_direct_re = direct_call_pattern(data_provider_lookup.values())

    for source in objects:
        if source.object_type not in INDEXED_SOURCE_TYPES:
            continue
        for block in source.source_blocks:
            for offset, line in enumerate(block.text.splitlines()):
                cleaned = active_line(line)
                if not cleaned.strip():
                    continue
                line_no = block.start_line + offset

                for match in PROCEDURE_DOT_CALL_RE.finditer(cleaned):
                    target_name = procedure_lookup.get(match.group("name").lower())
                    if target_name:
                        add_evidence(
                            evidences,
                            source=source,
                            target_type="Procedure",
                            target_name=target_name,
                            relation_kind="calls_procedure",
                            line=line_no,
                            column=match.start("name") + 1,
                            snippet=cleaned,
                            extractor_rule="procedure_dot_call",
                        )

                if procedure_direct_re is not None:
                    for match in procedure_direct_re.finditer(cleaned):
                        target_name = procedure_lookup.get(match.group("name").lower())
                        if target_name:
                            add_evidence(
                                evidences,
                                source=source,
                                target_type="Procedure",
                                target_name=target_name,
                                relation_kind="calls_procedure",
                                line=line_no,
                                column=match.start("name") + 1,
                                snippet=cleaned,
                                extractor_rule="procedure_direct_call",
                            )

                for match in WEBPANEL_DOT_LINK_RE.finditer(cleaned):
                    target_name = webpanel_lookup.get(match.group("name").lower())
                    if target_name:
                        add_evidence(
                            evidences,
                            source=source,
                            target_type="WebPanel",
                            target_name=target_name,
                            relation_kind="calls_webpanel",
                            line=line_no,
                            column=match.start("name") + 1,
                            snippet=cleaned,
                            extractor_rule="webpanel_dot_link",
                        )

                if data_provider_direct_re is not None:
                    for match in data_provider_direct_re.finditer(cleaned):
                        target_name = data_provider_lookup.get(match.group("name").lower())
                        if target_name:
                            add_evidence(
                                evidences,
                                source=source,
                                target_type="DataProvider",
                                target_name=target_name,
                                relation_kind="calls_dataprovider",
                                line=line_no,
                                column=match.start("name") + 1,
                                snippet=cleaned,
                                extractor_rule="dataprovider_direct_call",
                            )

    return dedupe_evidences(evidences)


def target_from_lookup(lookup: dict[str, str], raw_name: str) -> str | None:
    return lookup.get(raw_name.strip().lower())


def first_existing_target(
    lookups: dict[str, dict[str, str]],
    target_types: Iterable[str],
    raw_name: str,
) -> tuple[str, str] | None:
    for target_type in target_types:
        target_name = target_from_lookup(lookups.get(target_type, {}), raw_name)
        if target_name:
            return (target_type, target_name)
    return None


def typed_reference_targets(
    lookups: dict[str, dict[str, str]],
    raw_value: str,
    fallback_types: Iterable[str],
) -> list[tuple[str, str, str]]:
    value = raw_value.strip()
    if not value:
        return []
    candidates: list[tuple[str | None, str, str]] = []
    if ":" in value:
        prefix, name = value.split(":", 1)
        normalized_prefix = "Transaction" if prefix.strip().lower() == "bc" else normalize_type_label(prefix)
        candidates.append((normalized_prefix, name.strip(), value))
    else:
        candidates.append((None, value, value))

    targets: list[tuple[str, str, str]] = []
    for explicit_type, name, label in candidates:
        if explicit_type:
            target_name = target_from_lookup(lookups.get(explicit_type, {}), name)
            if target_name:
                targets.append((explicit_type, target_name, label))
            continue
        found = first_existing_target(lookups, fallback_types, name)
        if found:
            targets.append((found[0], found[1], label))
    return targets


def relation_kind_for_custom_type(target_type: str) -> str:
    if target_type == "Transaction":
        return "uses_business_component"
    if target_type == "Domain":
        return "uses_domain"
    return "uses_custom_type"


def extract_advanced_relations(objects: list[ObjectInfo]) -> list[Evidence]:
    evidences: list[Evidence] = []
    lookups = {
        object_type: case_insensitive_lookup(objects, object_type)
        for object_type in ("Procedure", "WebPanel", "DataProvider", "Transaction", "Table", "Attribute", "SDT", "Domain")
    }

    for source in objects:
        if source.object_type in INDEXED_SOURCE_TYPES:
            for block in source.source_blocks:
                for offset, line in enumerate(block.text.splitlines()):
                    cleaned = active_line(line)
                    if not cleaned.strip():
                        continue
                    line_no = block.start_line + offset

                    for match in FOR_EACH_TABLE_RE.finditer(cleaned):
                        target_name = target_from_lookup(lookups["Table"], match.group("name"))
                        if target_name:
                            add_evidence(
                                evidences,
                                source=source,
                                target_type="Table",
                                target_name=target_name,
                                relation_kind="reads_table",
                                line=line_no,
                                column=match.start("name") + 1,
                                snippet=cleaned,
                                extractor_rule="source_for_each_table",
                            )

                    for match in BC_LOAD_RE.finditer(cleaned):
                        receiver = match.group("receiver").lstrip("&")
                        target_name = target_from_lookup(lookups["Transaction"], receiver)
                        confidence = "direct"
                        if not target_name and len(lookups["Transaction"]) == 1:
                            target_name = next(iter(lookups["Transaction"].values()))
                            confidence = "inferred"
                        if target_name:
                            add_evidence(
                                evidences,
                                source=source,
                                target_type="Transaction",
                                target_name=target_name,
                                relation_kind="uses_business_component",
                                line=line_no,
                                column=match.start("receiver") + 1,
                                snippet=cleaned,
                                extractor_rule="source_business_component_load",
                                confidence=confidence,
                            )

        if source.object_type == "WorkWithForWeb":
            transaction_findings = xml_attribute_findings(source, {"transaction"}) + xml_tag_findings(source, {"transaction"})
            for finding in transaction_findings:
                target_name = target_from_lookup(lookups["Transaction"], finding.value)
                if target_name:
                    add_structural_evidence(
                        evidences,
                        source=source,
                        target_type="Transaction",
                        target_name=target_name,
                        relation_kind="extends_transaction",
                        finding=finding,
                        extractor_rule="workwith_transaction_reference",
                    )

            webpanel_findings = xml_attribute_findings(source, {"webpanel"}, {"link", "control", "item"})
            for finding in webpanel_findings:
                target_name = target_from_lookup(lookups["WebPanel"], finding.value)
                if target_name:
                    add_structural_evidence(
                        evidences,
                        source=source,
                        target_type="WebPanel",
                        target_name=target_name,
                        relation_kind="calls_webpanel",
                        finding=finding,
                        extractor_rule="workwith_webpanel_link",
                    )

            action_findings = xml_attribute_findings(source, {"object"}, {"action", "event"}) + xml_tag_findings(source, {"object"})
            for finding in action_findings:
                target = first_existing_target(lookups, ("Procedure", "WebPanel", "DataProvider"), finding.value)
                if target:
                    add_structural_evidence(
                        evidences,
                        source=source,
                        target_type=target[0],
                        target_name=target[1],
                        relation_kind="invokes_action_object",
                        finding=finding,
                        extractor_rule="workwith_action_object",
                    )

        if source.object_type == "SDT":
            custom_type_findings = (
                xml_property_findings(source, {"attcustomtype", "customtype", "itemtype", "collectionitemtype"})
                + xml_tag_findings(source, {"attcustomtype", "customtype", "itemtype", "collectionitemtype"})
                + xml_attribute_findings(source, {"attcustomtype", "customtype", "itemtype", "collectionitemtype"})
            )
            for finding in custom_type_findings:
                for target_type, target_name, _ in typed_reference_targets(
                    lookups,
                    finding.value,
                    ("Transaction", "SDT", "Domain", "Table", "Attribute"),
                ):
                    add_structural_evidence(
                        evidences,
                        source=source,
                        target_type=target_type,
                        target_name=target_name,
                        relation_kind=relation_kind_for_custom_type(target_type),
                        finding=finding,
                        extractor_rule="sdt_custom_type_reference",
                    )

        if source.object_type == "Attribute":
            domain_findings = (
                xml_property_findings(source, {"basedon", "domain"})
                + xml_tag_findings(source, {"basedon", "domain"})
                + xml_attribute_findings(source, {"basedon", "domain"})
            )
            for finding in domain_findings:
                target_name = target_from_lookup(lookups["Domain"], finding.value)
                if target_name:
                    add_structural_evidence(
                        evidences,
                        source=source,
                        target_type="Domain",
                        target_name=target_name,
                        relation_kind="based_on_domain",
                        finding=finding,
                        extractor_rule="attribute_domain_reference",
                    )

        if source.object_type == "Transaction":
            for finding in xml_tag_findings(source, {"table"}):
                target_name = target_from_lookup(lookups["Table"], finding.value)
                if target_name:
                    add_structural_evidence(
                        evidences,
                        source=source,
                        target_type="Table",
                        target_name=target_name,
                        relation_kind="persists_table",
                        finding=finding,
                        extractor_rule="transaction_table_reference",
                    )
            for finding in xml_tag_findings(source, {"attribute"}):
                target_name = target_from_lookup(lookups["Attribute"], finding.value)
                if target_name:
                    add_structural_evidence(
                        evidences,
                        source=source,
                        target_type="Attribute",
                        target_name=target_name,
                        relation_kind="uses_attribute",
                        finding=finding,
                        extractor_rule="transaction_attribute_reference",
                    )

    return dedupe_evidences(evidences)


def extract_all_relations(objects: list[ObjectInfo]) -> list[Evidence]:
    return dedupe_evidences([*extract_source_relations(objects), *extract_advanced_relations(objects)])


def create_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        DROP TABLE IF EXISTS relations;
        DROP TABLE IF EXISTS evidence;
        DROP TABLE IF EXISTS objects;
        DROP TABLE IF EXISTS metadata;

        CREATE TABLE metadata (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );

        CREATE TABLE objects (
            object_id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            name TEXT NOT NULL,
            guid TEXT,
            file_path TEXT NOT NULL,
            last_update TEXT,
            file_hash TEXT NOT NULL,
            UNIQUE(type, name)
        );

        CREATE TABLE evidence (
            evidence_id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_file TEXT NOT NULL,
            line INTEGER NOT NULL,
            column INTEGER NOT NULL,
            snippet TEXT NOT NULL,
            evidence_role TEXT NOT NULL,
            extractor_rule TEXT NOT NULL
        );

        CREATE TABLE relations (
            relation_id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_object_id INTEGER NOT NULL,
            target_type TEXT NOT NULL,
            target_name TEXT NOT NULL,
            relation_kind TEXT NOT NULL,
            evidence_id INTEGER NOT NULL,
            confidence TEXT NOT NULL,
            FOREIGN KEY(source_object_id) REFERENCES objects(object_id),
            FOREIGN KEY(evidence_id) REFERENCES evidence(evidence_id)
        );

        CREATE INDEX idx_objects_type_name ON objects(type, name);
        CREATE INDEX idx_relations_target ON relations(target_type, target_name);
        CREATE INDEX idx_relations_source ON relations(source_object_id);
        """
    )


def read_materialization_timestamp(path: Path | None) -> str | None:
    if path is None:
        return None
    text = read_text(path)
    match = FRONT_MATTER_TIMESTAMP_RE.search(text)
    return match.group("value") if match else None


def write_index(
    output_path: Path,
    objects: list[ObjectInfo],
    evidences: list[Evidence],
    *,
    input_kind: str,
    input_path: Path,
    index_build_run_at: str,
    last_xpz_materialization_run_at: str | None,
    catalog: dict[str, Any],
    catalog_override_path: Path | None,
) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if output_path.exists():
        output_path.unlink()

    conn = sqlite3.connect(output_path)
    try:
        create_schema(conn)
        metadata = [
            ("schema_version", EXPECTED_SCHEMA_VERSION),
            ("last_index_build_run_at", index_build_run_at),
            ("input_kind", input_kind),
            ("scope", ",".join(sorted({obj.object_type for obj in objects}))),
            ("extractor_signature", EXTRACTOR_SIGNATURE),
            ("inventory_validation_status", "not_provided"),
            ("object_type_catalog_version", str(catalog.get("version", ""))),
            ("object_type_catalog_type_count", str(len(catalog.get("types", {})))),
            ("object_type_catalog_override_path", str(catalog_override_path.resolve()) if catalog_override_path else ""),
        ]
        if input_kind == "source-root":
            metadata.append(("source_root", str(input_path)))
        else:
            metadata.append(("source_xpz" if input_kind == "xpz" else "source_xml", str(input_path)))
        if last_xpz_materialization_run_at:
            metadata.append(("last_xpz_materialization_run_at", last_xpz_materialization_run_at))
        conn.executemany("INSERT INTO metadata(key, value) VALUES (?, ?)", metadata)

        for obj in objects:
            conn.execute(
                """
                INSERT INTO objects(type, name, guid, file_path, last_update, file_hash)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (obj.object_type, obj.name, obj.guid, obj.file_path, obj.last_update, obj.file_hash),
            )

        object_ids = {(row[0], row[1]): row[2] for row in conn.execute("SELECT type, name, object_id FROM objects")}
        for evidence in evidences:
            cursor = conn.execute(
                """
                INSERT INTO evidence(source_file, line, column, snippet, evidence_role, extractor_rule)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    evidence.source_file,
                    evidence.line,
                    evidence.column,
                    evidence.snippet,
                    evidence.evidence_role,
                    evidence.extractor_rule,
                ),
            )
            conn.execute(
                """
                INSERT INTO relations(source_object_id, target_type, target_name, relation_kind, evidence_id, confidence)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    object_ids[(evidence.source_type, evidence.source_name)],
                    evidence.target_type,
                    evidence.target_name,
                    evidence.relation_kind,
                    cursor.lastrowid,
                    evidence.confidence,
                ),
            )
        conn.commit()
    finally:
        conn.close()


def row_to_dict(cursor: sqlite3.Cursor, row: tuple[Any, ...]) -> dict[str, Any]:
    return {description[0]: row[index] for index, description in enumerate(cursor.description)}


def fetch_all(conn: sqlite3.Connection, sql: str, params: tuple[Any, ...] = ()) -> list[dict[str, Any]]:
    cursor = conn.execute(sql, params)
    return [row_to_dict(cursor, row) for row in cursor.fetchall()]


def fetch_one(conn: sqlite3.Connection, sql: str, params: tuple[Any, ...] = ()) -> dict[str, Any] | None:
    cursor = conn.execute(sql, params)
    row = cursor.fetchone()
    return row_to_dict(cursor, row) if row is not None else None


def limit_rows(rows: list[dict[str, Any]], limit: int | None) -> list[dict[str, Any]]:
    if limit is None or limit <= 0:
        return rows
    return rows[:limit]


def validate_schema_version(conn: sqlite3.Connection) -> None:
    try:
        row = conn.execute("SELECT value FROM metadata WHERE key = 'schema_version'").fetchone()
    except sqlite3.Error as exc:
        raise ValueError(f"Index schema version not found. Rebuild the index before querying. Details: {exc}") from exc
    if row is None:
        raise ValueError("Index schema version not found. Rebuild the index before querying.")
    index_version = row[0]
    if index_version != EXPECTED_SCHEMA_VERSION:
        raise ValueError(
            f"Index schema version mismatch: index has {index_version}, engine expects {EXPECTED_SCHEMA_VERSION}. "
            "Rebuild the index before querying."
        )
    object_columns = {row[1] for row in conn.execute("PRAGMA table_info(objects)").fetchall()}
    if "guid" not in object_columns:
        raise ValueError("Index schema is missing required column 'guid'. Rebuild the index before querying.")


def index_metadata(conn: sqlite3.Connection) -> dict[str, Any]:
    rows = fetch_all(conn, "SELECT key, value FROM metadata ORDER BY key")
    metadata = {str(row["key"]): row["value"] for row in rows}
    last_index_build_run_at = metadata.get("last_index_build_run_at")
    if not last_index_build_run_at:
        raise ValueError("index-metadata requires metadata.last_index_build_run_at; regenerate before triage.")
    return {"query": "index-metadata", "metadata": metadata, "last_index_build_run_at": last_index_build_run_at}


def object_info(conn: sqlite3.Connection, object_type: str, object_name: str) -> dict[str, Any]:
    obj = fetch_one(
        conn,
        """
        SELECT object_id, type, name, guid, file_path, last_update, file_hash
        FROM objects
        WHERE type = ? AND LOWER(name) = LOWER(?)
        """,
        (object_type, object_name),
    )
    if obj is None:
        return {"query": "object-info", "object": {"type": object_type, "name": object_name}, "found": False}
    incoming = fetch_one(
        conn,
        "SELECT COUNT(*) AS count FROM relations WHERE target_type = ? AND LOWER(target_name) = LOWER(?)",
        (object_type, object_name),
    )
    outgoing = fetch_one(conn, "SELECT COUNT(*) AS count FROM relations WHERE source_object_id = ?", (obj["object_id"],))
    return {
        "query": "object-info",
        "object": obj,
        "found": True,
        "incoming_relations": incoming["count"] if incoming else 0,
        "outgoing_relations": outgoing["count"] if outgoing else 0,
    }


def search_objects(conn: sqlite3.Connection, object_name: str, object_type: str | None, limit: int | None) -> dict[str, Any]:
    pattern = object_name.replace("*", "%")
    if "%" not in pattern:
        pattern = f"%{pattern}%"
    params: list[Any] = [pattern]
    type_clause = ""
    if object_type:
        type_clause = "AND type = ?"
        params.append(object_type)
    rows = fetch_all(
        conn,
        f"""
        SELECT type, name, guid, file_path, last_update
        FROM objects
        WHERE name LIKE ? {type_clause}
        ORDER BY type, name
        """,
        tuple(params),
    )
    return {
        "query": "search-objects",
        "pattern": object_name,
        "object_type": object_type,
        "total": len(rows),
        "shown": len(limit_rows(rows, limit)),
        "results": limit_rows(rows, limit),
    }


def list_by_type(conn: sqlite3.Connection, object_type: str, limit: int | None) -> dict[str, Any]:
    rows = fetch_all(
        conn,
        """
        SELECT type, name, guid, file_path, last_update
        FROM objects
        WHERE type = ?
        ORDER BY LOWER(name), name
        """,
        (object_type,),
    )
    return {
        "query": "list-by-type",
        "object_type": object_type,
        "total": len(rows),
        "shown": len(limit_rows(rows, limit)),
        "results": limit_rows(rows, limit),
    }


def attribute_info(conn: sqlite3.Connection, object_name: str) -> dict[str, Any]:
    info = object_info(conn, "Attribute", object_name)
    if not info.get("found"):
        return {"query": "attribute-info", "object": {"type": "Attribute", "name": object_name}, "found": False}
    obj = info["object"]
    domain_row = fetch_one(
        conn,
        """
        SELECT r.target_type, r.target_name, r.relation_kind, e.source_file, e.line, e.extractor_rule
        FROM relations r
        JOIN evidence e ON e.evidence_id = r.evidence_id
        WHERE r.source_object_id = ? AND r.target_type = 'Domain'
        ORDER BY r.target_name
        LIMIT 1
        """,
        (obj["object_id"],),
    )
    writable_rows = fetch_all(
        conn,
        """
        SELECT o.name AS transaction_name, o.file_path, r.relation_kind, e.line, e.extractor_rule
        FROM relations r
        JOIN objects o ON o.object_id = r.source_object_id
        JOIN evidence e ON e.evidence_id = r.evidence_id
        WHERE o.type = 'Transaction' AND r.target_type = 'Attribute' AND LOWER(r.target_name) = LOWER(?)
        ORDER BY o.name
        """,
        (object_name,),
    )
    return {
        "query": "attribute-info",
        "object": obj,
        "found": True,
        "domain": {"name": domain_row["target_name"], "relation_kind": domain_row["relation_kind"]} if domain_row else None,
        "writable_transactions": writable_rows,
    }


def transaction_writable_attributes(conn: sqlite3.Connection, transaction_name: str, limit: int | None) -> dict[str, Any]:
    tx = fetch_one(
        conn,
        """
        SELECT object_id, type, name, guid, file_path, last_update, file_hash
        FROM objects
        WHERE type = 'Transaction' AND LOWER(name) = LOWER(?)
        """,
        (transaction_name,),
    )
    if tx is None:
        return {
            "query": "transaction-writable-attributes",
            "object": {"type": "Transaction", "name": transaction_name},
            "found": False,
            "total": 0,
            "shown": 0,
            "results": [],
        }
    rows = fetch_all(
        conn,
        """
        SELECT r.target_name AS attribute_name, r.relation_kind, e.source_file, e.line, e.extractor_rule
        FROM relations r
        JOIN evidence e ON e.evidence_id = r.evidence_id
        WHERE r.source_object_id = ? AND r.target_type = 'Attribute'
        ORDER BY r.target_name
        """,
        (tx["object_id"],),
    )
    limited = limit_rows(rows, limit)
    return {
        "query": "transaction-writable-attributes",
        "object": tx,
        "found": True,
        "total": len(rows),
        "shown": len(limited),
        "results": limited,
    }


def relation_rows_for_target(conn: sqlite3.Connection, object_type: str, object_name: str) -> list[dict[str, Any]]:
    return fetch_all(
        conn,
        """
        SELECT
            r.relation_id,
            o.type AS source_type,
            o.name AS source_name,
            o.file_path AS source_file,
            r.target_type,
            r.target_name,
            r.relation_kind,
            r.confidence,
            e.line,
            e.column,
            e.snippet,
            e.evidence_role,
            e.extractor_rule
        FROM relations r
        JOIN objects o ON o.object_id = r.source_object_id
        JOIN evidence e ON e.evidence_id = r.evidence_id
        WHERE r.target_type = ? AND LOWER(r.target_name) = LOWER(?)
        ORDER BY o.type, o.name, e.line
        """,
        (object_type, object_name),
    )


def relation_rows_for_source(conn: sqlite3.Connection, object_type: str, object_name: str) -> list[dict[str, Any]]:
    return fetch_all(
        conn,
        """
        SELECT
            r.relation_id,
            o.type AS source_type,
            o.name AS source_name,
            o.file_path AS source_file,
            r.target_type,
            r.target_name,
            r.relation_kind,
            r.confidence,
            e.line,
            e.column,
            e.snippet,
            e.evidence_role,
            e.extractor_rule
        FROM relations r
        JOIN objects o ON o.object_id = r.source_object_id
        JOIN evidence e ON e.evidence_id = r.evidence_id
        WHERE o.type = ? AND LOWER(o.name) = LOWER(?)
        ORDER BY r.target_type, r.target_name, e.line
        """,
        (object_type, object_name),
    )


def who_uses(conn: sqlite3.Connection, object_type: str, object_name: str, limit: int | None) -> dict[str, Any]:
    rows = relation_rows_for_target(conn, object_type, object_name)
    return {
        "query": "who-uses",
        "object": {"type": object_type, "name": object_name},
        "total": len(rows),
        "shown": len(limit_rows(rows, limit)),
        "results": limit_rows(rows, limit),
    }


def what_uses(conn: sqlite3.Connection, object_type: str, object_name: str, limit: int | None) -> dict[str, Any]:
    rows = relation_rows_for_source(conn, object_type, object_name)
    return {
        "query": "what-uses",
        "object": {"type": object_type, "name": object_name},
        "total": len(rows),
        "shown": len(limit_rows(rows, limit)),
        "results": limit_rows(rows, limit),
    }


def impact_basic(conn: sqlite3.Connection, object_type: str, object_name: str, limit: int | None) -> dict[str, Any]:
    info = object_info(conn, object_type, object_name)
    notice = "Impacto tecnico direto baseado no indice; nao representa impacto runtime completo."
    if info.get("found") is False:
        return {"query": "impact-basic", "object": {"type": object_type, "name": object_name}, "found": False, "notice": notice}
    incoming = who_uses(conn, object_type, object_name, limit)
    outgoing = what_uses(conn, object_type, object_name, limit)
    return {
        "query": "impact-basic",
        "object": info["object"],
        "found": True,
        "incoming_relations": info.get("incoming_relations", 0),
        "outgoing_relations": info.get("outgoing_relations", 0),
        "incoming_shown": incoming.get("shown", 0),
        "outgoing_shown": outgoing.get("shown", 0),
        "dependents": incoming.get("results", []),
        "dependencies": outgoing.get("results", []),
        "notice": notice,
    }


def functional_trace_basic(conn: sqlite3.Connection, object_type: str, object_name: str, limit: int | None) -> dict[str, Any]:
    impact = impact_basic(conn, object_type, object_name, None)
    response_contract = ["Evidencia direta", "Leitura adicional do XML", "Inferencia forte", "Hipotese"]
    notice = (
        "Triagem funcional basica baseada em indice tecnico derivado. "
        "Nao representa prova funcional completa nem substitui leitura do XML oficial."
    )
    if impact.get("found") is False:
        return {
            "query": "functional-trace-basic",
            "object": {"type": object_type, "name": object_name},
            "found": False,
            "technical_trace": [],
            "xml_reading_plan": [],
            "response_contract": response_contract,
            "notice": notice,
        }

    trace_rows: list[dict[str, Any]] = []
    for direction, section in (("incoming", "dependents"), ("outgoing", "dependencies")):
        for row in impact.get(section, []):
            if isinstance(row, dict):
                trace_row = dict(row)
                trace_row["direction"] = direction
                trace_rows.append(trace_row)

    def sort_key(row: dict[str, Any]) -> tuple[int, str, str, int]:
        direction_rank = 0 if row.get("direction") == "incoming" else 1
        line = row.get("line")
        return (
            direction_rank,
            str(row.get("target_type", "")),
            str(row.get("target_name", "")),
            int(line) if isinstance(line, int) else 0,
        )

    trace_rows = limit_rows(sorted(trace_rows, key=sort_key), limit)
    reading_plan_by_file: dict[str, dict[str, Any]] = {}
    obj = impact.get("object")
    if isinstance(obj, dict) and obj.get("file_path"):
        reading_plan_by_file[str(obj["file_path"])] = {
            "file_path": obj["file_path"],
            "reason": "Abrir o XML oficial do objeto principal antes de concluir funcionalmente.",
            "trigger": f"{object_type}:{object_name}",
            "index_limit": "O indice confirma existencia e relacoes tecnicas diretas; nao prova semantica funcional completa.",
        }
    for row in trace_rows:
        source_file = row.get("source_file")
        if not source_file:
            continue
        reading_plan_by_file.setdefault(
            str(source_file),
            {
                "file_path": source_file,
                "reason": "Abrir o XML oficial para revisar o trecho ancorado pela evidencia tecnica.",
                "trigger": f"{row.get('source_type')}:{row.get('source_name')} -> {row.get('target_type')}:{row.get('target_name')}",
                "index_limit": "A evidencia indica relacao tecnica direta; a conclusao funcional depende da leitura do XML oficial.",
            },
        )

    return {
        "query": "functional-trace-basic",
        "object": impact["object"],
        "found": True,
        "incoming_relations": impact.get("incoming_relations", 0),
        "outgoing_relations": impact.get("outgoing_relations", 0),
        "technical_trace_shown": len(trace_rows),
        "suppressed_redundant_custom_type_relations": 0,
        "technical_trace": trace_rows,
        "xml_reading_plan": list(reading_plan_by_file.values()),
        "response_contract": response_contract,
        "notice": notice,
    }


def show_evidence(
    conn: sqlite3.Connection,
    *,
    relation_id: int | None,
    source_type: str | None,
    source_name: str | None,
    target_type: str | None,
    target_name: str | None,
    limit: int | None,
) -> dict[str, Any]:
    if relation_id is not None:
        rows = fetch_all(
            conn,
            """
            SELECT
                r.relation_id,
                o.type AS source_type,
                o.name AS source_name,
                o.file_path AS source_file,
                r.target_type,
                r.target_name,
                r.relation_kind,
                r.confidence,
                e.line,
                e.column,
                e.snippet,
                e.evidence_role,
                e.extractor_rule
            FROM relations r
            JOIN objects o ON o.object_id = r.source_object_id
            JOIN evidence e ON e.evidence_id = r.evidence_id
            WHERE r.relation_id = ?
            """,
            (relation_id,),
        )
    else:
        if not all([source_type, source_name, target_type, target_name]):
            raise ValueError("show-evidence requires --relation-id or source/target type and name.")
        rows = fetch_all(
            conn,
            """
            SELECT
                r.relation_id,
                o.type AS source_type,
                o.name AS source_name,
                o.file_path AS source_file,
                r.target_type,
                r.target_name,
                r.relation_kind,
                r.confidence,
                e.line,
                e.column,
                e.snippet,
                e.evidence_role,
                e.extractor_rule
            FROM relations r
            JOIN objects o ON o.object_id = r.source_object_id
            JOIN evidence e ON e.evidence_id = r.evidence_id
            WHERE o.type = ? AND LOWER(o.name) = LOWER(?) AND r.target_type = ? AND LOWER(r.target_name) = LOWER(?)
            ORDER BY e.line
            """,
            (source_type, source_name, target_type, target_name),
        )
    return {"query": "show-evidence", "total": len(rows), "shown": len(limit_rows(rows, limit)), "results": limit_rows(rows, limit)}


def execute_query(
    conn: sqlite3.Connection,
    query: str,
    *,
    catalog: dict[str, Any] | None = None,
    catalog_override_path: Path | None = None,
    object_type: str | None = None,
    object_name: str | None = None,
    relation_id: int | None = None,
    source_type: str | None = None,
    source_name: str | None = None,
    target_type: str | None = None,
    target_name: str | None = None,
    limit: int | None = None,
) -> dict[str, Any]:
    if query == "index-metadata":
        return index_metadata(conn)
    if query == "search-objects":
        if not object_name:
            raise ValueError("search-objects requires --object-name.")
        return search_objects(conn, object_name, object_type, limit)
    if query == "list-by-type":
        if not object_type:
            raise ValueError("list-by-type requires --object-type.")
        return list_by_type(conn, object_type, limit)
    if query == "attribute-info":
        if not object_name:
            raise ValueError("attribute-info requires --object-name.")
        return attribute_info(conn, object_name)
    if query == "transaction-writable-attributes":
        if object_type and object_type != "Transaction":
            raise ValueError("transaction-writable-attributes requires --object-type Transaction when --object-type is provided.")
        if not object_name:
            raise ValueError("transaction-writable-attributes requires --object-name.")
        return transaction_writable_attributes(conn, object_name, limit)
    if query in {"object-info", "who-uses", "what-uses", "impact-basic", "functional-trace-basic"}:
        if not object_type or not object_name:
            raise ValueError(f"{query} requires --object-type and --object-name.")
        if query in SEMANTIC_QUERIES and not object_type_is_queryable(catalog, object_type):
            return semantic_query_block_payload(query, object_type, object_name, catalog_override_path)
        if query == "object-info":
            return object_info(conn, object_type, object_name)
        if query == "who-uses":
            return who_uses(conn, object_type, object_name, limit)
        if query == "what-uses":
            return what_uses(conn, object_type, object_name, limit)
        if query == "impact-basic":
            return impact_basic(conn, object_type, object_name, limit)
        return functional_trace_basic(conn, object_type, object_name, limit)
    if query == "show-evidence":
        return show_evidence(
            conn,
            relation_id=relation_id,
            source_type=source_type,
            source_name=source_name,
            target_type=target_type,
            target_name=target_name,
            limit=limit,
        )
    raise ValueError(f"Unsupported query: {query}")


def typed_name(row: dict[str, Any], prefix: str) -> str:
    return f"{row.get(prefix + '_type')}:{row.get(prefix + '_name')}"


def split_typed_name(value: str) -> tuple[str, str]:
    if ":" not in value:
        raise ValueError(f"Expected Type:Name value: {value}")
    return tuple(value.split(":", 1))  # type: ignore[return-value]


def validate_impact_basic(conn: sqlite3.Connection, raw_case: dict[str, Any]) -> dict[str, Any]:
    object_type, object_name = split_typed_name(raw_case["object"])
    result = impact_basic(conn, object_type, object_name, raw_case.get("limit"))
    failures: list[str] = []
    should_exist = bool(raw_case.get("should_exist", True))
    if bool(result.get("found")) != should_exist:
        failures.append(f"found={result.get('found')} expected {should_exist}")
    if should_exist:
        dependents = {typed_name(row, "source") for row in result.get("dependents", []) if isinstance(row, dict)}
        dependencies = {typed_name(row, "target") for row in result.get("dependencies", []) if isinstance(row, dict)}
        for expected in raw_case.get("expected_dependents", []):
            if expected not in dependents:
                failures.append(f"missing expected dependent {expected}")
        for expected in raw_case.get("expected_dependencies", []):
            if expected not in dependencies:
                failures.append(f"missing expected dependency {expected}")
    case_result = dict(raw_case)
    case_result["status"] = "failed" if failures else "passed"
    if failures:
        case_result["failures"] = failures
    return case_result


def validate_functional_trace_basic(conn: sqlite3.Connection, raw_case: dict[str, Any]) -> dict[str, Any]:
    object_type, object_name = split_typed_name(raw_case["object"])
    result = functional_trace_basic(conn, object_type, object_name, raw_case.get("limit"))
    failures: list[str] = []
    should_exist = bool(raw_case.get("should_exist", True))
    if bool(result.get("found")) != should_exist:
        failures.append(f"found={result.get('found')} expected {should_exist}")
    if should_exist:
        trace_rows = result.get("technical_trace", [])
        reading_plan = result.get("xml_reading_plan", [])
        trace_targets = {typed_name(row, "target") for row in trace_rows if isinstance(row, dict)}
        trace_sources = {typed_name(row, "source") for row in trace_rows if isinstance(row, dict)}
        plan_files = {str(row.get("file_path")) for row in reading_plan if isinstance(row, dict)}
        for expected in raw_case.get("expected_trace_targets", []):
            if expected not in trace_targets:
                failures.append(f"missing expected trace target {expected}")
        for expected in raw_case.get("expected_trace_sources", []):
            if expected not in trace_sources:
                failures.append(f"missing expected trace source {expected}")
        for expected in raw_case.get("expected_reading_plan_files", []):
            if expected not in plan_files:
                failures.append(f"missing expected reading plan file {expected}")
        for section in ("Evidencia direta", "Leitura adicional do XML", "Inferencia forte", "Hipotese"):
            if section not in result.get("response_contract", []):
                failures.append(f"missing response contract section {section}")
    case_result = dict(raw_case)
    case_result["status"] = "failed" if failures else "passed"
    if failures:
        case_result["failures"] = failures
    return case_result


def validate_object_info(conn: sqlite3.Connection, raw_case: dict[str, Any]) -> dict[str, Any]:
    object_type, object_name = split_typed_name(raw_case["object"])
    result = object_info(conn, object_type, object_name)
    failures: list[str] = []
    should_exist = bool(raw_case.get("should_exist", True))
    if bool(result.get("found")) != should_exist:
        failures.append(f"found={result.get('found')} expected {should_exist}")
    case_result = dict(raw_case)
    case_result["status"] = "failed" if failures else "passed"
    if failures:
        case_result["failures"] = failures
    return case_result


def validate_relation_case(evidences: list[Evidence], raw_case: dict[str, Any]) -> dict[str, Any]:
    source_type, source_name = split_typed_name(raw_case["source"])
    target_type, target_name = split_typed_name(raw_case["target"])
    expected_rule = raw_case["expected_rule"]
    should_exist = bool(raw_case.get("should_exist", True))
    exists = any(
        evidence.source_type == source_type
        and evidence.source_name == source_name
        and evidence.target_type == target_type
        and evidence.target_name == target_name
        and evidence.extractor_rule == expected_rule
        for evidence in evidences
    )
    passed = exists if should_exist else not exists
    case_result = dict(raw_case)
    case_result["status"] = "passed" if passed else "failed"
    if not passed:
        case_result["failures"] = ["relation expectation not met"]
    return case_result


def validate_query_cases(index_path: Path, validation_cases_path: Path) -> list[dict[str, Any]]:
    raw_cases = json.loads(read_text(validation_cases_path))
    conn = sqlite3.connect(index_path)
    try:
        validate_schema_version(conn)
        cases: list[dict[str, Any]] = []
        for raw_case in raw_cases.get("cases", []):
            query = raw_case.get("query")
            if query == "impact-basic":
                cases.append(validate_impact_basic(conn, raw_case))
            elif query == "functional-trace-basic":
                cases.append(validate_functional_trace_basic(conn, raw_case))
            elif query == "object-info":
                cases.append(validate_object_info(conn, raw_case))
            else:
                case_result = dict(raw_case)
                case_result["status"] = "failed"
                case_result["failures"] = [f"Unsupported query validation: {query}"]
                cases.append(case_result)
        return cases
    finally:
        conn.close()


def validate_build_cases(
    index_path: Path,
    validation_cases_path: Path | None,
    evidences: list[Evidence],
) -> list[dict[str, Any]]:
    if validation_cases_path is None:
        return []
    raw_cases = json.loads(read_text(validation_cases_path))
    if any("query" in raw_case for raw_case in raw_cases.get("cases", [])):
        return validate_query_cases(index_path, validation_cases_path)
    return [validate_relation_case(evidences, raw_case) for raw_case in raw_cases.get("cases", [])]


def format_text(result: dict[str, Any]) -> str:
    query = result.get("query")
    lines: list[str] = []
    if query == "index-metadata":
        lines.append("index-metadata")
        lines.append(f"last_index_build_run_at: {result.get('last_index_build_run_at')}")
        metadata = result.get("metadata", {})
        if isinstance(metadata, dict):
            for key in sorted(metadata):
                if key != "last_index_build_run_at":
                    lines.append(f"{key}: {metadata[key]}")
        return "\n".join(lines)

    obj = result.get("object")
    if isinstance(obj, dict):
        if result.get("found") is False:
            return f"{query}: {obj.get('type')}:{obj.get('name')} not found\n{result.get('notice', '')}".rstrip()
        lines.append(f"{query}: {obj.get('type')}:{obj.get('name')}")
        if "guid" in obj:
            lines.append(f"guid: {obj.get('guid')}")
        if "file_path" in obj:
            lines.append(f"file: {obj.get('file_path')}")
    elif query == "search-objects":
        lines.append(f"search-objects: {result.get('pattern')}")
    elif query == "list-by-type":
        lines.append(f"list-by-type: {result.get('object_type')}")
    else:
        lines.append(str(query))

    if query == "object-info":
        lines.append(f"incoming_relations: {result.get('incoming_relations', 0)}")
        lines.append(f"outgoing_relations: {result.get('outgoing_relations', 0)}")
        return "\n".join(lines)

    if query in {"who-uses", "what-uses", "show-evidence", "search-objects", "list-by-type"}:
        lines.append(f"results: {result.get('shown', 0)}/{result.get('total', 0)}")
        for row in result.get("results", []):
            if query in {"search-objects", "list-by-type"}:
                lines.append(f"- {row.get('type')}:{row.get('name')} {row.get('file_path')}")
            else:
                lines.append(
                    f"- #{row.get('relation_id')} {row.get('source_type')}:{row.get('source_name')} -> "
                    f"{row.get('target_type')}:{row.get('target_name')} [{row.get('relation_kind')}, {row.get('confidence')}]"
                )
                lines.append(f"  {row.get('source_file')}:{row.get('line')} via {row.get('extractor_rule')}")
                lines.append(f"  {row.get('snippet')}")
        return "\n".join(lines)

    if query == "impact-basic":
        lines.append(f"incoming_relations: {result.get('incoming_relations', 0)}")
        lines.append(f"outgoing_relations: {result.get('outgoing_relations', 0)}")
        lines.append(str(result.get("notice")))
        for section, label in (("dependents", "dependents"), ("dependencies", "dependencies")):
            lines.append(f"{label}:")
            rows = result.get(section, [])
            if not rows:
                lines.append("  (no results)")
            for row in rows:
                lines.append(
                    f"  - #{row.get('relation_id')} {row.get('source_type')}:{row.get('source_name')} -> "
                    f"{row.get('target_type')}:{row.get('target_name')} [{row.get('relation_kind')}, {row.get('confidence')}]"
                )
                lines.append(f"    {row.get('source_file')}:{row.get('line')} via {row.get('extractor_rule')}")
                lines.append(f"    {row.get('snippet')}")
        return "\n".join(lines)

    if query == "functional-trace-basic":
        lines.append(f"technical_trace: {result.get('technical_trace_shown', 0)}")
        for row in result.get("technical_trace", []):
            lines.append(
                f"  - {row.get('direction')} #{row.get('relation_id')} {row.get('source_type')}:{row.get('source_name')} -> "
                f"{row.get('target_type')}:{row.get('target_name')}"
            )
        lines.append("xml_reading_plan:")
        for item in result.get("xml_reading_plan", []):
            lines.append(f"  - {item.get('file_path')}")
        lines.append("response_contract: Evidencia direta | Leitura adicional do XML | Inferencia forte | Hipotese")
        return "\n".join(lines)

    return "\n".join(lines)


def print_payload(payload: dict[str, Any], output_format: str = "json") -> None:
    if output_format == "text":
        print(format_text(payload))
    else:
        print(json.dumps(payload, indent=2, ensure_ascii=False))


def command_build(args: argparse.Namespace) -> int:
    input_path = args.input.resolve()
    input_kind = detect_input_kind(input_path, args.input_kind)
    catalog, catalog_override_path = resolve_effective_catalog(
        source_root=input_path,
        parallel_kb_root=args.parallel_kb_root,
        catalog_override_path=args.catalog_override_path,
    )
    apply_effective_catalog(catalog)
    objects = collect_objects(input_path, input_kind)
    evidences = extract_all_relations(objects)
    index_build_run_at = now_utc()
    last_materialization = read_materialization_timestamp(args.source_metadata_path)
    output_path = args.output_path.resolve()
    write_index(
        output_path,
        objects,
        evidences,
        input_kind=input_kind,
        input_path=input_path,
        index_build_run_at=index_build_run_at,
        last_xpz_materialization_run_at=last_materialization,
        catalog=catalog,
        catalog_override_path=catalog_override_path,
    )
    cases = validate_build_cases(output_path, args.validation_cases_path, evidences)
    report = {
        "query": "build",
        "input_kind": input_kind,
        "input_path": str(input_path),
        "output_path": str(output_path),
        "last_index_build_run_at": index_build_run_at,
        "last_xpz_materialization_run_at": last_materialization,
        "objects_read_by_type": {object_type: sum(1 for obj in objects if obj.object_type == object_type) for object_type in sorted({obj.object_type for obj in objects})},
        "objects_written": len(objects),
        "relations_written": len(evidences),
        "schema_version": EXPECTED_SCHEMA_VERSION,
        "extractor_signature": EXTRACTOR_SIGNATURE,
        "inventory_validation_status": "not_provided",
        "catalog_override_path": str(catalog_override_path.resolve()) if catalog_override_path else None,
        "validation_cases_path": str(args.validation_cases_path.resolve()) if args.validation_cases_path else None,
        "cases": cases,
    }
    if args.validation_report_path:
        args.validation_report_path.parent.mkdir(parents=True, exist_ok=True)
        args.validation_report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print_payload(report)
    if args.fail_on_validation_failure and any(case.get("status") == "failed" for case in cases):
        return 2
    return 0


def command_query(args: argparse.Namespace) -> int:
    if not args.index_path.exists():
        raise ValueError(f"IndexPath not found: {args.index_path}")
    catalog, catalog_override_path = resolve_effective_catalog_for_query(
        index_path=args.index_path,
        parallel_kb_root=args.parallel_kb_root,
        catalog_override_path=args.catalog_override_path,
    )
    apply_effective_catalog(catalog)
    conn = sqlite3.connect(args.index_path)
    try:
        validate_schema_version(conn)
        result = execute_query(
            conn,
            args.query,
            catalog=catalog,
            catalog_override_path=catalog_override_path,
            object_type=args.object_type,
            object_name=args.object_name,
            relation_id=args.relation_id,
            source_type=args.source_type,
            source_name=args.source_name,
            target_type=args.target_type,
            target_name=args.target_name,
            limit=args.limit,
        )
    finally:
        conn.close()
    print_payload(result, args.format)
    if result.get("blocked"):
        return 11
    return 0


def command_validate_queries(args: argparse.Namespace) -> int:
    cases = validate_query_cases(args.index_path, args.validation_cases_path)
    report = {
        "index_path": str(args.index_path.resolve()),
        "validation_cases_path": str(args.validation_cases_path.resolve()),
        "cases": cases,
    }
    if args.validation_report_path:
        args.validation_report_path.parent.mkdir(parents=True, exist_ok=True)
        args.validation_report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print_payload(report)
    if args.fail_on_validation_failure and any(case.get("status") == "failed" for case in cases):
        return 2
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build and query a derived GeneXus KB Intelligence SQLite index.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    build = subparsers.add_parser("build", help="Build a KB Intelligence index.")
    build.add_argument("--input", required=True, type=Path)
    build.add_argument("--input-kind", choices=["auto", "source-root", "xpz", "xml"], default="auto")
    build.add_argument("--output-path", required=True, type=Path)
    build.add_argument("--source-metadata-path", type=Path)
    build.add_argument("--parallel-kb-root", type=Path)
    build.add_argument("--catalog-override-path", type=Path)
    build.add_argument("--validation-cases-path", type=Path)
    build.add_argument("--validation-report-path", type=Path)
    build.add_argument("--fail-on-validation-failure", action="store_true")
    build.set_defaults(func=command_build)

    query = subparsers.add_parser("query", help="Query a KB Intelligence index.")
    query.add_argument("--index-path", required=True, type=Path)
    query.add_argument("--parallel-kb-root", type=Path)
    query.add_argument("--catalog-override-path", type=Path)
    query.add_argument(
        "--query",
        required=True,
        choices=[
            "index-metadata",
            "search-objects",
            "list-by-type",
            "attribute-info",
            "transaction-writable-attributes",
            "object-info",
            "who-uses",
            "what-uses",
            "show-evidence",
            "impact-basic",
            "functional-trace-basic",
        ],
    )
    query.add_argument("--object-type")
    query.add_argument("--object-name")
    query.add_argument("--source-type")
    query.add_argument("--source-name")
    query.add_argument("--target-type")
    query.add_argument("--target-name")
    query.add_argument("--relation-id", type=int)
    query.add_argument("--limit", type=int)
    query.add_argument("--format", choices=["json", "text"], default="json")
    query.set_defaults(func=command_query)

    validate = subparsers.add_parser("validate-queries", help="Validate query behavior against JSON cases.")
    validate.add_argument("--index-path", required=True, type=Path)
    validate.add_argument("--validation-cases-path", required=True, type=Path)
    validate.add_argument("--validation-report-path", type=Path)
    validate.add_argument("--fail-on-validation-failure", action="store_true")
    validate.set_defaults(func=command_validate_queries)
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        raise SystemExit(1)
    except Exception as exc:
        print(str(exc), file=sys.stderr)
        raise SystemExit(1)
