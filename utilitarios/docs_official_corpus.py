#!/usr/bin/env python3
"""Canonical local corpus for official GeneXus, GAM, K2BTools, and WorkWithPlus docs."""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path
from typing import Any
from urllib.parse import unquote


WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DOC_MANIFEST = WORKSPACE_ROOT / "documentacao" / "referencias" / "corpus-docs-oficiais-manifest.json"
DEFAULT_DOC_CORPUS_OUT = WORKSPACE_ROOT / "artefatos" / "relatorios" / "corpus-docs-oficiais-genexus.json"
DEFAULT_HUMAN_DOC_PROJECTIONS = (
    WORKSPACE_ROOT / "documentacao" / "referencias" / "genexus-k2b-wwp-gam-fontes.md",
    WORKSPACE_ROOT / "documentacao" / "portal-genexus" / "v06-referencias-e-apendices" / "01-catalogo-fontes.md",
)
DOCS_MANIFEST_SCHEMA_VERSION = "1.0"
DOCS_CORPUS_SCHEMA_VERSION = "1.0"
URL_PREFIXES = ("https://", "http://")
ALLOWED_SOURCE_KINDS = {"official", "validated_practice", "community"}
LIST_FIELDS = {
    "frameworks",
    "compatibility",
    "reference_topics",
    "object_families",
    "framework_roles",
    "aliases",
    "query_terms",
    "notes",
}
TOPIC_LIST_FIELDS = {"frameworks", "aliases", "object_families", "framework_roles", "documents"}


def now_utc() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def normalize_text(value: str) -> str:
    return " ".join((value or "").split())


def slugify(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", normalize_text(value).strip().lower()).strip("-")


def tokenize(value: str) -> list[str]:
    return re.findall(r"[a-z0-9_:+-]+", normalize_text(value).lower())


def normalize_reference_url(value: str) -> str:
    normalized = normalize_text(unquote(value or "")).strip().strip("`")
    while normalized.endswith((",", ")", "]")):
        normalized = normalized[:-1]
    if normalized.endswith("="):
        normalized = normalized[:-1]
    return normalized


def unique_strings(values: list[str]) -> list[str]:
    deduped: list[str] = []
    for value in values:
        normalized = normalize_text(str(value))
        if normalized and normalized not in deduped:
            deduped.append(normalized)
    return deduped


def product_frameworks(product: str) -> list[str]:
    normalized = product.strip().lower()
    if normalized in {"gam", "k2btools", "workwithplus"}:
        return ["genexus", normalized]
    if normalized == "genexus":
        return ["genexus"]
    return [normalized] if normalized else ["generic"]


def parse_legacy_markdown_source(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8-sig")
    product = "generic"
    source_kind = "official"
    documents: list[dict[str, Any]] = []
    current_entry: dict[str, Any] | None = None

    for raw_line in text.splitlines():
        stripped = raw_line.strip()
        if stripped.startswith("## "):
            section = normalize_text(stripped[3:])
            product = slugify(section) or "generic"
            source_kind = "community" if product == "comunidade" else "official"
            current_entry = None
            continue
        if stripped.startswith("- ") and ": " in stripped:
            label, url = stripped[2:].split(": ", 1)
            if url.startswith(URL_PREFIXES):
                title = normalize_text(label)
                current_entry = {
                    "doc_id": slugify(f"{product}-{title}"),
                    "product": product,
                    "frameworks": product_frameworks(product),
                    "title": title,
                    "url": url.strip(),
                    "source_kind": source_kind,
                    "compatibility": [],
                    "reference_topics": [],
                    "object_families": [],
                    "framework_roles": [],
                    "aliases": unique_strings([title]),
                    "summary": "",
                    "query_terms": unique_strings(tokenize(title)),
                    "notes": [],
                    "last_reviewed_at": "",
                }
                documents.append(current_entry)
                continue
        if current_entry is not None and stripped.startswith("- "):
            note = normalize_text(stripped[2:])
            current_entry["notes"].append(note)
            if not current_entry["summary"]:
                current_entry["summary"] = note

    for document in documents:
        if not document["summary"]:
            document["summary"] = f"Legacy imported reference for {document['title']}."
        if not document["last_reviewed_at"]:
            document["last_reviewed_at"] = ""

    return {
        "manifest_schema_version": DOCS_MANIFEST_SCHEMA_VERSION,
        "topics": [],
        "documents": documents,
        "warnings": [f"Legacy markdown source '{path.name}' was converted into a manifest-like payload."],
    }


def load_manifest_payload(path: Path) -> dict[str, Any]:
    if path.suffix.lower() == ".md":
        return parse_legacy_markdown_source(path)
    return json.loads(path.read_text(encoding="utf-8-sig"))


def normalize_document(document: dict[str, Any]) -> dict[str, Any]:
    normalized = dict(document)
    normalized["doc_id"] = normalize_text(str(document.get("doc_id", ""))).lower()
    normalized["product"] = normalize_text(str(document.get("product", ""))).lower()
    normalized["title"] = normalize_text(str(document.get("title", "")))
    normalized["url"] = normalize_text(str(document.get("url", "")))
    normalized["source_kind"] = normalize_text(str(document.get("source_kind", ""))).lower()
    normalized["summary"] = normalize_text(str(document.get("summary", "")))
    normalized["last_reviewed_at"] = normalize_text(str(document.get("last_reviewed_at", "")))
    for field_name in LIST_FIELDS:
        value = document.get(field_name, [])
        normalized[field_name] = unique_strings([str(item) for item in value]) if isinstance(value, list) else []
    return normalized


def normalize_topic(topic: dict[str, Any]) -> dict[str, Any]:
    normalized = dict(topic)
    normalized["topic_id"] = normalize_text(str(topic.get("topic_id", ""))).lower()
    normalized["name"] = normalize_text(str(topic.get("name", "")))
    normalized["product"] = normalize_text(str(topic.get("product", ""))).lower()
    for field_name in TOPIC_LIST_FIELDS:
        value = topic.get(field_name, [])
        normalized[field_name] = unique_strings([str(item) for item in value]) if isinstance(value, list) else []
    return normalized


def validate_docs_manifest(manifest_path: Path | None = None, *, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    path = (manifest_path or DEFAULT_DOC_MANIFEST).resolve()
    raw_payload = payload if payload is not None else load_manifest_payload(path)
    documents = raw_payload.get("documents", [])
    topics = raw_payload.get("topics", [])
    warnings = list(raw_payload.get("warnings", [])) if isinstance(raw_payload.get("warnings"), list) else []
    errors: list[str] = []

    if raw_payload.get("manifest_schema_version") != DOCS_MANIFEST_SCHEMA_VERSION:
        errors.append(
            f"Manifest schema version must be '{DOCS_MANIFEST_SCHEMA_VERSION}', got '{raw_payload.get('manifest_schema_version')}'."
        )

    if not isinstance(documents, list):
        errors.append("Field 'documents' must be a list.")
        documents = []
    if not isinstance(topics, list):
        errors.append("Field 'topics' must be a list.")
        topics = []

    normalized_documents = [normalize_document(document) for document in documents if isinstance(document, dict)]
    normalized_topics = [normalize_topic(topic) for topic in topics if isinstance(topic, dict)]
    document_by_id: dict[str, dict[str, Any]] = {}
    topic_by_id: dict[str, dict[str, Any]] = {}
    duplicate_doc_ids: list[str] = []
    duplicate_topic_ids: list[str] = []

    required_document_fields = {
        "doc_id",
        "product",
        "frameworks",
        "title",
        "url",
        "source_kind",
        "compatibility",
        "reference_topics",
        "object_families",
        "framework_roles",
        "aliases",
        "summary",
        "query_terms",
        "notes",
        "last_reviewed_at",
    }
    required_topic_fields = {"topic_id", "name", "product", "frameworks", "aliases", "object_families", "framework_roles", "documents"}

    for raw_document, document in zip(documents, normalized_documents):
        missing = sorted(required_document_fields - set(raw_document))
        for field_name in missing:
            errors.append(f"Document '{document.get('doc_id') or '<missing doc_id>'}' is missing required field '{field_name}'.")
        if not document["doc_id"]:
            errors.append("Document has empty doc_id.")
        elif document["doc_id"] in document_by_id:
            duplicate_doc_ids.append(document["doc_id"])
        else:
            document_by_id[document["doc_id"]] = document
        if not document["title"]:
            errors.append(f"Document '{document['doc_id']}' has empty title.")
        if not document["url"].startswith(URL_PREFIXES):
            errors.append(f"Document '{document['doc_id']}' must use an absolute official/community URL.")
        if document["source_kind"] not in ALLOWED_SOURCE_KINDS:
            errors.append(f"Document '{document['doc_id']}' has invalid source_kind '{document['source_kind']}'.")
        if not document["frameworks"]:
            errors.append(f"Document '{document['doc_id']}' must declare at least one framework.")
        if not document["summary"]:
            errors.append(f"Document '{document['doc_id']}' must declare a non-empty summary.")
        if not document["reference_topics"]:
            warnings.append(f"Document '{document['doc_id']}' has no reference_topics.")
        if not document["query_terms"]:
            warnings.append(f"Document '{document['doc_id']}' has no query_terms.")

    for raw_topic, topic in zip(topics, normalized_topics):
        missing = sorted(required_topic_fields - set(raw_topic))
        for field_name in missing:
            errors.append(f"Topic '{topic.get('topic_id') or '<missing topic_id>'}' is missing required field '{field_name}'.")
        if not topic["topic_id"]:
            errors.append("Topic has empty topic_id.")
        elif topic["topic_id"] in topic_by_id:
            duplicate_topic_ids.append(topic["topic_id"])
        else:
            topic_by_id[topic["topic_id"]] = topic
        if not topic["name"]:
            errors.append(f"Topic '{topic['topic_id']}' must declare a readable name.")
        if not topic["frameworks"]:
            errors.append(f"Topic '{topic['topic_id']}' must declare at least one framework.")

    for duplicate_doc_id in sorted(set(duplicate_doc_ids)):
        errors.append(f"Found duplicate doc_id '{duplicate_doc_id}'.")
    for duplicate_topic_id in sorted(set(duplicate_topic_ids)):
        errors.append(f"Found duplicate topic_id '{duplicate_topic_id}'.")

    derived_topic_documents: dict[str, set[str]] = {topic_id: set() for topic_id in topic_by_id}
    for document in document_by_id.values():
        for topic_id in document["reference_topics"]:
            if topic_id not in topic_by_id:
                errors.append(f"Document '{document['doc_id']}' references unknown reference topic '{topic_id}'.")
                continue
            derived_topic_documents.setdefault(topic_id, set()).add(document["doc_id"])
            topic = topic_by_id[topic_id]
            if set(document["frameworks"]).isdisjoint(topic["frameworks"]):
                errors.append(
                    f"Document '{document['doc_id']}' is inconsistent with topic '{topic_id}' because frameworks do not overlap."
                )
            if document["object_families"] and topic["object_families"] and set(document["object_families"]).isdisjoint(topic["object_families"]):
                errors.append(
                    f"Document '{document['doc_id']}' is inconsistent with topic '{topic_id}' because object_families do not overlap."
                )
            if document["framework_roles"] and topic["framework_roles"] and set(document["framework_roles"]).isdisjoint(topic["framework_roles"]):
                errors.append(
                    f"Document '{document['doc_id']}' is inconsistent with topic '{topic_id}' because framework_roles do not overlap."
                )

    normalized_topics_out: list[dict[str, Any]] = []
    topics_without_documents: list[str] = []
    for topic_id, topic in sorted(topic_by_id.items()):
        declared_docs = set(topic["documents"])
        missing_docs = sorted(doc_id for doc_id in declared_docs if doc_id not in document_by_id)
        for missing_doc_id in missing_docs:
            errors.append(f"Topic '{topic_id}' references unknown document '{missing_doc_id}'.")
        merged_docs = sorted((declared_docs & set(document_by_id)) | derived_topic_documents.get(topic_id, set()))
        if not merged_docs:
            topics_without_documents.append(topic_id)
        normalized_topics_out.append(
            {
                **topic,
                "documents": merged_docs,
            }
        )

    for topic_id in topics_without_documents:
        errors.append(f"Topic '{topic_id}' has no supporting documents.")

    coverage = {
        "document_count": len(document_by_id),
        "topic_count": len(topic_by_id),
        "documents_without_topics": sorted(doc_id for doc_id, document in document_by_id.items() if not document["reference_topics"]),
        "topics_without_documents": topics_without_documents,
        "duplicate_doc_ids": sorted(set(duplicate_doc_ids)),
        "duplicate_topic_ids": sorted(set(duplicate_topic_ids)),
        "documents_missing_summary": sorted(doc_id for doc_id, document in document_by_id.items() if not document["summary"]),
        "documents_missing_query_terms": sorted(doc_id for doc_id, document in document_by_id.items() if not document["query_terms"]),
    }

    return {
        "manifest_path": str(path),
        "error_count": len(errors),
        "warning_count": len(warnings),
        "errors": errors,
        "warnings": warnings,
        "coverage": coverage,
        "manifest": {
            "manifest_schema_version": DOCS_MANIFEST_SCHEMA_VERSION,
            "documents": sorted(document_by_id.values(), key=lambda item: item["doc_id"]),
            "topics": normalized_topics_out,
        },
    }


def load_docs_manifest(manifest_path: Path | None = None) -> dict[str, Any]:
    report = validate_docs_manifest(manifest_path)
    if report["error_count"]:
        raise ValueError("; ".join(report["errors"]))
    return report["manifest"]


def extract_reference_urls_from_markdown(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8-sig")
    matches = set(re.findall(r"`(https?://[^`]+)`", text))
    matches.update(re.findall(r"https?://\S+", text))
    return {normalize_reference_url(match) for match in matches if normalize_reference_url(match)}


def validate_human_docs_projection(
    manifest_path: Path | None = None,
    *,
    human_doc_paths: list[Path] | tuple[Path, ...] | None = None,
) -> dict[str, Any]:
    report = validate_docs_manifest(manifest_path)
    if report["error_count"]:
        return {
            "manifest_path": str((manifest_path or DEFAULT_DOC_MANIFEST).resolve()),
            "error_count": report["error_count"],
            "errors": list(report["errors"]),
            "warnings": list(report["warnings"]),
            "missing_by_path": {},
        }

    docs_manifest = report["manifest"]
    human_doc_paths = tuple(human_doc_paths or DEFAULT_HUMAN_DOC_PROJECTIONS)
    errors: list[str] = []
    warnings: list[str] = []
    missing_by_path: dict[str, list[dict[str, str]]] = {}
    manifest_documents = [
        {
            "doc_id": document["doc_id"],
            "title": document["title"],
            "url": document["url"],
            "normalized_url": normalize_reference_url(document["url"]),
        }
        for document in docs_manifest["documents"]
    ]

    for path in human_doc_paths:
        resolved_path = Path(path).resolve()
        if not resolved_path.exists():
            errors.append(f"Human docs projection '{resolved_path}' does not exist.")
            continue
        projection_urls = extract_reference_urls_from_markdown(resolved_path)
        missing_docs = [
            {
                "doc_id": document["doc_id"],
                "title": document["title"],
                "url": document["url"],
            }
            for document in manifest_documents
            if document["normalized_url"] not in projection_urls
        ]
        if missing_docs:
            missing_by_path[str(resolved_path)] = missing_docs
            for document in missing_docs:
                errors.append(
                    f"Human docs projection '{resolved_path}' is missing canonical document "
                    f"'{document['doc_id']}' ({document['title']})."
                )

    return {
        "manifest_path": str((manifest_path or DEFAULT_DOC_MANIFEST).resolve()),
        "error_count": len(errors),
        "errors": errors,
        "warnings": warnings,
        "missing_by_path": missing_by_path,
    }


@lru_cache(maxsize=8)
def cached_manifest(path_str: str) -> dict[str, Any]:
    return load_docs_manifest(Path(path_str))


def manifest_for_queries(manifest_path: Path | None = None) -> dict[str, Any]:
    path = (manifest_path or DEFAULT_DOC_MANIFEST).resolve()
    return cached_manifest(str(path))


def reference_topic_titles(manifest_path: Path | None = None) -> dict[str, str]:
    manifest = manifest_for_queries(manifest_path)
    return {
        topic["topic_id"]: topic["name"]
        for topic in manifest["topics"]
    }


def reference_doc_ids_for_topics(
    topic_ids: list[str],
    *,
    object_family: str | None = None,
    frameworks: list[str] | None = None,
    compatibility: list[str] | None = None,
    manifest_path: Path | None = None,
) -> list[str]:
    manifest = manifest_for_queries(manifest_path)
    documents = manifest["documents"]
    wanted_topics = set(topic_ids)
    if not wanted_topics:
        return []
    frameworks = frameworks or []
    compatibility = [item.lower() for item in (compatibility or []) if item]
    ranked: list[tuple[int, str]] = []
    for document in documents:
        doc_topics = set(document["reference_topics"])
        overlap = wanted_topics & doc_topics
        if not overlap:
            continue
        if compatibility and set(compatibility).isdisjoint(item.lower() for item in document["compatibility"]):
            continue
        score = len(overlap) * 100
        if frameworks and not set(frameworks).isdisjoint(document["frameworks"]):
            score += 10
        if object_family and object_family in document["object_families"]:
            score += 5
        if compatibility:
            score += 5
        ranked.append((score, document["doc_id"]))
    return [doc_id for _, doc_id in sorted(ranked, key=lambda item: (-item[0], item[1]))]


def build_chunks(documents: list[dict[str, Any]], topic_titles: dict[str, str]) -> list[dict[str, Any]]:
    chunks: list[dict[str, Any]] = []
    for document in documents:
        topic_names = [topic_titles[topic_id] for topic_id in document["reference_topics"] if topic_id in topic_titles]
        text_parts = [
            document["title"],
            document["summary"],
            " ".join(topic_names),
            " ".join(document["aliases"]),
            " ".join(document["query_terms"]),
            " ".join(document["notes"]),
        ]
        chunks.append(
            {
                "chunk_id": f"{document['doc_id']}#summary",
                "doc_id": document["doc_id"],
                "product": document["product"],
                "frameworks": document["frameworks"],
                "reference_topics": document["reference_topics"],
                "object_families": document["object_families"],
                "framework_roles": document["framework_roles"],
                "text": normalize_text(" ".join(part for part in text_parts if part)),
            }
        )
    return chunks


def build_indexes(documents: list[dict[str, Any]]) -> dict[str, Any]:
    products: defaultdict[str, list[str]] = defaultdict(list)
    frameworks: defaultdict[str, list[str]] = defaultdict(list)
    compatibility: defaultdict[str, list[str]] = defaultdict(list)
    object_families: defaultdict[str, list[str]] = defaultdict(list)
    framework_roles: defaultdict[str, list[str]] = defaultdict(list)
    topics: defaultdict[str, list[str]] = defaultdict(list)
    documents_index: dict[str, str] = {}

    for document in documents:
        doc_id = document["doc_id"]
        documents_index[doc_id] = document["title"]
        products[document["product"]].append(doc_id)
        for framework in document["frameworks"]:
            frameworks[framework].append(doc_id)
        for compatibility_tag in document["compatibility"]:
            compatibility[compatibility_tag].append(doc_id)
        for family in document["object_families"]:
            object_families[family].append(doc_id)
        for role in document["framework_roles"]:
            framework_roles[role].append(doc_id)
        for topic_id in document["reference_topics"]:
            topics[topic_id].append(doc_id)

    def normalize_mapping(values: dict[str, list[str]]) -> dict[str, list[str]]:
        return {key: sorted(dict.fromkeys(item)) for key, item in sorted(values.items())}

    return {
        "products": normalize_mapping(products),
        "frameworks": normalize_mapping(frameworks),
        "compatibility": normalize_mapping(compatibility),
        "object_families": normalize_mapping(object_families),
        "framework_roles": normalize_mapping(framework_roles),
        "topics": normalize_mapping(topics),
        "documents": dict(sorted(documents_index.items())),
    }


def build_knowledge_packs(documents: list[dict[str, Any]], topics: list[dict[str, Any]]) -> dict[str, Any]:
    topic_names = {topic["topic_id"]: topic["name"] for topic in topics}
    packs: dict[str, Any] = {}
    family_ids = sorted(
        {
            family
            for document in documents
            for family in document["object_families"]
            if family
        }
    )
    for family in family_ids:
        family_documents = [document for document in documents if family in document["object_families"]]
        packs[family] = {
            "pack_id": f"family:{family}",
            "object_family": family,
            "doc_ids": [document["doc_id"] for document in family_documents],
            "reference_topics": sorted(
                {
                    topic_id
                    for document in family_documents
                    for topic_id in document["reference_topics"]
                }
            ),
            "frameworks": sorted(
                {
                    framework
                    for document in family_documents
                    for framework in document["frameworks"]
                }
            ),
            "framework_roles": sorted(
                {
                    role
                    for document in family_documents
                    for role in document["framework_roles"]
                }
            ),
            "topic_titles": sorted(
                {
                    topic_names[topic_id]
                    for document in family_documents
                    for topic_id in document["reference_topics"]
                    if topic_id in topic_names
                }
            ),
        }
    return packs


def build_semantic_corpus(manifest_path: Path | None = None) -> dict[str, Any]:
    report = validate_docs_manifest(manifest_path)
    if report["error_count"]:
        raise ValueError("; ".join(report["errors"]))
    manifest = report["manifest"]
    topic_titles = {topic["topic_id"]: topic["name"] for topic in manifest["topics"]}
    documents = manifest["documents"]
    chunks = build_chunks(documents, topic_titles)
    indexes = build_indexes(documents)
    knowledge_packs = build_knowledge_packs(documents, manifest["topics"])
    topic_entries = [
        {
            **topic,
            "document_count": len(topic["documents"]),
        }
        for topic in manifest["topics"]
    ]
    coverage = {
        **report["coverage"],
        "chunk_count": len(chunks),
    }
    return {
        "generated_at_utc": now_utc(),
        "manifest_path": str((manifest_path or DEFAULT_DOC_MANIFEST).resolve()),
        "corpus_schema_version": DOCS_CORPUS_SCHEMA_VERSION,
        "manifest_schema_version": DOCS_MANIFEST_SCHEMA_VERSION,
        "documents": documents,
        "topics": topic_entries,
        "chunks": chunks,
        "indexes": indexes,
        "knowledge_packs": knowledge_packs,
        "coverage": coverage,
        "warnings": report["warnings"],
    }


def _match_score(query_tokens: list[str], query_text: str, document: dict[str, Any], topic_titles: dict[str, str]) -> tuple[int, list[str]]:
    if not query_tokens and not query_text:
        return 1, ["filtered match"]

    score = 0
    reasons: list[str] = []
    title = document["title"].lower()
    summary = document["summary"].lower()
    aliases = " ".join(document["aliases"]).lower()
    query_terms = " ".join(document["query_terms"]).lower()
    notes = " ".join(document["notes"]).lower()
    topics = " ".join(topic_titles.get(topic_id, "") for topic_id in document["reference_topics"]).lower()

    haystacks = [
        ("title", title, 10),
        ("topic", topics, 8),
        ("alias", aliases, 7),
        ("query_terms", query_terms, 6),
        ("summary", summary, 5),
        ("notes", notes, 3),
    ]
    if query_text:
        for label, haystack, weight in haystacks:
            if query_text in haystack:
                score += weight
                reasons.append(f"{label} match")
    for token in query_tokens:
        for label, haystack, weight in haystacks:
            if token in haystack:
                score += weight
                reasons.append(f"{label}:{token}")
    return score, unique_strings(reasons)


def search_semantic_corpus(
    *,
    query: str,
    reference_topic: str | None = None,
    product: str | None = None,
    framework: str | None = None,
    framework_role: str | None = None,
    object_family: str | None = None,
    compatibility: str | None = None,
    limit: int = 10,
    manifest_path: Path | None = None,
) -> dict[str, Any]:
    corpus = build_semantic_corpus(manifest_path)
    topic_titles = {topic["topic_id"]: topic["name"] for topic in corpus["topics"]}
    query_text = normalize_text(query).lower()
    query_tokens = unique_strings(tokenize(query_text))
    matches: list[dict[str, Any]] = []
    related_topics: Counter[str] = Counter()

    for document in corpus["documents"]:
        if reference_topic and reference_topic not in document["reference_topics"]:
            continue
        if product and product.lower() != document["product"]:
            continue
        if framework and framework.lower() not in document["frameworks"]:
            continue
        if framework_role and framework_role.lower() not in document["framework_roles"]:
            continue
        if object_family and object_family.lower() not in document["object_families"]:
            continue
        if compatibility and compatibility.lower() not in [item.lower() for item in document["compatibility"]]:
            continue

        score, reasons = _match_score(query_tokens, query_text, document, topic_titles)
        if score <= 0:
            continue
        for topic_id in document["reference_topics"]:
            related_topics[topic_id] += 1
        matches.append(
            {
                "doc_id": document["doc_id"],
                "title": document["title"],
                "url": document["url"],
                "product": document["product"],
                "frameworks": document["frameworks"],
                "compatibility": document["compatibility"],
                "framework_roles": document["framework_roles"],
                "reference_topics": document["reference_topics"],
                "score": score,
                "why": ", ".join(reasons[:4]) or "metadata match",
            }
        )

    matches = sorted(matches, key=lambda item: (-item["score"], item["doc_id"]))[:limit]
    related_topic_entries = [
        {
            "topic_id": topic_id,
            "name": topic_titles.get(topic_id, topic_id),
            "match_count": count,
        }
        for topic_id, count in related_topics.most_common(limit)
    ]
    return {
        "generated_at_utc": now_utc(),
        "manifest_path": corpus["manifest_path"],
        "query": query,
        "reference_topic": reference_topic,
        "product": product,
        "framework": framework,
        "framework_role": framework_role,
        "object_family": object_family,
        "compatibility": compatibility,
        "match_count": len(matches),
        "matches": matches,
        "related_topics": related_topic_entries,
        "warnings": corpus["warnings"],
    }


def docs_corpus_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build a local semantic corpus from a versioned official-docs manifest.")
    parser.add_argument("--source", dest="manifest", help="Optional manifest JSON path. Legacy markdown sources are still accepted.")
    parser.add_argument("--out", help="Optional JSON output file")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    payload = build_semantic_corpus(Path(args.manifest) if args.manifest else DEFAULT_DOC_MANIFEST)
    output_path = Path(args.out) if args.out else DEFAULT_DOC_CORPUS_OUT
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(payload, ensure_ascii=True, indent=2), encoding="utf-8")
    if args.json or not args.out:
        print(json.dumps(payload, ensure_ascii=True, indent=2))
    return 0


def docs_search_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Search the local semantic corpus of official GeneXus-related docs.")
    parser.add_argument("--query", default="", help="Free-text query to rank candidate documents.")
    parser.add_argument("--reference-topic", help="Optional exact topic filter.")
    parser.add_argument("--product", help="Optional product filter.")
    parser.add_argument("--framework", help="Optional framework filter.")
    parser.add_argument("--framework-role", help="Optional framework role filter.")
    parser.add_argument("--object-family", help="Optional object family filter.")
    parser.add_argument("--compatibility", help="Optional compatibility filter such as gx18, gam, k2btools, or wwp-web.")
    parser.add_argument("--manifest", help="Optional manifest JSON path.")
    parser.add_argument("--limit", type=int, default=10, help="Maximum number of matches to return.")
    parser.add_argument("--json", action="store_true", help="Emit JSON to stdout")
    args = parser.parse_args(argv)

    payload = search_semantic_corpus(
        query=args.query,
        reference_topic=args.reference_topic,
        product=args.product,
        framework=args.framework,
        framework_role=args.framework_role,
        object_family=args.object_family,
        compatibility=args.compatibility,
        limit=args.limit,
        manifest_path=Path(args.manifest) if args.manifest else DEFAULT_DOC_MANIFEST,
    )
    if args.json:
        print(json.dumps(payload, ensure_ascii=True, indent=2))
    else:
        print(json.dumps(payload, ensure_ascii=True, indent=2))
    return 0
