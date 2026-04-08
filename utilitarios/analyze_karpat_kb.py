#!/usr/bin/env python3
"""Generate a stack-aware read-only authoring inventory for the ExternalProject KB."""

from __future__ import annotations

from genexus_authoring_profiles import catalog_main


if __name__ == "__main__":
    raise SystemExit(
        catalog_main(
            [
                "--kb-dir",
                r"C:\KBs\ExternalProject",
                "--stack",
                "wwp",
            ]
        )
    )
