#!/usr/bin/env python3
"""Validation, comparison, and certification helpers split out from the GeneXus platform facade."""

from __future__ import annotations

import os
import subprocess
import time
from pathlib import Path
from typing import Any

try:
    from .genexus_platform import (
        COMPARE_SCHEMA_VERSION,
        CRITICAL_FAMILIES_FOR_REAL_CERTIFICATION,
        CRITICAL_FRAMEWORK_ROLES_FOR_REAL_CERTIFICATION,
        GeneXusObject,
        KnowledgeBaseSnapshot,
        REAL_CERT_CONFIG_ENV,
        ValidationReport,
        XpzSnapshot,
        compatibility_targets_for_snapshot,
        first_source_text,
        list_object_parts,
        normalize_whitespace,
        object_delta_summary,
        parse_api_service_mappings,
        sha1_text,
        snapshot_genexus_input,
        snapshot_to_dict,
        source_markers,
        source_text_for_part,
        truthy_text,
    )
    from .genexus_platform_io import load_json_file
    from .edit_xpz import read_export_xml
except ImportError:
    from genexus_platform import (
        COMPARE_SCHEMA_VERSION,
        CRITICAL_FAMILIES_FOR_REAL_CERTIFICATION,
        CRITICAL_FRAMEWORK_ROLES_FOR_REAL_CERTIFICATION,
        GeneXusObject,
        KnowledgeBaseSnapshot,
        REAL_CERT_CONFIG_ENV,
        ValidationReport,
        XpzSnapshot,
        compatibility_targets_for_snapshot,
        first_source_text,
        list_object_parts,
        normalize_whitespace,
        object_delta_summary,
        parse_api_service_mappings,
        sha1_text,
        snapshot_genexus_input,
        snapshot_to_dict,
        source_markers,
        source_text_for_part,
        truthy_text,
    )
    from genexus_platform_io import load_json_file
    from edit_xpz import read_export_xml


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


def build_certification_report(
    before_path: Path,
    after_path: Path,
    plan_payload: dict[str, Any],
    validation_report: ValidationReport,
    *,
    bundle_dir: Path | None = None,
    real_cert_config_path: Path | None = None,
) -> dict[str, Any]:
    try:
        from .genexus_platform_mutation import (
            idempotent_reapply_for_plan,
            plan_is_replayable,
            roundtrip_stable_for_xpz,
            xml_encoding_from_text,
        )
    except ImportError:
        from genexus_platform_mutation import (
            idempotent_reapply_for_plan,
            plan_is_replayable,
            roundtrip_stable_for_xpz,
            xml_encoding_from_text,
        )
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


def validate_change(
    before_path: Path,
    after_path: Path,
    plan_payload: dict[str, Any] | None = None,
    *,
    real_cert_config_path: Path | None = None,
    bundle_dir: Path | None = None,
) -> ValidationReport:
    try:
        from .genexus_platform_mutation import (
            idempotent_reapply_for_plan,
            plan_is_replayable,
            roundtrip_stable_for_xpz,
            xml_encoding_from_text,
        )
    except ImportError:
        from genexus_platform_mutation import (
            idempotent_reapply_for_plan,
            plan_is_replayable,
            roundtrip_stable_for_xpz,
            xml_encoding_from_text,
        )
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
