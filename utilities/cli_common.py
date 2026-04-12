#!/usr/bin/env python3
"""Shared CLI helpers that do not depend on the GeneXus platform module."""

from __future__ import annotations

import sys
from collections.abc import Callable


def run_cli_entrypoint(callback: Callable[[], int], *, failure_prefix: str) -> int:
    try:
        return callback()
    except Exception as exc:
        print(f"{failure_prefix}: {exc}", file=sys.stderr)
        return 1
