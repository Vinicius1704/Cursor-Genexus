#!/usr/bin/env python3
"""Shared helpers for simple YAML front matter used across the workspace."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def read_utf8_text(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def parse_front_matter_text(text: str) -> tuple[dict[str, Any], str]:
    if not text.startswith("---\n"):
        return {}, text.strip()

    parts = text.split("---", 2)
    if len(parts) != 3:
        return {}, text.strip()

    _, front_matter, body = parts
    result: dict[str, Any] = {}
    current_list_key: str | None = None

    for raw_line in front_matter.splitlines():
        if current_list_key and raw_line.startswith("  - "):
            result.setdefault(current_list_key, []).append(raw_line[4:].strip().strip('"'))
            continue

        current_list_key = None
        if ":" not in raw_line:
            continue

        key, value = raw_line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if not value:
            result[key] = []
            current_list_key = key
            continue
        result[key] = value.strip('"')

    return result, body.strip()


def parse_front_matter_file(path: Path) -> tuple[dict[str, Any], str]:
    return parse_front_matter_text(read_utf8_text(path))


def front_matter_scalar(front_matter: dict[str, Any], field_name: str) -> str | None:
    value = front_matter.get(field_name)
    if isinstance(value, list):
        raise ValueError(f"Field '{field_name}' is not scalar.")
    return str(value) if value is not None else None


def front_matter_list(front_matter: dict[str, Any], field_name: str) -> list[str]:
    value = front_matter.get(field_name)
    if value is None:
        return []
    if isinstance(value, list):
        return [str(item) for item in value]
    return [str(value)]
