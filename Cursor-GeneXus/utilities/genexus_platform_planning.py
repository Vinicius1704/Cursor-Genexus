#!/usr/bin/env python3
"""Planning and intent resolution helpers split out from the GeneXus platform facade."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Any

try:
    from .genexus_platform import (
        CRITICAL_FAMILIES_FOR_REAL_CERTIFICATION,
        CRITICAL_FRAMEWORK_ROLES_FOR_REAL_CERTIFICATION,
        ChangeIntent,
        ChangePlan,
        GeneXusObject,
        KnowledgeBaseSnapshot,
        XpzSnapshot,
        compatibility_targets_for_snapshot,
        normalize_whitespace,
        object_summary_for_catalog,
        snapshot_genexus_input,
        snapshot_ref,
        stable_payload_hash,
    )
except ImportError:
    from genexus_platform import (
        CRITICAL_FAMILIES_FOR_REAL_CERTIFICATION,
        CRITICAL_FRAMEWORK_ROLES_FOR_REAL_CERTIFICATION,
        ChangeIntent,
        ChangePlan,
        GeneXusObject,
        KnowledgeBaseSnapshot,
        XpzSnapshot,
        compatibility_targets_for_snapshot,
        normalize_whitespace,
        object_summary_for_catalog,
        snapshot_genexus_input,
        snapshot_ref,
        stable_payload_hash,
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
