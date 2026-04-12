#!/usr/bin/env python3
"""CLI wrapper for local official-document corpus search."""

from __future__ import annotations

try:
    from .cli_common import run_cli_entrypoint
    from .docs_official_corpus import docs_search_main
except ImportError:
    from cli_common import run_cli_entrypoint
    from docs_official_corpus import docs_search_main


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(docs_search_main, failure_prefix="Failed to search official docs"))
