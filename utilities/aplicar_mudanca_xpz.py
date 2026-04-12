#!/usr/bin/env python3
"""CLI wrapper for deterministic XPZ mutation application."""

from __future__ import annotations

from genexus_platform import apply_main, run_cli_entrypoint


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(apply_main, failure_prefix="Failed to apply XPZ change plan"))
