#!/usr/bin/env python3
"""CLI wrapper for deterministic GeneXus change planning."""

from __future__ import annotations

from genexus_platform import plan_main, run_cli_entrypoint


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(plan_main, failure_prefix="Failed to plan change"))
