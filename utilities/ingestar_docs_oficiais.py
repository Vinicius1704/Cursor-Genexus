#!/usr/bin/env python3
"""CLI wrapper for local official-document corpus ingestion."""

from __future__ import annotations

try:
    from .cli_common import run_cli_entrypoint
    from .docs_official_corpus import docs_corpus_main
except ImportError:
    from cli_common import run_cli_entrypoint
    from docs_official_corpus import docs_corpus_main


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(docs_corpus_main, failure_prefix="Failed to ingest official docs"))
