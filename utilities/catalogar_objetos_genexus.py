#!/usr/bin/env python3
"""CLI wrapper for universal GeneXus object catalog generation."""

from __future__ import annotations

from genexus_platform import catalog_main, run_cli_entrypoint


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(catalog_main, failure_prefix="Failed to catalog GeneXus objects"))
