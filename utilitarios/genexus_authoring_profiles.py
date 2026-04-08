#!/usr/bin/env python3
"""Dual-stack authoring helpers for GeneXus, K2BTools, and WorkWithPlus."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

try:
    from .genexus_kb_readonly import (
        ensure_kb_directory,
        inspect_kb,
        parse_navigation_index,
        read_text_file,
        validate_safe_output_path,
        write_output_file,
    )
except ImportError:
    from genexus_kb_readonly import (
        ensure_kb_directory,
        inspect_kb,
        parse_navigation_index,
        read_text_file,
        validate_safe_output_path,
        write_output_file,
    )


WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
PORTAL_ROOT = WORKSPACE_ROOT / "documentacao" / "portal-genexus"
SKILLS_ROOT = WORKSPACE_ROOT / "habilidades-em-preparacao"
K2B_INSTALL_PATH = Path(r"C:\Program Files (x86)\Genexus U14 K2B Tools")
WWP_INSTALL_PATH = Path(r"C:\Program Files (x86)\GeneXus\GeneXus18")
STACK_CHOICES = ("generic", "k2b", "wwp")
WORKSPACE_OUTPUT_ROOTS = (
    WORKSPACE_ROOT / "documentacao" / "analises",
    WORKSPACE_ROOT / "artefatos" / "relatorios",
)

TOPIC_LIBRARY: dict[str, list[dict[str, Any]]] = {
    "generic": [
        {
            "topic_id": "transaction-and-bc",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?2277%2CBusiness+Component+variables+methods=",
                "https://wiki.genexus.com/commwiki/wiki?31696%2CBusiness+Component+Update+method=",
                "https://wiki.genexus.com/commwiki/wiki?8546%2CFunctions+in+Transactions=",
            ],
            "vendor_practice_sources": [],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [],
            "validation_mode": "kb+lab",
            "status": "strong_signal",
        },
        {
            "topic_id": "procedure-and-api",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?28213,Procedures+Category",
            ],
            "vendor_practice_sources": [],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [],
            "validation_mode": "kb+lab",
            "status": "strong_signal",
        },
        {
            "topic_id": "data-provider-and-sdt",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?56081%2CData+Provider+property+in+Attributes%2FVariables=",
            ],
            "vendor_practice_sources": [],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [],
            "validation_mode": "kb+lab",
            "status": "strong_signal",
        },
        {
            "topic_id": "screen-authoring",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?15974,Web+Panel+object",
            ],
            "vendor_practice_sources": [],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [],
            "validation_mode": "kb+manual-checklist",
            "status": "strong_signal",
        },
        {
            "topic_id": "validation-and-gxtest",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?46652,GXtest+Category",
            ],
            "vendor_practice_sources": [],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [],
            "validation_mode": "lab+gxtest",
            "status": "sinal fraco",
        },
    ],
    "k2b": [
        {
            "topic_id": "k2b-pattern-lifecycle",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?8546%2CFunctions+in+Transactions=",
            ],
            "vendor_practice_sources": [
                "https://wiki.k2btools.com/k2btools/wiki?21467%2CK2BTools+patterns=",
                "https://wiki.k2btools.com/k2btools/wiki?20836%2CShow+Preview+action+in+K2BTools+patterns=",
            ],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [
                "ExternalProject: K2BFSG.FastStartGAMMenu",
                "ExternalProject: WWPedido",
            ],
            "validation_mode": "kb+lab-k2b",
            "status": "confirmado",
        },
        {
            "topic_id": "k2b-menu-and-security",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option=",
            ],
            "vendor_practice_sources": [
                "https://wiki.k2btools.com/k2btools/wiki?22151%2CCreating+an+Entity+Services+instance=",
            ],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [
                "ExternalProject: K2BListAllMenusInitializations",
                "ExternalProject: K2BListAllStaticMenus",
                "ExternalProject: K2BFSG.FastStartGAMMenu",
            ],
            "validation_mode": "kb+lab-k2b",
            "status": "confirmado",
        },
    ],
    "wwp": [
        {
            "topic_id": "wwp-screen-authoring",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?15974,Web+Panel+object",
            ],
            "vendor_practice_sources": [
                "https://docs.workwithplus.com/web",
                "https://docs.workwithplus.com/com.wiki.wiki?646%2C%2C=",
                "https://docs.workwithplus.com/com.wiki.wiki?759%2CWorking+without+base+table%2C=",
            ],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [
                "ExternalProject: PessoaWW",
                "ExternalProject: SolicitacaoServicoWW",
                "ExternalProject: WWPBaseObjects.LoadMenu_GAMMenu",
            ],
            "validation_mode": "kb+lab-wwp",
            "status": "confirmado",
        },
        {
            "topic_id": "wwp-dynamic-forms",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?56081%2CData+Provider+property+in+Attributes%2FVariables=",
            ],
            "vendor_practice_sources": [
                "https://docs.workwithplus.com/web",
            ],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [
                "ExternalProject: WorkWithPlus.DynamicForms.WWP_FormWW",
                "ExternalProject: WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC",
            ],
            "validation_mode": "kb+lab-wwp",
            "status": "confirmado",
        },
        {
            "topic_id": "wwp-gam-integration",
            "official_sources": [
                "https://wiki.genexus.com/commwiki/wiki?16288,GAM+-+Applications+Registration+option=",
            ],
            "vendor_practice_sources": [
                "https://docs.workwithplus.com/wiki?60%2CToc%3AGAM+%2B+WorkWithPlus%2C=",
            ],
            "community_sources": [
                "https://stackoverflow.com/tags/genexus",
            ],
            "kb_evidence": [
                "ExternalProject: GAMWWUsers",
                "ExternalProject: GAMWWRoles",
                "ExternalProject: WWPBaseObjects.LoadMenu_GAMMenu",
            ],
            "validation_mode": "kb+lab-wwp",
            "status": "confirmado",
        },
    ],
}


def normalize_stack_profile(stack_profile: str) -> str:
    normalized = stack_profile.strip().lower()
    if normalized not in STACK_CHOICES and normalized != "all":
        raise ValueError(f"Unsupported stack profile: {stack_profile}")
    return normalized


def is_relative_to(path: Path, candidate_parent: Path) -> bool:
    try:
        path.relative_to(candidate_parent)
        return True
    except ValueError:
        return False


def find_gxtest_runner(installation_path: Path) -> Path | None:
    if not installation_path.exists():
        return None
    matches = sorted(installation_path.rglob("GXtestRunner.exe"))
    return matches[0] if matches else None


def inspect_installation(installation_path: Path, stack_profile: str) -> dict[str, Any]:
    geneXus_exe = installation_path / "GeneXus.exe"
    gxtest_runner = find_gxtest_runner(installation_path)
    return {
        "stack_profile": stack_profile,
        "path": str(installation_path),
        "geneXus_exe_present": geneXus_exe.exists(),
        "gxtest_runner_present": gxtest_runner is not None,
        "gxtest_runner_path": str(gxtest_runner) if gxtest_runner else None,
        "version_hint": installation_path.name,
        "ready_for_lab": geneXus_exe.exists(),
    }


def detect_installation_profiles() -> dict[str, Any]:
    k2b_installation = inspect_installation(K2B_INSTALL_PATH, "k2b")
    wwp_installation = inspect_installation(WWP_INSTALL_PATH, "wwp")
    ready_profiles = [
        profile
        for profile, payload in (("k2b", k2b_installation), ("wwp", wwp_installation))
        if payload["ready_for_lab"]
    ]

    warnings: list[str] = []
    if not k2b_installation["geneXus_exe_present"]:
        warnings.append("K2B installation is missing GeneXus.exe")
    if not wwp_installation["geneXus_exe_present"]:
        warnings.append("WWP installation is missing GeneXus.exe")

    return {
        "k2b_installation_path": str(K2B_INSTALL_PATH),
        "wwp_installation_path": str(WWP_INSTALL_PATH),
        "k2b_installation": k2b_installation,
        "wwp_installation": wwp_installation,
        "ready_profiles": ready_profiles,
        "warnings": warnings,
    }


def validate_workspace_output_path(output_path: Path) -> Path:
    resolved_output = output_path.expanduser().resolve(strict=False)
    if not any(is_relative_to(resolved_output, root.resolve()) for root in WORKSPACE_OUTPUT_ROOTS):
        allowed = ", ".join(str(root) for root in WORKSPACE_OUTPUT_ROOTS)
        raise ValueError(f"Output path must stay inside one of: {allowed}")
    return resolved_output


def infer_kb_stack_profile(report: dict[str, Any]) -> str:
    active_theme = (report["design_system"].get("active_theme") or "").lower()
    installation_path = (report["genexus_version"].get("installation_path") or "").lower()
    k2b_active = report["k2b_signals"]["status"].get("value") == "Active"
    wwp_matches = report["wwp_signals"]["navigation"]["match_count"]

    if k2b_active or "aries" in active_theme or "k2b tools" in installation_path:
        return "k2b"
    if "workwithplusds" in active_theme or ("genexus18" in installation_path and wwp_matches > 0):
        return "wwp"
    return "generic"


def validate_stack_compatibility(report: dict[str, Any], stack_profile: str) -> None:
    normalized = normalize_stack_profile(stack_profile)
    if normalized == "all":
        raise ValueError("The 'all' stack profile is not valid for a single KB analysis.")
    inferred = infer_kb_stack_profile(report)
    if normalized == "generic" or inferred == "generic":
        return
    if inferred != normalized:
        raise ValueError(
            f"Requested stack '{normalized}' does not match KB signals '{inferred}'. "
            "K2BTools and WorkWithPlus must not be mixed."
        )


def object_kind_from_name(name: str) -> str:
    lower_name = name.lower()
    if lower_name.endswith("_bc"):
        return "business_component"
    if lower_name.startswith("api") or lower_name.endswith("api"):
        return "api"
    if lower_name.startswith("pr"):
        return "procedure"
    if lower_name.startswith("wp") or lower_name.startswith("wc"):
        return "screen"
    if lower_name.endswith("ww") or "wwexport" in lower_name or "exportreport" in lower_name:
        return "work_with"
    if "loaddvcombo" in lower_name:
        return "support"
    if lower_name.startswith("wwpbaseobjects.") or lower_name.startswith("workwithplus.dynamicforms.") or lower_name.startswith("k2b"):
        return "pattern"
    return "transaction_or_panel"


def framework_from_entry(entry: dict[str, Any]) -> str:
    if "k2b" in entry["families"]:
        return "k2btools"
    if "wwp" in entry["families"]:
        return "workwithplus"
    if "gam" in entry["families"]:
        return "gam"
    return "genexus"


def pattern_role_from_entry(entry: dict[str, Any]) -> str:
    name = entry["name"].lower()
    if "menu" in name or "gammenu" in name:
        return "menu-security"
    if "dynamicforms" in name or "wwp_df_" in name or "wwp_form" in name:
        return "dynamic-form"
    if "masterpage" in name:
        return "master-page"
    if "entityservices" in name:
        return "entity-services"
    if "loadmenu" in name:
        return "menu-loader"
    if "ww" in name:
        return "workwith-surface"
    if name.startswith("api") or name.endswith("api") or name.startswith("prapi"):
        return "api-orchestration"
    return "business-surface"


def entry_to_exemplar(entry: dict[str, Any], *, confidence: str = "confirmed") -> dict[str, Any]:
    return {
        "name": entry["name"],
        "object_kind": object_kind_from_name(entry["name"]),
        "framework": framework_from_entry(entry),
        "pattern_role": pattern_role_from_entry(entry),
        "evidence": [
            {
                "source": "nav_objs.xml",
                "value": entry["navigation_path"],
            }
        ],
        "confidence": confidence,
    }


def unique_exemplars(entries: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[str] = set()
    result: list[dict[str, Any]] = []
    for entry in entries:
        if entry["name"] in seen:
            continue
        seen.add(entry["name"])
        result.append(entry_to_exemplar(entry))
    return result


def curated_match(entries: list[dict[str, Any]], *candidates: str) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    seen: set[str] = set()
    lowered_candidates = [candidate.lower() for candidate in candidates]
    for candidate in lowered_candidates:
        is_prefix = candidate.endswith("*")
        prefix = candidate[:-1] if is_prefix else candidate
        for entry in entries:
            lower_name = entry["name"].lower()
            if is_prefix and not lower_name.startswith(prefix):
                continue
            if not is_prefix and lower_name != candidate:
                continue
            if entry["name"] in seen:
                continue
            seen.add(entry["name"])
            result.append(entry)
    return result


def training_routes_for_stack(stack_profile: str, exemplar_names: list[str]) -> list[dict[str, Any]]:
    if stack_profile == "k2b":
        return [
            {
                "route_id": "k2b-menu-security",
                "title": "Menus, seguranca e GAM com K2B",
                "entry_objects": [name for name in exemplar_names if "menu" in name.lower() or "gam" in name.lower()],
            },
            {
                "route_id": "k2b-authoring-hybrid-workwith",
                "title": "Objetos de negocio expostos por WW e export/report",
                "entry_objects": [name for name in exemplar_names if "ww" in name.lower()],
            },
            {
                "route_id": "k2b-procedure-api",
                "title": "Procedures e APIs ancoradas na KB",
                "entry_objects": [name for name in exemplar_names if name.lower().startswith("pr") or "api" in name.lower()],
            },
        ]
    if stack_profile == "wwp":
        return [
            {
                "route_id": "wwp-dynamic-forms",
                "title": "Dynamic Forms e formularios de negocio",
                "entry_objects": [name for name in exemplar_names if "dynamicforms" in name.lower() or "form" in name.lower()],
            },
            {
                "route_id": "wwp-masterpage-menu-gam",
                "title": "Master pages, menu GAM e superficie WWPBaseObjects",
                "entry_objects": [name for name in exemplar_names if "menu" in name.lower() or "gam" in name.lower()],
            },
            {
                "route_id": "wwp-workwith-custom",
                "title": "Work With customizados sobre objetos de negocio",
                "entry_objects": [name for name in exemplar_names if name.lower().endswith("ww")],
            },
        ]
    return [
        {
            "route_id": "generic-object-selection",
            "title": "Escolha entre Transaction, Procedure, Data Provider, SDT e API",
            "entry_objects": exemplar_names[:6],
        }
    ]


def summarize_object_families(candidate_exemplars: list[dict[str, Any]]) -> dict[str, dict[str, Any]]:
    summary: dict[str, dict[str, Any]] = {}
    for exemplar in candidate_exemplars:
        family = exemplar["object_kind"]
        bucket = summary.setdefault(family, {"count": 0, "examples": []})
        bucket["count"] += 1
        if len(bucket["examples"]) < 5:
            bucket["examples"].append(exemplar["name"])
    if "pattern" not in summary:
        summary["pattern"] = {"count": 0, "examples": []}
    return summary


def build_pattern_signals(report: dict[str, Any], stack_profile: str) -> dict[str, Any]:
    return {
        "stack_profile": stack_profile,
        "active_theme": report["design_system"].get("active_theme"),
        "k2b_status": report["k2b_signals"]["status"].get("value"),
        "wwp_navigation_matches": report["wwp_signals"]["navigation"]["match_count"],
        "gam_data_store_present": report["gam_signals"]["data_store"]["present"],
        "inferred_kb_profile": infer_kb_stack_profile(report),
    }


def collect_candidate_entries(entries: list[dict[str, Any]], stack_profile: str) -> list[dict[str, Any]]:
    if stack_profile == "k2b":
        prioritized = curated_match(
            entries,
            "K2BFSG.FastStartGAMMenu",
            "K2BListAllMenusInitializations",
            "K2BListAllStaticMenus",
            "WWPedido",
            "ExportWWPedido",
            "ReportWWPedido",
            "prAPIClienteEmpresaCRUD",
            "APIAtulizaClienteEmpresas",
        )
    elif stack_profile == "wwp":
        prioritized = curated_match(
            entries,
            "PessoaWW",
            "SolicitacaoServicoWW",
            "WWPBaseObjects.LoadMenu_GAMMenu",
            "WWPBaseObjects.WorkWithPlusMasterPage",
            "WorkWithPlus.DynamicForms.WWP_FormWW",
            "WorkWithPlus.DynamicForms.WWP_DF_Wizard_WC",
            "GAMWWUsers",
            "GAMWWRoles",
            "GAMWWAppMenus",
            "GAMWWAppMenuOptions",
        )
    else:
        prioritized = curated_match(
            entries,
            "Pessoa",
            "Pessoa_BC",
            "SolicitacaoServico",
            "SolicitacaoServico_BC",
            "WWPedido",
            "prAPIClienteEmpresaCRUD",
            "WhatsAppAPI",
        )

    if prioritized:
        return prioritized

    fallback: list[dict[str, Any]] = []
    for entry in entries:
        if object_kind_from_name(entry["name"]) in {"business_component", "api", "procedure", "screen", "work_with", "pattern"}:
            fallback.append(entry)
    return fallback[:12]


def catalog_authoring_objects(kb_dir: Path, stack_profile: str) -> dict[str, Any]:
    normalized_stack = normalize_stack_profile(stack_profile)
    kb_dir = ensure_kb_directory(kb_dir)
    report = inspect_kb(kb_dir)
    validate_stack_compatibility(report, normalized_stack)
    navigation_entries = parse_navigation_index(kb_dir, warnings=[])
    candidate_entries = collect_candidate_entries(navigation_entries, normalized_stack)
    candidate_exemplars = unique_exemplars(candidate_entries)
    exemplar_names = [item["name"] for item in candidate_exemplars]

    warnings = list(report["warnings"])
    if normalized_stack == "k2b" and "GenericLoadRoutine" not in exemplar_names:
        warnings.append("GenericLoadRoutine nao apareceu em nav_objs.xml; use o dossie do projeto como evidencia complementar.")

    return {
        "kb_directory": str(kb_dir),
        "stack_profile": normalized_stack,
        "genexus_version": report["genexus_version"],
        "candidate_exemplars": candidate_exemplars,
        "object_families": summarize_object_families(candidate_exemplars),
        "pattern_signals": build_pattern_signals(report, normalized_stack),
        "training_routes": training_routes_for_stack(normalized_stack, exemplar_names),
        "warnings": warnings,
    }


def build_confidence_matrix(stack_profile: str) -> dict[str, Any]:
    normalized_stack = normalize_stack_profile(stack_profile)
    if normalized_stack not in STACK_CHOICES:
        raise ValueError("Confidence matrix only supports generic, k2b, or wwp.")

    topics = list(TOPIC_LIBRARY["generic"])
    if normalized_stack in {"k2b", "wwp"}:
        topics.extend(TOPIC_LIBRARY[normalized_stack])

    missing_evidence = [
        topic["topic_id"]
        for topic in topics
        if topic["validation_mode"] in {"lab+gxtest", "kb+lab"}
        and topic["status"] not in {"confirmado", "confirmed"}
    ]

    return {
        "stack_profile": normalized_stack,
        "topics": topics,
        "coverage_summary": {
            "topic_count": len(topics),
            "official_topic_count": sum(1 for topic in topics if topic["official_sources"]),
            "vendor_topic_count": sum(1 for topic in topics if topic["vendor_practice_sources"]),
            "community_topic_count": sum(1 for topic in topics if topic["community_sources"]),
        },
        "missing_evidence": missing_evidence,
        "warnings": [],
    }


def parse_front_matter(path: Path) -> tuple[dict[str, Any], str]:
    text = read_text_file(path)
    if not text.startswith("---\n"):
        return {}, text

    _, front_matter, body = text.split("---", 2)
    result: dict[str, Any] = {}
    current_list_key: str | None = None
    for line in front_matter.splitlines():
        if line.startswith("  - ") and current_list_key is not None:
            result.setdefault(current_list_key, []).append(line[4:].strip().strip('"'))
            continue
        current_list_key = None
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not value:
            result[key] = []
            current_list_key = key
        else:
            result[key] = value.strip('"')
    return result, body.strip()


def document_stack_profile(front_matter: dict[str, Any], default_profile: str = "generic") -> str:
    stack_profile = str(front_matter.get("stack_profile", default_profile)).strip().lower()
    if stack_profile not in STACK_CHOICES:
        return default_profile
    return stack_profile


def should_include_record(record_stack: str, requested_stack: str) -> bool:
    if requested_stack == "all":
        return True
    if requested_stack == "generic":
        return record_stack == "generic"
    return record_stack in {"generic", requested_stack}


def kb_exemplar_list(front_matter: dict[str, Any]) -> list[str]:
    raw_value = front_matter.get("kb_exemplar")
    if raw_value is None:
        return []
    if isinstance(raw_value, list):
        return [str(item) for item in raw_value]
    return [str(raw_value)]


def export_training_corpus_records(stack_profile: str) -> list[dict[str, Any]]:
    normalized_stack = normalize_stack_profile(stack_profile)
    records: list[dict[str, Any]] = []

    for path in sorted(PORTAL_ROOT.rglob("*.md")):
        front_matter, body = parse_front_matter(path)
        record_stack = document_stack_profile(front_matter, default_profile="generic")
        if not should_include_record(record_stack, normalized_stack):
            continue
        records.append(
            {
                "id": front_matter.get("id", path.stem),
                "titulo": front_matter.get("titulo", path.stem),
                "stack_profile": record_stack,
                "frameworks": front_matter.get("frameworks", []),
                "tags": front_matter.get("tags", []),
                "confianca": front_matter.get("confianca_maxima", "desconhecido"),
                "fonte_tipo": "portal",
                "texto": body,
                "relacionados": front_matter.get("relacionados", []),
                "kb_exemplars": kb_exemplar_list(front_matter),
            }
        )

    for path in sorted(SKILLS_ROOT.glob("*/SKILL.md")):
        text = read_text_file(path)
        stack_target = "generic"
        for line in text.splitlines():
            if line.startswith("Stack target:"):
                stack_target = line.split(":", 1)[1].strip().lower()
                break
        if stack_target not in STACK_CHOICES:
            stack_target = "generic"
        if not should_include_record(stack_target, normalized_stack):
            continue
        records.append(
            {
                "id": path.parent.name,
                "titulo": path.parent.name,
                "stack_profile": stack_target,
                "frameworks": [],
                "tags": [path.parent.name, "skill"],
                "confianca": "confirmado",
                "fonte_tipo": "skill",
                "texto": text,
                "relacionados": [],
                "kb_exemplars": [],
            }
        )

    for matrix_stack in STACK_CHOICES:
        if not should_include_record(matrix_stack, normalized_stack):
            continue
        matrix = build_confidence_matrix(matrix_stack)
        records.append(
            {
                "id": f"matriz-confianca-{matrix_stack}",
                "titulo": f"Matriz de confianca {matrix_stack}",
                "stack_profile": matrix_stack,
                "frameworks": [],
                "tags": ["matriz-confianca", matrix_stack],
                "confianca": "confirmado",
                "fonte_tipo": "matrix",
                "texto": json.dumps(matrix, ensure_ascii=True, indent=2),
                "relacionados": [],
                "kb_exemplars": [],
            }
        )

    return records


def render_installation_profiles_text(payload: dict[str, Any]) -> str:
    lines = [
        "Perfis GeneXus detectados:",
        f"- K2B: {payload['k2b_installation_path']}",
        f"- WWP: {payload['wwp_installation_path']}",
        f"- Perfis prontos: {', '.join(payload['ready_profiles']) or '<nenhum>'}",
    ]
    if payload["warnings"]:
        lines.append("Avisos:")
        lines.extend(f"- {warning}" for warning in payload["warnings"])
    return "\n".join(lines)


def render_authoring_catalog_markdown(payload: dict[str, Any]) -> str:
    lines = [
        f"# Catalogo de autoria: {Path(payload['kb_directory']).name}",
        "",
        f"- Stack: `{payload['stack_profile']}`",
        f"- Tema ativo: `{payload['pattern_signals'].get('active_theme') or '<desconhecido>'}`",
        "",
        "## Exemplares prioritarios",
        "",
    ]
    for exemplar in payload["candidate_exemplars"]:
        lines.append(
            f"- `{exemplar['name']}` | `{exemplar['object_kind']}` | `{exemplar['framework']}` | `{exemplar['pattern_role']}`"
        )
    lines.extend(["", "## Rotas de treino", ""])
    for route in payload["training_routes"]:
        lines.append(f"- `{route['route_id']}`: {route['title']}")
    lines.extend(["", "## Avisos", ""])
    if payload["warnings"]:
        lines.extend(f"- {warning}" for warning in payload["warnings"])
    else:
        lines.append("- <nenhum>")
    lines.append("")
    return "\n".join(lines)


def render_confidence_matrix_markdown(payload: dict[str, Any]) -> str:
    lines = [
        f"# Matriz de confianca: {payload['stack_profile']}",
        "",
        f"- Topicos: `{payload['coverage_summary']['topic_count']}`",
        f"- Topicos com fonte oficial: `{payload['coverage_summary']['official_topic_count']}`",
        "",
        "## Topicos",
        "",
    ]
    for topic in payload["topics"]:
        lines.append(f"- `{topic['topic_id']}` | status=`{topic['status']}` | validacao=`{topic['validation_mode']}`")
    lines.extend(["", "## Lacunas", ""])
    if payload["missing_evidence"]:
        lines.extend(f"- {item}" for item in payload["missing_evidence"])
    else:
        lines.append("- <nenhuma>")
    lines.append("")
    return "\n".join(lines)


def parse_catalog_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Catalog read-only GeneXus authoring exemplars by stack.")
    parser.add_argument("--kb-dir", required=True, help="Path to the GeneXus KB directory")
    parser.add_argument("--stack", required=True, choices=STACK_CHOICES, help="Target stack profile")
    parser.add_argument("--json-out", help="Optional JSON output path inside documentacao/analises or artefatos/relatorios")
    parser.add_argument("--md-out", help="Optional Markdown output path inside documentacao/analises or artefatos/relatorios")
    return parser


def parse_profiles_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Detect local GeneXus installation profiles for K2BTools and WorkWithPlus.")
    parser.add_argument("--json", action="store_true", help="Emit JSON instead of plain text")
    parser.add_argument("--json-out", help="Optional JSON output path inside documentacao/analises or artefatos/relatorios")
    return parser


def parse_matrix_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Build the confidence matrix for the dual GeneXus authoring portal.")
    parser.add_argument("--stack", required=True, choices=STACK_CHOICES, help="Target stack profile")
    parser.add_argument("--json-out", help="Optional JSON output path inside documentacao/analises or artefatos/relatorios")
    parser.add_argument("--md-out", help="Optional Markdown output path inside documentacao/analises or artefatos/relatorios")
    return parser


def parse_corpus_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Export a RAG-ready corpus from the GeneXus portal, skills, and matrices.")
    parser.add_argument("--stack", required=True, choices=("all",) + STACK_CHOICES, help="Stack profile filter for the export")
    parser.add_argument("--jsonl-out", help="Optional JSONL output path inside documentacao/analises or artefatos/relatorios")
    return parser


def profiles_main(argv: list[str] | None = None) -> int:
    parser = parse_profiles_parser()
    args = parser.parse_args(argv)
    payload = detect_installation_profiles()
    if args.json_out:
        safe_path = validate_workspace_output_path(Path(args.json_out))
        safe_path.parent.mkdir(parents=True, exist_ok=True)
        safe_path.write_text(json.dumps(payload, indent=2, ensure_ascii=True), encoding="utf-8")
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=True))
    else:
        print(render_installation_profiles_text(payload))
    return 0


def catalog_main(argv: list[str] | None = None) -> int:
    parser = parse_catalog_parser()
    args = parser.parse_args(argv)
    payload = catalog_authoring_objects(Path(args.kb_dir), args.stack)
    if args.json_out:
        write_output_file(Path(args.kb_dir), Path(args.json_out), json.dumps(payload, indent=2, ensure_ascii=True))
    if args.md_out:
        write_output_file(Path(args.kb_dir), Path(args.md_out), render_authoring_catalog_markdown(payload))
    print(json.dumps(payload, indent=2, ensure_ascii=True))
    return 0


def matrix_main(argv: list[str] | None = None) -> int:
    parser = parse_matrix_parser()
    args = parser.parse_args(argv)
    payload = build_confidence_matrix(args.stack)
    if args.json_out:
        safe_path = validate_workspace_output_path(Path(args.json_out))
        safe_path.parent.mkdir(parents=True, exist_ok=True)
        safe_path.write_text(json.dumps(payload, indent=2, ensure_ascii=True), encoding="utf-8")
    if args.md_out:
        safe_path = validate_workspace_output_path(Path(args.md_out))
        safe_path.parent.mkdir(parents=True, exist_ok=True)
        safe_path.write_text(render_confidence_matrix_markdown(payload), encoding="utf-8")
    print(json.dumps(payload, indent=2, ensure_ascii=True))
    return 0


def corpus_main(argv: list[str] | None = None) -> int:
    parser = parse_corpus_parser()
    args = parser.parse_args(argv)
    records = export_training_corpus_records(args.stack)
    if args.jsonl_out:
        safe_path = validate_workspace_output_path(Path(args.jsonl_out))
        safe_path.parent.mkdir(parents=True, exist_ok=True)
        with safe_path.open("w", encoding="utf-8") as handle:
            for record in records:
                handle.write(json.dumps(record, ensure_ascii=True) + "\n")
    else:
        for record in records:
            print(json.dumps(record, ensure_ascii=True))
    return 0
