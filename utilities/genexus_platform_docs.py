#!/usr/bin/env python3
"""Official docs helpers split out from the GeneXus platform facade."""

from __future__ import annotations

from pathlib import Path
from typing import Any

try:
    from .docs_official_corpus import DEFAULT_DOC_MANIFEST, build_semantic_corpus, docs_corpus_main as docs_manifest_corpus_main
except ImportError:
    from docs_official_corpus import DEFAULT_DOC_MANIFEST, build_semantic_corpus, docs_corpus_main as docs_manifest_corpus_main


DEFAULT_DOC_SOURCES = [DEFAULT_DOC_MANIFEST]


def parse_docs_source(path: Path) -> list[dict[str, Any]]:
    payload = build_semantic_corpus(path)
    return payload["documents"]


def ingest_official_docs(sources: list[Path]) -> dict[str, Any]:
    if not sources:
        sources = DEFAULT_DOC_SOURCES
    if len(sources) != 1:
        raise ValueError("Strong docs corpus ingestion expects a single canonical manifest source.")
    return build_semantic_corpus(sources[0])


def docs_corpus_main(argv: list[str] | None = None) -> int:
    return docs_manifest_corpus_main(argv)
