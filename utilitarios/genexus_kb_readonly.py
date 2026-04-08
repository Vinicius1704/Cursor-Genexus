#!/usr/bin/env python3
"""Read-only helpers for inspecting GeneXus knowledge base directories."""

from __future__ import annotations

import argparse
import json
import os
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any
from xml.etree import ElementTree as ET

try:
    from .cli_common import run_cli_entrypoint
except ImportError:
    from cli_common import run_cli_entrypoint


WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_KB_ROOT = Path(r"C:\KBs")
ALLOWED_OUTPUT_ROOTS = (
    WORKSPACE_ROOT / "documentacao" / "analises",
    WORKSPACE_ROOT / "artefatos" / "relatorios",
)
KEY_VALUE_PATTERN = re.compile(r"^[A-Za-z0-9_.:-]+\s*=")
DOCUMENTED_KB_ALIASES = {
    "external-project": {"display_name": "ExternalProject", "stack_profile": "k2b"},
    "externalproject": {"display_name": "ExternalProject", "stack_profile": "wwp"},
}
DOCUMENTED_KB_ALIAS_ENV_VARS = {
    "external-project": ("CURSOR_GENEXUS_AURORA_ERP_KB_DIR", "GENEXUS_K2B_KB_DIR"),
    "externalproject": ("CURSOR_GENEXUS_BOREAL_KB_DIR", "GENEXUS_WWP_KB_DIR"),
}


@dataclass(frozen=True)
class ResolvedKbTarget:
    actual_path: Path
    display_path: str
    alias_slug: str | None = None


def canonical_documented_kb_path(alias: str, *, kb_root: Path = DEFAULT_KB_ROOT) -> Path:
    normalized_alias = alias.strip().lower()
    alias_details = DOCUMENTED_KB_ALIASES.get(normalized_alias)
    if alias_details is None:
        raise ValueError(f"Unsupported documented KB alias: {alias}")
    return (kb_root / alias_details["display_name"]).resolve(strict=False)


def alias_slug_from_path(path: Path) -> str | None:
    normalized_name = path.name.strip().lower()
    for alias_slug, alias_details in DOCUMENTED_KB_ALIASES.items():
        if normalized_name in {alias_slug, str(alias_details["display_name"]).lower()}:
            return alias_slug
    return None


def candidate_kb_directories(kb_root: Path) -> list[Path]:
    if not kb_root.exists() or not kb_root.is_dir():
        return []
    return sorted(child.resolve() for child in kb_root.iterdir() if child.is_dir())


def inspect_kb_signal_score(kb_dir: Path, expected_stack: str) -> int:
    model_ini_path = kb_dir / "model.ini"
    if not model_ini_path.exists():
        return -1

    try:
        sections = parse_ini_sections(model_ini_path)
    except OSError:
        return -1

    model_section = select_model_section(sections)
    theme = str(model_section.get("Theme", "")).lower()
    k2b_status = str(model_section.get("K2BToolsStatus", "")).strip().lower()
    score = 0

    if expected_stack == "k2b":
        if k2b_status == "active":
            score += 8
        if "aries" in theme or "k2b" in theme:
            score += 4
    elif expected_stack == "wwp":
        if "workwithplusds" in theme:
            score += 8

    nav_entries = parse_navigation_index(kb_dir, warnings=[])
    family_counts = Counter(family for entry in nav_entries for family in entry["families"])

    if expected_stack == "k2b":
        score += min(family_counts.get("k2b", 0), 10)
        score -= min(family_counts.get("wwp", 0), 3)
    elif expected_stack == "wwp":
        score += min(family_counts.get("wwp", 0), 10)
        score -= min(family_counts.get("k2b", 0), 3)

    return score


def resolve_documented_kb_alias(alias: str, *, kb_root: Path = DEFAULT_KB_ROOT) -> Path | None:
    normalized_alias = alias.strip().lower()
    alias_details = DOCUMENTED_KB_ALIASES.get(normalized_alias)
    if alias_details is None:
        return None

    for env_var in DOCUMENTED_KB_ALIAS_ENV_VARS.get(normalized_alias, ()):
        raw_value = os.environ.get(env_var, "").strip()
        if not raw_value:
            continue
        candidate = Path(raw_value).expanduser().resolve(strict=False)
        if candidate.exists() and candidate.is_dir():
            return candidate

    canonical_path = canonical_documented_kb_path(normalized_alias, kb_root=kb_root)
    if canonical_path.exists() and canonical_path.is_dir():
        return canonical_path

    expected_stack = str(alias_details["stack_profile"])
    best_candidate: Path | None = None
    best_score = -1
    for candidate in candidate_kb_directories(kb_root):
        score = inspect_kb_signal_score(candidate, expected_stack)
        if score > best_score:
            best_candidate = candidate
            best_score = score

    if best_candidate is not None and best_score > 0:
        return best_candidate

    return None


def resolve_kb_target(kb_dir: Path, *, kb_root: Path = DEFAULT_KB_ROOT) -> ResolvedKbTarget:
    expanded_input = kb_dir.expanduser()
    resolved_input = expanded_input.resolve(strict=False)
    if resolved_input.exists():
        if not resolved_input.is_dir():
            raise NotADirectoryError(f"KB path is not a directory: {resolved_input}")
        return ResolvedKbTarget(actual_path=resolved_input, display_path=str(resolved_input))

    alias_slug = alias_slug_from_path(expanded_input)
    if alias_slug is None:
        raise FileNotFoundError(f"KB directory not found: {resolved_input}")

    actual_path = resolve_documented_kb_alias(alias_slug, kb_root=kb_root)
    if actual_path is None:
        display_path = canonical_documented_kb_path(alias_slug, kb_root=kb_root)
        raise FileNotFoundError(
            "Documented KB alias could not be resolved locally: "
            f"{display_path}. Set one of {', '.join(DOCUMENTED_KB_ALIAS_ENV_VARS[alias_slug])} "
            "or provide the real KB directory explicitly."
        )

    if expanded_input.is_absolute():
        display_path = str(expanded_input)
    else:
        display_path = str(canonical_documented_kb_path(alias_slug, kb_root=kb_root))
    return ResolvedKbTarget(actual_path=actual_path, display_path=display_path, alias_slug=alias_slug)


def sanitize_kb_rooted_path(actual_path: Path, *, actual_kb_dir: Path, display_kb_dir: str) -> str:
    resolved_actual = actual_path.expanduser().resolve(strict=False)
    resolved_kb_dir = actual_kb_dir.expanduser().resolve(strict=False)
    if not is_relative_to(resolved_actual, resolved_kb_dir):
        return str(resolved_actual)

    display_root = Path(display_kb_dir)
    relative_parts = list(resolved_actual.relative_to(resolved_kb_dir).parts)
    sanitized_parts: list[str] = []
    for part in relative_parts:
        if part == resolved_kb_dir.name:
            sanitized_parts.append(display_root.name)
            continue
        candidate = Path(part)
        if candidate.stem == resolved_kb_dir.name:
            sanitized_parts.append(f"{display_root.name}{candidate.suffix}")
            continue
        sanitized_parts.append(part)
    return str(display_root.joinpath(*sanitized_parts))


def ensure_kb_directory(kb_dir: Path) -> Path:
    return resolve_kb_target(kb_dir).actual_path


def resolve_path(path: Path) -> Path:
    return path.expanduser().resolve(strict=False)


def is_relative_to(path: Path, candidate_parent: Path) -> bool:
    try:
        path.relative_to(candidate_parent)
        return True
    except ValueError:
        return False


def validate_safe_output_path(kb_dir: Path, output_path: Path) -> Path:
    resolved_kb_dir = ensure_kb_directory(kb_dir)
    resolved_output = resolve_path(output_path)
    if is_relative_to(resolved_output, resolved_kb_dir):
        raise ValueError(f"Output path must not point inside the KB directory: {resolved_output}")

    if not any(is_relative_to(resolved_output, allowed_root) for allowed_root in ALLOWED_OUTPUT_ROOTS):
        allowed_list = ", ".join(str(path) for path in ALLOWED_OUTPUT_ROOTS)
        raise ValueError(f"Output path must stay inside one of: {allowed_list}")

    return resolved_output


def read_text_file(path: Path) -> str:
    encodings = ("utf-8", "utf-8-sig", "utf-16", "utf-16-le", "utf-16-be", "latin-1")
    last_error: UnicodeDecodeError | None = None
    for encoding in encodings:
        try:
            return path.read_text(encoding=encoding)
        except UnicodeDecodeError as exc:
            last_error = exc
    if last_error is not None:
        raise last_error
    raise UnicodeDecodeError("utf-8", b"", 0, 1, "Unknown decoding failure")


def parse_ini_sections(path: Path) -> dict[str, dict[str, str]]:
    sections: dict[str, dict[str, str]] = {}
    current_section: dict[str, str] | None = None

    for raw_line in read_text_file(path).splitlines():
        line = raw_line.strip()
        if not line or line.startswith((";", "#")):
            continue
        if line.startswith("[") and line.endswith("]"):
            section_name = line[1:-1].strip()
            current_section = sections.setdefault(section_name, {})
            continue
        if current_section is None:
            continue
        if not KEY_VALUE_PATTERN.match(raw_line):
            continue
        key, value = raw_line.split("=", 1)
        current_section[key.strip()] = value.strip()

    return sections


def read_xml_file(path: Path) -> ET.Element:
    xml_text = read_text_file(path).strip()
    try:
        return ET.fromstring(xml_text)
    except ET.ParseError:
        # GeneXus navigation indexes can be XML fragments instead of a full document.
        return ET.fromstring(f"<Root>{xml_text}</Root>")


def find_first_file(kb_dir: Path, pattern: str) -> Path | None:
    matches = sorted(kb_dir.glob(pattern))
    return matches[0] if matches else None


def list_directories(path: Path) -> list[str]:
    if not path.exists() or not path.is_dir():
        return []
    return sorted(child.name for child in path.iterdir() if child.is_dir())


def file_size(path: Path) -> int | None:
    if not path.exists():
        return None
    return path.stat().st_size


def parse_data_stores_section(section: dict[str, str]) -> list[dict[str, Any]]:
    stores: list[dict[str, Any]] = []
    for key in sorted(section):
        if not key.startswith("DataStore"):
            continue
        raw_value = section[key]
        parts = raw_value.rsplit(" ", 1)
        name = parts[0]
        enabled_flag = parts[1] if len(parts) == 2 else ""
        stores.append(
            {
                "slot": key,
                "name": name,
                "enabled_flag": enabled_flag,
                "confidence": "confirmed",
            }
        )

    return stores


def section_numeric_suffix(section_name: str) -> int | None:
    match = re.search(r"(\d+)$", section_name)
    if match is None:
        return None
    return int(match.group(1))


def select_data_store_section_name(sections: dict[str, dict[str, str]], model_section_name: str | None = None) -> str | None:
    section_names = list(sections)
    if not section_names:
        return None

    data_store_section_names = [name for name in section_names if name.startswith("DataStores")]
    if not data_store_section_names:
        return None

    if not model_section_name or model_section_name not in sections:
        return data_store_section_names[0]

    model_index = section_names.index(model_section_name)
    model_suffix = section_numeric_suffix(model_section_name)
    if model_suffix is not None:
        for section_name in data_store_section_names:
            if section_numeric_suffix(section_name) == model_suffix:
                return section_name

    ranked_candidates = sorted(
        (
            (
                abs(section_names.index(section_name) - model_index),
                abs((section_numeric_suffix(section_name) or 0) - (model_suffix or 0)),
                section_names.index(section_name),
                section_name,
            )
            for section_name in data_store_section_names
        )
    )
    return ranked_candidates[0][3]


def parse_data_stores(sections: dict[str, dict[str, str]], model_section_name: str | None = None) -> list[dict[str, Any]]:
    data_store_section_name = select_data_store_section_name(sections, model_section_name=model_section_name)
    if data_store_section_name is None:
        return []

    return parse_data_stores_section(sections[data_store_section_name])


def select_model_section_name(sections: dict[str, dict[str, str]]) -> str | None:
    candidate_names = [name for name in sections if name.startswith("MODEL")]
    if not candidate_names:
        return None

    for candidate_name in candidate_names:
        candidate = sections[candidate_name]
        if candidate.get("ModelType") == "Design" or candidate.get("Name") == "Design":
            return candidate_name
    return candidate_names[0]


def select_model_section(sections: dict[str, dict[str, str]]) -> dict[str, str]:
    selected_name = select_model_section_name(sections)
    if selected_name is None:
        return {}
    return sections[selected_name]


def parse_genexus_version(kb_dir: Path, warnings: list[str], *, display_kb_directory: str | None = None) -> dict[str, Any]:
    gxw_path = find_first_file(kb_dir, "*.gxw")
    if gxw_path is None:
        warnings.append("No .gxw file found")
        return {
            "file": None,
            "friendly_name": None,
            "friendly_version": None,
            "product_version": None,
            "version_number": None,
            "installation_path": None,
            "confidence": "unknown",
        }

    root = read_xml_file(gxw_path)
    display_file = (
        sanitize_kb_rooted_path(gxw_path, actual_kb_dir=kb_dir, display_kb_dir=display_kb_directory)
        if display_kb_directory
        else str(gxw_path)
    )
    return {
        "file": display_file,
        "friendly_name": root.findtext("FriendlyName"),
        "friendly_version": root.findtext("FriendlyVersion"),
        "product_version": root.findtext("ProductVersion"),
        "version_number": root.findtext("VersionNumber"),
        "installation_path": root.findtext("InstallationPath"),
        "confidence": "confirmed",
    }


def parse_connection_info(kb_dir: Path, warnings: list[str]) -> dict[str, Any]:
    path = kb_dir / "knowledgebase.connection"
    if not path.exists():
        warnings.append("knowledgebase.connection not found")
        return {
            "db_name": None,
            "server_instance": None,
            "integrated_security": None,
            "directory": None,
            "confidence": "unknown",
        }

    root = read_xml_file(path)
    return {
        "db_name": root.findtext("DBName"),
        "server_instance": root.findtext("ServerInstance"),
        "integrated_security": root.findtext("IntegratedSecurity"),
        "directory": root.findtext("Directory"),
        "confidence": "confirmed",
    }


def classify_navigation_object(name: str, navigation_path: str) -> tuple[list[str], str]:
    lower_name = name.lower()
    lower_path = navigation_path.lower()
    families: list[str] = []

    if (
        lower_name.startswith("k2b")
        or "k2btools" in lower_name
        or "k2bfsg" in lower_name
        or "\\k2btools\\" in lower_path
        or "\\k2bfsg\\" in lower_path
    ):
        families.append("k2b")

    if (
        lower_name.startswith("ww")
        or lower_name.endswith("ww")
        or lower_name.startswith("exportww")
        or lower_name.startswith("reportww")
        or "wwpbaseobjects" in lower_name
        or "workwith" in lower_name
        or "\\wwpbaseobjects\\" in lower_path
    ):
        families.append("wwp")

    if lower_name.startswith("gam") or "\\gam\\" in lower_path or ".gam" in lower_name:
        families.append("gam")

    if not families:
        families.append("custom")

    if "k2b" in families:
        primary = "k2b"
    elif "gam" in families:
        primary = "gam"
    elif "wwp" in families:
        primary = "wwp"
    else:
        primary = "custom"

    return families, primary


def navigation_context(navigation_path: str) -> dict[str, str]:
    normalized = (navigation_path or "").replace("\\", "/").strip("/")
    segments = [segment for segment in normalized.split("/") if segment]
    module = ""
    if "NVG" in segments:
        nvg_index = segments.index("NVG")
        if len(segments) > nvg_index + 2:
            module = segments[nvg_index + 1]
        elif segments:
            module = Path(segments[-1]).stem
    return {
        "normalized_path": normalized,
        "module": module or (segments[-2] if len(segments) >= 2 else ""),
        "hotspot": "/".join(segments[:4]) if len(segments) >= 4 else normalized,
    }


def parse_navigation_index(kb_dir: Path, warnings: list[str]) -> list[dict[str, Any]]:
    path = kb_dir / "nav_objs.xml"
    if not path.exists():
        warnings.append("nav_objs.xml not found")
        return []

    root = read_xml_file(path)
    entries: list[dict[str, Any]] = []
    for obj in root.findall(".//Object"):
        name = (obj.findtext("ObjName") or "").strip()
        navigation_path = (obj.findtext("ObjNavig") or "").strip()
        families, primary_kind = classify_navigation_object(name, navigation_path)
        context = navigation_context(navigation_path)
        entries.append(
            {
                "name": name,
                "navigation_path": navigation_path,
                "module": context["module"],
                "hotspot": context["hotspot"],
                "families": families,
                "primary_kind": primary_kind,
                "selectors": {"name": name, "navigation_path": navigation_path},
            }
        )
    return entries


def parse_iar_index(kb_dir: Path, warnings: list[str]) -> list[dict[str, Any]]:
    path = kb_dir / "iar_objs.xml"
    if not path.exists():
        warnings.append("iar_objs.xml not found")
        return []

    root = read_xml_file(path)
    entries: list[dict[str, Any]] = []
    for obj in root.findall(".//Object"):
        table_name = (obj.findtext("./Table/TableName") or "").strip()
        navigation_path = (obj.findtext("ObjNavig") or "").strip()
        if table_name or navigation_path:
            entries.append({"table_name": table_name, "navigation_path": navigation_path})
    return entries


def navigation_bucket(entries: list[dict[str, Any]], family: str, limit: int = 8) -> list[dict[str, Any]]:
    result = [entry for entry in entries if family in entry["families"]]
    return result[:limit]


def search_nav_objects(kb_dir: Path, query: str, kind: str = "all") -> list[dict[str, Any]]:
    kb_dir = ensure_kb_directory(kb_dir)
    warnings: list[str] = []
    entries = parse_navigation_index(kb_dir, warnings)
    query_lower = query.lower()
    kind_lower = kind.lower()
    matches: list[dict[str, Any]] = []

    for entry in entries:
        if query_lower not in entry["name"].lower() and query_lower not in entry["navigation_path"].lower():
            continue
        if kind_lower != "all" and kind_lower not in entry["families"]:
            continue
        matches.append(entry)

    return matches


def inspect_kb(kb_dir: Path, *, display_kb_directory: str | None = None) -> dict[str, Any]:
    resolved_kb_dir = ensure_kb_directory(kb_dir)
    warnings: list[str] = []
    rendered_kb_dir = display_kb_directory or str(resolved_kb_dir)

    model_ini_path = resolved_kb_dir / "model.ini"
    if not model_ini_path.exists():
        raise FileNotFoundError(f"model.ini not found in KB directory: {resolved_kb_dir}")

    sections = parse_ini_sections(model_ini_path)
    model_section_name = select_model_section_name(sections)
    model_section = sections.get(model_section_name, {}) if model_section_name else {}
    data_stores = parse_data_stores(sections, model_section_name=model_section_name)
    connection = parse_connection_info(resolved_kb_dir, warnings)
    genexus_version = parse_genexus_version(resolved_kb_dir, warnings, display_kb_directory=rendered_kb_dir)
    navigation_entries = parse_navigation_index(resolved_kb_dir, warnings)
    iar_entries = parse_iar_index(resolved_kb_dir, warnings)

    k2b_modules = [
        {
            "name": key.replace("K2BTools_Module_", "").replace("_Version", ""),
            "version": value,
            "confidence": "confirmed" if value and value != "0.0" else "weak_signal",
        }
        for key, value in sorted(model_section.items())
        if key.startswith("K2BTools_Module_")
    ]
    k2b_theme_versions = [
        {
            "name": key.replace("K2BTools_Theme_", "").replace("_Version", ""),
            "version": value,
            "confidence": "confirmed" if value and value != "0.0" else "weak_signal",
        }
        for key, value in sorted(model_section.items())
        if key.startswith("K2BTools_Theme_")
    ]

    k2b_navigation = navigation_bucket(navigation_entries, "k2b")
    wwp_navigation = navigation_bucket(navigation_entries, "wwp")
    gam_navigation = navigation_bucket(navigation_entries, "gam")
    custom_navigation = [entry for entry in navigation_entries if entry["primary_kind"] == "custom"][:8]

    active_theme = model_section.get("Theme")
    design_system_theme = next(
        (entry["name"] for entry in k2b_theme_versions if "Aries" in entry["name"] and entry["version"] not in {"", "0.0"}),
        None,
    )

    report = {
        "kb_directory": rendered_kb_dir,
        "genexus_version": genexus_version,
        "data_stores": data_stores,
        "security": {
            "integrated_security_level": model_section.get("IntegratedSecurityLevel"),
            "integrated_security_login_web": model_section.get("IntegratedSecurityLoginWeb"),
            "integrated_security_not_authorized_web": model_section.get("IntegratedSecurityNotAuthorizedWeb"),
            "gam_roles_synchronization": model_section.get("PWFEnableGamRolesSynchronization"),
            "connection_integrated_security": connection["integrated_security"],
            "confidence": "confirmed" if model_section.get("IntegratedSecurityLevel") else "unknown",
        },
        "k2b_signals": {
            "status": {
                "value": model_section.get("K2BToolsStatus"),
                "confidence": "confirmed" if model_section.get("K2BToolsStatus") == "Active" else "unknown",
            },
            "modules": k2b_modules,
            "theme_versions": k2b_theme_versions,
            "navigation": {
                "match_count": len(k2b_navigation),
                "confidence": "strong_signal" if k2b_navigation else "weak_signal",
                "examples": k2b_navigation,
            },
        },
        "wwp_signals": {
            "navigation": {
                "match_count": len(wwp_navigation),
                "confidence": "strong_signal" if wwp_navigation else "unknown",
                "examples": wwp_navigation,
            }
        },
        "gam_signals": {
            "data_store": {
                "present": any(store["name"] == "GAM" for store in data_stores),
                "confidence": "confirmed" if any(store["name"] == "GAM" for store in data_stores) else "unknown",
            },
            "navigation": {
                "match_count": len(gam_navigation),
                "confidence": "strong_signal" if gam_navigation else "weak_signal",
                "examples": gam_navigation,
            },
        },
        "design_system": {
            "active_theme": active_theme,
            "k2b_design_system_theme": design_system_theme,
            "css_libraries": list_directories(resolved_kb_dir / "CSSLibraries"),
            "k2b_folder_present": (resolved_kb_dir / "K2BTools-001").exists(),
            "confidence": "confirmed" if active_theme else "unknown",
        },
        "user_controls": {
            "directories": list_directories(resolved_kb_dir / "UserControls"),
            "confidence": "confirmed" if (resolved_kb_dir / "UserControls").exists() else "unknown",
        },
        "navigation_examples": {
            "k2b": k2b_navigation,
            "wwp": wwp_navigation,
            "gam": gam_navigation,
            "custom": custom_navigation,
        },
        "knowledge_base_connection": connection,
        "indexes": {
            "nav_objects": len(navigation_entries),
            "iar_objects": len(iar_entries),
            "kb_data_size_bytes": file_size(resolved_kb_dir / "kb.data"),
        },
        "warnings": warnings,
    }

    return report


def render_markdown_report(report: dict[str, Any]) -> str:
    lines: list[str] = [
        f"# Read-only KB report: {Path(report['kb_directory']).name}",
        "",
        f"- KB directory: `{report['kb_directory']}`",
        f"- GeneXus: `{report['genexus_version'].get('friendly_version') or '<unknown>'}`",
        f"- Theme: `{report['design_system'].get('active_theme') or '<unknown>'}`",
        f"- Data stores: `{', '.join(store['name'] for store in report['data_stores']) or '<none>'}`",
        "",
        "## Security",
        "",
        f"- IntegratedSecurityLevel: `{report['security'].get('integrated_security_level') or '<unknown>'}`",
        f"- Login object: `{report['security'].get('integrated_security_login_web') or '<unknown>'}`",
        f"- Not authorized object: `{report['security'].get('integrated_security_not_authorized_web') or '<unknown>'}`",
        f"- GAM role sync: `{report['security'].get('gam_roles_synchronization') or '<unknown>'}`",
        "",
        "## Framework Signals",
        "",
        f"- K2B status: `{report['k2b_signals']['status']['value'] or '<unknown>'}` ({report['k2b_signals']['status']['confidence']})",
        f"- WWP navigation matches: `{report['wwp_signals']['navigation']['match_count']}` ({report['wwp_signals']['navigation']['confidence']})",
        f"- GAM data store present: `{report['gam_signals']['data_store']['present']}` ({report['gam_signals']['data_store']['confidence']})",
        "",
        "## Navigation Examples",
        "",
    ]

    for family in ("k2b", "wwp", "gam", "custom"):
        lines.append(f"### {family.upper()}")
        examples = report["navigation_examples"][family]
        if not examples:
            lines.append("- <none>")
        else:
            for example in examples:
                lines.append(f"- `{example['name']}` -> `{example['navigation_path']}`")
        lines.append("")

    lines.extend(
        [
            "## Warnings",
            "",
        ]
    )
    if report["warnings"]:
        lines.extend(f"- {warning}" for warning in report["warnings"])
    else:
        lines.append("- <none>")
    lines.append("")
    return "\n".join(lines)


def render_text_report(report: dict[str, Any]) -> str:
    lines = [
        f"KB: {report['kb_directory']}",
        f"GeneXus: {report['genexus_version'].get('friendly_version') or '<unknown>'}",
        f"Theme: {report['design_system'].get('active_theme') or '<unknown>'}",
        f"K2B status: {report['k2b_signals']['status']['value'] or '<unknown>'}",
        f"WWP navigation matches: {report['wwp_signals']['navigation']['match_count']}",
        f"GAM data store present: {report['gam_signals']['data_store']['present']}",
        f"UserControls directories: {', '.join(report['user_controls']['directories']) or '<none>'}",
    ]
    if report["warnings"]:
        lines.append("Warnings:")
        lines.extend(f"- {warning}" for warning in report["warnings"])
    return "\n".join(lines)


def write_output_file(kb_dir: Path, output_path: Path, content: str) -> Path:
    safe_path = validate_safe_output_path(kb_dir, output_path)
    safe_path.parent.mkdir(parents=True, exist_ok=True)
    safe_path.write_text(content, encoding="utf-8")
    return safe_path


def build_inspect_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Inspect a GeneXus KB directory in read-only mode.")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout instead of the plain-text summary")
    parser.add_argument("kb_dir", help="Path to the GeneXus KB directory")
    parser.add_argument("--json-out", help="Optional JSON output path inside documentacao/analises or artefatos/relatorios")
    parser.add_argument("--md-out", help="Optional Markdown output path inside documentacao/analises or artefatos/relatorios")
    return parser


def build_search_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Search nav_objs.xml inside a GeneXus KB directory.")
    parser.add_argument("kb_dir", help="Path to the GeneXus KB directory")
    parser.add_argument("--query", required=True, help="Case-insensitive text to search in object names and navigation paths")
    parser.add_argument(
        "--kind",
        choices=("all", "k2b", "wwp", "gam", "custom"),
        default="all",
        help="Filter matches by framework family",
    )
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of plain text")
    return parser


def inspect_main(argv: list[str] | None = None) -> int:
    parser = build_inspect_parser()
    args = parser.parse_args(argv)

    kb_target = resolve_kb_target(Path(args.kb_dir))
    report = inspect_kb(kb_target.actual_path, display_kb_directory=kb_target.display_path)
    if args.json_out:
        write_output_file(kb_target.actual_path, Path(args.json_out), json.dumps(report, indent=2, ensure_ascii=True))
    if args.md_out:
        write_output_file(kb_target.actual_path, Path(args.md_out), render_markdown_report(report))

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=True))
    else:
        print(render_text_report(report))
    if args.json_out:
        print(f"JSON report saved to: {resolve_path(Path(args.json_out))}")
    if args.md_out:
        print(f"Markdown report saved to: {resolve_path(Path(args.md_out))}")
    return 0


def search_main(argv: list[str] | None = None) -> int:
    parser = build_search_parser()
    args = parser.parse_args(argv)

    kb_target = resolve_kb_target(Path(args.kb_dir))
    kb_dir = kb_target.actual_path
    warnings: list[str] = []
    entries = parse_navigation_index(kb_dir, warnings)
    matches = [
        entry
        for entry in entries
        if args.query.lower() in entry["name"].lower() or args.query.lower() in entry["navigation_path"].lower()
    ]
    if args.kind != "all":
        matches = [entry for entry in matches if args.kind in entry["families"]]

    payload = {
        "kb_directory": kb_target.display_path,
        "query": args.query,
        "kind": args.kind,
        "match_count": len(matches),
        "matches": matches,
        "warnings": warnings,
    }

    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=True))
        return 0

    print(f"KB: {payload['kb_directory']}")
    print(f"Query: {payload['query']}")
    print(f"Kind: {payload['kind']}")
    print(f"Matches: {payload['match_count']}")
    for match in matches:
        families = ", ".join(match["families"])
        print(f"- {match['name']} [{families}] -> {match['navigation_path']}")
    if warnings:
        print("Warnings:")
        for warning in warnings:
            print(f"- {warning}")
    return 0
