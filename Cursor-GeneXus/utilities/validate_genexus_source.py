#!/usr/bin/env python3
"""Pre-validate GeneXus source code before packaging into XPZ."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from xml.etree import ElementTree as ET

try:
    from edit_xpz import read_export_xml, dependency_maps
except ImportError:
    from utilities.edit_xpz import read_export_xml, dependency_maps

VARIABLE_USAGE_PATTERN = re.compile(r"&([A-Za-z_][A-Za-z0-9_]*)")
CALL_FUNCTION_PATTERN = re.compile(r"(?<![.\w])Call\s*\(", re.IGNORECASE)
EVENT_PARENS_PATTERN = re.compile(r"\bEvent\s+(Start|Load|Refresh)\s*\(", re.IGNORECASE)
FOR_EACH_AND_PATTERN = re.compile(r"\bWhere\b.*\bAND\b.*\bWhere\b", re.IGNORECASE | re.DOTALL)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Pre-validate GeneXus source code in XPZ files or standalone text.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    xpz_cmd = subparsers.add_parser(
        "xpz",
        help="Validate all objects inside an XPZ file.",
    )
    xpz_cmd.add_argument("xpz_path", help="Path to the .xpz file")
    xpz_cmd.add_argument("--json", action="store_true", help="Output results as JSON")

    text_cmd = subparsers.add_parser(
        "text",
        help="Validate a standalone GeneXus source text file.",
    )
    text_cmd.add_argument("source_path", help="Path to the .txt or .gx file with GeneXus source")

    return parser.parse_args()


class ValidationResult:
    def __init__(self, object_name: str, part_name: str) -> None:
        self.object_name = object_name
        self.part_name = part_name
        self.warnings: list[str] = []
        self.errors: list[str] = []

    @property
    def ok(self) -> bool:
        return len(self.errors) == 0

    def to_dict(self) -> dict:
        return {
            "object_name": self.object_name,
            "part_name": self.part_name,
            "ok": self.ok,
            "warnings": self.warnings,
            "errors": self.errors,
        }


def extract_declared_variables(part: ET.Element) -> set[str]:
    """Extract variable names declared in a Part element."""
    declared: set[str] = set()
    for var in part.findall("./Variable"):
        name = var.attrib.get("Name", "")
        if name:
            declared.add(name.lower())
    return declared


def extract_used_variables(source_text: str) -> set[str]:
    """Extract variable names referenced in source code (prefixed with &)."""
    return {match.lower() for match in VARIABLE_USAGE_PATTERN.findall(source_text)}


def check_undeclared_variables(
    source_text: str,
    declared: set[str],
    result: ValidationResult,
) -> None:
    """Warn about variables used but not declared."""
    used = extract_used_variables(source_text)
    builtin_vars = {
        "websession", "pgmname", "httprequest", "httpresponse",
        "dbconn", "true", "false", "return", "cancel",
    }
    undeclared = used - declared - builtin_vars
    for var in sorted(undeclared):
        result.warnings.append(
            f"spc0047-risk: Variable '&{var}' used in source but not declared. "
            f"GeneXus will assume N(10.2)."
        )


def check_syntax_patterns(source_text: str, result: ValidationResult) -> None:
    """Check for common GeneXus syntax anti-patterns."""
    if CALL_FUNCTION_PATTERN.search(source_text):
        result.warnings.append(
            "Possible syntax issue: 'Call(...)' detected. "
            "GeneXus uses 'ObjectName.Call(...)' not 'Call(ObjectName, ...)'."
        )

    if EVENT_PARENS_PATTERN.search(source_text):
        result.warnings.append(
            "Syntax issue: 'Event Start()' or 'Event Load()' with parentheses detected. "
            "Events do not use parentheses."
        )

    lines = source_text.splitlines()
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.lower().startswith("where") and ":" in stripped.split("//")[0]:
            if "!" not in stripped.split(":")[0]:
                result.warnings.append(
                    f"Line {i}: Possible syntax issue -- 'Where' with colon. "
                    f"GeneXus Where clauses do not use colons."
                )


def validate_part(
    obj_name: str,
    part: ET.Element,
    part_type_names: dict[str, str],
) -> ValidationResult | None:
    """Validate a single Part element."""
    part_type = part.attrib.get("type", "")
    part_name = part_type_names.get(part_type, part_type or "Unknown")
    source_elem = part.find("Source")
    source_text = (source_elem.text or "").strip() if source_elem is not None else ""

    if not source_text:
        return None

    result = ValidationResult(obj_name, part_name)
    declared = extract_declared_variables(part)
    check_undeclared_variables(source_text, declared, result)
    check_syntax_patterns(source_text, result)

    return result


def validate_xpz(path: Path) -> list[ValidationResult]:
    """Validate all objects and parts in an XPZ file."""
    _, xml_text = read_export_xml(path)
    root = ET.fromstring(xml_text)
    _, part_type_names = dependency_maps(root)

    results: list[ValidationResult] = []
    for obj in root.findall("./Objects/Object"):
        obj_name = obj.attrib.get("name", "<unnamed>")
        for part in obj.findall("./Part"):
            result = validate_part(obj_name, part, part_type_names)
            if result is not None:
                results.append(result)

    return results


def validate_text_file(path: Path) -> ValidationResult:
    """Validate a standalone GeneXus source file."""
    source_text = path.read_text(encoding="utf-8")
    result = ValidationResult(path.stem, "standalone")
    check_syntax_patterns(source_text, result)
    used = extract_used_variables(source_text)
    if used:
        result.warnings.append(
            f"Found {len(used)} variable reference(s) but no XML declarations to compare against. "
            f"Variables: {', '.join(sorted(used)[:10])}"
        )
    return result


def command_xpz(args: argparse.Namespace) -> int:
    results = validate_xpz(Path(args.xpz_path))

    total_warnings = sum(len(r.warnings) for r in results)
    total_errors = sum(len(r.errors) for r in results)

    if args.json:
        import json
        print(json.dumps(
            {
                "file": args.xpz_path,
                "parts_checked": len(results),
                "total_warnings": total_warnings,
                "total_errors": total_errors,
                "results": [r.to_dict() for r in results],
            },
            indent=2,
            ensure_ascii=True,
        ))
    else:
        print(f"Validated {len(results)} part(s) in {args.xpz_path}")
        for result in results:
            if result.warnings or result.errors:
                print(f"\n  {result.object_name} / {result.part_name}:")
                for warning in result.warnings:
                    print(f"    WARNING: {warning}")
                for error in result.errors:
                    print(f"    ERROR: {error}")

        if total_warnings == 0 and total_errors == 0:
            print("\nAll checks passed.")
        else:
            print(f"\n{total_warnings} warning(s), {total_errors} error(s)")

    return 1 if total_errors > 0 else 0


def command_text(args: argparse.Namespace) -> int:
    result = validate_text_file(Path(args.source_path))

    print(f"Validated {args.source_path}")
    for warning in result.warnings:
        print(f"  WARNING: {warning}")
    for error in result.errors:
        print(f"  ERROR: {error}")

    if result.ok and not result.warnings:
        print("  All checks passed.")

    return 1 if not result.ok else 0


def main() -> int:
    args = parse_args()

    try:
        if args.command == "xpz":
            return command_xpz(args)
        if args.command == "text":
            return command_text(args)
        raise ValueError(f"Unsupported command: {args.command}")
    except Exception as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
