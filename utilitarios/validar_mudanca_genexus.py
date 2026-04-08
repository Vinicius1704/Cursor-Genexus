#!/usr/bin/env python3
"""CLI wrapper for GeneXus mutation validation."""

from __future__ import annotations

from genexus_platform import run_cli_entrypoint, validate_main


if __name__ == "__main__":
    raise SystemExit(run_cli_entrypoint(validate_main, failure_prefix="Failed to validate change"))
