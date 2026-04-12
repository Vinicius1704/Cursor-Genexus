#!/usr/bin/env python3
"""CLI wrapper for GeneXus snapshot comparison."""

from __future__ import annotations

from genexus_platform import compare_main, run_cli_entrypoint


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(compare_main, failure_prefix="Failed to compare snapshots"))
