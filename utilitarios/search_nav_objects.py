#!/usr/bin/env python3
"""CLI wrapper for nav_objs.xml search."""

from __future__ import annotations

from cli_common import run_cli_entrypoint
from genexus_kb_readonly import search_main


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(lambda: search_main(), failure_prefix="search_nav_objects failed"))
