#!/usr/bin/env python3
"""Universal snapshot, planning, mutation, diff, and docs corpus helpers for GeneXus KB/XPZ."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
from collections import Counter
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable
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
DEFAULT_DOC_SOURCES = [DEFAULT_DOC_MANIFEST]
CATALOG_SCHEMA_VERSION = "2.0"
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


@dataclass
class MutationResult:
    ok: bool
    input_path: str
    output_path: str
    rollback_path: str
    changed_objects: list[str]
    operation_count: int
    warnings: list[str] = field(default_factory=list)


@dataclass
class ValidationReport:
    ok: bool
    changed_objects: list[str]
    diff: dict[str, Any]
    errors: list[str]
    warnings: list[str] = field(default_factory=list)


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def normalize_whitespace(value: str) -> str:
    return " ".join((value or "").split())


def slugify_label(value: str) -> str:
    return normalize_whitespace(value).strip().lower().replace(" ", "_")


def sha1_text(value: str | None) -> str | None:
    if value is None:
        return None
    return hashlib.sha1(value.encode("utf-8")).hexdigest()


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
    if any(token in haystack for token in ("loadmenu_gammenu", "gamww", "gammenu")) and ("wwp" in haystack or "workwithplus" in haystack):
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

    return KnowledgeBaseSnapshot(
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
    return XpzSnapshot(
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
    }


def snapshot_to_dict(snapshot: KnowledgeBaseSnapshot | XpzSnapshot) -> dict[str, Any]:
    return {
        "generated_at_utc": now_utc(),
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


def normalize_change_intent(payload: dict[str, Any]) -> ChangeIntent:
    target = str(payload.get("target", "")).strip()
    operations = payload.get("operations", [])
    if not target:
        raise ValueError("Change intent must include a non-empty 'target'.")
    if not isinstance(operations, list) or not operations:
        raise ValueError("Change intent must include a non-empty 'operations' list.")
    return ChangeIntent(target=target, operations=operations)


def plan_change(input_path: Path, intent_payload: dict[str, Any]) -> ChangePlan:
    snapshot = snapshot_genexus_input(input_path)
    intent = normalize_change_intent(intent_payload)
    target_object, errors = resolve_target_object(snapshot, intent.target)
    preconditions: list[str] = []
    postconditions: list[str] = []
    risks = list(snapshot.risks)
    normalized_operations: list[dict[str, Any]] = []
    supported = not errors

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

    plan_fingerprint = hashlib.sha1(
        json.dumps(
            {
                "input_kind": snapshot.input_kind,
                "input_path": snapshot.input_path,
                "target": intent.target,
                "operations": normalized_operations,
            },
            sort_keys=True,
        ).encode("utf-8")
    ).hexdigest()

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


def apply_change_plan(input_xpz: Path, plan_payload: dict[str, Any], *, output_path: Path, rollback_path: Path) -> MutationResult:
    if not bool(plan_payload.get("supported")):
        raise ValueError("Cannot apply an unsupported change plan.")
    if str(plan_payload.get("input_kind", "xpz")) != "xpz":
        raise ValueError("Only XPZ change plans can be applied.")

    rollback_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(input_xpz, rollback_path)

    xml_name, xml_text = read_export_xml(input_xpz)
    root = ET.fromstring(xml_text)
    part_type_names = part_name_map(root)
    changed_objects: list[str] = []

    for operation in plan_payload.get("operations", []):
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
        if target not in changed_objects:
            changed_objects.append(target)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    write_xpz(input_xpz, xml_name, root, output_path)
    return MutationResult(
        ok=True,
        input_path=input_xpz.name,
        output_path=str(output_path),
        rollback_path=str(rollback_path),
        changed_objects=changed_objects,
        operation_count=len(list(plan_payload.get("operations", []))),
        warnings=[],
    )


def object_lookup(snapshot: KnowledgeBaseSnapshot | XpzSnapshot) -> dict[str, GeneXusObject]:
    return {obj.fully_qualified_name or obj.name: obj for obj in snapshot.objects}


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

    return {
        "description_changed": before.description != after.description,
        "changed_properties": changed_properties,
        "changed_parts": changed_parts,
        "semantic_family_changed": before.semantic_family != after.semantic_family,
        "changed": bool(changed_properties or changed_parts or before.description != after.description or before.semantic_family != after.semantic_family),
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

    return {
        "before": snapshot_to_dict(before_snapshot),
        "after": snapshot_to_dict(after_snapshot),
        "diff": {
            "added_objects": added,
            "removed_objects": removed,
            "changed_objects": sorted(changed_details),
            "changed_object_count": len(changed_details),
            "changed_details": changed_details,
        },
    }


def validate_change(before_path: Path, after_path: Path, plan_payload: dict[str, Any] | None = None) -> ValidationReport:
    comparison = compare_snapshots(before_path, after_path)
    diff = comparison["diff"]
    errors: list[str] = []

    if plan_payload is not None:
        operations = list(plan_payload.get("operations", []))
        target_name = str((plan_payload.get("target_object") or {}).get("name", "")).strip()
        target_detail = diff["changed_details"].get(target_name)
        if target_name and target_name not in diff["changed_objects"]:
            errors.append(f"Target '{target_name}' did not change.")
        for operation in operations:
            kind = str(operation.get("kind", "")).strip()
            if not target_name or target_detail is None:
                continue
            if kind == "replace_source" and "Source" not in target_detail["changed_parts"]:
                errors.append(f"Target '{target_name}' did not change its Source part.")
            if kind == "replace_part_source":
                part_type_name = str(operation.get("part_type_name", "")).strip()
                if part_type_name and part_type_name not in target_detail["changed_parts"]:
                    errors.append(f"Target '{target_name}' did not change part '{part_type_name}'.")
            if kind == "set_property":
                property_name = str(operation.get("property_name", "")).strip()
                property_changed = property_name in target_detail["changed_properties"]
                if property_name == "Description" and target_detail["description_changed"]:
                    property_changed = True
                if property_name and not property_changed:
                    errors.append(f"Target '{target_name}' did not change property '{property_name}'.")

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

    return ValidationReport(
        ok=not errors,
        changed_objects=diff["changed_objects"],
        diff=diff,
        errors=errors,
        warnings=[],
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
    return json.loads(path.read_text(encoding="utf-8"))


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
    parser.add_argument("--intent-file", required=True, help="JSON file describing the change intent")
    parser.add_argument("--out", help="Optional JSON output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    plan = plan_change(Path(args.input_path), load_json_file(Path(args.intent_file)))
    payload = {
        "generated_at_utc": now_utc(),
        "supported": plan.supported,
        "input_kind": plan.input_kind,
        "input_path": plan.input_path,
        "target_object": plan.target_object,
        "operations": plan.operations,
        "preconditions": plan.preconditions,
        "postconditions": plan.postconditions,
        "risks": plan.risks,
        "errors": plan.errors,
        "plan_id": plan.plan_id,
    }
    maybe_write_json_output(payload, Path(args.out) if args.out else None)
    if args.json or not args.out:
        print(dump_json(payload))
    return 0


def apply_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Apply a deterministic change plan to a GeneXus XPZ.")
    parser.add_argument("input_xpz", help="Path to the source XPZ file")
    parser.add_argument("--plan-file", required=True, help="JSON file containing the change plan")
    parser.add_argument("--out", required=True, help="Output XPZ path")
    parser.add_argument("--rollback-out", required=True, help="Rollback XPZ path")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    result = apply_change_plan(
        Path(args.input_xpz),
        load_json_file(Path(args.plan_file)),
        output_path=Path(args.out),
        rollback_path=Path(args.rollback_out),
    )
    payload = {
        "generated_at_utc": now_utc(),
        "ok": result.ok,
        "input_path": result.input_path,
        "output_path": result.output_path,
        "rollback_path": result.rollback_path,
        "changed_objects": result.changed_objects,
        "operation_count": result.operation_count,
        "warnings": result.warnings,
    }
    if args.json:
        print(dump_json(payload))
    else:
        print(f"Mutated XPZ written to: {result.output_path}")
        print(f"Rollback XPZ written to: {result.rollback_path}")
    return 0


def validate_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate before/after GeneXus snapshots against structural diffs and supported postconditions. KB remains read-only support; writable mutation validation is XPZ-first."
    )
    parser.add_argument("before_path", help="Path to the original KB or XPZ")
    parser.add_argument("after_path", help="Path to the mutated KB or XPZ")
    parser.add_argument("--plan-file", help="Optional JSON plan file")
    parser.add_argument("--out", help="Optional JSON output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    report = validate_change(
        Path(args.before_path),
        Path(args.after_path),
        load_json_file(Path(args.plan_file)) if args.plan_file else None,
    )
    payload = {
        "generated_at_utc": now_utc(),
        "ok": report.ok,
        "changed_objects": report.changed_objects,
        "diff": report.diff,
        "errors": report.errors,
        "warnings": report.warnings,
    }
    maybe_write_json_output(payload, Path(args.out) if args.out else None)
    if args.json or not args.out:
        print(dump_json(payload))
    return 0 if report.ok else 1


def compare_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Compare two GeneXus snapshots and emit structural diffs with limited semantic tags.")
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
