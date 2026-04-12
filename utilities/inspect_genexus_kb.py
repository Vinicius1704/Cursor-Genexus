#!/usr/bin/env python3
"""CLI wrapper for read-only GeneXus KB inspection."""

from __future__ import annotations

from cli_common import run_cli_entrypoint
from genexus_kb_readonly import inspect_main


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(lambda: inspect_main(), failure_prefix="inspect_genexus_kb failed"))
