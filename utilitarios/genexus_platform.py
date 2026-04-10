#!/usr/bin/env python3
"""Universal snapshot, planning, mutation, diff, and docs corpus helpers for GeneXus KB/XPZ."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

try:
    from .docs_official_corpus import (
        reference_doc_ids_for_topics,
        reference_topic_titles,
    )
    from .genexus_platform_docs import DEFAULT_DOC_SOURCES, docs_corpus_main, ingest_official_docs, parse_docs_source
    from .genexus_platform_io import (
        WORKSPACE_ROOT,
        default_bundle_dir,
        default_bundle_files,
        dump_json,
        load_json_file,
        load_text_file,
        maybe_write_json_output,
        resolve_path,
        validate_mutation_artifact_targets,
        validate_workspace_mutation_path,
        workspace_temp_parent,
    )
    from .edit_xpz import dependency_maps as xpz_dependency_maps
    from .edit_xpz import find_object, read_export_xml, set_property, set_source_text, write_xpz
    from .genexus_kb_readonly import inspect_kb, parse_navigation_index, resolve_kb_target
    from .cli_common import run_cli_entrypoint
except ImportError:
    from docs_official_corpus import (
        reference_doc_ids_for_topics,
        reference_topic_titles,
    )
    from genexus_platform_docs import DEFAULT_DOC_SOURCES, docs_corpus_main, ingest_official_docs, parse_docs_source
    from genexus_platform_io import (
        WORKSPACE_ROOT,
        default_bundle_dir,
        default_bundle_files,
        dump_json,
        load_json_file,
        load_text_file,
        maybe_write_json_output,
        resolve_path,
        validate_mutation_artifact_targets,
        validate_workspace_mutation_path,
        workspace_temp_parent,
    )
    from edit_xpz import dependency_maps as xpz_dependency_maps
    from edit_xpz import find_object, read_export_xml, set_property, set_source_text, write_xpz
    from genexus_kb_readonly import inspect_kb, parse_navigation_index, resolve_kb_target
    from cli_common import run_cli_entrypoint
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

    try:
        from .genexus_platform_planning import plan_change as _plan_change
    except ImportError:
        from genexus_platform_planning import plan_change as _plan_change
    plan = _plan_change(Path(args.input_path), intent_payload)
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
    try:
        from .genexus_platform_mutation import apply_change_plan as _apply_change_plan
    except ImportError:
        from genexus_platform_mutation import apply_change_plan as _apply_change_plan
    result = _apply_change_plan(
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

    try:
        from .genexus_platform_validation import validate_change as _validate_change
    except ImportError:
        from genexus_platform_validation import validate_change as _validate_change
    report = _validate_change(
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

    try:
        from .genexus_platform_validation import compare_snapshots as _compare_snapshots
    except ImportError:
        from genexus_platform_validation import compare_snapshots as _compare_snapshots
    payload = _compare_snapshots(Path(args.before_path), Path(args.after_path))
    maybe_write_json_output(payload, Path(args.out) if args.out else None)
    if args.json or not args.out:
        print(dump_json(payload))
    return 0


_REEXPORT_MAP: dict[str, str] = {
    "resolve_target_object": "genexus_platform_planning",
    "request_candidates_from_keyword": "genexus_platform_planning",
    "resolve_request_target": "genexus_platform_planning",
    "extract_request_value": "genexus_platform_planning",
    "interpret_natural_language_intent": "genexus_platform_planning",
    "normalize_change_intent": "genexus_platform_planning",
    "plan_change": "genexus_platform_planning",
    "part_name_map": "genexus_platform_mutation",
    "set_named_part_source": "genexus_platform_mutation",
    "apply_operations_to_root": "genexus_platform_mutation",
    "xml_encoding_from_text": "genexus_platform_mutation",
    "bundle_paths": "genexus_platform_mutation",
    "roundtrip_stable_for_xpz": "genexus_platform_mutation",
    "idempotent_reapply_for_plan": "genexus_platform_mutation",
    "operation_has_replay_material": "genexus_platform_mutation",
    "plan_is_replayable": "genexus_platform_mutation",
    "perform_idempotence_check": "genexus_platform_mutation",
    "apply_change_plan": "genexus_platform_mutation",
    "object_lookup": "genexus_platform_validation",
    "semantic_state_for_object": "genexus_platform_validation",
    "semantic_state_changes": "genexus_platform_validation",
    "compare_object": "genexus_platform_validation",
    "compare_snapshots": "genexus_platform_validation",
    "certification_summary": "genexus_platform_validation",
    "build_certification_report": "genexus_platform_validation",
    "normalize_real_certification_step": "genexus_platform_validation",
    "load_real_certification_config": "genexus_platform_validation",
    "real_certification_context": "genexus_platform_validation",
    "expand_real_certification_command": "genexus_platform_validation",
    "run_real_certification_step": "genexus_platform_validation",
    "enrich_with_real_certification": "genexus_platform_validation",
    "validate_change": "genexus_platform_validation",
}


def __getattr__(name: str):  # noqa: E402
    if name in _REEXPORT_MAP:
        import importlib
        module_name = _REEXPORT_MAP[name]
        try:
            mod = importlib.import_module(f".{module_name}", __package__)
        except (ImportError, TypeError):
            mod = importlib.import_module(module_name)
        value = getattr(mod, name)
        globals()[name] = value
        return value
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
