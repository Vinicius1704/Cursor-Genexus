#!/usr/bin/env python3
"""CLI wrapper for universal GeneXus input snapshot generation."""

from __future__ import annotations

from genexus_platform import run_cli_entrypoint, snapshot_main


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(snapshot_main, failure_prefix="Failed to generate snapshot"))
