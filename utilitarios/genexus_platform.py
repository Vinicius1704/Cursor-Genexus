#!/usr/bin/env python3
"""Universal snapshot, planning, mutation, diff, and docs corpus helpers for GeneXus KB/XPZ."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable
from uuid import uuid4
from xml.etree import ElementTree as ET

try:
    from .docs_official_corpus import (
        DEFAULT_DOC_CORPUS_OUT,
        DEFAULT_DOC_MANIFEST,
        build_semantic_corpus,
        docs_corpus_main as docs_manifest_corpus_main,
        reference_doc_ids_for_topics,
        reference_topic_titles,
    )
    from .edit_xpz import dependency_maps as xpz_dependency_maps
    from .edit_xpz import find_object, read_export_xml, set_property, set_source_text, write_xpz
    from .genexus_kb_readonly import inspect_kb, parse_navigation_index, resolve_kb_target
except ImportError:
    from docs_official_corpus import (
        DEFAULT_DOC_CORPUS_OUT,
        DEFAULT_DOC_MANIFEST,
        build_semantic_corpus,
        docs_corpus_main as docs_manifest_corpus_main,
        reference_doc_ids_for_topics,
        reference_topic_titles,
    )
    from edit_xpz import dependency_maps as xpz_dependency_maps
    from edit_xpz import find_object, read_export_xml, set_property, set_source_text, write_xpz
    from genexus_kb_readonly import inspect_kb, parse_navigation_index, resolve_kb_target


WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
EXPORTS_ROOT = WORKSPACE_ROOT / "artefatos" / "exportacoes"
DEFAULT_DOC_SOURCES = [DEFAULT_DOC_MANIFEST]
CATALOG_SCHEMA_VERSION = "2.0"
PLATFORM_SCHEMA_VERSION = "3.0"
PLAN_SCHEMA_VERSION = "3.0"
BUNDLE_SCHEMA_VERSION = "3.0"
VALIDATION_SCHEMA_VERSION = "3.0"
COMPARE_SCHEMA_VERSION = "3.0"
REAL_CERT_CONFIG_ENV = "CURSOR_GENEXUS_REAL_CERT_CONFIG"
SUPPORTED_COMPATIBILITY_TARGETS = ["gx16", "gx17", "gx18"]
CRITICAL_FAMILIES_FOR_REAL_CERTIFICATION = {"api", "procedure", "transaction", "web_panel"}
CRITICAL_FRAMEWORK_ROLES_FOR_REAL_CERTIFICATION = {
    "application",
    "gam_menu_surface",
    "menu_gam_bridge",
    "menu_initializer",
    "menu_security_bridge",
    "role_or_permission_surface",
}
SUPPORTED_SEMANTIC_FAMILIES = {
    "api",
    "data_provider",
    "domain",
    "menu_or_pattern",
    "procedure",
    "sdt",
    "transaction",
    "web_panel",
}
URL_PREFIXES = ("https://", "http://")
REFERENCE_TOPICS = reference_topic_titles()
XML_DECLARATION_ENCODING_PATTERN = re.compile(r"<\?xml[^>]*encoding=[\"']([^\"']+)[\"']", re.IGNORECASE)


@dataclass
class PropertyBag:
    values: dict[str, str] = field(default_factory=dict)


@dataclass
class ObjectPart:
    type_name: str
    type_guid: str
    properties: PropertyBag = field(default_factory=PropertyBag)
    has_source: bool = False
    source_text: str | None = None
    source_hash: str | None = None
    source_line_count: int = 0


@dataclass
class MutationSupport:
    supports_source: bool
    supports_properties: bool
    supports_part_source: bool


@dataclass
class FrameworkSignals:
    frameworks: list[str]
    reasons: list[str] = field(default_factory=list)


@dataclass
class DependencyGraph:
    object_type_names: dict[str, str] = field(default_factory=dict)
    part_type_names: dict[str, str] = field(default_factory=dict)


@dataclass
class GeneXusObject:
    name: str
    fully_qualified_name: str
    guid: str
    type_name: str
    description: str
    semantic_family: str
    semantic_status: str
    mutation_support: MutationSupport
    properties: PropertyBag = field(default_factory=PropertyBag)
    parts: list[ObjectPart] = field(default_factory=list)
    framework_signals: FrameworkSignals = field(default_factory=lambda: FrameworkSignals(frameworks=["genexus"]))
    classification: dict[str, Any] = field(default_factory=dict)
    semantic_profile: dict[str, Any] = field(default_factory=dict)
    framework_profile: dict[str, Any] = field(default_factory=dict)
    structure_profile: dict[str, Any] = field(default_factory=dict)
    selectors: dict[str, Any] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class KnowledgeBaseSnapshot:
    input_kind: str
    input_path: str
    detected_version: dict[str, Any]
    frameworks_detected: list[str]
    semantic_coverage: dict[str, Any]
    object_count: int
    objects: list[GeneXusObject]
    risks: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class XpzSnapshot(KnowledgeBaseSnapshot):
    pass


@dataclass
class ChangeIntent:
    target: str
    operations: list[dict[str, Any]]
    source_kind: str = "structured_intent"
    request_text: str = ""
    normalized_request: str = ""
    ambiguity_status: str = "resolved"
    target_candidates: list[str] = field(default_factory=list)
    evidence_refs: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)


@dataclass
class ChangePlan:
    supported: bool
    input_kind: str
    input_path: str
    target_object: dict[str, Any] | None
    operations: list[dict[str, Any]]
    preconditions: list[str]
    postconditions: list[str]
    risks: list[str]
    errors: list[str]
    plan_id: str
    request_id: str = ""
    request_text: str = ""
    input_snapshot_ref: str = ""
    resolved_intent: dict[str, Any] = field(default_factory=dict)
    target_selectors: dict[str, Any] = field(default_factory=dict)
    evidence_refs: list[str] = field(default_factory=list)
    reference_topics: list[str] = field(default_factory=list)
    reference_doc_ids: list[str] = field(default_factory=list)
    risk_summary: dict[str, Any] = field(default_factory=dict)
    ambiguity_status: str = "resolved"
    compatibility_targets: list[str] = field(default_factory=list)


@dataclass
class MutationResult:
    ok: bool
    input_path: str
    output_path: str
    rollback_path: str
    changed_objects: list[str]
    operation_count: int
    warnings: list[str] = field(default_factory=list)
    bundle_dir: str = ""
    bundle_files: dict[str, str] = field(default_factory=dict)
    certification: dict[str, Any] = field(default_factory=dict)


@dataclass
class ValidationReport:
    ok: bool
    changed_objects: list[str]
    diff: dict[str, Any]
    errors: list[str]
    warnings: list[str] = field(default_factory=list)
    request_consistency: dict[str, Any] = field(default_factory=dict)
    certification: dict[str, Any] = field(default_factory=dict)
    invariants: dict[str, Any] = field(default_factory=dict)


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def stable_payload_hash(payload: dict[str, Any]) -> str:
    return hashlib.sha1(json.dumps(payload, sort_keys=True, ensure_ascii=True).encode("utf-8")).hexdigest()


def normalize_whitespace(value: str) -> str:
    return " ".join((value or "").split())


def slugify_label(value: str) -> str:
    return normalize_whitespace(value).strip().lower().replace(" ", "_")


def sha1_text(value: str | None) -> str | None:
    if value is None:
        return None
    return hashlib.sha1(value.encode("utf-8")).hexdigest()


def file_sha1(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest()


def snapshot_ref(snapshot: KnowledgeBaseSnapshot | XpzSnapshot) -> str:
    payload = {
        "input_kind": snapshot.input_kind,
        "input_path": snapshot.input_path,
        "object_count": snapshot.object_count,
        "frameworks": snapshot.frameworks_detected,
        "detected_version": snapshot.detected_version,
    }
    return f"{snapshot.input_kind}:{stable_payload_hash(payload)[:12]}"


def parse_object_properties(node: ET.Element | None) -> dict[str, str]:
    values: dict[str, str] = {}
    if node is None:
        return values
    for prop in node.findall("./Property"):
        name = (prop.findtext("Name") or "").strip()
        value = (prop.findtext("Value") or "").strip()
        if name:
            values[name] = value
    return values


def truthy_text(value: str | None) -> bool:
    return (value or "").strip().lower() in {"1", "true", "yes", "y"}


def infer_navigation_type_name(name: str) -> str:
    lower_name = name.lower()
    if lower_name.startswith("api") or lower_name.endswith("api"):
        return "API"
    if lower_name.startswith("pr"):
        return "Procedure"
    if lower_name.endswith("_bc"):
        return "Transaction"
    if lower_name.endswith("ww") or lower_name.startswith("ww"):
        return "Web Master Panel"
    if lower_name.startswith("k2b") and "menu" in lower_name:
        return "K2BMenu"
    return "Navigation Object"


def resolve_declared_type_name(type_name: str, name: str, *, input_kind: str) -> tuple[str, str]:
    normalized_type = normalize_whitespace(type_name)
    if input_kind == "xpz" and normalized_type and normalized_type not in {"Unknown"}:
        return normalized_type, "dependency_graph"

    inferred = infer_navigation_type_name(name)
    if inferred != "Navigation Object":
        inferred_source = "namespace_rule" if any(token in name for token in (".", "_")) else "name_fallback"
        return inferred, inferred_source

    if normalized_type:
        return normalized_type, "dependency_graph" if input_kind == "xpz" else "name_fallback"
    return "Unknown", "name_fallback"


def semantic_family_from_declared_type(type_name: str, name: str) -> str:
    lower_name = name.lower()
    if type_name == "Procedure":
        return "procedure"
    if type_name == "Data Provider":
        return "data_provider"
    if type_name in {"Web Master Panel", "Web Panel"}:
        return "web_panel"
    if type_name == "Transaction":
        return "transaction"
    if type_name == "Structured Data Type":
        return "sdt"
    if type_name == "Domain":
        return "domain"
    if type_name == "API":
        return "api"
    if type_name in {"K2BMenu", "Pattern Settings"}:
        return "menu_or_pattern"
    if lower_name.startswith("api") or lower_name.endswith("api"):
        return "api"
    if "menu" in lower_name and any(token in lower_name for token in ("k2b", "wwp", "gam", "workwithplus")):
        return "menu_or_pattern"
    return "unknown"


def detect_framework_signals_for_text(*chunks: str) -> FrameworkSignals:
    haystack = " ".join(chunk for chunk in chunks if chunk).lower()
    frameworks = ["genexus"]
    reasons: list[str] = []
    if "k2b" in haystack or "aries" in haystack:
        frameworks.append("k2btools")
        reasons.append("k2b markers")
    if any(token in haystack for token in ("wwp", "workwithplus", "workwith", "dynamicform")):
        frameworks.append("workwithplus")
        reasons.append("wwp markers")
    if "gam" in haystack:
        frameworks.append("gam")
        reasons.append("gam markers")

    deduped_frameworks: list[str] = []
    for framework in frameworks:
        if framework not in deduped_frameworks:
            deduped_frameworks.append(framework)

    deduped_reasons: list[str] = []
    for reason in reasons:
        if reason not in deduped_reasons:
            deduped_reasons.append(reason)

    return FrameworkSignals(frameworks=deduped_frameworks, reasons=deduped_reasons)


def list_object_parts(parts: list[ObjectPart]) -> list[str]:
    return sorted(dict.fromkeys(part.type_name for part in parts))


def parts_with_source(parts: list[ObjectPart]) -> list[str]:
    return sorted(dict.fromkeys(part.type_name for part in parts if part.has_source))


def get_part(parts: list[ObjectPart], part_type_name: str) -> ObjectPart | None:
    for part in parts:
        if part.type_name == part_type_name:
            return part
    return None


def source_text_for_part(parts: list[ObjectPart], part_type_name: str) -> str:
    part = get_part(parts, part_type_name)
    if part is None:
        return ""
    return part.source_text or ""


def first_source_text(parts: list[ObjectPart]) -> str:
    for preferred in ("Source", "Service Source", "Rules", "Structure", "Events", "Layout"):
        source_text = source_text_for_part(parts, preferred)
        if source_text:
            return source_text
    for part in parts:
        if part.source_text:
            return part.source_text
    return ""


def source_markers(source_text: str, marker_map: dict[str, str]) -> list[str]:
    haystack = (source_text or "").lower()
    return [label for token, label in marker_map.items() if token in haystack]


def build_structure_profile(properties: dict[str, str], parts: list[ObjectPart]) -> dict[str, Any]:
    return {
        "part_count": len(parts),
        "part_types": list_object_parts(parts),
        "parts_with_source": parts_with_source(parts),
        "part_source_line_counts": {
            part.type_name: part.source_line_count
            for part in parts
            if part.has_source
        },
        "part_source_hashes": {
            part.type_name: part.source_hash
            for part in parts
            if part.has_source and part.source_hash is not None
        },
        "property_count": len(properties),
        "property_names": sorted(properties),
    }


def framework_topics_for_roles(framework_roles: list[str]) -> list[str]:
    topics: list[str] = []
    if any(role in framework_roles for role in ("application", "role_or_permission_surface", "menu_security_bridge", "repository_or_backend_support", "gam_menu_surface")):
        topics.append("gam:applications")
    if any(role in framework_roles for role in ("entity_services", "transaction_form_or_pattern_surface")):
        topics.extend(["k2btools:patterns", "k2btools:entity_services_instance"])
    if any(role in framework_roles for role in ("menu_initializer", "menu_gam_bridge")):
        topics.extend(["k2btools:application_menus_gam_integration", "k2btools:show_menu_in_application"])
    if "design_system_aries" in framework_roles:
        topics.append("k2btools:aries_sample_applications")
    if any(role in framework_roles for role in ("workwith_surface", "dynamic_forms", "master_page", "base_objects_infrastructure", "gam_menu_surface")):
        topics.append("workwithplus:web")
    if "prompt_or_filter" in framework_roles:
        topics.append("workwithplus:filter_prompt")
    if any(role in framework_roles for role in ("gam_menu_surface", "master_page")):
        topics.extend(["workwithplus:add_menu_items", "workwithplus:gam_workwithplus"])
    if "base_objects_infrastructure" in framework_roles:
        topics.append("workwithplus:gam_backend_packaged")
    return sorted(dict.fromkeys(topic for topic in topics if topic in REFERENCE_TOPICS))


def object_role_for_family(
    semantic_family: str,
    declared_type_name: str,
    name: str,
    properties: dict[str, str],
) -> str:
    lower_name = name.lower()
    if semantic_family == "procedure":
        if truthy_text(properties.get("MainProgram")):
            return "main_program_procedure"
        return "procedure"
    if semantic_family == "transaction":
        if truthy_text(properties.get("Business Component")):
            return "business_component_transaction"
        return "transaction"
    if semantic_family == "data_provider":
        return "declarative_output_provider"
    if semantic_family == "api":
        return "service_contract"
    if semantic_family == "web_panel":
        if declared_type_name == "Web Master Panel" or "masterpage" in lower_name:
            return "web_master_panel"
        return "web_panel"
    if semantic_family == "sdt":
        return "structured_data_type"
    if semantic_family == "domain":
        return "domain_definition"
    if semantic_family == "menu_or_pattern":
        return "menu_or_pattern"
    return "unknown"


def extract_procedure_profile(name: str, properties: dict[str, str], parts: list[ObjectPart]) -> tuple[dict[str, Any], str]:
    evidence: list[str] = []
    observed_parts = list_object_parts(parts)
    observed_properties = sorted(properties)
    source_text = source_text_for_part(parts, "Source") or first_source_text(parts)
    markers = source_markers(
        source_text,
        {
            "parm(": "parm",
            "sub(": "sub",
            "for each": "for each",
            "call(": "call",
        },
    )
    if truthy_text(properties.get("MainProgram")):
        evidence.append("MainProgram property present")
    if "Rules" in observed_parts:
        evidence.append("Rules part present")
    if markers:
        evidence.append(f"Source markers: {', '.join(markers)}")
    confidence = "high" if truthy_text(properties.get("MainProgram")) or len(markers) >= 2 else "medium" if source_text else "low"
    summary_parts = ["Procedure object"]
    if truthy_text(properties.get("MainProgram")):
        summary_parts.append("flagged as main program")
    if markers:
        summary_parts.append(f"with source markers {', '.join(markers)}")
    return (
        {
            "extractor_id": "procedure",
            "observed_parts": observed_parts,
            "observed_properties": observed_properties,
            "summary": "; ".join(summary_parts),
            "evidence": evidence,
            "reference_topics": ["genexus:procedure_source"],
        },
        confidence,
    )


def extract_transaction_profile(properties: dict[str, str], parts: list[ObjectPart]) -> tuple[dict[str, Any], str]:
    evidence: list[str] = []
    observed_parts = list_object_parts(parts)
    observed_properties = sorted(properties)
    if truthy_text(properties.get("Business Component")):
        evidence.append("Business Component property enabled")
    if properties.get("IntegratedSecurityPermissionPrefix"):
        evidence.append("IntegratedSecurityPermissionPrefix property present")
    if "Rules" in observed_parts:
        evidence.append("Rules part present")
    if "Structure" in observed_parts:
        evidence.append("Structure part present")
    confidence = "high" if len(evidence) >= 2 else "medium" if evidence else "low"
    reference_topics = ["genexus:transaction_object"]
    if truthy_text(properties.get("Business Component")):
        reference_topics.append("genexus:business_component_property")
    summary = "Transaction object"
    if evidence:
        summary += f" with {', '.join(item.lower() for item in evidence[:2])}"
    return (
        {
            "extractor_id": "transaction",
            "observed_parts": observed_parts,
            "observed_properties": observed_properties,
            "summary": summary,
            "evidence": evidence,
            "reference_topics": reference_topics,
        },
        confidence,
    )


def extract_data_provider_profile(parts: list[ObjectPart], properties: dict[str, str]) -> tuple[dict[str, Any], str]:
    observed_parts = list_object_parts(parts)
    observed_properties = sorted(properties)
    source_text = source_text_for_part(parts, "Source") or first_source_text(parts)
    evidence: list[str] = []
    if source_text:
        evidence.append("Source part present")
    if "{" in source_text and "}" in source_text:
        evidence.append("Declarative block markers present")
    if "=" in source_text:
        evidence.append("Assignment-style output markers present")
    confidence = "high" if len(evidence) >= 2 else "medium" if evidence else "low"
    return (
        {
            "extractor_id": "data_provider",
            "observed_parts": observed_parts,
            "observed_properties": observed_properties,
            "summary": "Data Provider with declarative output mapping" if confidence != "low" else "Data Provider object",
            "evidence": evidence,
            "reference_topics": ["genexus:data_provider_object"],
        },
        confidence,
    )


def parse_api_service_mappings(service_source: str) -> list[dict[str, str]]:
    mappings: list[dict[str, str]] = []
    for match in re.finditer(r"([A-Za-z_][A-Za-z0-9_]*)\s*(?:\([^)]*\))?\s*=>\s*([A-Za-z_][A-Za-z0-9_\.]*)", service_source):
        mappings.append({"service_name": match.group(1), "implementation": match.group(2)})
    return mappings


def extract_api_profile(parts: list[ObjectPart], properties: dict[str, str]) -> tuple[dict[str, Any], str]:
    observed_parts = list_object_parts(parts)
    observed_properties = sorted(properties)
    service_source = source_text_for_part(parts, "Service Source") or source_text_for_part(parts, "Source")
    event_source = source_text_for_part(parts, "Events")
    mappings = parse_api_service_mappings(service_source)
    evidence: list[str] = []
    if service_source:
        evidence.append("Service Source part present")
    if mappings:
        evidence.append(f"Service mappings detected: {len(mappings)}")
    if event_source:
        evidence.append("Events part present")
    confidence = "high" if service_source and mappings else "medium" if service_source else "low"
    summary = "API object"
    if mappings:
        summary += f" exposing {len(mappings)} service mapping(s)"
    return (
        {
            "extractor_id": "api",
            "observed_parts": observed_parts,
            "observed_properties": observed_properties,
            "summary": summary,
            "evidence": evidence,
            "reference_topics": ["genexus:api_object"],
        },
        confidence,
    )


def extract_web_panel_profile(
    declared_type_name: str,
    name: str,
    parts: list[ObjectPart],
    properties: dict[str, str],
) -> tuple[dict[str, Any], str]:
    observed_parts = list_object_parts(parts)
    observed_properties = sorted(properties)
    combined_source = " ".join(part.source_text or "" for part in parts)
    evidence: list[str] = []
    for part_name in ("Source", "Events", "Layout"):
        if part_name in observed_parts:
            evidence.append(f"{part_name} part present")
    markers = source_markers(
        combined_source,
        {
            "prompt": "prompt",
            "filter": "filter",
            "export": "export",
            "context": "context",
            "masterpage": "masterpage",
            "dynamicforms": "dynamicforms",
            "dynamicform": "dynamicform",
        },
    )
    if markers:
        evidence.append(f"UI markers: {', '.join(markers)}")
    confidence = "high" if len(evidence) >= 2 else "medium" if evidence else "low"
    extractor_id = "web_master_panel" if declared_type_name == "Web Master Panel" or "masterpage" in name.lower() else "web_panel"
    summary = "Web master panel" if extractor_id == "web_master_panel" else "Web panel"
    if markers:
        summary += f" with {', '.join(markers)} markers"
    return (
        {
            "extractor_id": extractor_id,
            "observed_parts": observed_parts,
            "observed_properties": observed_properties,
            "summary": summary,
            "evidence": evidence,
            "reference_topics": ["genexus:web_panel_object"],
        },
        confidence,
    )


def extract_sdt_profile(parts: list[ObjectPart], properties: dict[str, str]) -> tuple[dict[str, Any], str]:
    observed_parts = list_object_parts(parts)
    observed_properties = sorted(properties)
    structure_source = source_text_for_part(parts, "Structure") or first_source_text(parts)
    evidence = ["Structure part present"] if structure_source else []
    confidence = "high" if structure_source else "low"
    return (
        {
            "extractor_id": "sdt",
            "observed_parts": observed_parts,
            "observed_properties": observed_properties,
            "summary": "Structured Data Type definition",
            "evidence": evidence,
            "reference_topics": ["genexus:structured_data_type"],
        },
        confidence,
    )


def extract_domain_profile(parts: list[ObjectPart], properties: dict[str, str]) -> tuple[dict[str, Any], str]:
    observed_parts = list_object_parts(parts)
    observed_properties = sorted(properties)
    structure_source = source_text_for_part(parts, "Structure") or first_source_text(parts)
    evidence: list[str] = []
    if structure_source:
        evidence.append("Structure part present")
    if "=" in structure_source or "," in structure_source:
        evidence.append("Enumerated definition markers present")
    confidence = "high" if len(evidence) >= 2 else "medium" if evidence else "low"
    return (
        {
            "extractor_id": "domain",
            "observed_parts": observed_parts,
            "observed_properties": observed_properties,
            "summary": "Domain definition",
            "evidence": evidence,
            "reference_topics": ["genexus:domain_object"],
        },
        confidence,
    )


def extract_menu_or_pattern_profile(name: str, parts: list[ObjectPart], properties: dict[str, str]) -> tuple[dict[str, Any], str]:
    observed_parts = list_object_parts(parts)
    observed_properties = sorted(properties)
    combined_source = " ".join(part.source_text or "" for part in parts)
    evidence: list[str] = []
    if "Source" in observed_parts:
        evidence.append("Source part present")
    if "Layout" in observed_parts:
        evidence.append("Layout part present")
    markers = source_markers(
        combined_source,
        {
            "menuitem": "menuitem",
            "menu": "menu",
            "pattern": "pattern",
            "loadmenu": "loadmenu",
            "gammenu": "gammenu",
        },
    )
    if markers:
        evidence.append(f"Menu markers: {', '.join(markers)}")
    if "pattern" in name.lower():
        evidence.append("Pattern naming markers present")
    confidence = "high" if len(evidence) >= 2 else "medium" if evidence else "low"
    summary = "Menu or pattern surface"
    if markers:
        summary += f" with markers {', '.join(markers)}"
    return (
        {
            "extractor_id": "menu_or_pattern",
            "observed_parts": observed_parts,
            "observed_properties": observed_properties,
            "summary": summary,
            "evidence": evidence,
            "reference_topics": ["k2btools:patterns"],
        },
        confidence,
    )


def extract_semantic_profile(
    semantic_family: str,
    declared_type_name: str,
    name: str,
    properties: dict[str, str],
    parts: list[ObjectPart],
) -> tuple[dict[str, Any], str]:
    if semantic_family == "procedure":
        return extract_procedure_profile(name, properties, parts)
    if semantic_family == "transaction":
        return extract_transaction_profile(properties, parts)
    if semantic_family == "data_provider":
        return extract_data_provider_profile(parts, properties)
    if semantic_family == "api":
        return extract_api_profile(parts, properties)
    if semantic_family == "web_panel":
        return extract_web_panel_profile(declared_type_name, name, parts, properties)
    if semantic_family == "sdt":
        return extract_sdt_profile(parts, properties)
    if semantic_family == "domain":
        return extract_domain_profile(parts, properties)
    if semantic_family == "menu_or_pattern":
        return extract_menu_or_pattern_profile(name, parts, properties)
    return (
        {
            "extractor_id": "structural_only",
            "observed_parts": list_object_parts(parts),
            "observed_properties": sorted(properties),
            "summary": "Structural-only object classification",
            "evidence": [],
            "reference_topics": [],
        },
        "low",
    )


def build_framework_profile(
    name: str,
    fully_qualified_name: str,
    description: str,
    properties: dict[str, str],
    parts: list[ObjectPart],
    framework_signals: FrameworkSignals,
) -> dict[str, Any]:
    lower_name = name.lower()
    lower_fqn = fully_qualified_name.lower()
    combined_source = " ".join(part.source_text or "" for part in parts)
    haystack = " ".join(
        [
            lower_name,
            lower_fqn,
            description.lower(),
            combined_source.lower(),
            " ".join(value.lower() for value in properties.values()),
        ]
    )
    context_haystack = " ".join(
        [
            description.lower(),
            combined_source.lower(),
            " ".join(value.lower() for value in properties.values()),
        ]
    )
    framework_roles: list[str] = []
    signals = list(framework_signals.reasons)

    def add_role(role: str, signal: str) -> None:
        if role not in framework_roles:
            framework_roles.append(role)
        if signal not in signals:
            signals.append(signal)

    if lower_name.startswith("gamapplication") or lower_fqn.startswith("gamapplication") or "gam application" in haystack:
        add_role("application", "gam application markers")
    if any(token in haystack for token in ("gampermission", "gamrole", "permission")) and "gam" in haystack:
        add_role("role_or_permission_surface", "gam permission markers")
    if any(token in haystack for token in ("gamrepository", "gam backend", "repository connection")):
        add_role("repository_or_backend_support", "gam repository markers")
    if "gammenu" in haystack or "menu" in haystack and "gam" in haystack:
        add_role("menu_security_bridge", "gam menu markers")

    if "k2bentityservices" in haystack:
        add_role("entity_services", "k2b entity services markers")
    if any(token in haystack for token in ("k2blistallmenusinitializations", "k2blistallstaticmenus", "faststartgammenuloader")):
        add_role("menu_initializer", "k2b menu initialization markers")
    if any(token in haystack for token in ("gamapplicationmenutok2bmultilevelmenu", "faststartgammenu", "gammenu")) and "k2b" in haystack:
        add_role("menu_gam_bridge", "k2b menu/gam bridge markers")
    if "aries" in haystack:
        add_role("design_system_aries", "aries design system markers")
    if any(token in haystack for token in ("k2btrnform", "k2bmenu", "pattern settings", "pattern")) and "k2b" in haystack:
        add_role("transaction_form_or_pattern_surface", "k2b pattern markers")

    if lower_name.startswith("ww") or ".ww" in lower_fqn or lower_fqn.startswith("ww"):
        add_role("workwith_surface", "ww workwith markers")
    if any(token in haystack for token in ("prompt", "filter", "searchwc", "managefilters", "savefilteras", "exportoptions")):
        add_role("prompt_or_filter", "wwp prompt/filter markers")
    if any(token in haystack for token in ("dynamicforms", "wwp_df_", "dynamicform")):
        add_role("dynamic_forms", "wwp dynamic forms markers")
    if "masterpage" in haystack:
        add_role("master_page", "wwp master page markers")
    if any(token in context_haystack for token in ("loadmenu_gammenu", "gamww", "gammenu")) and ("wwp" in haystack or "workwithplus" in haystack):
        add_role("gam_menu_surface", "wwp gam menu markers")
    if "wwpbaseobjects" in haystack:
        add_role("base_objects_infrastructure", "wwp base objects markers")

    framework_candidates: Counter[str] = Counter()
    for role in framework_roles:
        if role in {"application", "role_or_permission_surface", "menu_security_bridge", "repository_or_backend_support"}:
            framework_candidates["gam"] += 1
        elif role in {"entity_services", "menu_initializer", "menu_gam_bridge", "design_system_aries", "transaction_form_or_pattern_surface"}:
            framework_candidates["k2btools"] += 1
        elif role in {"workwith_surface", "prompt_or_filter", "dynamic_forms", "master_page", "gam_menu_surface", "base_objects_infrastructure"}:
            framework_candidates["workwithplus"] += 1

    primary_framework = "genexus"
    if framework_candidates:
        primary_framework = sorted(framework_candidates.items(), key=lambda item: (-item[1], item[0]))[0][0]
    elif framework_signals.frameworks and framework_signals.frameworks != ["genexus"]:
        primary_framework = next((framework for framework in framework_signals.frameworks if framework != "genexus"), "genexus")

    confidence = "high" if framework_roles else "medium" if primary_framework != "genexus" else "low"
    return {
        "primary_framework": primary_framework,
        "framework_roles": sorted(framework_roles),
        "signals": sorted(dict.fromkeys(signals)),
        "confidence": confidence,
    }


def classification_status(input_kind: str, semantic_family: str, confidence: str) -> str:
    if input_kind != "xpz":
        return "structural_only"
    if semantic_family in SUPPORTED_SEMANTIC_FAMILIES and confidence in {"high", "medium"}:
        return "semantic"
    return "structural_only"


def build_object_analysis(
    *,
    input_kind: str,
    name: str,
    fully_qualified_name: str,
    type_name: str,
    description: str,
    properties: dict[str, str],
    parts: list[ObjectPart],
    framework_signals: FrameworkSignals,
) -> tuple[str, str, dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any], dict[str, Any]]:
    declared_type_name, declared_type_source = resolve_declared_type_name(type_name, fully_qualified_name or name, input_kind=input_kind)
    semantic_family = semantic_family_from_declared_type(declared_type_name, fully_qualified_name or name)
    semantic_profile, confidence = extract_semantic_profile(
        semantic_family,
        declared_type_name,
        fully_qualified_name or name,
        properties,
        parts,
    )
    framework_profile = build_framework_profile(
        name,
        fully_qualified_name or name,
        description,
        properties,
        parts,
        framework_signals,
    )
    semantic_profile["reference_topics"] = sorted(
        dict.fromkeys(
            topic
            for topic in semantic_profile.get("reference_topics", []) + framework_topics_for_roles(framework_profile["framework_roles"])
            if topic in REFERENCE_TOPICS
        )
    )
    semantic_profile["reference_doc_ids"] = reference_doc_ids_for_topics(
        semantic_profile["reference_topics"],
        object_family=semantic_family,
        frameworks=framework_signals.frameworks,
    )
    object_role = object_role_for_family(semantic_family, declared_type_name, fully_qualified_name or name, properties)
    status = classification_status(input_kind, semantic_family, confidence)
    classification = {
        "declared_type_name": declared_type_name,
        "declared_type_source": declared_type_source,
        "semantic_family": semantic_family,
        "object_role": object_role,
        "confidence": confidence,
        "status": status,
    }
    structure_profile = build_structure_profile(properties, parts)
    selectors = {
        "name": name,
        "fully_qualified_name": fully_qualified_name or name,
        "guid": "",
        "declared_type_name": declared_type_name,
        "semantic_family": semantic_family,
        "primary_framework": framework_profile["primary_framework"],
    }
    return semantic_family, status, classification, semantic_profile, framework_profile, structure_profile, selectors


def mutation_support_for_parts(parts: list[ObjectPart], *, allow_mutation: bool) -> MutationSupport:
    if not allow_mutation:
        return MutationSupport(False, False, False)
    parts_with_source = [part for part in parts if part.has_source]
    return MutationSupport(
        supports_source=any(part.type_name == "Source" for part in parts_with_source) or len(parts_with_source) == 1,
        supports_properties=True,
        supports_part_source=bool(parts_with_source),
    )


def build_semantic_coverage(objects: list[GeneXusObject]) -> dict[str, Any]:
    family_counter = Counter(obj.semantic_family for obj in objects)
    confidence_counter = Counter((obj.classification or {}).get("confidence", "low") for obj in objects)
    object_role_counter = Counter((obj.classification or {}).get("object_role", "unknown") for obj in objects)
    framework_role_counter: Counter[str] = Counter()
    for obj in objects:
        for role in (obj.framework_profile or {}).get("framework_roles", []):
            framework_role_counter[role] += 1
    supported_families = sorted(
        {
            obj.semantic_family
            for obj in objects
            if obj.semantic_status == "semantic" and obj.semantic_family in SUPPORTED_SEMANTIC_FAMILIES
        }
    )
    structural_only_families = sorted(
        {
            obj.semantic_family
            for obj in objects
            if obj.semantic_status != "semantic" and obj.semantic_family in SUPPORTED_SEMANTIC_FAMILIES
        }
    )
    unsupported_families = sorted(family for family in family_counter if family not in SUPPORTED_SEMANTIC_FAMILIES and family != "unknown")
    return {
        "supported_families": supported_families,
        "structural_only_families": structural_only_families,
        "unsupported_families": unsupported_families,
        "objects_with_semantic_support": sum(1 for obj in objects if obj.semantic_status == "semantic"),
        "objects_with_structural_only": sum(1 for obj in objects if obj.semantic_status != "semantic"),
        "family_counts": dict(sorted(family_counter.items())),
        "confidence_counts": dict(sorted(confidence_counter.items())),
        "object_role_counts": dict(sorted(object_role_counter.items())),
        "framework_role_counts": dict(sorted(framework_role_counter.items())),
    }


def compatibility_targets_for_snapshot(snapshot: KnowledgeBaseSnapshot | XpzSnapshot) -> list[str]:
    targets = list(SUPPORTED_COMPATIBILITY_TARGETS)
    lower_frameworks = {framework.lower() for framework in snapshot.frameworks_detected}
    if "gam" in lower_frameworks:
        targets.append("gam")
    if "k2btools" in lower_frameworks:
        targets.append("k2btools")
    if "workwithplus" in lower_frameworks:
        targets.append("wwp-web")
    return sorted(dict.fromkeys(targets))


def navigation_context_for_path(navigation_path: str) -> dict[str, str]:
    normalized = (navigation_path or "").replace("\\", "/").strip("/")
    segments = [segment for segment in normalized.split("/") if segment]
    module = segments[-2] if len(segments) >= 2 else ""
    hotspot = "/".join(segments[:4]) if len(segments) >= 4 else normalized
    return {
        "normalized_path": normalized,
        "module": module,
        "hotspot": hotspot,
    }


def object_delta_summary(obj: GeneXusObject) -> dict[str, Any]:
    return {
        "name": obj.name,
        "fully_qualified_name": obj.fully_qualified_name,
        "semantic_family": obj.semantic_family,
        "semantic_status": obj.semantic_status,
        "object_role": (obj.classification or {}).get("object_role", "unknown"),
        "summary": (obj.semantic_profile or {}).get("summary", ""),
        "framework_roles": list((obj.framework_profile or {}).get("framework_roles", [])),
        "reference_topics": list((obj.semantic_profile or {}).get("reference_topics", [])),
        "reference_doc_ids": list((obj.semantic_profile or {}).get("reference_doc_ids", [])),
    }


def kb_candidate_target_entry(obj: GeneXusObject) -> dict[str, Any]:
    navigation_context = navigation_context_for_path(str(obj.metadata.get("navigation_path", "")))
    framework_roles = list((obj.framework_profile or {}).get("framework_roles", []))
    priority = 1
    reasons = [f"semantic_family={obj.semantic_family}"]
    if framework_roles:
        priority += 2
        reasons.append(f"framework_roles={','.join(framework_roles)}")
    if obj.semantic_family in {"api", "procedure", "transaction", "web_panel"}:
        priority += 1
        reasons.append("central_family")
    if obj.semantic_status == "semantic":
        priority += 1
        reasons.append("semantic_coverage")
    if navigation_context["module"]:
        priority += 1
        reasons.append(f"module={navigation_context['module']}")
    return {
        "name": obj.name,
        "fully_qualified_name": obj.fully_qualified_name,
        "type_name": obj.type_name,
        "semantic_family": obj.semantic_family,
        "semantic_status": obj.semantic_status,
        "object_role": (obj.classification or {}).get("object_role", "unknown"),
        "framework_roles": framework_roles,
        "navigation_path": navigation_context["normalized_path"],
        "module": navigation_context["module"],
        "hotspot": navigation_context["hotspot"],
        "priority": priority,
        "selectors": obj.selectors,
        "reference_topics": list((obj.semantic_profile or {}).get("reference_topics", [])),
        "reference_doc_ids": list((obj.semantic_profile or {}).get("reference_doc_ids", [])),
        "evidence_sources": ["nav_objs.xml"],
        "reasoning": reasons,
        "xpz_handoff": {
            "strategy": "export_or_create_xpz_then_plan_mutation",
            "suggested_target": obj.fully_qualified_name or obj.name,
            "validate_after_export": [
                "confirm target object exists in XPZ",
                "confirm semantic family and framework roles remain consistent",
                "confirm the requested mutation surface is supported",
            ],
            "ambiguity_status": "structural_only" if obj.semantic_status != "semantic" else "resolved",
        },
    }


def build_kb_evidence_pack(
    snapshot: KnowledgeBaseSnapshot,
    report: dict[str, Any],
    navigation_entries: list[dict[str, Any]],
    *,
    actual_kb_dir: Path,
) -> dict[str, Any]:
    candidate_targets = sorted(
        (kb_candidate_target_entry(obj) for obj in snapshot.objects),
        key=lambda item: (-item["priority"], item["name"].lower()),
    )
    source_coverage = {
        "model.ini": (actual_kb_dir / "model.ini").exists(),
        "knowledgebase.connection": (actual_kb_dir / "knowledgebase.connection").exists(),
        "gxw": bool(report.get("genexus_version", {}).get("file")),
        "nav_objs.xml": (actual_kb_dir / "nav_objs.xml").exists(),
        "iar_objs.xml": (actual_kb_dir / "iar_objs.xml").exists(),
        "gxrestspc": (actual_kb_dir / "GXRESTSPC").exists(),
        "user_controls": (actual_kb_dir / "UserControls").exists(),
        "css_libraries": (actual_kb_dir / "CSSLibraries").exists(),
    }
    module_counter = Counter(item["module"] or "<unknown>" for item in candidate_targets)
    hotspot_counter = Counter(item["hotspot"] or "<unknown>" for item in candidate_targets)
    return {
        "support_model": "kb_read_only_support",
        "compatibility_targets": compatibility_targets_for_snapshot(snapshot),
        "indexes_detected": {
            "model_ini": source_coverage["model.ini"],
            "knowledgebase_connection": source_coverage["knowledgebase.connection"],
            "gxw": source_coverage["gxw"],
            "nav_objs": source_coverage["nav_objs.xml"] and bool(navigation_entries),
            "iar_objs": source_coverage["iar_objs.xml"],
        },
        "source_coverage": source_coverage,
        "coverage_available": {
            "object_count": snapshot.object_count,
            "semantic_coverage": snapshot.semantic_coverage,
            "frameworks_detected": snapshot.frameworks_detected,
        },
        "framework_signals": {
            "k2btools": report.get("k2b_signals", {}),
            "workwithplus": report.get("wwp_signals", {}),
            "gam": report.get("gam_signals", {}),
        },
        "configuration": {
            "design_system": report.get("design_system", {}),
            "security": report.get("security", {}),
            "data_stores": report.get("data_stores", []),
            "genexus_version": report.get("genexus_version", {}),
        },
        "inventory_summary": {
            "top_modules": dict(module_counter.most_common(8)),
            "top_hotspots": dict(hotspot_counter.most_common(8)),
        },
        "candidate_targets": candidate_targets,
        "support_limits": [
            "KB remains read-only support; mutations and writable deliverables require XPZ artifacts.",
            "Use the KB evidence pack for target resolution, framework context, and XPZ work preparation.",
            "Evidence quality falls back to structural-only whenever the KB does not expose enough metadata for semantic confirmation.",
        ],
        "preparar_trabalho_xpz": {
            "supported": True,
            "strategy": "resolve context in KB, then create or export XPZ before planning mutations",
            "candidate_count": len(candidate_targets),
        },
        "interpretation_risks": list(snapshot.risks),
    }


def frameworks_detected_for_objects(objects: list[GeneXusObject]) -> list[str]:
    frameworks = {"genexus"}
    for obj in objects:
        frameworks.update(obj.framework_signals.frameworks)
    return sorted(frameworks)


def detect_input_kind(path: Path) -> str:
    if path.is_dir():
        if (path / "model.ini").exists():
            return "kb"
        return "mixed_directory"
    return "xpz"


def snapshot_kb_input(kb_dir: Path) -> KnowledgeBaseSnapshot:
    kb_target = resolve_kb_target(kb_dir)
    report = inspect_kb(kb_target.actual_path, display_kb_directory=kb_target.display_path)
    warnings: list[str] = list(report.get("warnings", []))
    navigation_entries = parse_navigation_index(kb_target.actual_path, warnings=[])
    objects: list[GeneXusObject] = []
    for entry in navigation_entries:
        inferred_type_name = infer_navigation_type_name(entry["name"])
        framework_map = {
            "custom": "genexus",
            "k2b": "k2btools",
            "wwp": "workwithplus",
            "gam": "gam",
        }
        object_frameworks = ["genexus"]
        for family in entry["families"]:
            mapped = framework_map.get(family)
            if mapped and mapped not in object_frameworks:
                object_frameworks.append(mapped)
        framework_signals = FrameworkSignals(frameworks=object_frameworks, reasons=["navigation index"])
        semantic_family, semantic_status, classification, semantic_profile, framework_profile, structure_profile, selectors = build_object_analysis(
            input_kind="kb",
            name=entry["name"],
            fully_qualified_name=entry["name"],
            type_name=inferred_type_name,
            description="",
            properties={},
            parts=[],
            framework_signals=framework_signals,
        )
        objects.append(
            GeneXusObject(
                name=entry["name"],
                fully_qualified_name=entry["name"],
                guid="",
                type_name=inferred_type_name,
                description="",
                semantic_family=semantic_family,
                semantic_status=semantic_status,
                mutation_support=MutationSupport(False, False, False),
                framework_signals=framework_signals,
                classification=classification,
                semantic_profile=semantic_profile,
                framework_profile=framework_profile,
                structure_profile=structure_profile,
                selectors={**selectors, "guid": ""},
                metadata={"navigation_path": entry["navigation_path"]},
            )
        )

    frameworks_detected = ["genexus"]
    if report["k2b_signals"]["status"]["value"] == "Active":
        frameworks_detected.append("k2btools")
    if report["wwp_signals"]["navigation"]["match_count"] > 0:
        frameworks_detected.append("workwithplus")
    if report["gam_signals"]["data_store"]["present"]:
        frameworks_detected.append("gam")
    if any("gam" in entry["name"].lower() or "gam" in entry["navigation_path"].lower() for entry in navigation_entries):
        frameworks_detected.append("gam")

    frameworks_detected = sorted(set(frameworks_detected) | set(frameworks_detected_for_objects(objects)))

    provisional_snapshot = KnowledgeBaseSnapshot(
        input_kind="kb",
        input_path=report["kb_directory"],
        detected_version=report["genexus_version"],
        frameworks_detected=frameworks_detected,
        semantic_coverage=build_semantic_coverage(objects),
        object_count=len(objects),
        objects=objects,
        risks=[
            "KB inputs are read-only support only; use them for inspection, target resolution, and evidence.",
            "Create or export an XPZ artifact before applying mutations or generating writable deliverables.",
        ],
        warnings=warnings,
        metadata={
            "design_system": report["design_system"],
            "security": report["security"],
            "data_stores": report["data_stores"],
        },
    )
    provisional_snapshot.metadata.update(
        {
            "compatibility": compatibility_targets_for_snapshot(provisional_snapshot),
            "compatibility_targets": compatibility_targets_for_snapshot(provisional_snapshot),
            "support_limits": [
                "KB remains read-only support; writable outputs require XPZ artifacts.",
                "Use candidate targets and evidence to prepare the XPZ workflow before mutation.",
            ],
        }
    )
    refresh_object_reference_docs(provisional_snapshot)
    evidence_pack = build_kb_evidence_pack(
        provisional_snapshot,
        report,
        navigation_entries,
        actual_kb_dir=kb_target.actual_path,
    )
    provisional_snapshot.metadata["candidate_targets"] = evidence_pack["candidate_targets"]
    provisional_snapshot.metadata["evidence"] = evidence_pack
    provisional_snapshot.metadata["evidence_pack"] = evidence_pack
    return provisional_snapshot


def snapshot_mixed_directory(path: Path) -> KnowledgeBaseSnapshot:
    nested_inputs: list[dict[str, str]] = []
    for child in sorted(path.iterdir()):
        if child.is_dir() and (child / "model.ini").exists():
            nested_inputs.append({"kind": "kb", "path": child.name})
        elif child.is_file() and child.suffix.lower() in {".xpz", ".xml"}:
            nested_inputs.append({"kind": "xpz", "path": child.name})

    return KnowledgeBaseSnapshot(
        input_kind="mixed_directory",
        input_path=path.name,
        detected_version={},
        frameworks_detected=[],
        semantic_coverage={
            "supported_families": [],
            "structural_only_families": [],
            "unsupported_families": [],
            "objects_with_semantic_support": 0,
            "objects_with_structural_only": 0,
            "family_counts": {},
            "confidence_counts": {},
            "object_role_counts": {},
            "framework_role_counts": {},
        },
        object_count=0,
        objects=[],
        risks=["Mixed directories are inventoried, not mutated directly."],
        warnings=["Directory does not look like a standalone KB. Nested inputs were listed instead."],
        metadata={"nested_inputs": nested_inputs},
    )


def parse_xpz_parts(obj: ET.Element, part_type_names: dict[str, str]) -> list[ObjectPart]:
    parts: list[ObjectPart] = []
    for part in obj.findall("./Part"):
        type_guid = part.attrib.get("type", "")
        type_name = part_type_names.get(type_guid, type_guid or "Unknown")
        source_text = part.findtext("Source", default="")
        parts.append(
            ObjectPart(
                type_name=type_name,
                type_guid=type_guid,
                properties=PropertyBag(parse_object_properties(part.find("Properties"))),
                has_source=bool(source_text.strip()),
                source_text=source_text if source_text.strip() else None,
                source_hash=sha1_text(source_text) if source_text.strip() else None,
                source_line_count=len(source_text.splitlines()) if source_text.strip() else 0,
            )
        )
    return parts


def parse_xpz_objects(root: ET.Element, dependency_graph: DependencyGraph) -> list[GeneXusObject]:
    objects: list[GeneXusObject] = []
    for obj in root.findall("./Objects/Object"):
        name = obj.attrib.get("name", "")
        fully_qualified_name = obj.attrib.get("fullyQualifiedName", "") or name
        type_guid = obj.attrib.get("type", "")
        type_name = dependency_graph.object_type_names.get(type_guid, type_guid or "Unknown")
        description = obj.attrib.get("description", "")
        properties = parse_object_properties(obj.find("Properties"))
        parts = parse_xpz_parts(obj, dependency_graph.part_type_names)
        framework_signals = detect_framework_signals_for_text(
            name,
            fully_qualified_name,
            description,
            *properties.values(),
            *(part.source_text or "" for part in parts),
        )
        semantic_family, semantic_status, classification, semantic_profile, framework_profile, structure_profile, selectors = build_object_analysis(
            input_kind="xpz",
            name=name,
            fully_qualified_name=fully_qualified_name,
            type_name=type_name,
            description=description,
            properties=properties,
            parts=parts,
            framework_signals=framework_signals,
        )
        objects.append(
            GeneXusObject(
                name=name,
                fully_qualified_name=fully_qualified_name,
                guid=obj.attrib.get("guid", ""),
                type_name=type_name,
                description=description,
                semantic_family=semantic_family,
                semantic_status=semantic_status,
                mutation_support=mutation_support_for_parts(parts, allow_mutation=True),
                properties=PropertyBag(properties),
                parts=parts,
                framework_signals=framework_signals,
                classification=classification,
                semantic_profile=semantic_profile,
                framework_profile=framework_profile,
                structure_profile=structure_profile,
                selectors={**selectors, "guid": obj.attrib.get("guid", "")},
                metadata={
                    "last_update": obj.attrib.get("lastUpdate", ""),
                    "user": obj.attrib.get("user", ""),
                },
            )
        )
    return objects


def snapshot_xpz_input(path: Path) -> XpzSnapshot:
    xml_name, xml_text = read_export_xml(path)
    root = ET.fromstring(xml_text)
    object_type_names, part_type_names = xpz_dependency_maps(root)
    dependency_graph = DependencyGraph(object_type_names=object_type_names, part_type_names=part_type_names)
    objects = parse_xpz_objects(root, dependency_graph)
    kmw = root.find("./KMW")
    version_node = root.find("./Source/Version")
    detected_version = {
        "kmw_major": kmw.findtext("MajorVersion", default="").strip() if kmw is not None else "",
        "kmw_minor": kmw.findtext("MinorVersion", default="").strip() if kmw is not None else "",
        "kmw_build": kmw.findtext("Build", default="").strip() if kmw is not None else "",
        "knowledge_base_version": (version_node.attrib.get("name", "") if version_node is not None else ""),
        "xml_entry": path.name if path.suffix.lower() == ".xpz" else xml_name,
    }
    snapshot = XpzSnapshot(
        input_kind="xpz",
        input_path=path.name,
        detected_version=detected_version,
        frameworks_detected=frameworks_detected_for_objects(objects),
        semantic_coverage=build_semantic_coverage(objects),
        object_count=len(objects),
        objects=objects,
        risks=[],
        warnings=[],
        metadata={"xml_entry": xml_name, "dependency_graph": asdict(dependency_graph)},
    )
    snapshot.metadata["compatibility_targets"] = compatibility_targets_for_snapshot(snapshot)
    snapshot.metadata["support_model"] = "xpz_first_mutation"
    snapshot.metadata["evidence_pack"] = {
        "support_model": "xpz_roundtrip_mutation",
        "compatibility_targets": snapshot.metadata["compatibility_targets"],
        "roundtrip_contract": "parse_normalize_mutate_serialize_reparse",
        "critical_families_for_real_certification": sorted(CRITICAL_FAMILIES_FOR_REAL_CERTIFICATION),
        "object_count": snapshot.object_count,
    }
    refresh_object_reference_docs(snapshot)
    return snapshot


def snapshot_genexus_input(path: Path | str) -> KnowledgeBaseSnapshot | XpzSnapshot:
    input_path = Path(path)
    if not input_path.exists():
        raise FileNotFoundError(f"Input path not found: {input_path}")
    input_kind = detect_input_kind(input_path)
    if input_kind == "kb":
        return snapshot_kb_input(input_path)
    if input_kind == "mixed_directory":
        return snapshot_mixed_directory(input_path)
    return snapshot_xpz_input(input_path)


def object_summary_for_catalog(obj: GeneXusObject) -> dict[str, Any]:
    return {
        "name": obj.name,
        "fully_qualified_name": obj.fully_qualified_name,
        "type_name": obj.type_name,
        "description": obj.description,
        "semantic_family": obj.semantic_family,
        "semantic_status": obj.semantic_status,
        "frameworks": obj.framework_signals.frameworks,
        "mutation_support": asdict(obj.mutation_support),
        "part_types": [part.type_name for part in obj.parts],
        "classification": obj.classification,
        "semantic_profile": obj.semantic_profile,
        "framework_profile": obj.framework_profile,
        "structure_profile": obj.structure_profile,
        "selectors": obj.selectors,
    }


def object_summary_for_snapshot(obj: GeneXusObject) -> dict[str, Any]:
    return {
        "name": obj.name,
        "fully_qualified_name": obj.fully_qualified_name,
        "type_name": obj.type_name,
        "description": obj.description,
        "semantic_family": obj.semantic_family,
        "semantic_status": obj.semantic_status,
        "frameworks": obj.framework_signals.frameworks,
        "mutation_support": asdict(obj.mutation_support),
        "part_types": [part.type_name for part in obj.parts],
        "classification": obj.classification,
        "semantic_profile": obj.semantic_profile,
        "framework_profile": obj.framework_profile,
        "structure_profile": obj.structure_profile,
        "selectors": obj.selectors,
        "metadata": obj.metadata,
    }


def snapshot_to_dict(snapshot: KnowledgeBaseSnapshot | XpzSnapshot) -> dict[str, Any]:
    return {
        "generated_at_utc": now_utc(),
        "snapshot_schema_version": PLATFORM_SCHEMA_VERSION,
        "input_kind": snapshot.input_kind,
        "input_path": snapshot.input_path,
        "detected_version": snapshot.detected_version,
        "frameworks_detected": snapshot.frameworks_detected,
        "semantic_coverage": snapshot.semantic_coverage,
        "object_count": snapshot.object_count,
        "objects": [object_summary_for_snapshot(obj) for obj in snapshot.objects],
        "risks": snapshot.risks,
        "warnings": snapshot.warnings,
        "metadata": snapshot.metadata,
    }


def refresh_object_reference_docs(snapshot: KnowledgeBaseSnapshot | XpzSnapshot) -> None:
    compatibility = compatibility_targets_for_snapshot(snapshot)
    for obj in snapshot.objects:
        topics = list((obj.semantic_profile or {}).get("reference_topics", []))
        obj.semantic_profile["reference_doc_ids"] = reference_doc_ids_for_topics(
            topics,
            object_family=obj.semantic_family,
            frameworks=obj.framework_signals.frameworks,
            compatibility=compatibility,
        )


def resolve_target_object(snapshot: KnowledgeBaseSnapshot | XpzSnapshot, target: str) -> tuple[GeneXusObject | None, list[str]]:
    matches = [
        obj
        for obj in snapshot.objects
        if obj.name == target or obj.fully_qualified_name == target
    ]
    if not matches:
        return None, [f"Target object '{target}' was not found in the snapshot."]
    if len(matches) > 1:
        return None, [f"Target object '{target}' is ambiguous in the snapshot."]
    return matches[0], []


def request_candidates_from_keyword(snapshot: KnowledgeBaseSnapshot | XpzSnapshot, request_text: str) -> list[GeneXusObject]:
    request_lower = request_text.lower()
    candidates: list[tuple[int, GeneXusObject]] = []
    for obj in snapshot.objects:
        score = 0
        haystack = " ".join(
            [
                obj.name.lower(),
                obj.fully_qualified_name.lower(),
                obj.semantic_family.lower(),
                " ".join((obj.framework_profile or {}).get("framework_roles", [])),
                " ".join((obj.semantic_profile or {}).get("evidence", [])),
            ]
        )
        if "menu" in request_lower and "menu" in haystack:
            score += 3
        if "api" in request_lower and obj.semantic_family == "api":
            score += 3
        if any(term in request_lower for term in ("transaction", "transacao", "bc", "business component")) and obj.semantic_family == "transaction":
            score += 3
        if any(term in request_lower for term in ("procedure", "procedimento", "source", "fonte")) and obj.semantic_family == "procedure":
            score += 2
        if any(term in request_lower for term in ("panel", "web panel", "tela")) and obj.semantic_family == "web_panel":
            score += 2
        if score:
            candidates.append((score, obj))
    return [obj for _, obj in sorted(candidates, key=lambda item: (-item[0], item[1].name.lower()))]


def resolve_request_target(snapshot: KnowledgeBaseSnapshot | XpzSnapshot, request_text: str) -> tuple[GeneXusObject | None, list[str], list[str]]:
    request_lower = request_text.lower()
    exact_matches = [
        obj
        for obj in snapshot.objects
        if obj.name.lower() in request_lower or obj.fully_qualified_name.lower() in request_lower
    ]
    if len(exact_matches) == 1:
        return exact_matches[0], [], [f"Target resolved from direct request mention: {exact_matches[0].name}"]
    if len(exact_matches) > 1:
        names = sorted(dict.fromkeys(obj.name for obj in exact_matches))
        return None, names, [f"Multiple direct target mentions found: {', '.join(names)}"]

    keyword_matches = request_candidates_from_keyword(snapshot, request_text)
    if len(keyword_matches) > 1:
        names = sorted(dict.fromkeys(obj.name for obj in keyword_matches[:10]))
        return None, names, [f"Multiple semantic candidates found: {', '.join(names)}"]
    if len(keyword_matches) == 1:
        names = sorted(dict.fromkeys(obj.name for obj in keyword_matches))
        return None, names, [f"Request requires an explicit target mention; inferred candidate: {keyword_matches[0].name}"]
    return None, [], ["No target object could be resolved from the natural-language request."]


def extract_request_value(request_text: str, *, keywords: list[str]) -> str:
    request = request_text.strip()
    lower_request = request.lower()
    for keyword in keywords:
        index = lower_request.find(keyword)
        if index >= 0:
            value = request[index + len(keyword) :].strip(" :.-\n\t")
            return value.strip("`\"'")
    return ""


def interpret_natural_language_intent(
    snapshot: KnowledgeBaseSnapshot | XpzSnapshot,
    request_text: str,
) -> ChangeIntent:
    normalized_request = request_text.strip()
    if not normalized_request:
        raise ValueError("Natural-language request must not be empty.")

    target_object, target_candidates, evidence_refs = resolve_request_target(snapshot, normalized_request)
    errors: list[str] = []
    operations: list[dict[str, Any]] = []
    ambiguity_status = "resolved"
    target_name = target_object.name if target_object is not None else ""
    lower_request = normalized_request.lower()

    if target_object is None:
        ambiguity_status = "ambiguous" if target_candidates else "unresolved"
        if target_candidates:
            errors.append(
                "Natural-language request is ambiguous; plausible targets: "
                + ", ".join(target_candidates)
                + "."
            )
        else:
            errors.append("Natural-language request did not resolve to a target object in the snapshot.")
    elif "description" in lower_request or "descricao" in lower_request:
        property_match = re.search(
            r"(?i)(?:description|descricao)\s+de\s+[A-Za-z0-9_.]+\s+(?:por|para)\s+(.+)$",
            normalized_request,
        )
        property_value = property_match.group(1).strip() if property_match else ""
        if not property_value:
            errors.append("Natural-language request did not provide the new Description value.")
        else:
            operations.append(
                {
                    "kind": "set_property",
                    "target": target_name,
                    "property_name": "Description",
                    "property_value": property_value,
                }
            )
            evidence_refs.append("Operation interpreted as Description update")
    elif "part" in lower_request or "parte" in lower_request:
        part_match = re.search(
            r"(?i)(?:part|parte)\s+([A-Za-z][A-Za-z ]+?)\s+de\s+[A-Za-z0-9_.]+\s+(?:por|para)\s+(.+)$",
            normalized_request,
        )
        part_type_name = normalize_whitespace(part_match.group(1)) if part_match else ""
        source_text = part_match.group(2).strip() if part_match else ""
        if not part_type_name or not source_text:
            errors.append("Natural-language request did not provide both the target part and the replacement source text.")
        else:
            operations.append(
                {
                    "kind": "replace_part_source",
                    "target": target_name,
                    "part_type_name": part_type_name,
                    "source_text": source_text,
                }
            )
            evidence_refs.append(f"Operation interpreted as part-source replacement for {part_type_name}")
    elif any(term in lower_request for term in ("source", "fonte", "codigo", "código", "body")):
        source_match = re.search(
            r"(?i)(?:source|fonte|codigo|código|body)\s+de\s+[A-Za-z0-9_.]+\s+(?:por|para)\s+(.+)$",
            normalized_request,
        )
        source_text = source_match.group(1).strip() if source_match else ""
        if not source_text:
            source_text = extract_request_value(
                normalized_request,
                keywords=["source por", "source para", "fonte por", "fonte para", "codigo por", "codigo para", "código por", "código para"],
            )
        if not source_text:
            errors.append("Natural-language request did not provide replacement source text.")
        else:
            operations.append(
                {
                    "kind": "replace_source",
                    "target": target_name,
                    "source_text": source_text,
                }
            )
            evidence_refs.append("Operation interpreted as source replacement")
    else:
        errors.append("Natural-language request did not map to a supported mutation kind.")

    return ChangeIntent(
        target=target_name,
        operations=operations,
        source_kind="natural_language",
        request_text=normalized_request,
        normalized_request=normalize_whitespace(normalized_request),
        ambiguity_status=ambiguity_status,
        target_candidates=target_candidates,
        evidence_refs=evidence_refs,
        errors=errors,
    )


def normalize_change_intent(payload: dict[str, Any]) -> ChangeIntent:
    target = str(payload.get("target", "")).strip()
    operations = payload.get("operations", [])
    if not target:
        raise ValueError("Change intent must include a non-empty 'target'.")
    if not isinstance(operations, list) or not operations:
        raise ValueError("Change intent must include a non-empty 'operations' list.")
    return ChangeIntent(
        target=target,
        operations=operations,
        source_kind="structured_intent",
        request_text=str(payload.get("request_text", "")).strip(),
        normalized_request=normalize_whitespace(str(payload.get("request_text", "")).strip()),
    )


def plan_change(input_path: Path, intent_payload: dict[str, Any]) -> ChangePlan:
    snapshot = snapshot_genexus_input(input_path)
    if str(intent_payload.get("request", "")).strip():
        intent = interpret_natural_language_intent(snapshot, str(intent_payload.get("request", "")))
        target_object = next((obj for obj in snapshot.objects if obj.name == intent.target), None) if intent.target else None
        errors = list(intent.errors)
    else:
        intent = normalize_change_intent(intent_payload)
        target_object, errors = resolve_target_object(snapshot, intent.target)
    preconditions: list[str] = []
    postconditions: list[str] = []
    risks = list(snapshot.risks)
    normalized_operations: list[dict[str, Any]] = []
    evidence_refs = list(intent.evidence_refs)
    supported = not errors and intent.ambiguity_status == "resolved"
    ambiguity_status = intent.ambiguity_status

    if snapshot.input_kind != "xpz":
        supported = False
        errors.append(
            "KB inputs are read-only support only in the current platform; create or export an XPZ artifact before mutation."
        )

    for operation in intent.operations:
        kind = str(operation.get("kind", "")).strip()
        normalized: dict[str, Any] = {"kind": kind, "target": intent.target}
        if kind == "replace_source":
            if target_object is None or not target_object.mutation_support.supports_source:
                supported = False
                errors.append(f"Target '{intent.target}' does not support source replacement.")
                continue
            normalized["source_text"] = str(operation.get("source_text", ""))
            preconditions.append("target object exposes a mutable Source part")
            postconditions.append("object source updated")
        elif kind == "replace_part_source":
            part_type_name = str(operation.get("part_type_name", "")).strip()
            if not part_type_name:
                supported = False
                errors.append("replace_part_source requires 'part_type_name'.")
                continue
            if target_object is None or not target_object.mutation_support.supports_part_source:
                supported = False
                errors.append(f"Target '{intent.target}' does not support part source replacement.")
                continue
            normalized["part_type_name"] = part_type_name
            normalized["source_text"] = str(operation.get("source_text", ""))
            preconditions.append(f"target object exposes a mutable part '{part_type_name}'")
            postconditions.append("target part source updated")
        elif kind == "set_property":
            property_name = str(operation.get("property_name", "")).strip()
            if not property_name:
                supported = False
                errors.append("set_property requires 'property_name'.")
                continue
            normalized["property_name"] = property_name
            normalized["property_value"] = str(operation.get("property_value", ""))
            preconditions.append("target object accepts top-level properties")
            postconditions.append("target property updated")
        else:
            supported = False
            errors.append(f"Unsupported mutation kind '{kind}'.")
            continue
        normalized_operations.append(normalized)

    if target_object is not None and target_object.semantic_status != "semantic":
        risks.append(f"Target '{target_object.name}' is only available with structural coverage.")
    if target_object is not None:
        evidence_refs.append(f"Target selectors resolved for {target_object.name}")
        evidence_refs.extend(
            f"semantic_evidence: {item}"
            for item in list((target_object.semantic_profile or {}).get("evidence", []))[:3]
        )

    fingerprint_payload = {
        "input_kind": snapshot.input_kind,
        "input_path": snapshot.input_path,
        "target": intent.target,
        "operations": normalized_operations,
        "request_text": intent.request_text,
        "source_kind": intent.source_kind,
    }
    plan_fingerprint = stable_payload_hash(fingerprint_payload)
    reference_topics = list((target_object.semantic_profile or {}).get("reference_topics", [])) if target_object is not None else []
    reference_doc_ids = list((target_object.semantic_profile or {}).get("reference_doc_ids", [])) if target_object is not None else []
    request_id = stable_payload_hash(
        {
            "input_snapshot_ref": snapshot_ref(snapshot),
            "request_text": intent.request_text,
            "target": intent.target,
            "operations": normalized_operations,
        }
    )[:12]
    risk_summary = {
        "risk_count": len(sorted(set(risks))),
        "items": sorted(set(risks)),
        "needs_real_certification": bool(
            target_object
            and (
                target_object.semantic_family in CRITICAL_FAMILIES_FOR_REAL_CERTIFICATION
                or set((target_object.framework_profile or {}).get("framework_roles", []))
                & CRITICAL_FRAMEWORK_ROLES_FOR_REAL_CERTIFICATION
            )
        ),
    }

    return ChangePlan(
        supported=supported,
        input_kind=snapshot.input_kind,
        input_path=snapshot.input_path,
        target_object=object_summary_for_catalog(target_object) if target_object is not None else None,
        operations=normalized_operations,
        preconditions=sorted(set(preconditions)),
        postconditions=sorted(set(postconditions)),
        risks=sorted(set(risks)),
        errors=errors,
        plan_id=plan_fingerprint[:12],
        request_id=request_id,
        request_text=intent.request_text,
        input_snapshot_ref=snapshot_ref(snapshot),
        resolved_intent={
            "target": intent.target,
            "source_kind": intent.source_kind,
            "normalized_request": intent.normalized_request,
            "target_candidates": intent.target_candidates,
            "operations": normalized_operations,
            "operation_count": len(normalized_operations),
        },
        target_selectors=dict(target_object.selectors) if target_object is not None else {},
        evidence_refs=sorted(dict.fromkeys(ref for ref in evidence_refs if ref)),
        reference_topics=reference_topics,
        reference_doc_ids=reference_doc_ids,
        risk_summary=risk_summary,
        ambiguity_status=ambiguity_status,
        compatibility_targets=compatibility_targets_for_snapshot(snapshot),
    )


def part_name_map(root: ET.Element) -> dict[str, str]:
    _, part_type_names = xpz_dependency_maps(root)
    return part_type_names


def set_named_part_source(obj: ET.Element, part_type_names: dict[str, str], part_type_name: str, source_text: str) -> None:
    matches = [
        part
        for part in obj.findall("./Part")
        if part_type_names.get(part.attrib.get("type", ""), part.attrib.get("type", "")) == part_type_name
    ]
    if not matches:
        raise ValueError(f"Object '{obj.attrib.get('name', '')}' does not contain a part named '{part_type_name}'.")
    if len(matches) > 1:
        raise ValueError(f"Object '{obj.attrib.get('name', '')}' contains multiple parts named '{part_type_name}'.")
    source_node = matches[0].find("Source")
    if source_node is None:
        source_node = ET.SubElement(matches[0], "Source")
    source_node.text = source_text


def apply_operations_to_root(root: ET.Element, operations: list[dict[str, Any]]) -> list[str]:
    part_type_names = part_name_map(root)
    changed_objects: list[str] = []
    for operation in operations:
        target = str(operation.get("target", "")).strip()
        kind = str(operation.get("kind", "")).strip()
        obj = find_object(root, target)
        if kind == "replace_source":
            set_source_text(obj, part_type_names, str(operation.get("source_text", "")))
        elif kind == "replace_part_source":
            set_named_part_source(
                obj,
                part_type_names,
                str(operation.get("part_type_name", "")),
                str(operation.get("source_text", "")),
            )
        elif kind == "set_property":
            set_property(obj, str(operation.get("property_name", "")), str(operation.get("property_value", "")))
        else:
            raise ValueError(f"Unsupported mutation kind '{kind}'.")
        if target and target not in changed_objects:
            changed_objects.append(target)
    return changed_objects


def xml_encoding_from_text(xml_text: str) -> str:
    match = XML_DECLARATION_ENCODING_PATTERN.search(xml_text[:200])
    if match is None:
        return "utf-8"
    return match.group(1).lower()


def bundle_paths(bundle_dir: Path) -> dict[str, Path]:
    return {
        "bundle_manifest": bundle_dir / "bundle-manifest.json",
        "real_certification_log": bundle_dir / "real-certification.log",
        "resolved_plan": bundle_dir / "resolved-plan.json",
        "diff": bundle_dir / "diff.json",
        "validation_report": bundle_dir / "validation-report.json",
        "certification_report": bundle_dir / "certification-report.json",
    }


def roundtrip_stable_for_xpz(path: Path) -> bool:
    xml_name, xml_text = read_export_xml(path)
    root = ET.fromstring(xml_text)
    roundtrip_path = workspace_temp_parent() / f"roundtrip-{uuid4().hex}.xpz"
    try:
        write_xpz(path, xml_name, root, roundtrip_path)
        return compare_snapshots(path, roundtrip_path)["diff"]["changed_object_count"] == 0
    finally:
        if roundtrip_path.exists():
            roundtrip_path.unlink()


def idempotent_reapply_for_plan(path: Path, plan_payload: dict[str, Any]) -> bool:
    xml_name, xml_text = read_export_xml(path)
    root = ET.fromstring(xml_text)
    apply_operations_to_root(root, list(plan_payload.get("operations", [])))
    candidate_path = workspace_temp_parent() / f"idempotent-{uuid4().hex}.xpz"
    try:
        write_xpz(path, xml_name, root, candidate_path)
        return compare_snapshots(path, candidate_path)["diff"]["changed_object_count"] == 0
    finally:
        if candidate_path.exists():
            candidate_path.unlink()


def operation_has_replay_material(operation: dict[str, Any]) -> bool:
    kind = str(operation.get("kind", "")).strip()
    if kind == "replace_source":
        return "source_text" in operation
    if kind == "replace_part_source":
        return "part_type_name" in operation and "source_text" in operation
    if kind == "set_property":
        return "property_name" in operation and ("property_value" in operation or str(operation.get("property_name", "")) == "Description")
    return False


def plan_is_replayable(plan_payload: dict[str, Any]) -> bool:
    for operation in plan_payload.get("operations", []):
        kind = str(operation.get("kind", "")).strip()
        if kind == "replace_source" and "source_text" not in operation:
            return False
        if kind == "replace_part_source" and ("source_text" not in operation or "part_type_name" not in operation):
            return False
        if kind == "set_property" and ("property_name" not in operation or "property_value" not in operation):
            return False
    return True


def normalize_real_certification_step(step_name: str, payload: dict[str, Any] | None) -> dict[str, Any] | None:
    if payload is None:
        return None
    command = payload.get("command")
    if not isinstance(command, list) or not command:
        raise ValueError(f"Real certification step '{step_name}' requires a non-empty 'command' list.")
    return {
        "command": [str(item) for item in command],
        "timeout_seconds": int(payload.get("timeout_seconds", 300)),
    }


def load_real_certification_config(config_path: Path | None = None) -> dict[str, Any]:
    resolved_path = config_path
    if resolved_path is None:
        env_value = os.environ.get(REAL_CERT_CONFIG_ENV, "").strip()
        if env_value:
            resolved_path = Path(env_value)
    if resolved_path is None:
        return {
            "policy": "disabled",
            "import": None,
            "build": None,
            "config_source": None,
            "configured": False,
        }
    payload = load_json_file(resolved_path)
    policy = str(payload.get("policy", "critical_only")).strip().lower()
    if policy not in {"disabled", "critical_only", "always"}:
        raise ValueError("Real certification policy must be one of: disabled, critical_only, always.")
    return {
        "policy": policy,
        "import": normalize_real_certification_step("import", payload.get("import")),
        "build": normalize_real_certification_step("build", payload.get("build")),
        "config_source": str(resolved_path),
        "configured": True,
    }


def real_certification_context(
    *,
    before_path: Path,
    after_path: Path,
    bundle_dir: Path | None,
    certification: dict[str, Any],
) -> dict[str, str]:
    return {
        "before_path": str(before_path),
        "after_path": str(after_path),
        "bundle_dir": str(bundle_dir) if bundle_dir is not None else "",
        "changed_families_csv": ",".join(certification.get("changed_families", [])),
        "changed_framework_roles_csv": ",".join(certification.get("changed_framework_roles", [])),
        "proof_class": str(certification.get("proof_class", "")),
    }


def expand_real_certification_command(command: list[str], context: dict[str, str]) -> list[str]:
    try:
        return [item.format(**context) for item in command]
    except KeyError as exc:
        raise ValueError(f"Unknown placeholder in real certification command: {exc.args[0]}") from exc


def run_real_certification_step(
    *,
    step_name: str,
    step_config: dict[str, Any],
    context: dict[str, str],
    log_path: Path | None = None,
) -> dict[str, Any]:
    command = expand_real_certification_command(step_config["command"], context)
    started = time.perf_counter()
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=False,
            timeout=int(step_config["timeout_seconds"]),
        )
        timed_out = False
        returncode = result.returncode
        stdout = result.stdout
        stderr = result.stderr
    except subprocess.TimeoutExpired as exc:
        timed_out = True
        returncode = -1
        stdout = exc.stdout or ""
        stderr = exc.stderr or f"Timed out after {step_config['timeout_seconds']} seconds."
    duration_ms = int((time.perf_counter() - started) * 1000)
    step_report = {
        "name": step_name,
        "command": command,
        "timeout_seconds": int(step_config["timeout_seconds"]),
        "duration_ms": duration_ms,
        "returncode": returncode,
        "passed": returncode == 0 and not timed_out,
        "timed_out": timed_out,
        "stdout": stdout,
        "stderr": stderr,
    }
    if log_path is not None:
        log_path.parent.mkdir(parents=True, exist_ok=True)
        with log_path.open("a", encoding="utf-8") as handle:
            handle.write(f"[{step_name}] command={' '.join(command)}\n")
            handle.write(f"[{step_name}] returncode={returncode} duration_ms={duration_ms} timed_out={timed_out}\n")
            if stdout:
                handle.write(f"[{step_name}] stdout:\n{stdout}\n")
            if stderr:
                handle.write(f"[{step_name}] stderr:\n{stderr}\n")
            handle.write("\n")
    return step_report


def enrich_with_real_certification(
    certification: dict[str, Any],
    *,
    before_path: Path,
    after_path: Path,
    bundle_dir: Path | None,
    config_path: Path | None,
) -> dict[str, Any]:
    config = load_real_certification_config(config_path)
    real_report = {
        "attempted": False,
        "eligible": certification["critical_surface"],
        "status": "disabled",
        "details": "Real import/build certification is disabled in the current environment.",
        "config_source": config["config_source"],
        "steps": [],
        "supported_proof_classes": ["structural_verified", "certified_real_import", "certified_real_build"],
    }
    structural_ok = certification.get("proof_class") == "structural_verified"
    if not structural_ok:
        real_report["status"] = "skipped_due_to_structural_failure"
        real_report["details"] = "Structural verification failed, so real certification was not attempted."
        certification["real_certification"] = real_report
        return certification
    if config["policy"] == "disabled":
        certification["real_certification"] = real_report
        return certification
    if config["policy"] == "critical_only" and not certification["critical_surface"]:
        real_report["status"] = "not_required"
        real_report["details"] = "Real certification is configured for critical surfaces only."
        certification["real_certification"] = real_report
        return certification

    configured_steps = [(name, config[name]) for name in ("import", "build") if config[name] is not None]
    if not configured_steps:
        real_report["status"] = "failed_configuration"
        real_report["details"] = "Real certification was requested by policy, but no import/build command was configured."
        certification["proof_class"] = "structural_failed"
        certification["real_certification"] = real_report
        return certification

    real_report["attempted"] = True
    real_report["status"] = "running"
    real_report["details"] = "Running configured real certification steps."
    log_path = (bundle_dir / "real-certification.log") if bundle_dir is not None else None
    context = real_certification_context(
        before_path=before_path,
        after_path=after_path,
        bundle_dir=bundle_dir,
        certification=certification,
    )
    for step_name, step_config in configured_steps:
        step_report = run_real_certification_step(
            step_name=step_name,
            step_config=step_config,
            context=context,
            log_path=log_path,
        )
        real_report["steps"].append(step_report)
        if not step_report["passed"]:
            real_report["status"] = "failed"
            real_report["details"] = f"Real certification step '{step_name}' failed."
            certification["proof_class"] = "structural_failed"
            certification["real_certification"] = real_report
            return certification

    if any(name == "build" for name, _ in configured_steps):
        certification["proof_class"] = "certified_real_build"
    else:
        certification["proof_class"] = "certified_real_import"
    real_report["status"] = "passed"
    real_report["details"] = "Configured real certification completed successfully."
    certification["real_certification"] = real_report
    return certification


def build_certification_report(
    before_path: Path,
    after_path: Path,
    plan_payload: dict[str, Any],
    validation_report: ValidationReport,
    *,
    bundle_dir: Path | None = None,
    real_cert_config_path: Path | None = None,
) -> dict[str, Any]:
    before_snapshot = snapshot_genexus_input(before_path)
    after_snapshot = snapshot_genexus_input(after_path)
    before_xml_text = read_export_xml(before_path)[1]
    after_xml_text = read_export_xml(after_path)[1]
    after_lookup = object_lookup(after_snapshot)
    operation_targets = [str(operation.get("target", "")).strip() for operation in plan_payload.get("operations", []) if str(operation.get("target", "")).strip()]
    targets_resolved = all(target in after_lookup for target in operation_targets)
    invariants = {
        **validation_report.invariants,
        "xml_valid": True,
        "encoding_preserved": xml_encoding_from_text(before_xml_text) == xml_encoding_from_text(after_xml_text),
        "roundtrip_stable": roundtrip_stable_for_xpz(after_path),
        "targets_resolved": targets_resolved,
        "idempotent_reapply": idempotent_reapply_for_plan(after_path, plan_payload) if plan_is_replayable(plan_payload) else True,
    }
    certification = certification_summary(
        before_snapshot=before_snapshot,
        after_snapshot=after_snapshot,
        diff=validation_report.diff,
        plan_payload=plan_payload,
        request_consistency=validation_report.request_consistency,
        invariants=invariants,
    )
    proof_ok = (
        validation_report.ok
        and invariants["input_kind_stable"]
        and invariants["dependency_graph_preserved"]
        and invariants["objects_removed"]
        and invariants["xml_valid"]
        and invariants["encoding_preserved"]
        and invariants["roundtrip_stable"]
        and invariants["targets_resolved"]
        and invariants["idempotent_reapply"]
    )
    certification["invariants"] = invariants
    if not proof_ok:
        certification["proof_class"] = "structural_failed"
    return enrich_with_real_certification(
        certification,
        before_path=before_path,
        after_path=after_path,
        bundle_dir=bundle_dir,
        config_path=real_cert_config_path,
    )


def apply_change_plan(
    input_xpz: Path,
    plan_payload: dict[str, Any],
    *,
    output_path: Path,
    rollback_path: Path,
    bundle_dir: Path | None = None,
    real_cert_config_path: Path | None = None,
) -> MutationResult:
    if not bool(plan_payload.get("supported")):
        raise ValueError("Cannot apply an unsupported change plan.")
    if str(plan_payload.get("input_kind", "xpz")) != "xpz":
        raise ValueError("Only XPZ change plans can be applied.")

    requested_bundle_dir = bundle_dir or default_bundle_dir(input_xpz)
    resolved_input_xpz, resolved_output_path, resolved_rollback_path, resolved_bundle_dir = validate_mutation_artifact_targets(
        input_xpz,
        output_path,
        rollback_path,
        requested_bundle_dir,
    )

    resolved_rollback_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(resolved_input_xpz, resolved_rollback_path)

    xml_name, xml_text = read_export_xml(resolved_input_xpz)
    root = ET.fromstring(xml_text)
    changed_objects = apply_operations_to_root(root, list(plan_payload.get("operations", [])))

    resolved_output_path.parent.mkdir(parents=True, exist_ok=True)
    write_xpz(resolved_input_xpz, xml_name, root, resolved_output_path)
    resolved_bundle_dir.mkdir(parents=True, exist_ok=True)
    validation_report = validate_change(
        resolved_input_xpz,
        resolved_output_path,
        plan_payload,
        real_cert_config_path=real_cert_config_path,
        bundle_dir=resolved_bundle_dir,
    )
    certification = validation_report.certification
    bundle_file_map = bundle_paths(resolved_bundle_dir)
    bundle_file_map["output_xpz"] = resolved_output_path
    bundle_file_map["rollback_xpz"] = resolved_rollback_path
    bundle_payloads = {
        bundle_file_map["resolved_plan"]: {
            "generated_at_utc": now_utc(),
            "bundle_schema_version": BUNDLE_SCHEMA_VERSION,
            **plan_payload,
        },
        bundle_file_map["diff"]: {
            "generated_at_utc": now_utc(),
            "bundle_schema_version": BUNDLE_SCHEMA_VERSION,
            "before_path": resolved_input_xpz.name,
            "after_path": resolved_output_path.name,
            "diff": validation_report.diff,
        },
        bundle_file_map["validation_report"]: {
            "generated_at_utc": now_utc(),
            "bundle_schema_version": BUNDLE_SCHEMA_VERSION,
            "ok": validation_report.ok,
            "changed_objects": validation_report.changed_objects,
            "diff": validation_report.diff,
            "errors": validation_report.errors,
            "warnings": validation_report.warnings,
            "request_consistency": validation_report.request_consistency,
            "certification": certification,
            "invariants": certification["invariants"],
            "proof_class": certification["proof_class"],
        },
        bundle_file_map["certification_report"]: {
            "generated_at_utc": now_utc(),
            "bundle_schema_version": BUNDLE_SCHEMA_VERSION,
            **certification,
        },
    }
    for path, payload in bundle_payloads.items():
        path.write_text(dump_json(payload), encoding="utf-8")

    bundle_manifest_payload = {
        "generated_at_utc": now_utc(),
        "bundle_schema_version": BUNDLE_SCHEMA_VERSION,
        "input_snapshot_ref": snapshot_ref(snapshot_genexus_input(resolved_input_xpz)),
        "output_snapshot_ref": snapshot_ref(snapshot_genexus_input(resolved_output_path)),
        "validation_ok": validation_report.ok,
        "proof_class": certification["proof_class"],
        "artifacts": {
            key: {
                "path": str(path),
                "sha1": file_sha1(path),
            }
            for key, path in {
                "output_xpz": resolved_output_path,
                "rollback_xpz": resolved_rollback_path,
                **{key: value for key, value in bundle_file_map.items() if key != "bundle_manifest"},
            }.items()
            if path.exists()
        },
    }
    bundle_file_map["bundle_manifest"].write_text(dump_json(bundle_manifest_payload), encoding="utf-8")
    result_ok = validation_report.ok and certification["proof_class"] in {
        "structural_verified",
        "certified_real_import",
        "certified_real_build",
    }

    return MutationResult(
        ok=result_ok,
        input_path=resolved_input_xpz.name,
        output_path=str(resolved_output_path),
        rollback_path=str(resolved_rollback_path),
        changed_objects=changed_objects,
        operation_count=len(list(plan_payload.get("operations", []))),
        warnings=list(validation_report.warnings),
        bundle_dir=str(resolved_bundle_dir),
        bundle_files={
            "output_xpz": str(resolved_output_path),
            "rollback_xpz": str(resolved_rollback_path),
            **{key: str(value) for key, value in bundle_file_map.items()},
        },
        certification=certification,
    )


def object_lookup(snapshot: KnowledgeBaseSnapshot | XpzSnapshot) -> dict[str, GeneXusObject]:
    return {obj.fully_qualified_name or obj.name: obj for obj in snapshot.objects}


def semantic_state_for_object(obj: GeneXusObject) -> dict[str, Any]:
    source_text = first_source_text(obj.parts)
    if obj.semantic_family == "procedure":
        return {
            "markers": source_markers(
                source_text,
                {
                    "parm(": "parm",
                    "sub(": "sub",
                    "for each": "for each",
                    "call(": "call",
                },
            ),
            "main_program": truthy_text(obj.properties.values.get("MainProgram")),
        }
    if obj.semantic_family == "transaction":
        return {
            "business_component": truthy_text(obj.properties.values.get("Business Component")),
            "integrated_security_permission_prefix": obj.properties.values.get("IntegratedSecurityPermissionPrefix", ""),
            "has_rules_part": "Rules" in list_object_parts(obj.parts),
            "has_structure_part": "Structure" in list_object_parts(obj.parts),
        }
    if obj.semantic_family == "data_provider":
        return {
            "markers": source_markers(
                source_text,
                {
                    "{": "declarative_block",
                    "=": "assignment_mapping",
                },
            ),
        }
    if obj.semantic_family == "api":
        service_source = source_text_for_part(obj.parts, "Service Source") or source_text
        mappings = parse_api_service_mappings(service_source)
        return {
            "service_names": [mapping["service_name"] for mapping in mappings],
            "implementations": [mapping["implementation"] for mapping in mappings],
            "event_part_present": "Events" in list_object_parts(obj.parts),
        }
    if obj.semantic_family == "web_panel":
        return {
            "markers": source_markers(
                " ".join(part.source_text or "" for part in obj.parts),
                {
                    "prompt": "prompt",
                    "filter": "filter",
                    "export": "export",
                    "context": "context",
                    "masterpage": "masterpage",
                    "dynamicforms": "dynamicforms",
                    "dynamicform": "dynamicform",
                },
            ),
            "extractor_id": (obj.semantic_profile or {}).get("extractor_id", ""),
        }
    if obj.semantic_family == "menu_or_pattern":
        return {
            "markers": source_markers(
                " ".join(part.source_text or "" for part in obj.parts),
                {
                    "menuitem": "menuitem",
                    "menu": "menu",
                    "pattern": "pattern",
                    "loadmenu": "loadmenu",
                },
            ),
            "layout_present": "Layout" in list_object_parts(obj.parts),
        }
    if obj.semantic_family in {"sdt", "domain"}:
        return {
            "structure_hash": sha1_text(source_text_for_part(obj.parts, "Structure") or source_text),
        }
    return {}


def semantic_state_changes(before_state: dict[str, Any], after_state: dict[str, Any]) -> dict[str, Any]:
    changed_fields: dict[str, Any] = {}
    for key in sorted(set(before_state) | set(after_state)):
        before_value = before_state.get(key)
        after_value = after_state.get(key)
        if before_value != after_value:
            changed_fields[key] = {"before": before_value, "after": after_value}
    before_markers = before_state.get("markers", []) if isinstance(before_state.get("markers", []), list) else []
    after_markers = after_state.get("markers", []) if isinstance(after_state.get("markers", []), list) else []
    return {
        "changed_fields": changed_fields,
        "markers_added": [marker for marker in after_markers if marker not in before_markers],
        "markers_removed": [marker for marker in before_markers if marker not in after_markers],
    }


def compare_object(before: GeneXusObject, after: GeneXusObject) -> dict[str, Any]:
    changed_properties = sorted(
        name
        for name in set(before.properties.values) | set(after.properties.values)
        if before.properties.values.get(name) != after.properties.values.get(name)
    )
    changed_parts: list[str] = []
    before_parts = {part.type_name: part for part in before.parts}
    after_parts = {part.type_name: part for part in after.parts}
    for part_name in sorted(set(before_parts) | set(after_parts)):
        before_part = before_parts.get(part_name)
        after_part = after_parts.get(part_name)
        before_hash = before_part.source_hash if before_part is not None else None
        after_hash = after_part.source_hash if after_part is not None else None
        if before_hash != after_hash:
            changed_parts.append(part_name)
    semantic_changes = semantic_state_changes(semantic_state_for_object(before), semantic_state_for_object(after))
    framework_roles_before = set((before.framework_profile or {}).get("framework_roles", []))
    framework_roles_after = set((after.framework_profile or {}).get("framework_roles", []))
    classification_changes = {
        field_name: {
            "before": (before.classification or {}).get(field_name),
            "after": (after.classification or {}).get(field_name),
        }
        for field_name in ("semantic_family", "object_role", "confidence", "status")
        if (before.classification or {}).get(field_name) != (after.classification or {}).get(field_name)
    }

    return {
        "description_changed": before.description != after.description,
        "changed_properties": changed_properties,
        "changed_parts": changed_parts,
        "semantic_family_changed": before.semantic_family != after.semantic_family,
        "semantic_diff": {
            "family": after.semantic_family or before.semantic_family,
            "before_summary": (before.semantic_profile or {}).get("summary", ""),
            "after_summary": (after.semantic_profile or {}).get("summary", ""),
            "summary_changed": normalize_whitespace((before.semantic_profile or {}).get("summary", "")) != normalize_whitespace(
                (after.semantic_profile or {}).get("summary", "")
            ),
            "markers_added": semantic_changes["markers_added"],
            "markers_removed": semantic_changes["markers_removed"],
            "state_changes": semantic_changes["changed_fields"],
            "framework_roles_added": sorted(framework_roles_after - framework_roles_before),
            "framework_roles_removed": sorted(framework_roles_before - framework_roles_after),
            "framework_role_changes": {
                "added": sorted(framework_roles_after - framework_roles_before),
                "removed": sorted(framework_roles_before - framework_roles_after),
            },
            "classification_changes": classification_changes,
            "invariants_checked": [
                "semantic_family_stable" if before.semantic_family == after.semantic_family else "semantic_family_changed",
                "framework_role_delta_tracked",
            ],
        },
        "changed": bool(
            changed_properties
            or changed_parts
            or before.description != after.description
            or before.semantic_family != after.semantic_family
            or semantic_changes["changed_fields"]
            or framework_roles_before != framework_roles_after
        ),
    }


def compare_snapshots(before_path: Path, after_path: Path) -> dict[str, Any]:
    before_snapshot = snapshot_genexus_input(before_path)
    after_snapshot = snapshot_genexus_input(after_path)
    before_lookup = object_lookup(before_snapshot)
    after_lookup = object_lookup(after_snapshot)
    added = sorted(name for name in after_lookup if name not in before_lookup)
    removed = sorted(name for name in before_lookup if name not in after_lookup)
    changed_details: dict[str, Any] = {}
    for name in sorted(set(before_lookup) & set(after_lookup)):
        detail = compare_object(before_lookup[name], after_lookup[name])
        if detail["changed"]:
            changed_details[name] = detail
    changed_families = sorted(
        {
            detail["semantic_diff"]["family"]
            for detail in changed_details.values()
            if detail.get("semantic_diff", {}).get("family")
        }
    )
    changed_framework_roles = sorted(
        {
            role
            for detail in changed_details.values()
            for role in detail.get("semantic_diff", {}).get("framework_roles_added", [])
            + detail.get("semantic_diff", {}).get("framework_roles_removed", [])
        }
    )

    return {
        "compare_schema_version": COMPARE_SCHEMA_VERSION,
        "before": snapshot_to_dict(before_snapshot),
        "after": snapshot_to_dict(after_snapshot),
        "diff": {
            "added_objects": added,
            "added_object_details": [object_delta_summary(after_lookup[name]) for name in added],
            "removed_objects": removed,
            "removed_object_details": [object_delta_summary(before_lookup[name]) for name in removed],
            "changed_objects": sorted(changed_details),
            "changed_object_count": len(changed_details),
            "semantic_changed_objects": sorted(
                name
                for name, detail in changed_details.items()
                if (
                    detail.get("semantic_diff", {}).get("summary_changed")
                    or detail.get("semantic_diff", {}).get("state_changes")
                    or detail.get("semantic_diff", {}).get("markers_added")
                    or detail.get("semantic_diff", {}).get("markers_removed")
                    or detail.get("semantic_diff", {}).get("framework_roles_added")
                    or detail.get("semantic_diff", {}).get("framework_roles_removed")
                )
            ),
            "changed_details": changed_details,
            "proof_hints": {
                "semantic_diff_level": "strong",
                "changed_families": changed_families,
                "changed_framework_roles": changed_framework_roles,
            },
        },
    }


def certification_summary(
    *,
    before_snapshot: KnowledgeBaseSnapshot | XpzSnapshot,
    after_snapshot: KnowledgeBaseSnapshot | XpzSnapshot,
    diff: dict[str, Any],
    plan_payload: dict[str, Any] | None,
    request_consistency: dict[str, Any],
    invariants: dict[str, Any],
) -> dict[str, Any]:
    changed_lookup = object_lookup(after_snapshot)
    changed_families = sorted(
        dict.fromkeys(
            changed_lookup[name].semantic_family
            for name in diff["changed_objects"]
            if name in changed_lookup
        )
    )
    changed_framework_roles = sorted(
        {
            role
            for name in diff["changed_objects"]
            if name in changed_lookup
            for role in (changed_lookup[name].framework_profile or {}).get("framework_roles", [])
        }
    )
    critical_surface = bool(
        set(changed_families) & CRITICAL_FAMILIES_FOR_REAL_CERTIFICATION
        or set(changed_framework_roles) & CRITICAL_FRAMEWORK_ROLES_FOR_REAL_CERTIFICATION
    )
    trail = [
        {
            "name": "after_snapshot_parse",
            "status": "passed",
            "details": "Mutated artifact was reparsed successfully.",
        },
        {
            "name": "dependency_graph_preserved",
            "status": "passed" if invariants["dependency_graph_preserved"] else "failed",
            "details": "Dependency graph must stay stable across XPZ mutations.",
        },
        {
            "name": "request_consistency",
            "status": "passed" if request_consistency["target_resolved"] and request_consistency["operations_backed_by_diff"] else "failed",
            "details": (
                "Resolved plan target exists in the mutated snapshot and operations are observable in the structural/semantic diff."
                if request_consistency["target_resolved"] and request_consistency["operations_backed_by_diff"]
                else "Resolved plan target is missing or its operations are not observable in the structural/semantic diff."
            ),
        },
        {
            "name": "idempotent_reapply",
            "status": "passed" if invariants.get("idempotent_reapply", True) else "failed",
            "details": "Reapplying the same plan over the already-mutated artifact should be a no-op.",
        },
    ]
    proof_class = (
        "structural_verified"
        if invariants["input_kind_stable"]
        and invariants["dependency_graph_preserved"]
        and invariants.get("idempotent_reapply", True)
        and invariants["objects_removed"]
        and request_consistency["target_resolved"]
        and request_consistency["operations_backed_by_diff"]
        else "structural_failed"
    )
    return {
        "proof_policy": "mixed",
        "proof_class": proof_class,
        "changed_families": changed_families,
        "changed_framework_roles": changed_framework_roles,
        "critical_surface": critical_surface,
        "recommendations": (
            ["Real import/build certification recommended for this critical family or framework surface."]
            if critical_surface
            else []
        ),
        "compatibility_targets": compatibility_targets_for_snapshot(after_snapshot),
        "trail": trail,
        "reference_doc_ids": list(plan_payload.get("reference_doc_ids", [])) if plan_payload else [],
    }


def validate_change(
    before_path: Path,
    after_path: Path,
    plan_payload: dict[str, Any] | None = None,
    *,
    real_cert_config_path: Path | None = None,
    bundle_dir: Path | None = None,
) -> ValidationReport:
    comparison = compare_snapshots(before_path, after_path)
    before_snapshot = snapshot_genexus_input(before_path)
    after_snapshot = snapshot_genexus_input(after_path)
    diff = comparison["diff"]
    errors: list[str] = []
    request_consistency = {
        "request_text_present": bool(plan_payload and str(plan_payload.get("request_text", "")).strip()),
        "target_resolved": False,
        "operations_backed_by_diff": True,
        "source_kind": str((plan_payload or {}).get("resolved_intent", {}).get("source_kind", "")).strip(),
    }
    invariants = {
        "input_kind_stable": before_snapshot.input_kind == after_snapshot.input_kind,
        "dependency_graph_preserved": before_snapshot.metadata.get("dependency_graph") == after_snapshot.metadata.get("dependency_graph"),
        "objects_removed": not bool(diff["removed_objects"]),
        "idempotent_reapply": True,
        "xml_valid": True,
        "encoding_preserved": True,
        "roundtrip_stable": True,
        "targets_resolved": True,
    }

    if not invariants["input_kind_stable"]:
        errors.append("Input kind changed across validation boundaries.")
    if before_snapshot.input_kind == "xpz" and not invariants["dependency_graph_preserved"]:
        errors.append("XPZ dependency graph changed unexpectedly after mutation.")
    if not invariants["objects_removed"]:
        errors.append("Objects were removed unexpectedly after mutation.")
    if before_snapshot.input_kind == "xpz" and after_snapshot.input_kind == "xpz":
        before_xml_text = read_export_xml(before_path)[1]
        after_xml_text = read_export_xml(after_path)[1]
        invariants["encoding_preserved"] = xml_encoding_from_text(before_xml_text) == xml_encoding_from_text(after_xml_text)
        invariants["roundtrip_stable"] = roundtrip_stable_for_xpz(after_path)
        if not invariants["encoding_preserved"]:
            errors.append("XML encoding changed unexpectedly after mutation.")
        if not invariants["roundtrip_stable"]:
            errors.append("Mutated XPZ failed the roundtrip stability check.")
    if plan_payload is not None:
        operations = list(plan_payload.get("operations", []))
        target_name = str((plan_payload.get("target_object") or {}).get("name", "")).strip()
        after_lookup = object_lookup(after_snapshot)
        target_detail = diff["changed_details"].get(target_name)
        request_consistency["target_resolved"] = bool(target_name and target_name in after_lookup and target_name not in diff["removed_objects"])
        invariants["targets_resolved"] = bool(
            not target_name
            or (
                target_name in after_lookup
                and target_name not in diff["removed_objects"]
            )
        )
        if target_name and target_name not in diff["changed_objects"]:
            errors.append(f"Target '{target_name}' did not change.")
            request_consistency["operations_backed_by_diff"] = False
        if target_name and not invariants["targets_resolved"]:
            errors.append(f"Target '{target_name}' was not resolved in the mutated snapshot.")
            request_consistency["operations_backed_by_diff"] = False
        for operation in operations:
            kind = str(operation.get("kind", "")).strip()
            if not target_name or target_detail is None:
                continue
            if kind == "replace_source" and "Source" not in target_detail["changed_parts"]:
                errors.append(f"Target '{target_name}' did not change its Source part.")
                request_consistency["operations_backed_by_diff"] = False
            if kind == "replace_part_source":
                part_type_name = str(operation.get("part_type_name", "")).strip()
                if part_type_name and part_type_name not in target_detail["changed_parts"]:
                    errors.append(f"Target '{target_name}' did not change part '{part_type_name}'.")
                    request_consistency["operations_backed_by_diff"] = False
            if kind == "set_property":
                property_name = str(operation.get("property_name", "")).strip()
                property_changed = property_name in target_detail["changed_properties"]
                if property_name == "Description" and target_detail["description_changed"]:
                    property_changed = True
                if property_name and not property_changed:
                    errors.append(f"Target '{target_name}' did not change property '{property_name}'.")
                    request_consistency["operations_backed_by_diff"] = False

        postconditions = [str(item).strip() for item in plan_payload.get("postconditions", []) if str(item).strip()]
        for postcondition in postconditions:
            if not target_name or target_detail is None:
                continue
            if postcondition == "object source updated":
                if not any(str(op.get("kind", "")).strip() == "replace_source" for op in operations):
                    errors.append("Postcondition 'object source updated' is not backed by a replace_source operation.")
                elif "Source" not in target_detail["changed_parts"]:
                    errors.append(f"Target '{target_name}' did not satisfy postcondition 'object source updated'.")
                continue
            if postcondition == "target part source updated":
                matching_ops = [op for op in operations if str(op.get("kind", "")).strip() == "replace_part_source"]
                if not matching_ops:
                    errors.append("Postcondition 'target part source updated' is not backed by a replace_part_source operation.")
                    continue
                for operation in matching_ops:
                    part_type_name = str(operation.get("part_type_name", "")).strip()
                    if part_type_name and part_type_name not in target_detail["changed_parts"]:
                        errors.append(
                            f"Target '{target_name}' did not satisfy postcondition 'target part source updated' for part '{part_type_name}'."
                        )
                continue
            if postcondition == "target property updated":
                matching_ops = [op for op in operations if str(op.get("kind", "")).strip() == "set_property"]
                if not matching_ops:
                    errors.append("Postcondition 'target property updated' is not backed by a set_property operation.")
                    continue
                for operation in matching_ops:
                    property_name = str(operation.get("property_name", "")).strip()
                    property_changed = property_name in target_detail["changed_properties"]
                    if property_name == "Description" and target_detail["description_changed"]:
                        property_changed = True
                    if property_name and not property_changed:
                        errors.append(
                            f"Target '{target_name}' did not satisfy postcondition 'target property updated' for property '{property_name}'."
                        )
                continue
            errors.append(f"Unsupported postcondition '{postcondition}'.")

    if (
        plan_payload is not None
        and bool(plan_payload.get("supported"))
        and before_snapshot.input_kind == "xpz"
        and after_snapshot.input_kind == "xpz"
        and plan_is_replayable(plan_payload)
        and invariants["targets_resolved"]
    ):
        try:
            invariants["idempotent_reapply"] = idempotent_reapply_for_plan(after_path, plan_payload)
        except Exception:
            invariants["idempotent_reapply"] = False
        if not invariants["idempotent_reapply"]:
            errors.append("Mutation is not idempotent when the same plan is reapplied to the mutated XPZ.")

    certification = certification_summary(
        before_snapshot=before_snapshot,
        after_snapshot=after_snapshot,
        diff=diff,
        plan_payload=plan_payload,
        request_consistency=request_consistency,
        invariants=invariants,
    )
    if errors:
        certification["proof_class"] = "structural_failed"
    certification["invariants"] = invariants
    certification = enrich_with_real_certification(
        certification,
        before_path=before_path,
        after_path=after_path,
        bundle_dir=bundle_dir,
        config_path=real_cert_config_path,
    )
    if errors:
        certification["proof_class"] = "structural_failed"
    return ValidationReport(
        ok=not errors,
        changed_objects=diff["changed_objects"],
        diff=diff,
        errors=errors,
        warnings=[],
        request_consistency=request_consistency,
        certification=certification,
        invariants=invariants,
    )


def parse_docs_source(path: Path) -> list[dict[str, Any]]:
    payload = build_semantic_corpus(path)
    return payload["documents"]


def ingest_official_docs(sources: list[Path]) -> dict[str, Any]:
    if not sources:
        sources = DEFAULT_DOC_SOURCES
    if len(sources) != 1:
        raise ValueError("Strong docs corpus ingestion expects a single canonical manifest source.")
    return build_semantic_corpus(sources[0])


def dump_json(payload: dict[str, Any]) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=True)


def maybe_write_json_output(payload: dict[str, Any], output_path: Path | None) -> None:
    if output_path is None:
        return
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(dump_json(payload), encoding="utf-8")


def snapshot_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a normalized snapshot for a KB, XPZ, or mixed directory.")
    parser.add_argument("input_path", help="Path to a KB directory, XPZ file, or mixed directory")
    parser.add_argument("--out", help="Optional JSON output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    payload = snapshot_to_dict(snapshot_genexus_input(Path(args.input_path)))
    maybe_write_json_output(payload, Path(args.out) if args.out else None)
    if args.json or not args.out:
        print(dump_json(payload))
    return 0


def catalog_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Catalog GeneXus objects with semantic coverage and mutation support.")
    parser.add_argument("input_path", help="Path to a KB directory, XPZ file, or mixed directory")
    parser.add_argument("--out", help="Optional JSON output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    snapshot = snapshot_genexus_input(Path(args.input_path))
    payload = {
        "generated_at_utc": now_utc(),
        "catalog_schema_version": CATALOG_SCHEMA_VERSION,
        "input_kind": snapshot.input_kind,
        "input_path": snapshot.input_path,
        "object_count": snapshot.object_count,
        "frameworks_detected": snapshot.frameworks_detected,
        "semantic_coverage": snapshot.semantic_coverage,
        "objects": [object_summary_for_catalog(obj) for obj in snapshot.objects],
        "warnings": snapshot.warnings,
        "risks": snapshot.risks,
    }
    maybe_write_json_output(payload, Path(args.out) if args.out else None)
    if args.json or not args.out:
        print(dump_json(payload))
    return 0


def load_json_file(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def load_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def resolve_path(path: Path) -> Path:
    return path.expanduser().resolve(strict=False)


def is_relative_to(path: Path, candidate_parent: Path) -> bool:
    try:
        path.relative_to(candidate_parent)
        return True
    except ValueError:
        return False


def validate_workspace_mutation_path(path: Path, *, label: str) -> Path:
    resolved = resolve_path(path)
    if not is_relative_to(resolved, WORKSPACE_ROOT.resolve()):
        raise ValueError(f"{label} must stay inside the workspace: {WORKSPACE_ROOT}")
    return resolved


def default_bundle_dir(input_xpz: Path, explicit_bundle_dir: Path | None = None) -> Path:
    if explicit_bundle_dir is not None:
        return explicit_bundle_dir
    normalized_name = re.sub(r"[^A-Za-z0-9._-]+", "-", input_xpz.stem).strip("-") or "xpz"
    path_hash = hashlib.sha1(str(resolve_path(input_xpz)).encode("utf-8")).hexdigest()[:8]
    return EXPORTS_ROOT / f"{normalized_name}-{path_hash}-bundle"


def validate_mutation_artifact_targets(
    input_xpz: Path,
    output_path: Path,
    rollback_path: Path,
    bundle_dir: Path,
) -> tuple[Path, Path, Path, Path]:
    resolved_input = resolve_path(input_xpz)
    resolved_output = validate_workspace_mutation_path(output_path, label="Output XPZ path")
    resolved_rollback = validate_workspace_mutation_path(rollback_path, label="Rollback XPZ path")
    resolved_bundle = validate_workspace_mutation_path(bundle_dir, label="Bundle directory")

    if resolved_output == resolved_input:
        raise ValueError("Output XPZ path must differ from the input XPZ path.")
    if resolved_rollback == resolved_input:
        raise ValueError("Rollback XPZ path must differ from the input XPZ path.")
    if resolved_output == resolved_rollback:
        raise ValueError("Output XPZ path must differ from the rollback XPZ path.")
    if resolved_bundle in {resolved_output, resolved_rollback}:
        raise ValueError("Bundle directory must differ from output and rollback XPZ file paths.")

    return resolved_input, resolved_output, resolved_rollback, resolved_bundle


def workspace_temp_parent() -> Path:
    path = WORKSPACE_ROOT / "artefatos" / "temporarios"
    path.mkdir(parents=True, exist_ok=True)
    return path


def default_bundle_files(bundle_dir: Path) -> dict[str, Path]:
    return {
        "output_xpz": bundle_dir / "output.xpz",
        "rollback_xpz": bundle_dir / "rollback.xpz",
        "bundle_manifest": bundle_dir / "bundle-manifest.json",
        "real_certification_log": bundle_dir / "real-certification.log",
        "resolved_plan": bundle_dir / "resolved-plan.json",
        "diff": bundle_dir / "diff.json",
        "validation_report": bundle_dir / "validation-report.json",
        "certification_report": bundle_dir / "certification-report.json",
    }


def perform_idempotence_check(plan_payload: dict[str, Any], output_path: Path, bundle_dir: Path) -> dict[str, Any]:
    second_output = bundle_dir / ".idempotence-output.xpz"
    second_rollback = bundle_dir / ".idempotence-rollback.xpz"
    try:
        apply_change_plan(output_path, plan_payload, output_path=second_output, rollback_path=second_rollback)
        idempotence_diff = compare_snapshots(output_path, second_output)["diff"]
        return {
            "checked": True,
            "passed": idempotence_diff["changed_object_count"] == 0,
            "changed_object_count": idempotence_diff["changed_object_count"],
        }
    finally:
        for path in (second_output, second_rollback):
            if path.exists():
                path.unlink()


def run_cli_entrypoint(callback: Callable[[], int], *, failure_prefix: str) -> int:
    try:
        return callback()
    except Exception as exc:
        print(f"{failure_prefix}: {exc}", file=sys.stderr)
        return 1


def plan_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Transform GeneXus context plus change intent into a deterministic change plan. KB inputs are read-only support; supported write plans target XPZ artifacts."
    )
    parser.add_argument("input_path", help="Path to the source KB or XPZ. KB is support-only; writable plans require XPZ.")
    source_group = parser.add_mutually_exclusive_group(required=True)
    source_group.add_argument("--intent-file", help="JSON file describing the structured change intent")
    source_group.add_argument("--request", "--request-text", dest="request", help="Natural-language request to interpret into a deterministic plan")
    source_group.add_argument("--request-file", help="Text file containing a natural-language request")
    parser.add_argument("--out", help="Optional JSON output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    intent_payload: dict[str, Any]
    if args.intent_file:
        intent_payload = load_json_file(Path(args.intent_file))
    elif args.request is not None:
        intent_payload = {"request": args.request}
    else:
        intent_payload = {"request": load_text_file(Path(args.request_file))}

    plan = plan_change(Path(args.input_path), intent_payload)
    payload = {
        "generated_at_utc": now_utc(),
        "plan_schema_version": PLAN_SCHEMA_VERSION,
        "supported": plan.supported,
        "input_kind": plan.input_kind,
        "input_path": plan.input_path,
        "request_id": plan.request_id,
        "request_text": plan.request_text,
        "input_snapshot_ref": plan.input_snapshot_ref,
        "resolved_intent": plan.resolved_intent,
        "target_object": plan.target_object,
        "target_selectors": plan.target_selectors,
        "operations": plan.operations,
        "preconditions": plan.preconditions,
        "postconditions": plan.postconditions,
        "evidence_refs": plan.evidence_refs,
        "reference_topics": plan.reference_topics,
        "reference_doc_ids": plan.reference_doc_ids,
        "risk_summary": plan.risk_summary,
        "ambiguity_status": plan.ambiguity_status,
        "compatibility_targets": plan.compatibility_targets,
        "risks": plan.risks,
        "errors": plan.errors,
        "plan_id": plan.plan_id,
    }
    maybe_write_json_output(payload, Path(args.out) if args.out else None)
    if args.json or not args.out:
        print(dump_json(payload))
    return 0


def apply_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Apply a deterministic change plan to a GeneXus XPZ and emit a complete audit bundle.")
    parser.add_argument("input_xpz", help="Path to the source XPZ file")
    parser.add_argument("--plan-file", required=True, help="JSON file containing the change plan")
    parser.add_argument("--out", help="Optional output XPZ path. Defaults to bundle/output.xpz")
    parser.add_argument("--rollback-out", help="Optional rollback XPZ path. Defaults to bundle/rollback.xpz")
    parser.add_argument("--bundle-dir", help="Optional bundle directory. Defaults to <input>-bundle")
    parser.add_argument("--real-cert-config", help="Optional JSON file describing the local real import/build certification harness")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    input_xpz = Path(args.input_xpz)
    plan_payload = load_json_file(Path(args.plan_file))
    bundle_dir = default_bundle_dir(input_xpz, Path(args.bundle_dir) if args.bundle_dir else None)
    bundle_files = default_bundle_files(bundle_dir)
    output_path = Path(args.out) if args.out else bundle_files["output_xpz"]
    rollback_path = Path(args.rollback_out) if args.rollback_out else bundle_files["rollback_xpz"]
    result = apply_change_plan(
        input_xpz,
        plan_payload,
        output_path=output_path,
        rollback_path=rollback_path,
        bundle_dir=bundle_dir,
        real_cert_config_path=Path(args.real_cert_config) if args.real_cert_config else None,
    )
    payload = {
        "generated_at_utc": now_utc(),
        "bundle_schema_version": BUNDLE_SCHEMA_VERSION,
        "ok": result.ok,
        "input_path": result.input_path,
        "output_path": result.output_path,
        "rollback_path": result.rollback_path,
        "changed_objects": result.changed_objects,
        "operation_count": result.operation_count,
        "warnings": result.warnings,
        "bundle_dir": result.bundle_dir,
        "bundle_files": result.bundle_files,
        "proof_class": result.certification.get("proof_class", "unknown"),
        "certification": result.certification,
    }
    if args.json:
        print(dump_json(payload))
    else:
        print(f"Mutated XPZ written to: {result.output_path}")
        print(f"Rollback XPZ written to: {result.rollback_path}")
        print(f"Bundle directory: {bundle_dir}")
    return 0 if result.ok else 1


def validate_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate before/after GeneXus snapshots against structural diffs and supported postconditions. KB remains read-only support; writable mutation validation is XPZ-first."
    )
    parser.add_argument("before_path", help="Path to the original KB or XPZ")
    parser.add_argument("after_path", help="Path to the mutated KB or XPZ")
    parser.add_argument("--plan-file", help="Optional JSON plan file")
    parser.add_argument("--bundle-dir", help="Optional bundle directory for real-certification logs")
    parser.add_argument("--real-cert-config", help="Optional JSON file describing the local real import/build certification harness")
    parser.add_argument("--out", help="Optional JSON output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    report = validate_change(
        Path(args.before_path),
        Path(args.after_path),
        load_json_file(Path(args.plan_file)) if args.plan_file else None,
        real_cert_config_path=Path(args.real_cert_config) if args.real_cert_config else None,
        bundle_dir=Path(args.bundle_dir) if args.bundle_dir else None,
    )
    payload = {
        "generated_at_utc": now_utc(),
        "validation_schema_version": VALIDATION_SCHEMA_VERSION,
        "ok": report.ok,
        "changed_objects": report.changed_objects,
        "diff": report.diff,
        "errors": report.errors,
        "warnings": report.warnings,
        "request_consistency": report.request_consistency,
        "invariants": report.invariants,
        "certification": report.certification,
        "proof_class": report.certification.get("proof_class", "unknown"),
    }
    maybe_write_json_output(payload, Path(args.out) if args.out else None)
    if args.json or not args.out:
        print(dump_json(payload))
    return 0 if report.ok else 1


def compare_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare two GeneXus snapshots and emit structural plus semantic diffs.")
    parser.add_argument("before_path", help="Path to the original KB or XPZ")
    parser.add_argument("after_path", help="Path to the mutated KB or XPZ")
    parser.add_argument("--out", help="Optional JSON output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    payload = compare_snapshots(Path(args.before_path), Path(args.after_path))
    maybe_write_json_output(payload, Path(args.out) if args.out else None)
    if args.json or not args.out:
        print(dump_json(payload))
    return 0


def docs_corpus_main(argv: list[str] | None = None) -> int:
    return docs_manifest_corpus_main(argv)
