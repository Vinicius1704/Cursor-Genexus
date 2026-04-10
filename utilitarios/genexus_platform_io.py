#!/usr/bin/env python3
"""Shared IO and workspace-path helpers for the GeneXus platform facade."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any


WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
EXPORTS_ROOT = WORKSPACE_ROOT / "artefatos" / "exportacoes"


def dump_json(payload: dict[str, Any]) -> str:
    return json.dumps(payload, indent=2, ensure_ascii=True)


def maybe_write_json_output(payload: dict[str, Any], output_path: Path | None) -> None:
    if output_path is None:
        return
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(dump_json(payload), encoding="utf-8")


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
