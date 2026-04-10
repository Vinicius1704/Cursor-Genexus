#!/usr/bin/env python3
"""Mutation and apply helpers split out from the GeneXus platform facade."""

from __future__ import annotations

import shutil
from pathlib import Path
from typing import Any
from uuid import uuid4
from xml.etree import ElementTree as ET

try:
    from .genexus_platform import (
        BUNDLE_SCHEMA_VERSION,
        MutationResult,
        XML_DECLARATION_ENCODING_PATTERN,
        file_sha1,
        now_utc,
        snapshot_genexus_input,
        snapshot_ref,
    )
    from .genexus_platform_io import (
        default_bundle_dir,
        dump_json,
        validate_mutation_artifact_targets,
        workspace_temp_parent,
    )
    from .edit_xpz import dependency_maps as xpz_dependency_maps
    from .edit_xpz import find_object, read_export_xml, set_property, set_source_text, write_xpz
except ImportError:
    from genexus_platform import (
        BUNDLE_SCHEMA_VERSION,
        MutationResult,
        XML_DECLARATION_ENCODING_PATTERN,
        file_sha1,
        now_utc,
        snapshot_genexus_input,
        snapshot_ref,
    )
    from genexus_platform_io import (
        default_bundle_dir,
        dump_json,
        validate_mutation_artifact_targets,
        workspace_temp_parent,
    )
    from edit_xpz import dependency_maps as xpz_dependency_maps
    from edit_xpz import find_object, read_export_xml, set_property, set_source_text, write_xpz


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
    try:
        from .genexus_platform_validation import compare_snapshots
    except ImportError:
        from genexus_platform_validation import compare_snapshots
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
    try:
        from .genexus_platform_validation import compare_snapshots
    except ImportError:
        from genexus_platform_validation import compare_snapshots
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


def perform_idempotence_check(plan_payload: dict[str, Any], output_path: Path, bundle_dir: Path) -> dict[str, Any]:
    try:
        from .genexus_platform_validation import compare_snapshots
    except ImportError:
        from genexus_platform_validation import compare_snapshots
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
        for p in (second_output, second_rollback):
            if p.exists():
                p.unlink()


def apply_change_plan(
    input_xpz: Path,
    plan_payload: dict[str, Any],
    *,
    output_path: Path,
    rollback_path: Path,
    bundle_dir: Path | None = None,
    real_cert_config_path: Path | None = None,
) -> MutationResult:
    try:
        from .genexus_platform_validation import validate_change
    except ImportError:
        from genexus_platform_validation import validate_change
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
    for file_path, payload in bundle_payloads.items():
        file_path.write_text(dump_json(payload), encoding="utf-8")

    bundle_manifest_payload = {
        "generated_at_utc": now_utc(),
        "bundle_schema_version": BUNDLE_SCHEMA_VERSION,
        "input_snapshot_ref": snapshot_ref(snapshot_genexus_input(resolved_input_xpz)),
        "output_snapshot_ref": snapshot_ref(snapshot_genexus_input(resolved_output_path)),
        "validation_ok": validation_report.ok,
        "proof_class": certification["proof_class"],
        "artifacts": {
            key: {
                "path": str(artifact_path),
                "sha1": file_sha1(artifact_path),
            }
            for key, artifact_path in {
                "output_xpz": resolved_output_path,
                "rollback_xpz": resolved_rollback_path,
                **{key: value for key, value in bundle_file_map.items() if key != "bundle_manifest"},
            }.items()
            if artifact_path.exists()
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
