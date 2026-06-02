#!/usr/bin/env python3
"""Workspace contract parsing, validation, and catalog export."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from pathlib import Path
from typing import Any

try:
    from .docs_official_corpus import DEFAULT_DOC_MANIFEST, DEFAULT_HUMAN_DOC_PROJECTIONS, validate_docs_manifest, validate_human_docs_projection
    from .front_matter import parse_front_matter_file, parse_front_matter_text
except ImportError:
    from docs_official_corpus import DEFAULT_DOC_MANIFEST, DEFAULT_HUMAN_DOC_PROJECTIONS, validate_docs_manifest, validate_human_docs_projection
    from front_matter import parse_front_matter_file, parse_front_matter_text


WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
PORTAL_ROOT = WORKSPACE_ROOT / "documentation" / "genexus-portal"
SKILLS_ROOT = WORKSPACE_ROOT / "skills-in-preparation"
ANALYSES_ROOT = WORKSPACE_ROOT / "documentation" / "analyses"
REPORTS_ROOT = WORKSPACE_ROOT / "artifacts" / "reports"
TEMP_ROOT = WORKSPACE_ROOT / "artifacts" / "temporary"
STACK_CHOICES = ("generic", "k2b", "wwp")
PORTAL_ALLOWED_TYPES = {"portal", "volume", "capitulo", "apendice"}
PORTAL_ALLOWED_CONFIDENCE = {"confirmado", "sinal forte", "sinal fraco", "desconhecido"}
ALLOWED_FRAMEWORKS = {"genexus", "gam", "k2btools", "workwithplus"}
SKILL_ALLOWED_TYPES = {"triage", "analysis", "adapter", "authoring", "validation", "orchestration"}
SKILL_ALLOWED_SCOPES = {"generic", "k2b", "wwp", "xpz"}
SKILL_ALLOWED_MATURITY = {"seed", "operational", "audited"}
SKILL_REQUIRED_FIELDS = {
    "id",
    "titulo",
    "stack_profile",
    "skill_type",
    "kb_scope",
    "frameworks",
    "fontes_principais",
    "relacionados",
    "maturidade",
    "tags",
}
SKILL_REQUIRED_SECTIONS = {
    "## Purpose",
    "## When to use",
    "## Primary references",
    "## Workflow",
    "## Guardrails",
    "## Outputs",
    "## Handoff",
}
PORTAL_REQUIRED_FIELDS = {
    "id",
    "titulo",
    "tipo",
    "stack_profile",
    "frameworks",
    "confianca_maxima",
    "fontes_principais",
    "relacionados",
    "tags",
}
WORKSPACE_OUTPUT_ROOTS = (TEMP_ROOT,)
MATURITY_CRITERIA = {
    "seed": "estrutura minima valida com metadata e secoes obrigatorias",
    "operational": "referencias, workflow, guardrails e outputs completos para uso recorrente",
    "audited": "coberta por validacao estrutural automatica e consumida pelos exportadores sem excecao",
}
XPZ_OPERATIONAL_PLAYBOOK = WORKSPACE_ROOT / "documentation" / "guides" / "xpz-end-to-end-operational-playbook.md"
XPZ_OPERATIONAL_PLAYBOOK_WORKSPACE_PATH = "documentation/guides/xpz-end-to-end-operational-playbook.md"
XPZ_OPERATIONAL_PLAYBOOK_SKILL_REFERENCE = "../../documentation/guides/xpz-end-to-end-operational-playbook.md"
XPZ_AUDITED_SKILL_IDS = [
    "genexus-xpz-workflow",
    "genexus-xpz-reader",
    "genexus-xpz-builder",
    "genexus-xpz-sync",
    "genexus-xpz-doc-builder",
    "genexus-xpz-kb-parallel-setup",
    "genexus-xpz-index-triage",
    "genexus-xpz-msbuild-import-export",
    "genexus-xpz-msbuild-build",
    "genexus-xpz-daemon",
]
XPZ_SEED_SKILL_IDS: list[str] = []
XPZ_EXTERNAL_EXECUTION_SKILL_IDS = [
    "genexus-xpz-msbuild-import-export",
    "genexus-xpz-msbuild-build",
    "genexus-xpz-daemon",
]
XPZ_EXTERNAL_AUTOMATION_UTILITY = WORKSPACE_ROOT / "utilities" / "xpz_external_automation.py"
XPZ_SCRIPTS_MANIFEST = WORKSPACE_ROOT / "documentation" / "references" / "genexus-xpz-scripts-manifest.json"
XPZ_SCRIPTS_MANIFEST_COMMIT = "b00e213f09710cdd2ad5799adc95b3b4a0fb82b6"
XPZ_REMOTE_SCRIPT_COUNT = 132
XPZ_REMOTE_MAINTENANCE_SCRIPT_COUNT = 6
XPZ_SCRIPT_ABSORPTION_MODES = {
    "python_engine",
    "local_xml_gate",
    "real_msbuild_gate",
    "doc_generation",
    "template_only",
    "maintenance_reference",
    "synthetic_fixture_only",
}
XPZ_EXTERNAL_AUTOMATION_REQUIRED_PHRASES = [
    "msbuild-run",
    "I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION",
    "BACKUP_REQUIRED_OPERATIONS",
    "ensure_working_directory",
    "ensure_log_path_allowed",
    "KNOWN_GENEXUS_DIRS",
    "KNOWN_MSBUILD_PATHS",
]
XPZ_AUDIT_PLAYBOOK_PHRASES = [
    "genexus_knowledge.py preflight",
    "Test-*KbSetupAudit.ps1",
    "Test-*KbMetadataWrapper.ps1",
    "genexus_kb_intelligence.py build",
    "index-metadata",
    "Test-*KbSourceSanity.ps1",
    "Test-*KbPackageCollision.ps1",
    "msbuild-run --operation build-all",
    "Test-*RuntimeFreshness",
    "Test-*KbConsistency",
    "RPT_INTERNAL_NAME",
    "validacao externa real no GeneXus",
]
XPZ_AUDIT_TEMPLATE_FILES = [
    "Test-GeneXusMsBuildSetup.example.ps1",
    "Invoke-GeneXusXpzExport.example.ps1",
    "Invoke-GeneXusXpzImport.example.ps1",
    "Register-XpzWatchTask.example.ps1",
    "Update-KbFromXpz.example.ps1",
    "Get-KbMetadata.example.ps1",
    "Test-KbMetadataWrapper.example.ps1",
    "Test-KbPackageCollision.example.ps1",
    "Test-KbSetupAudit.example.ps1",
    "Test-XpzKbMetadataWrapper.example.ps1",
    "Test-XpzPackageCollision.example.ps1",
    "Test-XpzSetupAudit.example.ps1",
    "Invoke-GeneXusKbBuildAll.example.ps1",
    "Invoke-GeneXusKbSpecifyGenerate.example.ps1",
    "Watch-GeneXusMsBuildLog.example.ps1",
    "Test-GeneXusKbConsistency.example.ps1",
    "Test-GeneXusRuntimeFreshness.example.ps1",
    "Test-GeneXusTransactionCoherence.example.ps1",
    "Build-GeneXusImportFileEnvelope.example.ps1",
    "Test-GeneXusImportFileEnvelope.example.ps1",
    "Test-XpzWrapperInventory.example.ps1",
    "Test-XpzPowerShellRuntime.example.ps1",
    "Invoke-PrePushMechanicalChecks.example.ps1",
    "New-XpzImportPackage.example.ps1",
    "Get-GeneXusImportPackageObjectInventory.example.ps1",
    "Test-GeneXusFrontAcervoDrift.example.ps1",
    "Edit-GeneXusXmlSurgical.example.ps1",
    "Set-XpzSetupAuditTimestamp.example.ps1",
]
PORTAL_VOLUME_STACKS = {
    "v08-k2btools-track": "k2b",
    "v09-workwithplus-track": "wwp",
}
LIST_FIELDS = {"frameworks", "fontes_principais", "relacionados", "tags"}
MARKDOWN_LINK_PATTERN = re.compile(
    r'\[.*?\]\(([^)]+)\)'
    r'|'
    r'^\[.*?\]:\s*(.+)$',
    re.MULTILINE,
)
MARKDOWN_LINK_OR_IMAGE_PATTERN = re.compile(r'!?\[[^\]]*\]\([^)]+\)')
ABSOLUTE_LOCAL_PATH_PATTERN = re.compile(
    r'^([A-Za-z]:[/\\]|/[^/])',
)
INLINE_CODE_PATTERN = re.compile(r"`[^`]*`")
PATH_LIKE_PATTERN = re.compile(
    r"\b(?:documentation|guides|analyses|references|tests|artifacts|utilities|skills-in-preparation)"
    r"(?:/[A-Za-z0-9._\\/-]+)+",
    re.IGNORECASE,
)
FORBIDDEN_MEMORY_TOKEN_CODEPOINTS = (
    (107, 97, 114, 112, 97, 116),
    (116, 101, 111, 99, 111, 109, 112, 101, 114, 112),
    (116, 101, 111, 99, 111, 109, 112),
    (97, 117, 114, 111, 114, 97, 101, 114, 112),
    (97, 117, 114, 111, 114, 97, 45, 101, 114, 112),
    (98, 111, 114, 101, 97, 108),
    (100, 97, 100, 111, 115, 99, 97, 114, 103, 97, 115, 105, 115, 116, 101, 109, 97),
    (102, 105, 99, 104, 97, 45, 99, 97, 100, 97, 115, 116, 114, 97, 108, 45, 112, 97, 114, 99, 101, 105, 114, 111),
    (112, 114, 105, 109, 112, 114, 105, 109, 105, 114, 102, 105, 99, 104, 97, 112, 97, 114, 99, 101, 105, 114, 111, 110, 101, 103, 111, 99, 105, 111),
    (107, 50, 98, 101, 110, 116, 105, 116, 121, 115, 101, 114, 118, 105, 99, 101, 115, 112, 97, 114, 99, 101, 105, 114, 111, 115, 110, 101, 103, 111, 99, 105, 111, 115),
)
FORBIDDEN_MEMORY_TOKENS = tuple(
    "".join(chr(codepoint) for codepoint in sequence)
    for sequence in FORBIDDEN_MEMORY_TOKEN_CODEPOINTS
)
FORBIDDEN_ANONYMIZATION_PATTERN = re.compile(
    r"(?i)\b("
    + "|".join(re.escape(token) for token in FORBIDDEN_MEMORY_TOKENS)
    + r")\b"
)
FORBIDDEN_PORTUGUESE_DIRECTORY_SEGMENTS = {
    "artefatos",
    "documentacao",
    "habilidades-em-preparacao",
    "testes",
    "utilitarios",
    "analises",
    "guias",
    "referencias",
    "superpoderes",
    "portal-genexus",
    "exportacoes",
    "relatorios",
    "temporarios",
    "v01-fundamentos",
    "v02-mapas-genericos",
    "v03-frameworks-e-padroes",
    "v04-operacao-e-diagnostico",
    "v05-casos-guiados",
    "v06-referencias-e-apendices",
    "v07-fundamentos-de-autoria",
    "v08-trilha-k2btools",
    "v09-trilha-workwithplus",
}
EDITORIAL_PTBR_CORE_PATHS = (
    WORKSPACE_ROOT / "README.md",
    WORKSPACE_ROOT / "CHANGELOG.md",
    WORKSPACE_ROOT / "documentation" / "README.md",
    WORKSPACE_ROOT / "documentation" / "guides" / "README.md",
    WORKSPACE_ROOT / "documentation" / "guides" / "plataforma-de-contratos-do-workspace.md",
    WORKSPACE_ROOT / "documentation" / "guides" / "genexus-kb-readonly-playbook.md",
    WORKSPACE_ROOT / "documentation" / "analyses" / "README.md",
    WORKSPACE_ROOT / "documentation" / "analyses" / "2026-04-12-politica-sem-memoria-fixa.md",
    WORKSPACE_ROOT / "documentation" / "references" / "README.md",
    WORKSPACE_ROOT / "documentation" / "references" / "genexus-k2b-wwp-gam-fontes.md",
    WORKSPACE_ROOT / "documentation" / "genexus-portal" / "README.md",
)
HYBRID_EDITORIAL_TOKENS = {
    "documentation": "documentacao",
    "guides": "guias",
    "analyses": "analises",
    "references": "referencias",
    "tests": "testes",
}


def read_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def write_text_file(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    return path


def relative_workspace_path(path: Path) -> str:
    return path.resolve().relative_to(WORKSPACE_ROOT.resolve()).as_posix()


def normalize_stack_profile(stack_profile: str, *, allow_all: bool = False) -> str:
    normalized = stack_profile.strip().lower()
    allowed = set(STACK_CHOICES)
    if allow_all:
        allowed.add("all")
    if normalized not in allowed:
        raise ValueError(f"Unsupported stack profile: {stack_profile}")
    return normalized


def is_relative_to(path: Path, candidate_parent: Path) -> bool:
    try:
        path.relative_to(candidate_parent)
        return True
    except ValueError:
        return False


def validate_workspace_output_path(output_path: Path) -> Path:
    resolved_output = output_path.expanduser().resolve(strict=False)
    if not any(is_relative_to(resolved_output, root.resolve()) for root in WORKSPACE_OUTPUT_ROOTS):
        allowed = ", ".join(str(root) for root in WORKSPACE_OUTPUT_ROOTS)
        raise ValueError(f"Output path must stay inside one of: {allowed}")
    return resolved_output


def parse_markdown_document(path: Path) -> tuple[dict[str, Any], str]:
    return parse_front_matter_file(path)


def markdown_sections(text: str) -> set[str]:
    return {line.strip() for line in text.splitlines() if line.startswith("## ")}


def expected_portal_stack_profile(path: Path) -> str:
    relative_parts = path.relative_to(PORTAL_ROOT).parts
    if not relative_parts:
        return "generic"
    return PORTAL_VOLUME_STACKS.get(relative_parts[0], "generic")


def should_include_record(record_stack: str, requested_stack: str) -> bool:
    if requested_stack == "all":
        return True
    if requested_stack == "generic":
        return record_stack == "generic"
    return record_stack in {"generic", requested_stack}


def reference_kind(field_name: str) -> str:
    return "reference" if field_name == "fontes_principais" else "related path"


def resolve_workspace_reference(owner_path: Path, reference: str) -> Path | None:
    reference = reference.strip()
    if not reference or "://" in reference:
        return None
    return (owner_path.parent / reference).resolve()


def validate_list_field(
    path: Path,
    front_matter: dict[str, Any],
    field_name: str,
    errors: list[dict[str, str]],
) -> list[str]:
    value = front_matter.get(field_name)
    if not isinstance(value, list):
        errors.append(
            {
                "path": relative_workspace_path(path),
                "message": f"Field '{field_name}' must be a YAML list.",
            }
        )
        return []
    normalized_items = [str(item).strip() for item in value]
    duplicates = sorted({item for item in normalized_items if item and normalized_items.count(item) > 1})
    if duplicates:
        add_error(errors, path, f"Field '{field_name}' contains duplicates: {', '.join(duplicates)}.")
    return normalized_items


def add_error(errors: list[dict[str, str]], path: Path, message: str) -> None:
    errors.append({"path": relative_workspace_path(path), "message": message})


def tracked_workspace_files() -> list[Path]:
    try:
        result = subprocess.run(
            ["git", "ls-files"],
            cwd=WORKSPACE_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        relative_paths = [line.strip() for line in result.stdout.splitlines() if line.strip()]
        return [
            resolved_path
            for relative_path in relative_paths
            for resolved_path in [WORKSPACE_ROOT / relative_path]
            if resolved_path.exists()
        ]
    except (OSError, subprocess.CalledProcessError):
        return [
            path
            for path in WORKSPACE_ROOT.rglob("*")
            if path.is_file() and ".git" not in path.parts
        ]


def validate_forbidden_workspace_tokens(paths: list[Path] | tuple[Path, ...] | None = None) -> list[dict[str, str]]:
    errors: list[dict[str, str]] = []
    candidate_paths = sorted(paths or tracked_workspace_files())

    for path in candidate_paths:
        if is_relative_to(path.resolve(), REPORTS_ROOT.resolve()) and path.name != ".gitkeep":
            add_error(
                errors,
                path,
                "Tracked report artifacts are not allowed; KB/XPZ analysis outputs must be ephemeral.",
            )
            continue

        if is_relative_to(path.resolve(), ANALYSES_ROOT.resolve()) and path.suffix.lower() == ".json":
            add_error(
                errors,
                path,
                "Tracked JSON inventories under documentation/analyses are not allowed; keep only generic prose documentation.",
            )
            continue

        if FORBIDDEN_ANONYMIZATION_PATTERN.search(path.as_posix()):
            add_error(
                errors,
                path,
                "Tracked file path contains forbidden third-party memory identifier.",
            )
            continue

        try:
            content = read_text_file(path)
        except (OSError, UnicodeDecodeError):
            continue

        match = FORBIDDEN_ANONYMIZATION_PATTERN.search(content)
        if match:
            add_error(
                errors,
                path,
                "Tracked file content contains forbidden third-party memory identifier.",
            )

    return errors


def validate_directory_names_are_english(paths: list[Path] | tuple[Path, ...] | None = None) -> list[dict[str, str]]:
    errors: list[dict[str, str]] = []
    candidate_paths = sorted(paths or tracked_workspace_files())

    for path in candidate_paths:
        try:
            relative_path = path.resolve().relative_to(WORKSPACE_ROOT.resolve())
        except ValueError:
            relative_path = path
        directory_parts = tuple(part.lower() for part in relative_path.parts[:-1])
        offending_segments = sorted(set(directory_parts) & FORBIDDEN_PORTUGUESE_DIRECTORY_SEGMENTS)
        if offending_segments:
            add_error(
                errors,
                path,
                "Tracked file path uses forbidden Portuguese directory names: "
                + ", ".join(offending_segments)
                + ".",
            )

    return errors


def strip_editorial_exemptions(text: str) -> str:
    text = MARKDOWN_LINK_OR_IMAGE_PATTERN.sub("", text)
    text = INLINE_CODE_PATTERN.sub("", text)
    text = PATH_LIKE_PATTERN.sub("", text)
    return text


def validate_core_editorial_language(paths: list[Path] | tuple[Path, ...] | None = None) -> list[dict[str, str]]:
    errors: list[dict[str, str]] = []
    candidate_paths = sorted(paths or EDITORIAL_PTBR_CORE_PATHS)

    for path in candidate_paths:
        try:
            _, body = parse_markdown_document(path)
        except (OSError, UnicodeDecodeError):
            continue
        except Exception:
            try:
                body = read_text_file(path)
            except (OSError, UnicodeDecodeError):
                continue

        normalized = strip_editorial_exemptions(body).lower()
        for token, preferred in HYBRID_EDITORIAL_TOKENS.items():
            if re.search(rf"\b{re.escape(token)}\b", normalized):
                add_error(
                    errors,
                    path,
                    f"Core human-facing prose uses hybrid editorial term '{token}'; prefer '{preferred}'.",
                )

    return errors


def validate_references(
    path: Path,
    field_name: str,
    references: list[str],
    errors: list[dict[str, str]],
) -> None:
    for reference in references:
        if field_name == "fontes_principais" and reference.startswith(("https://", "http://")):
            continue
        resolved = resolve_workspace_reference(path, reference)
        if resolved is None:
            add_error(errors, path, f"{reference_kind(field_name).capitalize()} '{reference}' must be a local relative path.")
            continue
        if not resolved.exists():
            add_error(errors, path, f"{reference_kind(field_name).capitalize()} '{reference}' does not resolve to an existing file.")


def extract_body_links(body: str) -> list[str]:
    links = []
    for match in MARKDOWN_LINK_PATTERN.finditer(body):
        link = (match.group(1) or match.group(2) or "").strip()
        if link:
            links.append(link)
    return links


def validate_body_links(
    path: Path,
    body: str,
    errors: list[dict[str, str]],
) -> None:
    for link in extract_body_links(body):
        if link.startswith(("https://", "http://")):
            continue
        if link.startswith("#"):
            continue
        if ABSOLUTE_LOCAL_PATH_PATTERN.match(link):
            add_error(errors, path, f"Body link '{link}' uses absolute local path; use a relative path instead.")
            continue
        resolved = resolve_workspace_reference(path, link)
        if resolved is not None and not resolved.exists():
            add_error(errors, path, f"Body link '{link}' does not resolve to an existing file.")


def validate_skill_document(path: Path) -> list[dict[str, str]]:
    front_matter, body = parse_markdown_document(path)
    errors: list[dict[str, str]] = []

    missing_fields = sorted(SKILL_REQUIRED_FIELDS - set(front_matter))
    for field_name in missing_fields:
        add_error(errors, path, f"Missing required skill field '{field_name}'.")

    frameworks = validate_list_field(path, front_matter, "frameworks", errors)
    fontes_principais = validate_list_field(path, front_matter, "fontes_principais", errors)
    relacionados = validate_list_field(path, front_matter, "relacionados", errors)
    tags = validate_list_field(path, front_matter, "tags", errors)

    stack_profile = str(front_matter.get("stack_profile", "")).strip().lower()
    if stack_profile not in STACK_CHOICES:
        add_error(errors, path, f"Invalid skill stack_profile '{front_matter.get('stack_profile')}'.")

    skill_type = str(front_matter.get("skill_type", "")).strip().lower()
    if skill_type not in SKILL_ALLOWED_TYPES:
        add_error(errors, path, f"Invalid skill_type '{front_matter.get('skill_type')}'.")

    kb_scope = str(front_matter.get("kb_scope", "")).strip().lower()
    if kb_scope not in SKILL_ALLOWED_SCOPES:
        add_error(errors, path, f"Invalid kb_scope '{front_matter.get('kb_scope')}'.")

    maturidade = str(front_matter.get("maturidade", "")).strip().lower()
    if maturidade not in SKILL_ALLOWED_MATURITY:
        add_error(errors, path, f"Invalid maturidade '{front_matter.get('maturidade')}'.")

    if frameworks and not set(frameworks).issubset(ALLOWED_FRAMEWORKS):
        add_error(errors, path, f"Invalid frameworks: {frameworks}.")

    if not tags:
        add_error(errors, path, "Field 'tags' must not be empty.")
    if not frameworks:
        add_error(errors, path, "Field 'frameworks' must not be empty.")
    if not fontes_principais:
        add_error(errors, path, "Field 'fontes_principais' must not be empty.")

    validate_references(path, "fontes_principais", fontes_principais, errors)
    validate_references(path, "relacionados", relacionados, errors)

    sections = markdown_sections(body)
    for section_name in sorted(SKILL_REQUIRED_SECTIONS):
        if section_name not in sections:
            add_error(errors, path, f"Missing required section '{section_name}'.")

    validate_body_links(path, body, errors)
    return errors


def audit_xpz_operational_surface() -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    skills: list[dict[str, Any]] = []
    template_records: list[dict[str, Any]] = []
    exportable_skill_ids = {
        path.parent.name
        for path in SKILLS_ROOT.glob("*/SKILL.md")
        if should_include_record(skill_record_from_path(path)["stack_profile"], "all")
    }

    if not XPZ_OPERATIONAL_PLAYBOOK.exists():
        add_error(errors, XPZ_OPERATIONAL_PLAYBOOK, "XPZ operational playbook is missing.")
        playbook_text = ""
    else:
        playbook_text = read_text_file(XPZ_OPERATIONAL_PLAYBOOK)
        for phrase in XPZ_AUDIT_PLAYBOOK_PHRASES:
            if phrase not in playbook_text:
                add_error(errors, XPZ_OPERATIONAL_PLAYBOOK, f"XPZ operational playbook is missing required phrase '{phrase}'.")
    if not XPZ_EXTERNAL_AUTOMATION_UTILITY.exists():
        add_error(errors, XPZ_EXTERNAL_AUTOMATION_UTILITY, "XPZ external automation planning utility is missing.")
    else:
        utility_body = read_text_file(XPZ_EXTERNAL_AUTOMATION_UTILITY)
        for phrase in XPZ_EXTERNAL_AUTOMATION_REQUIRED_PHRASES:
            if phrase not in utility_body:
                add_error(errors, XPZ_EXTERNAL_AUTOMATION_UTILITY, f"XPZ external automation utility is missing required gate phrase '{phrase}'.")

    template_root = WORKSPACE_ROOT / "templates" / "powershell" / "xpz-platform"
    for template_name in XPZ_AUDIT_TEMPLATE_FILES:
        template_path = template_root / template_name
        exists = template_path.exists()
        template_records.append(
            {
                "path": relative_workspace_path(template_path),
                "exists": exists,
            }
        )
        if not exists:
            add_error(errors, template_path, "Required XPZ audit PowerShell template is missing.")

    for skill_id in [*XPZ_AUDITED_SKILL_IDS, *XPZ_SEED_SKILL_IDS]:
        skill_path = SKILLS_ROOT / skill_id / "SKILL.md"
        before_errors = len(errors)
        if not skill_path.exists():
            add_error(errors, skill_path, "Required XPZ skill is missing.")
            skills.append(
                {
                    "id": skill_id,
                    "path": relative_workspace_path(skill_path),
                    "maturidade": "",
                    "audit_status": "fail",
                    "catalog_exported": False,
                }
            )
            continue

        front_matter, body = parse_markdown_document(skill_path)
        maturity = str(front_matter.get("maturidade", "")).strip().lower()
        sources = [str(item) for item in front_matter.get("fontes_principais", [])]
        kb_scope = str(front_matter.get("kb_scope", "")).strip().lower()
        skill_record = skill_record_from_path(skill_path)
        catalog_exported = skill_record["id"] == skill_id and skill_id in exportable_skill_ids

        if str(front_matter.get("id", "")).strip() != skill_id:
            add_error(errors, skill_path, f"XPZ audit expected skill id '{skill_id}'.")
        if kb_scope != "xpz":
            add_error(errors, skill_path, "XPZ audit skills must keep kb_scope 'xpz'.")
        if not catalog_exported:
            add_error(errors, skill_path, "XPZ audit skill is not exported by the workspace catalog.")

        if skill_id in XPZ_AUDITED_SKILL_IDS:
            if maturity != "audited":
                add_error(errors, skill_path, "XPZ skill must be maturidade 'audited'.")
            if XPZ_OPERATIONAL_PLAYBOOK_SKILL_REFERENCE not in sources:
                add_error(errors, skill_path, "Audited XPZ skill must reference the end-to-end operational playbook.")
            if skill_id in XPZ_EXTERNAL_EXECUTION_SKILL_IDS:
                body_lower = body.lower()
                if "xpz_external_automation.py" not in body:
                    add_error(errors, skill_path, "External XPZ skill must reference xpz_external_automation.py.")
                if "approval" not in body_lower and "aprovacao" not in body_lower:
                    add_error(errors, skill_path, "External XPZ skill must require explicit approval.")
                if "will_execute" not in body and "will_register_task" not in body:
                    add_error(errors, skill_path, "External XPZ skill must expose non-execution plan flags.")
                if skill_id != "genexus-xpz-daemon" and "I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION" not in body:
                    add_error(errors, skill_path, "Executable MSBuild XPZ skill must document the explicit approval token.")
        else:
            if maturity != "seed":
                add_error(errors, skill_path, "Experimental XPZ skill must remain maturidade 'seed'.")
            if "experimental" not in body.lower():
                add_error(errors, skill_path, "Experimental XPZ skill must explicitly describe its experimental status.")

        skills.append(
            {
                "id": skill_id,
                "path": relative_workspace_path(skill_path),
                "maturidade": maturity,
                "audit_status": "pass" if len(errors) == before_errors else "fail",
                "catalog_exported": catalog_exported,
            }
        )

    return {
        "error_count": len(errors),
        "errors": errors,
        "playbook": XPZ_OPERATIONAL_PLAYBOOK_WORKSPACE_PATH,
        "audited_skill_ids": list(XPZ_AUDITED_SKILL_IDS),
        "seed_skill_ids": list(XPZ_SEED_SKILL_IDS),
        "external_execution_skill_ids": list(XPZ_EXTERNAL_EXECUTION_SKILL_IDS),
        "skills": skills,
        "templates": template_records,
    }


def validate_xpz_scripts_manifest() -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    if not XPZ_SCRIPTS_MANIFEST.exists():
        add_error(errors, XPZ_SCRIPTS_MANIFEST, "XPZ scripts absorption manifest is missing.")
        return {
            "path": relative_workspace_path(XPZ_SCRIPTS_MANIFEST),
            "error_count": len(errors),
            "errors": errors,
            "script_count": 0,
            "absorption_modes": {},
        }

    try:
        payload = json.loads(read_text_file(XPZ_SCRIPTS_MANIFEST))
    except json.JSONDecodeError as exc:
        add_error(errors, XPZ_SCRIPTS_MANIFEST, f"XPZ scripts absorption manifest is invalid JSON: {exc}.")
        return {
            "path": relative_workspace_path(XPZ_SCRIPTS_MANIFEST),
            "error_count": len(errors),
            "errors": errors,
            "script_count": 0,
            "absorption_modes": {},
        }

    snapshot = payload.get("source_snapshot", {})
    if snapshot.get("commit") != XPZ_SCRIPTS_MANIFEST_COMMIT:
        add_error(errors, XPZ_SCRIPTS_MANIFEST, "XPZ scripts absorption manifest commit does not match the curated snapshot.")
    if snapshot.get("remote_script_count") != XPZ_REMOTE_SCRIPT_COUNT:
        add_error(errors, XPZ_SCRIPTS_MANIFEST, f"XPZ scripts absorption manifest remote_script_count is not {XPZ_REMOTE_SCRIPT_COUNT}.")
    if snapshot.get("maintenance_script_count") != XPZ_REMOTE_MAINTENANCE_SCRIPT_COUNT:
        add_error(errors, XPZ_SCRIPTS_MANIFEST, f"XPZ scripts absorption manifest maintenance_script_count is not {XPZ_REMOTE_MAINTENANCE_SCRIPT_COUNT}.")

    scripts = payload.get("scripts")
    if not isinstance(scripts, list):
        add_error(errors, XPZ_SCRIPTS_MANIFEST, "XPZ scripts absorption manifest field 'scripts' must be a list.")
        scripts = []

    seen_paths: set[str] = set()
    mode_counts: dict[str, int] = {}
    for index, record in enumerate(scripts, start=1):
        if not isinstance(record, dict):
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"XPZ scripts absorption record #{index} must be an object.")
            continue
        remote_path = str(record.get("remote_path", "")).strip()
        mode = str(record.get("absorption_mode", "")).strip()
        status = str(record.get("status", "")).strip()
        local_surface = str(record.get("local_surface", "")).strip()
        tests = record.get("tests")
        if not (remote_path.startswith("scripts/") or remote_path.startswith("scripts-maintenance/")):
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"Script absorption record #{index} has invalid remote_path '{remote_path}'.")
        if remote_path.startswith("scripts/") and len(remote_path.split("/")) != 2:
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"Script absorption record #{index} must use a top-level scripts/ path, got '{remote_path}'.")
        if remote_path in seen_paths:
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"Duplicate script absorption remote_path '{remote_path}'.")
        seen_paths.add(remote_path)
        if mode not in XPZ_SCRIPT_ABSORPTION_MODES:
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"Script '{remote_path}' has invalid absorption_mode '{mode}'.")
        mode_counts[mode] = mode_counts.get(mode, 0) + 1
        if status != "absorbed":
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"Script '{remote_path}' must have status 'absorbed'.")
        if not local_surface:
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"Script '{remote_path}' must declare local_surface.")
        if not isinstance(tests, list) or not tests:
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"Script '{remote_path}' must declare tests.")
        if "kbexemplo" in remote_path.lower() and mode != "synthetic_fixture_only":
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"Script '{remote_path}' must remain synthetic_fixture_only.")

    script_count = sum(1 for path in seen_paths if path.startswith("scripts/"))
    maintenance_count = sum(1 for path in seen_paths if path.startswith("scripts-maintenance/"))
    expected_total = XPZ_REMOTE_SCRIPT_COUNT + XPZ_REMOTE_MAINTENANCE_SCRIPT_COUNT
    if script_count != XPZ_REMOTE_SCRIPT_COUNT:
        add_error(errors, XPZ_SCRIPTS_MANIFEST, f"XPZ scripts absorption manifest must cover {XPZ_REMOTE_SCRIPT_COUNT} top-level scripts, got {script_count}.")
    if maintenance_count != XPZ_REMOTE_MAINTENANCE_SCRIPT_COUNT:
        add_error(errors, XPZ_SCRIPTS_MANIFEST, f"XPZ scripts absorption manifest must cover {XPZ_REMOTE_MAINTENANCE_SCRIPT_COUNT} maintenance scripts, got {maintenance_count}.")
    if len(seen_paths) != expected_total:
        add_error(errors, XPZ_SCRIPTS_MANIFEST, f"XPZ scripts absorption manifest must cover {expected_total} script records, got {len(seen_paths)}.")
    for required_mode in XPZ_SCRIPT_ABSORPTION_MODES:
        if mode_counts.get(required_mode, 0) == 0:
            add_error(errors, XPZ_SCRIPTS_MANIFEST, f"XPZ scripts absorption manifest has no '{required_mode}' record.")

    return {
        "path": relative_workspace_path(XPZ_SCRIPTS_MANIFEST),
        "error_count": len(errors),
        "errors": errors,
        "script_count": len(seen_paths),
        "top_level_script_count": script_count,
        "maintenance_script_count": maintenance_count,
        "absorption_modes": mode_counts,
    }


def validate_portal_document(path: Path) -> list[dict[str, str]]:
    front_matter, body = parse_markdown_document(path)
    errors: list[dict[str, str]] = []

    missing_fields = sorted(PORTAL_REQUIRED_FIELDS - set(front_matter))
    for field_name in missing_fields:
        add_error(errors, path, f"Missing required portal field '{field_name}'.")

    stack_profile = str(front_matter.get("stack_profile", "")).strip().lower()
    if stack_profile not in STACK_CHOICES:
        add_error(errors, path, f"Invalid portal stack_profile '{front_matter.get('stack_profile')}'.")
    else:
        expected_stack = expected_portal_stack_profile(path)
        if stack_profile != expected_stack:
            add_error(errors, path, f"Portal stack_profile '{stack_profile}' must be '{expected_stack}' for this volume.")

    portal_type = str(front_matter.get("tipo", "")).strip().lower()
    if portal_type not in PORTAL_ALLOWED_TYPES:
        add_error(errors, path, f"Invalid portal tipo '{front_matter.get('tipo')}'.")

    confidence = str(front_matter.get("confianca_maxima", "")).strip().lower()
    if confidence not in PORTAL_ALLOWED_CONFIDENCE:
        add_error(errors, path, f"Invalid confianca_maxima '{front_matter.get('confianca_maxima')}'.")

    frameworks = validate_list_field(path, front_matter, "frameworks", errors)
    fontes_principais = validate_list_field(path, front_matter, "fontes_principais", errors)
    relacionados = validate_list_field(path, front_matter, "relacionados", errors)
    tags = validate_list_field(path, front_matter, "tags", errors)

    if frameworks and not set(frameworks).issubset(ALLOWED_FRAMEWORKS):
        add_error(errors, path, f"Invalid frameworks: {frameworks}.")
    if not frameworks:
        add_error(errors, path, "Field 'frameworks' must not be empty.")
    if not fontes_principais:
        add_error(errors, path, "Field 'fontes_principais' must not be empty.")
    if not tags:
        add_error(errors, path, "Field 'tags' must not be empty.")

    validate_references(path, "fontes_principais", fontes_principais, errors)
    validate_references(path, "relacionados", relacionados, errors)
    validate_body_links(path, body, errors)
    return errors


def validate_workspace_contracts(
    docs_manifest_path: Path | None = None,
    *,
    human_projection_paths: list[Path] | tuple[Path, ...] | None = None,
) -> dict[str, Any]:
    return validate_workspace_contracts_with_docs(
        DEFAULT_DOC_MANIFEST if docs_manifest_path is None else docs_manifest_path,
        human_projection_paths=human_projection_paths,
    )


def validate_workspace_contracts_with_docs(
    docs_manifest_path: Path | None,
    *,
    human_projection_paths: list[Path] | tuple[Path, ...] | None = None,
) -> dict[str, Any]:
    errors: list[dict[str, str]] = []
    skill_paths = sorted(SKILLS_ROOT.glob("*/SKILL.md"))
    portal_paths = sorted(PORTAL_ROOT.rglob("*.md"))

    for path in skill_paths:
        errors.extend(validate_skill_document(path))
    for path in portal_paths:
        errors.extend(validate_portal_document(path))
    errors.extend(validate_forbidden_workspace_tokens())
    errors.extend(validate_directory_names_are_english())
    errors.extend(validate_core_editorial_language())
    docs_report = validate_docs_manifest(docs_manifest_path) if docs_manifest_path else None
    if docs_report is not None:
        manifest_path = Path(docs_report["manifest_path"])
        for message in docs_report["errors"]:
            add_error(errors, manifest_path, message)
    human_projection_report = (
        validate_human_docs_projection(
            docs_manifest_path,
            human_doc_paths=tuple(human_projection_paths or DEFAULT_HUMAN_DOC_PROJECTIONS),
        )
        if docs_manifest_path
        else None
    )
    if human_projection_report is not None:
        for path_str, missing_docs in human_projection_report["missing_by_path"].items():
            projection_path = Path(path_str)
            for document in missing_docs:
                add_error(
                    errors,
                    projection_path,
                    f"Missing canonical docs entry '{document['doc_id']}' ({document['title']}).",
                )
    xpz_operational_audit = audit_xpz_operational_surface()
    errors.extend(xpz_operational_audit["errors"])
    xpz_scripts_manifest = validate_xpz_scripts_manifest()
    errors.extend(xpz_scripts_manifest["errors"])

    return {
        "error_count": len(errors),
        "errors": errors,
        "counts": {
            "skill_documents": len(skill_paths),
            "portal_documents": len(portal_paths),
            "docs_documents": 0 if docs_report is None else docs_report["coverage"]["document_count"],
            "docs_topics": 0 if docs_report is None else docs_report["coverage"]["topic_count"],
        },
        "maturity_criteria": MATURITY_CRITERIA,
        "docs_manifest": None
        if docs_report is None
        else {
            "path": relative_workspace_path(Path(docs_report["manifest_path"])),
            "error_count": docs_report["error_count"],
            "warning_count": docs_report["warning_count"],
            "coverage": docs_report["coverage"],
            "warnings": docs_report["warnings"],
        },
        "docs_human_projection": None
        if human_projection_report is None
        else {
            "paths": [
                relative_workspace_path(Path(path_str))
                if is_relative_to(Path(path_str), WORKSPACE_ROOT.resolve())
                else path_str
                for path_str in sorted(human_projection_report["missing_by_path"])
            ]
            or [
                relative_workspace_path(path.resolve())
                if is_relative_to(path.resolve(), WORKSPACE_ROOT.resolve())
                else str(path.resolve())
                for path in tuple(human_projection_paths or DEFAULT_HUMAN_DOC_PROJECTIONS)
            ],
            "error_count": human_projection_report["error_count"],
            "warning_count": len(human_projection_report["warnings"]),
        },
        "xpz_operational_audit": {
            "playbook": xpz_operational_audit["playbook"],
            "error_count": xpz_operational_audit["error_count"],
            "audited_skill_ids": xpz_operational_audit["audited_skill_ids"],
            "seed_skill_ids": xpz_operational_audit["seed_skill_ids"],
            "external_execution_skill_ids": xpz_operational_audit["external_execution_skill_ids"],
            "templates": xpz_operational_audit["templates"],
        },
        "xpz_scripts_manifest": xpz_scripts_manifest,
    }


def skill_related_ids(path: Path, relacionados: list[str]) -> list[str]:
    dependencies: list[str] = []
    for related in relacionados:
        resolved = resolve_workspace_reference(path, related)
        if resolved is None or not resolved.exists():
            continue
        if resolved.name == "SKILL.md" and is_relative_to(resolved, SKILLS_ROOT.resolve()):
            dependencies.append(resolved.parent.name)
    return dependencies


def skill_record_from_path(path: Path) -> dict[str, Any]:
    front_matter, body = parse_markdown_document(path)
    relacionados = [str(item) for item in front_matter.get("relacionados", [])]
    frameworks = [str(item) for item in front_matter.get("frameworks", [])]
    tags = [str(item) for item in front_matter.get("tags", [])]
    fontes_principais = [str(item) for item in front_matter.get("fontes_principais", [])]
    return {
        "id": str(front_matter.get("id", path.parent.name)),
        "titulo": str(front_matter.get("titulo", path.parent.name)),
        "stack_profile": str(front_matter.get("stack_profile", "generic")).lower(),
        "frameworks": frameworks,
        "tags": tags,
        "confianca": "confirmado",
        "fonte_tipo": "skill",
        "texto": body,
        "relacionados": relacionados,
        "fontes_principais": fontes_principais,
        "kb_exemplars": [],
        "tipo": "skill",
        "caminho": relative_workspace_path(path),
        "skill_type": str(front_matter.get("skill_type", "")),
        "kb_scope": str(front_matter.get("kb_scope", "")),
        "maturidade": str(front_matter.get("maturidade", "")),
        "handoff_skills": skill_related_ids(path, relacionados),
    }


def portal_record_from_path(path: Path) -> dict[str, Any]:
    front_matter, body = parse_markdown_document(path)
    return {
        "id": str(front_matter.get("id", path.stem)),
        "titulo": str(front_matter.get("titulo", path.stem)),
        "stack_profile": str(front_matter.get("stack_profile", "generic")).lower(),
        "frameworks": [str(item) for item in front_matter.get("frameworks", [])],
        "tags": [str(item) for item in front_matter.get("tags", [])],
        "confianca": str(front_matter.get("confianca_maxima", "desconhecido")),
        "fonte_tipo": "portal",
        "texto": body,
        "relacionados": [str(item) for item in front_matter.get("relacionados", [])],
        "fontes_principais": [str(item) for item in front_matter.get("fontes_principais", [])],
        "kb_exemplars": [],
        "tipo": str(front_matter.get("tipo", "capitulo")),
        "caminho": relative_workspace_path(path),
    }


def matrix_records_for_stack(requested_stack: str) -> list[dict[str, Any]]:
    try:
        from .genexus_authoring_profiles import build_confidence_matrix
    except ImportError:
        from genexus_authoring_profiles import build_confidence_matrix

    records: list[dict[str, Any]] = []
    for matrix_stack in STACK_CHOICES:
        if not should_include_record(matrix_stack, requested_stack):
            continue
        matrix = build_confidence_matrix(matrix_stack)
        records.append(
            {
                "id": f"matriz-confianca-{matrix_stack}",
                "titulo": f"Matriz de confianca {matrix_stack}",
                "stack_profile": matrix_stack,
                "frameworks": [],
                "tags": ["matriz-confianca", matrix_stack],
                "confianca": "confirmado",
                "fonte_tipo": "matrix",
                "texto": json.dumps(matrix, ensure_ascii=True, indent=2),
                "relacionados": [],
                "fontes_principais": [],
                "kb_exemplars": [],
                "tipo": "matrix",
                "caminho": "<generated>",
            }
        )
    return records


def export_workspace_catalog(stack_profile: str) -> dict[str, Any]:
    normalized_stack = normalize_stack_profile(stack_profile, allow_all=True)
    records: list[dict[str, Any]] = []
    xpz_operational_audit = audit_xpz_operational_surface()
    xpz_audit_status_by_skill = {
        record["id"]: record["audit_status"]
        for record in xpz_operational_audit["skills"]
    }

    for path in sorted(PORTAL_ROOT.rglob("*.md")):
        record = portal_record_from_path(path)
        if should_include_record(record["stack_profile"], normalized_stack):
            records.append(record)

    for path in sorted(SKILLS_ROOT.glob("*/SKILL.md")):
        record = skill_record_from_path(path)
        if record["id"] in xpz_audit_status_by_skill:
            record["xpz_audit_status"] = xpz_audit_status_by_skill[record["id"]]
        if should_include_record(record["stack_profile"], normalized_stack):
            records.append(record)

    records.extend(matrix_records_for_stack(normalized_stack))

    maturity_counts = {level: 0 for level in SKILL_ALLOWED_MATURITY}
    for record in records:
        if record["fonte_tipo"] == "skill" and record["maturidade"] in maturity_counts:
            maturity_counts[record["maturidade"]] += 1

    return {
        "stack_profile": normalized_stack,
        "record_count": len(records),
        "records": records,
        "counts": {
            "portal": sum(1 for record in records if record["fonte_tipo"] == "portal"),
            "skill": sum(1 for record in records if record["fonte_tipo"] == "skill"),
            "matrix": sum(1 for record in records if record["fonte_tipo"] == "matrix"),
        },
        "maturity_counts": maturity_counts,
        "maturity_criteria": MATURITY_CRITERIA,
        "xpz_operational_audit": {
            "playbook": xpz_operational_audit["playbook"],
            "error_count": xpz_operational_audit["error_count"],
            "audited_skill_ids": xpz_operational_audit["audited_skill_ids"],
            "seed_skill_ids": xpz_operational_audit["seed_skill_ids"],
            "external_execution_skill_ids": xpz_operational_audit["external_execution_skill_ids"],
        },
    }


def render_validation_text(payload: dict[str, Any]) -> str:
    lines = [
        "Validacao do workspace:",
        f"- Skills: {payload['counts']['skill_documents']}",
        f"- Portal: {payload['counts']['portal_documents']}",
        f"- Docs: {payload['counts'].get('docs_documents', 0)}",
        f"- Topics: {payload['counts'].get('docs_topics', 0)}",
        f"- Errors: {payload['error_count']}",
    ]
    docs_manifest = payload.get("docs_manifest")
    if docs_manifest:
        lines.append(f"- Docs manifest: {docs_manifest['path']}")
        lines.append(f"- Docs warnings: {docs_manifest['warning_count']}")
    xpz_operational_audit = payload.get("xpz_operational_audit")
    if xpz_operational_audit:
        lines.append(f"- XPZ audit errors: {xpz_operational_audit['error_count']}")
        lines.append(f"- XPZ audited skills: {len(xpz_operational_audit['audited_skill_ids'])}")
    xpz_scripts_manifest = payload.get("xpz_scripts_manifest")
    if xpz_scripts_manifest:
        lines.append(f"- XPZ scripts: {xpz_scripts_manifest['script_count']}")
        lines.append(f"- XPZ script manifest errors: {xpz_scripts_manifest['error_count']}")
    if payload["errors"]:
        lines.append("")
        lines.append("Erros:")
        for error in payload["errors"]:
            lines.append(f"- {error['path']}: {error['message']}")
    return "\n".join(lines)


def render_workspace_catalog_markdown(payload: dict[str, Any]) -> str:
    lines = [
        f"# Catalogo do workspace: {payload['stack_profile']}",
        "",
        f"- Registros: `{payload['record_count']}`",
        f"- Portal: `{payload['counts']['portal']}`",
        f"- Skills: `{payload['counts']['skill']}`",
        f"- Matrizes: `{payload['counts']['matrix']}`",
        "",
        "## Maturidade das skills",
        "",
    ]

    for level, description in payload["maturity_criteria"].items():
        lines.append(f"- `{level}`: {description} (`{payload['maturity_counts'].get(level, 0)}` skills)")

    for stack in ("generic", "k2b", "wwp"):
        stack_records = [record for record in payload["records"] if record["stack_profile"] == stack]
        if not stack_records:
            continue
        lines.extend(["", f"## Stack `{stack}`", ""])
        for record in stack_records:
            lines.append(f"- `{record['fonte_tipo']}` | `{record['id']}` | {record['titulo']}")
            if record["fonte_tipo"] == "skill" and record["handoff_skills"]:
                lines.append(f"Handoff: {', '.join(record['handoff_skills'])}")

    return "\n".join(lines) + "\n"


def validate_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate workspace contracts for skills, portal pages, cross references, and the canonical official-docs manifest.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = parser.parse_args(argv)

    payload = validate_workspace_contracts()
    if args.json:
        print(json.dumps(payload, ensure_ascii=True, indent=2))
    else:
        print(render_validation_text(payload))
    return 0 if payload["error_count"] == 0 else 1


def catalog_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Export a normalized catalog of portal pages, skills, and confidence matrices.")
    parser.add_argument("--stack", default="all", choices=(*STACK_CHOICES, "all"), help="Filter catalog by stack profile.")
    parser.add_argument("--json", action="store_true", help="Emit JSON output.")
    parser.add_argument("--out", type=Path, help="Write the rendered output to a workspace path.")
    args = parser.parse_args(argv)

    payload = export_workspace_catalog(args.stack)
    rendered = json.dumps(payload, ensure_ascii=True, indent=2) if args.json else render_workspace_catalog_markdown(payload)
    if args.out:
        write_text_file(validate_workspace_output_path(args.out), rendered)
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(validate_main())
