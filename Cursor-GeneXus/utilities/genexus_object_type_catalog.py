#!/usr/bin/env python3
"""Load the curated GeneXus object type catalog with optional local override."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any


WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BASE_CATALOG = WORKSPACE_ROOT / "documentation" / "references" / "gx-object-type-catalog.json"
DEFAULT_OVERRIDE_RELATIVE = Path("scripts") / "gx-object-type-catalog.override.json"


def load_catalog_file(path: Path) -> dict[str, Any]:
    try:
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError as exc:
        raise RuntimeError(f"Object type catalog not found: {path}") from exc
    if not isinstance(payload.get("types"), dict):
        raise RuntimeError(f"Object type catalog has invalid 'types': {path}")
    return payload


def normalize_type_entries(types: dict[str, Any]) -> dict[str, dict[str, Any]]:
    normalized: dict[str, dict[str, Any]] = {}
    for canonical_type, raw_entry in types.items():
        if not isinstance(raw_entry, dict):
            raise RuntimeError(f"Object type catalog entry must be an object: {canonical_type}")
        entry = dict(raw_entry)
        entry["canonicalType"] = str(canonical_type)
        normalized[str(canonical_type)] = entry
    return normalized


def merge_catalogs(base: dict[str, Any], override: dict[str, Any] | None) -> dict[str, Any]:
    merged_types = normalize_type_entries(base["types"])
    if override is not None:
        merged_types.update(normalize_type_entries(override["types"]))
    return {
        "version": int(base.get("version", 0)),
        "types": merged_types,
        "schemaVersion": override.get("schemaVersion") if override else base.get("schemaVersion"),
    }


def resolve_parallel_kb_root(source_root: Path, explicit_root: Path | None) -> Path | None:
    if explicit_root is not None:
        return explicit_root.resolve()
    if source_root.name.casefold() == "objetosdakbemxml":
        return source_root.parent.resolve()
    return None


def resolve_parallel_kb_root_from_index(index_path: Path, explicit_root: Path | None) -> Path | None:
    if explicit_root is not None:
        return explicit_root.resolve()
    parent = index_path.resolve().parent
    if parent.name.casefold() == "kbintelligence":
        return parent.parent.resolve()
    return None


def resolve_override_path(parallel_kb_root: Path | None, explicit_override: Path | None) -> Path | None:
    if explicit_override is not None:
        resolved = explicit_override.resolve()
        return resolved if resolved.is_file() else None
    if parallel_kb_root is None:
        return None
    candidate = parallel_kb_root / DEFAULT_OVERRIDE_RELATIVE
    return candidate if candidate.is_file() else None


def resolve_effective_catalog(
    *,
    source_root: Path,
    parallel_kb_root: Path | None = None,
    catalog_override_path: Path | None = None,
    base_catalog_path: Path | None = None,
) -> tuple[dict[str, Any], Path | None]:
    base = load_catalog_file((base_catalog_path or DEFAULT_BASE_CATALOG).resolve())
    resolved_parallel = resolve_parallel_kb_root(source_root, parallel_kb_root)
    override_path = resolve_override_path(resolved_parallel, catalog_override_path)
    override = load_catalog_file(override_path) if override_path else None
    return merge_catalogs(base, override), override_path


def resolve_effective_catalog_for_query(
    *,
    index_path: Path,
    parallel_kb_root: Path | None = None,
    catalog_override_path: Path | None = None,
    base_catalog_path: Path | None = None,
) -> tuple[dict[str, Any], Path | None]:
    base = load_catalog_file((base_catalog_path or DEFAULT_BASE_CATALOG).resolve())
    resolved_parallel = resolve_parallel_kb_root_from_index(index_path, parallel_kb_root)
    override_path = resolve_override_path(resolved_parallel, catalog_override_path)
    override = load_catalog_file(override_path) if override_path else None
    return merge_catalogs(base, override), override_path


def guid_index(catalog: dict[str, Any]) -> dict[str, str]:
    result: dict[str, str] = {}
    for canonical_type, entry in catalog["types"].items():
        guid = entry.get("objectTypeGuid")
        if guid:
            result[str(guid).lower()] = str(canonical_type)
    return result


def label_index(catalog: dict[str, Any], fallback: dict[str, str]) -> dict[str, str]:
    result = dict(fallback)
    for canonical_type, entry in catalog["types"].items():
        labels = {
            str(canonical_type),
            str(canonical_type).replace("_", " "),
            str(entry.get("folderName") or ""),
        }
        for label in labels:
            normalized = " ".join(label.lower().split())
            if normalized:
                result[normalized] = str(canonical_type)
                result[normalized.replace(" ", "")] = str(canonical_type)
    return result


def queryable_by_type(catalog: dict[str, Any], canonical_type: str) -> bool:
    entry = catalog.get("types", {}).get(canonical_type)
    if not isinstance(entry, dict):
        return True
    return bool(entry.get("queryableByKbIntelligence", True))
