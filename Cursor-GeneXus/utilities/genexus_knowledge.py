#!/usr/bin/env python3
"""Local GeneXus knowledge layer built from curated XPZ Markdown cards."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from .front_matter import front_matter_list, front_matter_scalar, parse_front_matter_file
except ImportError:
    from front_matter import front_matter_list, front_matter_scalar, parse_front_matter_file


WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = WORKSPACE_ROOT / "documentation" / "references" / "genexus-knowledge-manifest.json"
REMOTE_COVERAGE_PATH = WORKSPACE_ROOT / "documentation" / "genexus-portal" / "v10-xpz-platform-track" / "04-remote-markdown-coverage.md"
DEFAULT_CORPUS_OUT = WORKSPACE_ROOT / "artifacts" / "reports" / "genexus-knowledge-corpus.json"
REPORTS_ROOT = WORKSPACE_ROOT / "artifacts" / "reports"
SCHEMA_VERSION = "1.0"
CORPUS_SCHEMA_VERSION = "1.0"
ALLOWED_CARD_TYPES = {"concept", "remote_markdown"}
ALLOWED_CONFIDENCE = {"confirmed", "strong_signal", "weak_signal", "unknown", "controlled_experimental", "controlled_external"}
REQUIRED_CARD_FIELDS = {
    "card_id",
    "card_type",
    "title",
    "summary",
    "topics",
    "frameworks",
    "kb_scope",
    "confidence",
    "source_paths",
    "skills",
    "portal_refs",
    "query_terms",
    "guardrails",
    "agent_actions",
    "card_path",
}
REQUIRED_REMOTE_FIELDS = {"remote_path", "card_id", "card_path", "concept_cards", "curation_group", "status"}
LIST_FIELDS = {"topics", "frameworks", "source_paths", "skills", "portal_refs", "query_terms", "guardrails", "agent_actions"}


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def normalize_text(value: str) -> str:
    return " ".join(str(value or "").split())


def tokenize(value: str) -> list[str]:
    return re.findall(r"[a-z0-9_:+-]+", normalize_text(value).lower())


def unique_strings(values: list[str]) -> list[str]:
    result: list[str] = []
    for value in values:
        normalized = normalize_text(str(value))
        if normalized and normalized not in result:
            result.append(normalized)
    return result


def workspace_relative(path: Path) -> str:
    return path.resolve().relative_to(WORKSPACE_ROOT.resolve()).as_posix()


def resolve_workspace_reference(reference: str) -> Path:
    candidate = Path(reference)
    if candidate.is_absolute():
        return candidate.resolve()
    return (WORKSPACE_ROOT / reference).resolve()


def is_relative_to(path: Path, parent: Path) -> bool:
    try:
        path.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False


def load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8-sig"))


def expected_remote_markdown_paths() -> list[str]:
    text = REMOTE_COVERAGE_PATH.read_text(encoding="utf-8-sig")
    in_block = False
    paths: list[str] = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if line == "```text":
            in_block = True
            continue
        if in_block and line == "```":
            break
        if in_block and line.endswith(".md"):
            paths.append(line)
    return sorted(paths)


def normalize_card(raw_card: dict[str, Any]) -> dict[str, Any]:
    card = dict(raw_card)
    for field_name in LIST_FIELDS:
        value = raw_card.get(field_name, [])
        card[field_name] = unique_strings([str(item) for item in value]) if isinstance(value, list) else []
    for field_name in {"card_id", "card_type", "title", "summary", "kb_scope", "confidence", "card_path"}:
        card[field_name] = normalize_text(str(raw_card.get(field_name, "")))
    return card


def validate_card_markdown(card: dict[str, Any], errors: list[str]) -> None:
    card_path = resolve_workspace_reference(card["card_path"])
    if not card_path.exists():
        errors.append(f"Card '{card['card_id']}' references missing card_path '{card['card_path']}'.")
        return
    try:
        front_matter, body = parse_front_matter_file(card_path)
    except Exception as exc:
        errors.append(f"Card '{card['card_id']}' cannot be parsed: {exc}.")
        return

    if front_matter_scalar(front_matter, "id") != card["card_id"]:
        errors.append(f"Card '{card['card_id']}' front matter id does not match manifest.")
    if front_matter_scalar(front_matter, "card_type") != card["card_type"]:
        errors.append(f"Card '{card['card_id']}' front matter card_type does not match manifest.")
    if front_matter_scalar(front_matter, "kb_scope") != card["kb_scope"]:
        errors.append(f"Card '{card['card_id']}' front matter kb_scope does not match manifest.")
    if set(front_matter_list(front_matter, "skills")) != set(card["skills"]):
        errors.append(f"Card '{card['card_id']}' front matter skills do not match manifest.")
    if not body.strip():
        errors.append(f"Card '{card['card_id']}' has empty body.")


def validate_knowledge_manifest(manifest_path: Path | None = None, *, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    path = (manifest_path or MANIFEST_PATH).resolve()
    raw_payload = payload if payload is not None else load_json(path)
    errors: list[str] = []

    if raw_payload.get("genexus_knowledge_schema_version") != SCHEMA_VERSION:
        errors.append(
            "Manifest genexus_knowledge_schema_version must be "
            f"'{SCHEMA_VERSION}', got '{raw_payload.get('genexus_knowledge_schema_version')}'."
        )

    raw_cards = raw_payload.get("cards", [])
    raw_remote_sources = raw_payload.get("remote_markdown_sources", [])
    if not isinstance(raw_cards, list):
        errors.append("Field 'cards' must be a list.")
        raw_cards = []
    if not isinstance(raw_remote_sources, list):
        errors.append("Field 'remote_markdown_sources' must be a list.")
        raw_remote_sources = []

    cards = [normalize_card(card) for card in raw_cards if isinstance(card, dict)]
    card_by_id: dict[str, dict[str, Any]] = {}
    duplicate_card_ids: list[str] = []

    for raw_card, card in zip(raw_cards, cards):
        missing = sorted(REQUIRED_CARD_FIELDS - set(raw_card))
        for field_name in missing:
            errors.append(f"Card '{card.get('card_id') or '<missing>'}' is missing required field '{field_name}'.")
        if not card["card_id"]:
            errors.append("Card has empty card_id.")
        elif card["card_id"] in card_by_id:
            duplicate_card_ids.append(card["card_id"])
        else:
            card_by_id[card["card_id"]] = card
        if card["card_type"] not in ALLOWED_CARD_TYPES:
            errors.append(f"Card '{card['card_id']}' has invalid card_type '{card['card_type']}'.")
        if card["confidence"] not in ALLOWED_CONFIDENCE:
            errors.append(f"Card '{card['card_id']}' has invalid confidence '{card['confidence']}'.")
        if card["kb_scope"] != "xpz":
            errors.append(f"Card '{card['card_id']}' must use kb_scope 'xpz'.")
        for field_name in LIST_FIELDS:
            if not card[field_name]:
                errors.append(f"Card '{card['card_id']}' field '{field_name}' must not be empty.")
        for skill_id in card["skills"]:
            skill_path = WORKSPACE_ROOT / "skills-in-preparation" / skill_id / "SKILL.md"
            if not skill_path.exists():
                errors.append(f"Card '{card['card_id']}' references missing skill '{skill_id}'.")
        for portal_ref in card["portal_refs"]:
            if not resolve_workspace_reference(portal_ref).exists():
                errors.append(f"Card '{card['card_id']}' references missing portal_ref '{portal_ref}'.")
        validate_card_markdown(card, errors)

    for duplicate_card_id in sorted(set(duplicate_card_ids)):
        errors.append(f"Found duplicate card_id '{duplicate_card_id}'.")

    remote_entries: list[dict[str, Any]] = []
    remote_by_path: dict[str, dict[str, Any]] = {}
    duplicate_remote_paths: list[str] = []
    for raw_entry in raw_remote_sources:
        if not isinstance(raw_entry, dict):
            continue
        entry = dict(raw_entry)
        missing = sorted(REQUIRED_REMOTE_FIELDS - set(entry))
        for field_name in missing:
            errors.append(f"Remote markdown entry is missing required field '{field_name}'.")
        remote_path = normalize_text(str(entry.get("remote_path", "")))
        entry["remote_path"] = remote_path
        entry["concept_cards"] = unique_strings([str(item) for item in entry.get("concept_cards", [])]) if isinstance(entry.get("concept_cards"), list) else []
        remote_entries.append(entry)
        if not remote_path:
            errors.append("Remote markdown entry has empty remote_path.")
        elif remote_path in remote_by_path:
            duplicate_remote_paths.append(remote_path)
        else:
            remote_by_path[remote_path] = entry
        if entry.get("status") != "curated":
            errors.append(f"Remote markdown '{remote_path}' must have status 'curated'.")
        card_id = normalize_text(str(entry.get("card_id", "")))
        if card_id not in card_by_id:
            errors.append(f"Remote markdown '{remote_path}' references missing card_id '{card_id}'.")
        for concept_id in entry["concept_cards"]:
            if concept_id not in card_by_id:
                errors.append(f"Remote markdown '{remote_path}' references missing concept card '{concept_id}'.")
        card_path = normalize_text(str(entry.get("card_path", "")))
        if card_path and not resolve_workspace_reference(card_path).exists():
            errors.append(f"Remote markdown '{remote_path}' references missing card_path '{card_path}'.")

    for duplicate_remote_path in sorted(set(duplicate_remote_paths)):
        errors.append(f"Found duplicate remote_path '{duplicate_remote_path}'.")

    expected_paths = expected_remote_markdown_paths()
    manifest_remote_paths = sorted(remote_by_path)
    missing_remote_sources = sorted(set(expected_paths) - set(manifest_remote_paths))
    extra_remote_sources = sorted(set(manifest_remote_paths) - set(expected_paths))
    missing_remote_cards = sorted(
        remote_path
        for remote_path, entry in remote_by_path.items()
        if normalize_text(str(entry.get("card_id", ""))) not in card_by_id
    )
    if missing_remote_sources:
        errors.append("Manifest is missing remote Markdown sources: " + ", ".join(missing_remote_sources))
    if extra_remote_sources:
        errors.append("Manifest declares unknown remote Markdown sources: " + ", ".join(extra_remote_sources))

    return {
        "manifest_path": str(path),
        "error_count": len(errors),
        "errors": errors,
        "coverage": {
            "card_count": len(card_by_id),
            "concept_card_count": sum(1 for card in card_by_id.values() if card["card_type"] == "concept"),
            "remote_markdown_card_count": sum(1 for card in card_by_id.values() if card["card_type"] == "remote_markdown"),
            "remote_markdown_count": len(remote_by_path),
            "expected_remote_markdown_count": len(expected_paths),
            "missing_remote_markdown_sources": missing_remote_sources,
            "extra_remote_markdown_sources": extra_remote_sources,
            "missing_remote_markdown_cards": missing_remote_cards,
            "duplicate_card_ids": sorted(set(duplicate_card_ids)),
            "duplicate_remote_paths": sorted(set(duplicate_remote_paths)),
        },
        "manifest": {
            "genexus_knowledge_schema_version": SCHEMA_VERSION,
            "source_snapshot": raw_payload.get("source_snapshot", {}),
            "cards": sorted(card_by_id.values(), key=lambda item: item["card_id"]),
            "remote_markdown_sources": sorted(remote_entries, key=lambda item: item.get("remote_path", "")),
        },
    }


def load_knowledge_manifest(manifest_path: Path | None = None) -> dict[str, Any]:
    report = validate_knowledge_manifest(manifest_path)
    if report["error_count"]:
        raise ValueError("; ".join(report["errors"]))
    return report["manifest"]


def card_text(card: dict[str, Any]) -> str:
    path = resolve_workspace_reference(card["card_path"])
    _, body = parse_front_matter_file(path)
    return normalize_text(body)


def build_knowledge_corpus(manifest_path: Path | None = None) -> dict[str, Any]:
    report = validate_knowledge_manifest(manifest_path)
    if report["error_count"]:
        raise ValueError("; ".join(report["errors"]))
    manifest = report["manifest"]
    cards = manifest["cards"]
    chunks: list[dict[str, Any]] = []
    indexes: dict[str, defaultdict[str, list[str]]] = {
        "topics": defaultdict(list),
        "skills": defaultdict(list),
        "source_paths": defaultdict(list),
        "confidence": defaultdict(list),
        "card_type": defaultdict(list),
    }
    for card in cards:
        text_parts = [
            card["title"],
            card["summary"],
            " ".join(card["topics"]),
            " ".join(card["query_terms"]),
            " ".join(card["guardrails"]),
            " ".join(card["agent_actions"]),
            card_text(card),
        ]
        chunks.append(
            {
                "chunk_id": f"{card['card_id']}#card",
                "card_id": card["card_id"],
                "card_type": card["card_type"],
                "topics": card["topics"],
                "skills": card["skills"],
                "text": normalize_text(" ".join(text_parts)),
            }
        )
        for field_name, index_name in [
            ("topics", "topics"),
            ("skills", "skills"),
            ("source_paths", "source_paths"),
        ]:
            for value in card[field_name]:
                indexes[index_name][value].append(card["card_id"])
        indexes["confidence"][card["confidence"]].append(card["card_id"])
        indexes["card_type"][card["card_type"]].append(card["card_id"])

    normalized_indexes = {
        index_name: {key: sorted(set(values)) for key, values in sorted(index.items())}
        for index_name, index in indexes.items()
    }
    return {
        "generated_at_utc": now_utc(),
        "manifest_path": str((manifest_path or MANIFEST_PATH).resolve()),
        "corpus_schema_version": CORPUS_SCHEMA_VERSION,
        "genexus_knowledge_schema_version": SCHEMA_VERSION,
        "cards": cards,
        "remote_markdown_sources": manifest["remote_markdown_sources"],
        "chunks": chunks,
        "indexes": normalized_indexes,
        "coverage": report["coverage"],
    }


def ensure_reports_output(path: Path) -> Path:
    resolved = path.resolve()
    if not is_relative_to(resolved, REPORTS_ROOT):
        raise ValueError(f"Knowledge corpus output must stay under {workspace_relative(REPORTS_ROOT)}.")
    resolved.parent.mkdir(parents=True, exist_ok=True)
    return resolved


def _match_score(query_tokens: list[str], query_text: str, card: dict[str, Any]) -> tuple[int, list[str]]:
    score = 0
    reasons: list[str] = []
    haystacks = [
        ("title", card["title"].lower(), 12),
        ("topics", " ".join(card["topics"]).lower(), 9),
        ("query_terms", " ".join(card["query_terms"]).lower(), 8),
        ("guardrails", " ".join(card["guardrails"]).lower(), 7),
        ("summary", card["summary"].lower(), 5),
        ("actions", " ".join(card["agent_actions"]).lower(), 4),
        ("skills", " ".join(card["skills"]).lower(), 4),
        ("source_paths", " ".join(card["source_paths"]).lower(), 3),
    ]
    if query_text:
        for label, haystack, weight in haystacks:
            if query_text in haystack:
                score += weight * 2
                reasons.append(f"{label} phrase")
    for token in query_tokens:
        for label, haystack, weight in haystacks:
            if token in haystack:
                score += weight
                reasons.append(f"{label}:{token}")
    if card["card_type"] == "concept":
        score += 3
    return score, unique_strings(reasons)


def search_knowledge(*, query: str, limit: int = 10, manifest_path: Path | None = None) -> dict[str, Any]:
    manifest = load_knowledge_manifest(manifest_path)
    query_text = normalize_text(query).lower()
    query_tokens = unique_strings(tokenize(query_text))
    matches: list[dict[str, Any]] = []
    topics: Counter[str] = Counter()
    skills: Counter[str] = Counter()
    for card in manifest["cards"]:
        score, reasons = _match_score(query_tokens, query_text, card)
        if score <= 0:
            continue
        for topic in card["topics"]:
            topics[topic] += 1
        for skill in card["skills"]:
            skills[skill] += 1
        matches.append(
            {
                "card_id": card["card_id"],
                "title": card["title"],
                "card_type": card["card_type"],
                "score": score,
                "why": ", ".join(reasons[:5]) or "metadata match",
                "skills": card["skills"],
                "topics": card["topics"],
                "portal_refs": card["portal_refs"],
                "guardrails": card["guardrails"],
                "source_paths": card["source_paths"],
                "confidence": card["confidence"],
            }
        )
    matches = sorted(matches, key=lambda item: (-item["score"], item["card_type"] != "concept", item["card_id"]))[:limit]
    return {
        "generated_at_utc": now_utc(),
        "query": query,
        "match_count": len(matches),
        "matches": matches,
        "related_topics": [{"topic": topic, "match_count": count} for topic, count in topics.most_common(limit)],
        "related_skills": [{"skill": skill, "match_count": count} for skill, count in skills.most_common(limit)],
    }


PROFILE_RULES = {
    "xpz_skills_setup": {
        "tokens": {"xpz-skills-setup", "global", "globais", "codex", "claude", "opencode", "symlink", "junction"},
        "required_cards": ["xpz-skills-setup", "xpz-wrapper-inventory"],
        "recommended_skills": ["genexus-xpz-workflow"],
        "risks": ["Setup global de skills e auditoria de links; nao instalar ferramentas nem copiar bundles sem aprovacao."],
        "confidence": "controlled_external",
    },
    "msbuild_build": {
        "tokens": {"buildall", "specify", "specifyall", "generate", "generateonly", "pos-import", "reorg", "watcher", "runtime", "freshness"},
        "required_cards": ["xpz-msbuild-build", "xpz-explicit-import-build-permission", "xpz-runtime-freshness-gate", "xpz-kb-consistency-check"],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-msbuild-build", "genexus-validation-and-gxtest"],
        "risks": ["Build/specify/generate pos-import e fluxo gated; execucao real exige token, paths, log JSON, backup e reorg/Fix aprovados."],
        "confidence": "controlled_external",
    },
    "msbuild": {
        "tokens": {"msbuild", "headless", "importar", "exportar"},
        "required_cards": ["xpz-msbuild-headless", "xpz-explicit-import-build-permission", "xpz-header-structure", "xpz-delta-only-import-package", "xpz-wwp-import-order"],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-msbuild-import-export", "genexus-validation-and-gxtest"],
        "risks": ["MSBuild/headless e fluxo externo gated; dry-run e padrao, execucao real exige approval token, backup quando aplicavel e logs JSON completos."],
        "confidence": "controlled_external",
    },
    "daemon": {
        "tokens": {"daemon", "scheduler", "agendamento", "agendar", "watch", "observar"},
        "required_cards": ["xpz-daemon-automation", "xpz-parallel-folder-gate"],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-daemon", "genexus-xpz-sync"],
        "risks": ["Automacao recorrente exige fluxo manual validado, logs e rollback."],
        "confidence": "weak_signal",
    },
    "kb_intelligence": {
        "tokens": {"intelligence", "indice", "index", "functional", "trace", "consulta", "triagem"},
        "required_cards": ["xpz-parallel-folder-gate", "xpz-kb-intelligence-index", "xpz-metadata-drift-gate"],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-kb-parallel-setup", "genexus-xpz-index-triage"],
        "risks": ["Ausencia no indice nao prova inexistencia; o gate precisa estar OK."],
        "confidence": "strong_signal",
    },
    "kb_parallel_setup": {
        "tokens": {
            "auditar",
            "audit",
            "setup",
            "bootstrap",
            "wrapper",
            "metadatawrapper",
            "setupaudit",
            "test-kbsetupaudit",
            "test-kbmetadatawrapper",
        },
        "required_cards": [
            "xpz-parallel-folder-gate",
            "xpz-kb-setup-audit-gate",
            "xpz-metadata-wrapper-contract",
            "xpz-metadata-drift-gate",
        ],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-kb-parallel-setup", "genexus-xpz-index-triage"],
        "risks": ["Auditoria de setup nao substitui gates especificos nem autoriza recriar pasta com historico real."],
        "confidence": "strong_signal",
    },
    "xpz_sync": {
        "tokens": {"sync", "sincronizar", "atualizar", "operacional"},
        "required_cards": ["xpz-sync-operational-copy", "xpz-parallel-folder-gate"],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-sync", "genexus-xpz-kb-parallel-setup"],
        "risks": ["Sync deve preservar origem e nao tocar KB real sem gate explicito."],
        "confidence": "strong_signal",
    },
    "xpz_builder": {
        "tokens": {"criar", "gerar", "builder", "build", "clonar", "transaction", "procedure", "webpanel", "xpz"},
        "required_cards": [
            "xpz-header-structure",
            "xpz-conservative-builder",
            "xpz-delta-only-import-package",
            "xpz-object-families-risk",
            "xpz-functional-block-review",
            "xpz-source-sanity-gate",
            "xpz-package-round-collision",
            "xpz-report-procedure-packaging-gate",
        ],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-builder", "genexus-authoring-foundations", "genexus-validation-and-gxtest"],
        "risks": ["Validacao GeneXus externa ainda pendente; estrutura local nao prova importacao ou build."],
        "confidence": "strong_signal",
    },
    "xpz_reader": {
        "tokens": {"ler", "inspecionar", "analisar", "diagnosticar", "xml", "xpz"},
        "required_cards": ["xpz-header-structure", "xpz-part-types-dependencies", "xpz-stable-variable-fields"],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-reader"],
        "risks": ["Leitura estrutural nao confirma runtime, importacao ou build."],
        "confidence": "strong_signal",
    },
    "documentation": {
        "tokens": {"documentar", "documentacao", "markdown", "relatorio", "curadoria"},
        "required_cards": ["xpz-documentation-builder", "xpz-history-traceability"],
        "recommended_skills": ["genexus-xpz-workflow", "genexus-xpz-doc-builder"],
        "risks": ["Documentacao derivada deve ser sanitizada e nao pode versionar inventario bruto."],
        "confidence": "strong_signal",
    },
}


def classify_intent(task: str) -> str:
    tokens = set(tokenize(task))
    lower = task.lower()
    if "xpz-skills-setup" in lower:
        return "xpz_skills_setup"
    if "kb intelligence" in lower:
        return "kb_intelligence"
    for profile in ["xpz_skills_setup", "msbuild_build", "msbuild", "daemon", "kb_parallel_setup", "kb_intelligence", "xpz_sync", "documentation"]:
        rules = PROFILE_RULES[profile]
        if tokens & rules["tokens"] or any(token in lower for token in rules["tokens"]):
            return profile
    reader_action_tokens = PROFILE_RULES["xpz_reader"]["tokens"] - {"xpz", "xml"}
    builder_action_tokens = PROFILE_RULES["xpz_builder"]["tokens"] - {"xpz"}
    if tokens & reader_action_tokens:
        return "xpz_reader"
    if tokens & builder_action_tokens:
        return "xpz_builder"
    if "xpz" in tokens or "xml" in tokens:
        return "xpz_reader"
    return "generic"


def augment_required_cards(required_cards: list[str], task: str) -> list[str]:
    lower = task.lower()
    augmented = list(required_cards)

    def add(card_id: str) -> None:
        if card_id not in augmented:
            augmented.append(card_id)

    if any(term in lower for term in ["workwithforweb", "workwithweb", "cdata"]):
        add("xpz-workwithweb-cdata-anchor")
    if any(term in lower for term in ["gxcontroltype", "fileupload", "ucw"]):
        add("xpz-ucw-gxcontroltype-reference")
    if any(term in lower for term in ["runtime freshness", "runtime", "freshness"]):
        add("xpz-runtime-freshness-gate")
    if any(term in lower for term in ["kb consistency", "checkknowledgebase", "consistency", "consistencia"]):
        add("xpz-kb-consistency-check")
    if any(term in lower for term in ["transaction coherence", "transaction", "business component"]):
        add("xpz-transaction-coherence")
    if any(term in lower for term in ["import_file", "import file", "envelope"]):
        add("xpz-import-envelope")
        add("xpz-delta-only-import-package")
    if any(term in lower for term in ["objectlist", "includeitems", "importkbinformation", "exportall", "delta-only"]):
        add("xpz-delta-only-import-package")
    if any(
        term in lower
        for term in [
            "import automatico",
            "importar xpz",
            "buildar",
            "pos-import",
            "post-import",
            "buildall",
            "specify-generate",
            "specify generate",
            "execucao real",
            "confirm-automatic-import",
            "confirm-post-import-build",
        ]
    ):
        add("xpz-explicit-import-build-permission")
    if any(term in lower for term in ["wrapper inventory", "inventario de wrapper", "inventariar wrapper"]):
        add("xpz-wrapper-inventory")
    return augmented


def preflight_knowledge(*, task: str, manifest_path: Path | None = None) -> dict[str, Any]:
    manifest = load_knowledge_manifest(manifest_path)
    card_by_id = {card["card_id"]: card for card in manifest["cards"]}
    profile = classify_intent(task)
    if profile == "generic":
        rules = {
            "required_cards": ["xpz-agent-preflight"],
            "recommended_skills": ["genexus-xpz-workflow"],
            "risks": ["Tarefa GeneXus generica; confirmar se envolve KB, XPZ, framework ou documentacao antes de agir."],
            "confidence": "unknown",
        }
    else:
        rules = PROFILE_RULES[profile]
    required_cards = augment_required_cards(list(rules["required_cards"]), task)
    selected_cards = [card_by_id[card_id] for card_id in required_cards if card_id in card_by_id]
    guardrails = unique_strings([guardrail for card in selected_cards for guardrail in card["guardrails"]])
    agent_actions = unique_strings([action for card in selected_cards for action in card["agent_actions"]])
    return {
        "generated_at_utc": now_utc(),
        "task": task,
        "intent_profile": profile,
        "recommended_skills": unique_strings(list(rules["recommended_skills"])),
        "required_cards": required_cards,
        "guardrails": guardrails,
        "agent_actions": agent_actions,
        "risks": list(rules["risks"]),
        "validation_commands": [
            "python utilities/workspace_contracts.py",
            "python -m unittest discover -s tests -p test_genexus_knowledge.py",
        ],
        "confidence": str(rules["confidence"]),
    }


def render_validation_text(report: dict[str, Any]) -> str:
    lines = [
        "Validacao da GeneXus Knowledge Layer:",
        f"- Cards: {report['coverage']['card_count']}",
        f"- Concept cards: {report['coverage']['concept_card_count']}",
        f"- Remote Markdown cards: {report['coverage']['remote_markdown_card_count']}",
        f"- Remote Markdown sources: {report['coverage']['remote_markdown_count']}",
        f"- Errors: {report['error_count']}",
    ]
    if report["errors"]:
        lines.append("")
        lines.append("Erros:")
        lines.extend(f"- {error}" for error in report["errors"])
    return "\n".join(lines)


def validate_main(args: argparse.Namespace) -> int:
    report = validate_knowledge_manifest(Path(args.manifest) if args.manifest else MANIFEST_PATH)
    if args.json:
        print(json.dumps(report, ensure_ascii=True, indent=2))
    else:
        print(render_validation_text(report))
    return 0 if report["error_count"] == 0 else 1


def build_main(args: argparse.Namespace) -> int:
    payload = build_knowledge_corpus(Path(args.manifest) if args.manifest else MANIFEST_PATH)
    output_path = ensure_reports_output(Path(args.out) if args.out else DEFAULT_CORPUS_OUT)
    output_path.write_text(json.dumps(payload, ensure_ascii=True, indent=2) + "\n", encoding="utf-8")
    if args.json:
        print(json.dumps(payload, ensure_ascii=True, indent=2))
    else:
        print(f"Corpus escrito em {workspace_relative(output_path)}")
    return 0


def search_main(args: argparse.Namespace) -> int:
    payload = search_knowledge(query=args.query, limit=args.limit, manifest_path=Path(args.manifest) if args.manifest else MANIFEST_PATH)
    print(json.dumps(payload, ensure_ascii=True, indent=2))
    return 0


def preflight_main(args: argparse.Namespace) -> int:
    payload = preflight_knowledge(task=args.task, manifest_path=Path(args.manifest) if args.manifest else MANIFEST_PATH)
    print(json.dumps(payload, ensure_ascii=True, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Validate, build, search, and preflight the local GeneXus Knowledge Layer.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    validate_parser = subparsers.add_parser("validate", help="Validate manifest, cards, links, and remote Markdown coverage.")
    validate_parser.add_argument("--manifest", help="Optional manifest JSON path.")
    validate_parser.add_argument("--json", action="store_true", help="Emit JSON.")
    validate_parser.set_defaults(callback=validate_main)

    build_parser = subparsers.add_parser("build", help="Build a searchable corpus under artifacts/reports.")
    build_parser.add_argument("--manifest", help="Optional manifest JSON path.")
    build_parser.add_argument("--out", help="Optional output path under artifacts/reports.")
    build_parser.add_argument("--json", action="store_true", help="Emit JSON.")
    build_parser.set_defaults(callback=build_main)

    search_parser = subparsers.add_parser("search", help="Search knowledge cards with deterministic lexical ranking.")
    search_parser.add_argument("--manifest", help="Optional manifest JSON path.")
    search_parser.add_argument("--query", required=True, help="Free-text query.")
    search_parser.add_argument("--limit", type=int, default=10, help="Maximum matches.")
    search_parser.add_argument("--json", action="store_true", help="Emit JSON; kept for CLI symmetry.")
    search_parser.set_defaults(callback=search_main)

    preflight_parser = subparsers.add_parser("preflight", help="Classify a GeneXus task and return required knowledge cards.")
    preflight_parser.add_argument("--manifest", help="Optional manifest JSON path.")
    preflight_parser.add_argument("--task", required=True, help="Task description.")
    preflight_parser.add_argument("--json", action="store_true", help="Emit JSON; kept for CLI symmetry.")
    preflight_parser.set_defaults(callback=preflight_main)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    return int(args.callback(args))


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"Failed to run GeneXus knowledge layer: {exc}", file=sys.stderr)
        raise SystemExit(1)
