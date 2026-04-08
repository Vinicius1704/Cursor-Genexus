#!/usr/bin/env python3
"""CLI wrapper for local official-document corpus ingestion."""

from __future__ import annotations

from genexus_platform import docs_corpus_main, run_cli_entrypoint


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(docs_corpus_main, failure_prefix="Failed to ingest official docs"))
