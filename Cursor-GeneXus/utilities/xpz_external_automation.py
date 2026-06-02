#!/usr/bin/env python3
"""Plan and run gated external XPZ/GeneXus automation."""

from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import subprocess
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

try:
    from .workspace_contracts import validate_workspace_output_path, write_text_file
except ImportError:
    from workspace_contracts import validate_workspace_output_path, write_text_file


APPROVAL_TOKEN = "I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION"
MSBUILD_OPERATIONS = {
    "probe",
    "open",
    "kb-property",
    "import-preview",
    "import",
    "export",
    "specify-generate",
    "build-all",
    "consistency",
    "watch-log",
}
XPZ_OPERATIONS = {"import", "import-preview", "export"}
BACKUP_REQUIRED_OPERATIONS = {"import", "build-all"}
POST_IMPORT_BUILD_OPERATIONS = {"build-all", "specify-generate"}
WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
TEMP_ROOT = WORKSPACE_ROOT / "artifacts" / "temporary"
MSBUILD_EXIT_CODES_CATALOG = WORKSPACE_ROOT / "documentation" / "references" / "msbuild-exit-codes.catalog.json"
PROGRAM_FILES_X86 = Path(r"C:\Program Files (x86)")
KNOWN_GENEXUS_DIRS = (
    Path(r"C:\Program Files (x86)\GeneXus\GeneXus18"),
    Path(r"C:\GeneXus\GeneXus18"),
)
KNOWN_MSBUILD_PATHS = (
    Path(r"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\MSBuild\Current\Bin\MSBuild.exe"),
    Path(r"C:\Program Files (x86)\Microsoft Visual Studio\2022\BuildTools\MSBuild\Current\Bin\amd64\MSBuild.exe"),
    Path(r"C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\MSBuild\Current\Bin\MSBuild.exe"),
    Path(r"C:\Program Files (x86)\Microsoft Visual Studio\2019\BuildTools\MSBuild\Current\Bin\amd64\MSBuild.exe"),
)
Runner = Callable[[list[str], int], subprocess.CompletedProcess[str]]


def normalize_plan_path(path: Path | str | None) -> str:
    if path is None:
        return ""
    return str(path).replace("\\", "/")


def normalize_item_list(values: list[str] | tuple[str, ...] | None) -> list[str]:
    if not values:
        return []
    return [value.strip() for value in values if str(value).strip()]


def semicolon_join(values: list[str]) -> str:
    return ";".join(values)


def requested_context_payload(
    *,
    object_list: list[str] | tuple[str, ...] | None = None,
    include_items: list[str] | tuple[str, ...] | None = None,
    exclude_items: list[str] | tuple[str, ...] | None = None,
    index_path: Path | None = None,
    parallel_kb_root: Path | None = None,
) -> dict[str, Any]:
    return {
        "ObjectList": normalize_item_list(object_list),
        "IncludeItems": normalize_item_list(include_items),
        "ExcludeItems": normalize_item_list(exclude_items),
        "IndexPath": normalize_plan_path(index_path),
        "ParallelKbRoot": normalize_plan_path(parallel_kb_root),
    }


def add_requested_context_command_parts(command_parts: list[str], context: dict[str, Any]) -> None:
    if context["ObjectList"]:
        command_parts.append(f"/property:ObjectList={semicolon_join(context['ObjectList'])}")
    if context["IncludeItems"]:
        command_parts.append(f"/property:IncludeItems={semicolon_join(context['IncludeItems'])}")
    if context["ExcludeItems"]:
        command_parts.append(f"/property:ExcludeItems={semicolon_join(context['ExcludeItems'])}")
    if context["IndexPath"]:
        command_parts.append(f"/property:IndexPath={context['IndexPath']}")
    if context["ParallelKbRoot"]:
        command_parts.append(f"/property:ParallelKbRoot={context['ParallelKbRoot']}")


def import_items_for_context(context: dict[str, Any]) -> list[str]:
    return context["IncludeItems"] or context["ObjectList"]


def validate_delta_only_msbuild_context(operation: str, context: dict[str, Any]) -> None:
    if operation == "export" and not context["ObjectList"]:
        raise ValueError("Delta-only export requires explicit ObjectList; broad ExportAll is not allowed.")
    if operation in {"import", "import-preview"} and not import_items_for_context(context):
        raise ValueError("Delta-only import requires explicit IncludeItems or ObjectList inventory.")


def permission_card(card_id: str, *, confirmed: bool = False) -> dict[str, Any]:
    catalog = {
        "confirm-automatic-import": {
            "operation": "import",
            "prompt_pt": "Pergunta obrigatoria: o usuario deseja executar import automatico agora?",
            "required_flag": "--confirm-automatic-import",
            "guardrail": "permissao de import automatico nao autoriza build",
        },
        "confirm-post-import-build": {
            "operation": "post-import-build",
            "prompt_pt": "Pergunta obrigatoria: o usuario deseja buildar apos import concluido?",
            "required_flag": "--confirm-post-import-build",
            "guardrail": "permissao de build pos-import e separada da permissao de import",
        },
    }
    card = dict(catalog[card_id])
    card.update(
        {
            "id": card_id,
            "default_response": "deny",
            "confirmed": bool(confirmed),
            "never_infer_from_context": True,
        }
    )
    return card


def permission_cards_for_operation(
    operation: str,
    *,
    confirm_automatic_import: bool = False,
    confirm_post_import_build: bool = False,
) -> list[dict[str, Any]]:
    cards: list[dict[str, Any]] = []
    if operation == "import":
        cards.append(permission_card("confirm-automatic-import", confirmed=confirm_automatic_import))
    if operation in POST_IMPORT_BUILD_OPERATIONS:
        cards.append(permission_card("confirm-post-import-build", confirmed=confirm_post_import_build))
    return cards


def validate_after_import_log(after_import_log: Path) -> dict[str, Any]:
    try:
        payload = json.loads(after_import_log.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValueError(f"After-import log not found: {after_import_log}") from exc
    except json.JSONDecodeError as exc:
        raise ValueError(f"After-import log is not valid JSON: {after_import_log}") from exc
    if payload.get("operation") != "import" or payload.get("will_execute") is not True or payload.get("status") != "completed":
        raise ValueError("Post-import build requires a completed real import log.")
    return payload


def validate_explicit_permission_gates(
    *,
    operation: str,
    confirm_automatic_import: bool,
    confirm_post_import_build: bool,
    after_import_log: Path | None,
    external_import_confirmed: bool,
) -> dict[str, Any]:
    evidence: dict[str, Any] = {
        "external_import_confirmed": bool(external_import_confirmed),
        "after_import_log": normalize_plan_path(after_import_log),
        "after_import_log_valid": False,
    }
    if operation == "import" and not confirm_automatic_import:
        raise ValueError("Real automatic import requires explicit --confirm-automatic-import.")
    if operation in POST_IMPORT_BUILD_OPERATIONS:
        if not confirm_post_import_build:
            raise ValueError("Real post-import build requires explicit --confirm-post-import-build.")
        if after_import_log is None and not external_import_confirmed:
            raise ValueError("Post-import build requires completed import evidence via --after-import-log or --external-import-confirmed.")
        if after_import_log is not None:
            validate_after_import_log(after_import_log)
            evidence["after_import_log_valid"] = True
    return evidence


def load_msbuild_exit_codes_catalog(catalog_path: Path | None = None) -> dict[str, Any]:
    path = (catalog_path or MSBUILD_EXIT_CODES_CATALOG).resolve()
    return json.loads(path.read_text(encoding="utf-8-sig"))


def classify_msbuild_exit_code(exit_code: int, catalog_path: Path | None = None) -> dict[str, Any]:
    catalog = load_msbuild_exit_codes_catalog(catalog_path)
    for record in catalog.get("codes", []):
        if isinstance(record, dict) and record.get("exit") == exit_code:
            result = dict(record)
            result["catalog_path"] = normalize_plan_path(catalog_path or MSBUILD_EXIT_CODES_CATALOG)
            return result
    return {
        "exit": exit_code,
        "category": "desconhecido",
        "summary": "Exit code not found in curated MSBuild catalog.",
        "wrappers": [],
        "catalog_path": normalize_plan_path(catalog_path or MSBUILD_EXIT_CODES_CATALOG),
    }


def is_relative_to(path: Path, candidate_parent: Path) -> bool:
    try:
        path.relative_to(candidate_parent)
        return True
    except ValueError:
        return False


def approval_payload(approval_token: str | None) -> dict[str, Any]:
    approved = approval_token == APPROVAL_TOKEN
    return {
        "approved": approved,
        "required_token": APPROVAL_TOKEN,
        "provided": bool(approval_token),
    }


def normalized_operation(operation: str) -> str:
    candidate = operation.strip().lower()
    if candidate not in MSBUILD_OPERATIONS:
        allowed = ", ".join(sorted(MSBUILD_OPERATIONS))
        raise ValueError(f"Unsupported MSBuild operation '{operation}'. Expected one of: {allowed}.")
    return candidate


def load_persistent_path() -> str:
    pieces = [os.environ.get("PATH", "")]
    if os.name == "nt":
        for scope in ("User", "Machine"):
            try:
                import winreg

                hive = winreg.HKEY_CURRENT_USER if scope == "User" else winreg.HKEY_LOCAL_MACHINE
                key_path = "Environment" if scope == "User" else r"SYSTEM\CurrentControlSet\Control\Session Manager\Environment"
                with winreg.OpenKey(hive, key_path) as key:
                    value, _ = winreg.QueryValueEx(key, "Path")
                    pieces.append(str(value))
            except OSError:
                continue
    return os.pathsep.join(piece for piece in pieces if piece)


def resolve_msbuild_path(explicit_path: Path | None, *, require_existing: bool) -> Path | None:
    candidates: list[Path] = []
    if explicit_path is not None:
        candidates.append(explicit_path)
    found = shutil.which("MSBuild.exe", path=load_persistent_path())
    if found:
        candidates.append(Path(found))
    candidates.extend(KNOWN_MSBUILD_PATHS)
    for candidate in candidates:
        resolved = candidate.expanduser().resolve(strict=False)
        if resolved.exists():
            return resolved
    if require_existing:
        raise ValueError("MSBuild.exe was not found; pass --msbuild-path explicitly or add it to PATH.")
    return explicit_path


def resolve_genexus_dir(explicit_dir: Path | None, *, require_existing: bool) -> Path | None:
    candidates: list[Path] = []
    if explicit_dir is not None:
        candidates.append(explicit_dir)
    candidates.extend(KNOWN_GENEXUS_DIRS)
    for candidate in candidates:
        resolved = candidate.expanduser().resolve(strict=False)
        if resolved.exists() and resolved.is_dir():
            return resolved
    if require_existing:
        raise ValueError("GeneXus directory was not found; pass --geneXus-dir explicitly.")
    return explicit_dir


def ensure_log_path_allowed(log_path: Path) -> Path:
    resolved = log_path.expanduser().resolve(strict=False)
    if is_relative_to(resolved, WORKSPACE_ROOT.resolve()) and not is_relative_to(resolved, TEMP_ROOT.resolve()):
        raise ValueError("LogPath inside the workspace must stay under artifacts/temporary.")
    resolved.parent.mkdir(parents=True, exist_ok=True)
    return resolved


def ensure_working_directory(path: Path) -> Path:
    resolved = path.expanduser().resolve(strict=False)
    if is_relative_to(resolved, PROGRAM_FILES_X86.resolve(strict=False)):
        raise ValueError("WorkingDirectory must not be under Program Files (x86).")
    resolved.mkdir(parents=True, exist_ok=True)
    return resolved


def operation_target(operation: str) -> str:
    return {
        "probe": "Probe",
        "open": "OpenKb",
        "kb-property": "GetKbProperty",
        "import-preview": "ImportPreview",
        "import": "ImportXpz",
        "export": "ExportXpz",
        "specify-generate": "SpecifyGenerate",
        "build-all": "BuildAll",
        "consistency": "CheckKnowledgeBase",
        "watch-log": "WatchLog",
    }[operation]


def xml_escape(value: Path | str | bool | None) -> str:
    if value is None:
        return ""
    if isinstance(value, bool):
        return "true" if value else "false"
    return html.escape(str(value), quote=True)


def msbuild_operation_body(operation: str, *, fix: bool, allow_reorg: bool) -> str:
    open_kb = """    <OpenKnowledgeBase Directory="$(KBPath)" CaptureOutput="true">
      <Output TaskParameter="TaskOutput" PropertyName="OpenOutput" />
    </OpenKnowledgeBase>
    <SetActiveVersion Condition="'$(KBVersion)' != ''" VersionName="$(KBVersion)" />
    <SetActiveEnvironment Condition="'$(KBEnvironment)' != ''" EnvironmentName="$(KBEnvironment)" />
    <GetActiveVersion CaptureOutput="true">
      <Output TaskParameter="TaskOutput" PropertyName="ActiveVersionOutput" />
    </GetActiveVersion>
    <GetActiveEnvironment CaptureOutput="true">
      <Output TaskParameter="TaskOutput" PropertyName="ActiveEnvironmentOutput" />
    </GetActiveEnvironment>"""
    close_and_trace = """    <Message Text="__OPEN_OUTPUT__=$(OpenOutput)" Importance="High" />
    <Message Text="__ACTIVE_VERSION__=$(ActiveVersionOutput)" Importance="High" />
    <Message Text="__ACTIVE_ENVIRONMENT__=$(ActiveEnvironmentOutput)" Importance="High" />
    <CloseKnowledgeBase />"""
    if operation == "probe":
        return """    <Message Text="__CURSOR_GENEXUS_PROBE__=true" Importance="High" />"""
    if operation == "watch-log":
        return """    <Message Text="__CURSOR_GENEXUS_WATCH_LOG__=$(LogPath)" Importance="High" />"""
    if operation == "open":
        return f"{open_kb}\n{close_and_trace}"
    if operation == "kb-property":
        return f"""{open_kb}
    <GetKnowledgeBaseProperty Name="$(PropertyName)">
      <Output TaskParameter="Value" PropertyName="PropertyValue" />
    </GetKnowledgeBaseProperty>
    <Message Text="__PROP_VALUE__=$(PropertyValue)" Importance="High" />
{close_and_trace}"""
    if operation == "import-preview":
        return f"""{open_kb}
    <Import File="$(XpzPath)" PreviewMode="true" AutomaticBackup="false" ImportType="DifferentObject" LanguageTranslations="Keep" RedefineExternalPrograms="false" ImportKBInformation="false" IncludeItems="$(IncludeItems)" ExcludeItems="$(ExcludeItems)">
      <Output TaskParameter="ImportedItems" ItemName="ImportedItem" />
    </Import>
    <Message Text="__IMPORT_PREVIEW_DONE__=true" Importance="High" />
    <Message Text="__IMPORTED_ITEM__=%(ImportedItem.Identity)" Importance="High" Condition="'@(ImportedItem)' != ''" />
{close_and_trace}"""
    if operation == "import":
        return f"""{open_kb}
    <Import File="$(XpzPath)" PreviewMode="false" AutomaticBackup="false" ImportType="DifferentObject" LanguageTranslations="Keep" RedefineExternalPrograms="false" ImportKBInformation="false" IncludeItems="$(IncludeItems)" ExcludeItems="$(ExcludeItems)">
      <Output TaskParameter="ImportedItems" ItemName="ImportedItem" />
    </Import>
    <Message Text="__IMPORT_DONE__=true" Importance="High" />
    <Message Text="__IMPORTED_ITEM__=%(ImportedItem.Identity)" Importance="High" Condition="'@(ImportedItem)' != ''" />
{close_and_trace}"""
    if operation == "export":
        return f"""{open_kb}
    <Export File="$(XpzPath)" Objects="$(ObjectList)" DependencyType="ReferencesTo" ReferenceType="Minimal" ExportKBInfo="false" />
    <Message Text="__EXPORT_DONE__=true" Importance="High" />
{close_and_trace}"""
    if operation == "specify-generate":
        return f"""{open_kb}
    <SpecifyAll ForceRebuild="false" DetailedNavigation="false" CaptureOutput="true">
      <Output TaskParameter="TaskOutput" PropertyName="SpecifyOutput" />
    </SpecifyAll>
    <Message Text="__SPECIFY_DONE__=true" Importance="High" />
    <GenerateOnly CaptureOutput="true">
      <Output TaskParameter="TaskOutput" PropertyName="GenerateOutput" />
    </GenerateOnly>
    <Message Text="__GENERATE_DONE__=true" Importance="High" />
{close_and_trace}"""
    if operation == "build-all":
        fail_if_reorg = not allow_reorg
        return f"""{open_kb}
    <BuildAll ForceRebuild="false" CompileMains="false" DetailedNavigation="false" FailIfReorg="{xml_escape(fail_if_reorg)}" DoNotExecuteReorg="false" CaptureOutput="true">
      <Output TaskParameter="TaskOutput" PropertyName="BuildOutput" />
    </BuildAll>
    <Message Text="__BUILDALL_DONE__=true" Importance="High" />
{close_and_trace}"""
    if operation == "consistency":
        return f"""{open_kb}
    <CheckKnowledgeBase Fix="{xml_escape(fix)}" />
    <Message Text="__CONSISTENCY_DONE__=true" Importance="High" />
{close_and_trace}"""
    raise ValueError(f"Unsupported MSBuild operation body: {operation}")


def build_msbuild_project_text(
    *,
    operation: str,
    kb_path: Path,
    geneXus_dir: Path | None,
    xpz_path: Path | None,
    fix: bool,
    allow_reorg: bool,
    property_name: str,
    log_path: Path | None = None,
    object_list: list[str] | tuple[str, ...] | None = None,
    include_items: list[str] | tuple[str, ...] | None = None,
    exclude_items: list[str] | tuple[str, ...] | None = None,
    index_path: Path | None = None,
    parallel_kb_root: Path | None = None,
) -> str:
    targets_path = ""
    if geneXus_dir is not None:
        candidate = geneXus_dir / "Genexus.Tasks.targets"
        if candidate.exists():
            targets_path = str(candidate)
    import_line = f'  <Import Project="{xml_escape(targets_path)}" />' if targets_path else "  <!-- Genexus.Tasks.targets not resolved in this generated dry-run-compatible project. -->"
    properties = {
        "KBPath": xml_escape(kb_path),
        "XpzPath": "" if xpz_path is None else xml_escape(xpz_path),
        "Operation": operation,
        "Fix": xml_escape(fix),
        "AllowReorg": xml_escape(allow_reorg),
        "PropertyName": xml_escape(property_name),
        "LogPath": "" if log_path is None else xml_escape(log_path),
        "ObjectList": xml_escape(semicolon_join(normalize_item_list(object_list))),
        "IncludeItems": xml_escape(semicolon_join(normalize_item_list(include_items) or normalize_item_list(object_list))),
        "ExcludeItems": xml_escape(semicolon_join(normalize_item_list(exclude_items))),
        "IndexPath": "" if index_path is None else xml_escape(index_path),
        "ParallelKbRoot": "" if parallel_kb_root is None else xml_escape(parallel_kb_root),
        "KBVersion": "",
        "KBEnvironment": "",
    }
    property_lines = "\n".join(f"    <{key}>{value}</{key}>" for key, value in properties.items())
    target = operation_target(operation)
    operation_body = msbuild_operation_body(operation, fix=fix, allow_reorg=allow_reorg)
    return f"""<?xml version="1.0" encoding="utf-8"?>
<Project DefaultTargets="Run" xmlns="http://schemas.microsoft.com/developer/msbuild/2003">
{import_line}
  <PropertyGroup>
{property_lines}
  </PropertyGroup>
  <Target Name="Run">
    <Message Text="__CURSOR_GENEXUS_OPERATION__=$(Operation)" Importance="High" />
    <Message Text="__CURSOR_GENEXUS_TARGET__={target}" Importance="High" />
{operation_body}
    <OnError ExecuteTargets="CloseOnError" />
  </Target>
  <Target Name="CloseOnError">
    <CloseKnowledgeBase ContinueOnError="WarnAndContinue" />
  </Target>
</Project>
"""


def default_runner(command: list[str], timeout_seconds: int) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False,
        timeout=timeout_seconds,
    )


def build_command_preview(msbuild_path: Path | None, project_path: Path, operation: str) -> list[str]:
    command = str(msbuild_path) if msbuild_path is not None else "MSBuild.exe"
    return [command, str(project_path), "/target:Run", "/nologo", "/verbosity:minimal", "/nodeReuse:false", f"/property:CursorGeneXusOperation={operation}"]


def build_msbuild_run(
    *,
    operation: str,
    kb_path: Path,
    working_directory: Path,
    log_path: Path,
    xpz_path: Path | None = None,
    genexus_dir: Path | None = None,
    msbuild_path: Path | None = None,
    object_list: list[str] | tuple[str, ...] | None = None,
    include_items: list[str] | tuple[str, ...] | None = None,
    exclude_items: list[str] | tuple[str, ...] | None = None,
    index_path: Path | None = None,
    parallel_kb_root: Path | None = None,
    execute: bool = False,
    approval_token: str | None = None,
    backup_confirmed: bool = False,
    confirm_automatic_import: bool = False,
    confirm_post_import_build: bool = False,
    after_import_log: Path | None = None,
    external_import_confirmed: bool = False,
    fix: bool = False,
    allow_reorg: bool = False,
    confirm_reorg: bool = False,
    property_name: str = "Name",
    timeout_seconds: int = 1800,
    runner: Runner = default_runner,
) -> dict[str, Any]:
    operation = normalized_operation(operation)
    approval = approval_payload(approval_token)
    dry_run = not execute
    project_path = working_directory / f"cursor-genexus-{operation}.msbuild"
    resolved_msbuild = resolve_msbuild_path(msbuild_path, require_existing=execute)
    resolved_genexus = resolve_genexus_dir(genexus_dir, require_existing=execute)
    command_preview = build_command_preview(resolved_msbuild, project_path, operation)
    requested_context = requested_context_payload(
        object_list=object_list,
        include_items=include_items,
        exclude_items=exclude_items,
        index_path=index_path,
        parallel_kb_root=parallel_kb_root,
    )
    validate_delta_only_msbuild_context(operation, requested_context)
    add_requested_context_command_parts(command_preview, requested_context)
    permission_cards = permission_cards_for_operation(
        operation,
        confirm_automatic_import=confirm_automatic_import,
        confirm_post_import_build=confirm_post_import_build,
    )
    payload: dict[str, Any] = {
        "kind": "msbuild-run",
        "operation": operation,
        "execution_model": "gated_real_execution",
        "execution_mode": "dry-run" if dry_run else "pending",
        "will_execute": False,
        "approval": approval,
        "kb_path": normalize_plan_path(kb_path),
        "xpz_path": normalize_plan_path(xpz_path),
        "working_directory": normalize_plan_path(working_directory),
        "log_path": normalize_plan_path(log_path),
        "geneXus_dir": normalize_plan_path(resolved_genexus),
        "msbuild_path": normalize_plan_path(resolved_msbuild),
        "command_preview": command_preview,
        "requested_context": requested_context,
        "timeout_seconds": timeout_seconds,
        "backup_confirmed": backup_confirmed,
        "permission_cards": permission_cards,
        "import_evidence": {
            "external_import_confirmed": bool(external_import_confirmed),
            "after_import_log": normalize_plan_path(after_import_log),
            "after_import_log_valid": False,
        },
        "fix": fix,
        "allow_reorg": allow_reorg,
        "confirm_reorg": confirm_reorg,
        "property_name": property_name,
    }

    if dry_run:
        resolved_working_directory = ensure_working_directory(working_directory)
        resolved_log_path = ensure_log_path_allowed(log_path)
        payload["status"] = "dry-run"
        payload["blocked_reason"] = "Pass --execute with approval token and required gates to run GeneXus/MSBuild."
        payload["working_directory"] = normalize_plan_path(resolved_working_directory)
        payload["log_path"] = normalize_plan_path(resolved_log_path)
        resolved_log_path.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
        return payload

    if not approval["approved"]:
        raise ValueError("Real GeneXus/MSBuild execution requires the approval token.")
    payload["import_evidence"] = validate_explicit_permission_gates(
        operation=operation,
        confirm_automatic_import=confirm_automatic_import,
        confirm_post_import_build=confirm_post_import_build,
        after_import_log=after_import_log,
        external_import_confirmed=external_import_confirmed,
    )
    if operation in XPZ_OPERATIONS and xpz_path is None:
        raise ValueError(f"Operation '{operation}' requires an explicit XPZ path.")
    if operation in {"import", "import-preview"} and xpz_path is not None and not xpz_path.exists():
        raise ValueError(f"XPZ path not found: {xpz_path}")
    if operation in BACKUP_REQUIRED_OPERATIONS and not backup_confirmed:
        raise ValueError(f"Operation '{operation}' requires explicit backup confirmation.")
    if operation == "consistency" and fix and not backup_confirmed:
        raise ValueError("Consistency fix requires explicit backup confirmation.")
    if operation == "build-all" and allow_reorg and not confirm_reorg:
        raise ValueError("BuildAll reorg requires explicit reorg confirmation.")
    if not kb_path.exists():
        raise ValueError(f"KB path not found: {kb_path}")
    if operation == "kb-property" and not property_name.strip():
        raise ValueError("Operation 'kb-property' requires a non-empty property name.")
    if resolved_genexus is None or not (resolved_genexus / "Genexus.Tasks.targets").exists():
        raise ValueError("Genexus.Tasks.targets was not found; pass --geneXus-dir pointing to a valid GeneXus installation.")

    resolved_working_directory = ensure_working_directory(working_directory)
    resolved_log_path = ensure_log_path_allowed(log_path)
    project_path = resolved_working_directory / f"cursor-genexus-{operation}.msbuild"
    project_text = build_msbuild_project_text(
        operation=operation,
        kb_path=kb_path.expanduser().resolve(strict=False),
        geneXus_dir=resolved_genexus,
        xpz_path=xpz_path.expanduser().resolve(strict=False) if xpz_path else None,
        fix=fix,
        allow_reorg=allow_reorg,
        property_name=property_name,
        log_path=resolved_log_path,
        object_list=object_list,
        include_items=include_items,
        exclude_items=exclude_items,
        index_path=index_path,
        parallel_kb_root=parallel_kb_root,
    )
    project_path.write_text(project_text, encoding="utf-8", newline="\n")
    command = build_command_preview(resolved_msbuild, project_path, operation)
    add_requested_context_command_parts(command, requested_context)
    completed = runner(command, timeout_seconds)

    payload.update(
        {
            "execution_mode": "executed",
            "will_execute": True,
            "status": "completed" if completed.returncode == 0 else "failed",
            "exit_code": completed.returncode,
            "stdout": completed.stdout,
            "stderr": completed.stderr,
            "generated_project_path": normalize_plan_path(project_path),
            "command_preview": command,
            "executed_at": datetime.now(timezone.utc).isoformat(),
        }
    )
    if operation == "import" and completed.returncode == 0:
        payload["next_permission_card"] = permission_card("confirm-post-import-build")
    resolved_log_path.write_text(json.dumps(payload, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    return payload


def build_msbuild_plan(
    *,
    operation: str,
    kb_path: Path,
    xpz_path: Path | None = None,
    msbuild_path: Path | None = None,
    log_path: Path,
    approval_token: str | None = None,
    confirm_automatic_import: bool = False,
    confirm_post_import_build: bool = False,
    after_import_log: Path | None = None,
    external_import_confirmed: bool = False,
    object_list: list[str] | tuple[str, ...] | None = None,
    include_items: list[str] | tuple[str, ...] | None = None,
    exclude_items: list[str] | tuple[str, ...] | None = None,
    index_path: Path | None = None,
    parallel_kb_root: Path | None = None,
) -> dict[str, Any]:
    operation = normalized_operation(operation)
    if operation in {"import", "export", "import-preview"} and xpz_path is None:
        raise ValueError(f"MSBuild {operation} plan requires an explicit XPZ path.")

    approval = approval_payload(approval_token)
    status = "external-execution-plan-ready" if approval["approved"] else "blocked-pending-explicit-approval"
    command_parts = [
        normalize_plan_path(msbuild_path) if msbuild_path is not None else "MSBuild.exe",
        f"/target:{operation}",
        f"/property:KnowledgeBase={normalize_plan_path(kb_path)}",
        f"/property:LogPath={normalize_plan_path(log_path)}",
    ]
    if xpz_path is not None:
        command_parts.append(f"/property:XpzPath={normalize_plan_path(xpz_path)}")
    requested_context = requested_context_payload(
        object_list=object_list,
        include_items=include_items,
        exclude_items=exclude_items,
        index_path=index_path,
        parallel_kb_root=parallel_kb_root,
    )
    validate_delta_only_msbuild_context(operation, requested_context)
    add_requested_context_command_parts(command_parts, requested_context)
    permission_cards = permission_cards_for_operation(
        operation,
        confirm_automatic_import=confirm_automatic_import,
        confirm_post_import_build=confirm_post_import_build,
    )

    return {
        "kind": "msbuild-import-export",
        "operation": operation,
        "status": status,
        "external_execution_required": True,
        "will_execute": False,
        "approval": approval,
        "kb_path": normalize_plan_path(kb_path),
        "xpz_path": normalize_plan_path(xpz_path),
        "msbuild_path": normalize_plan_path(msbuild_path),
        "log_path": normalize_plan_path(log_path),
        "command_preview": command_parts,
        "requested_context": requested_context,
        "permission_cards": permission_cards,
        "import_evidence": {
            "external_import_confirmed": bool(external_import_confirmed),
            "after_import_log": normalize_plan_path(after_import_log),
            "after_import_log_valid": False,
        },
        "handoff": "Execute manually or through gated msbuild-run in a reviewed GeneXus real environment only after backup, approval, logs, import/specification/build checks, and workspace gates.",
    }


def build_daemon_plan(
    *,
    task_name: str,
    watch_folder: Path,
    script_path: Path,
    log_path: Path,
    interval_minutes: int,
    approval_token: str | None = None,
) -> dict[str, Any]:
    if not task_name.strip():
        raise ValueError("Daemon plan requires a non-empty task name.")
    if interval_minutes < 1:
        raise ValueError("Daemon interval must be at least 1 minute.")

    approval = approval_payload(approval_token)
    status = "external-registration-plan-ready" if approval["approved"] else "blocked-pending-explicit-approval"
    return {
        "kind": "xpz-daemon",
        "task_name": task_name,
        "status": status,
        "external_execution_required": True,
        "will_register_task": False,
        "approval": approval,
        "permission_cards": [],
        "watch_folder": normalize_plan_path(watch_folder),
        "script_path": normalize_plan_path(script_path),
        "log_path": normalize_plan_path(log_path),
        "interval_minutes": interval_minutes,
        "command_preview": [
            "Register-ScheduledTask",
            f"-TaskName {task_name}",
            f"-Trigger every {interval_minutes} minutes",
            f"-Action powershell -File {normalize_plan_path(script_path)}",
        ],
        "handoff": "Register in Task Scheduler only after manual sync succeeds, gates pass, rollback is documented, and the user explicitly approves external registration.",
    }


def emit_plan(plan: dict[str, Any], out_path: Path | None) -> None:
    rendered = json.dumps(plan, ensure_ascii=True, indent=2)
    if out_path is None:
        print(rendered)
        return
    write_text_file(validate_workspace_output_path(out_path), rendered + "\n")


def add_msbuild_common_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument("--operation", required=True, choices=sorted(MSBUILD_OPERATIONS))
    parser.add_argument("--kb-path", required=True, type=Path)
    parser.add_argument("--xpz-path", type=Path)
    parser.add_argument("--msbuild-path", type=Path)
    parser.add_argument("--geneXus-dir", "--genexus-dir", dest="geneXus_dir", type=Path)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument("--approval-token")
    parser.add_argument("--property-name", default="Name")
    parser.add_argument("--object-list", action="append", default=[])
    parser.add_argument("--include-item", dest="include_items", action="append", default=[])
    parser.add_argument("--exclude-item", dest="exclude_items", action="append", default=[])
    parser.add_argument("--index-path", type=Path)
    parser.add_argument("--parallel-kb-root", type=Path)
    parser.add_argument("--confirm-automatic-import", action="store_true")
    parser.add_argument("--confirm-post-import-build", action="store_true")
    parser.add_argument("--after-import-log", type=Path)
    parser.add_argument("--external-import-confirmed", action="store_true")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate or execute gated XPZ external automation plans.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    msbuild = subparsers.add_parser("msbuild-plan", help="Generate a reviewed MSBuild/headless import-export plan.")
    add_msbuild_common_arguments(msbuild)
    msbuild.add_argument("--out", type=Path)

    run = subparsers.add_parser("msbuild-run", help="Dry-run or execute a gated MSBuild/GeneXus operation.")
    add_msbuild_common_arguments(run)
    run.add_argument("--working-directory", required=True, type=Path)
    run.add_argument("--execute", action="store_true")
    run.add_argument("--backup-confirmed", action="store_true")
    run.add_argument("--fix", action="store_true")
    run.add_argument("--allow-reorg", action="store_true")
    run.add_argument("--confirm-reorg", action="store_true")
    run.add_argument("--timeout-seconds", type=int, default=1800)
    run.add_argument("--out", type=Path)

    daemon = subparsers.add_parser("daemon-plan", help="Generate a reviewed local scheduler plan without registering it.")
    daemon.add_argument("--task-name", required=True)
    daemon.add_argument("--watch-folder", required=True, type=Path)
    daemon.add_argument("--script-path", required=True, type=Path)
    daemon.add_argument("--log-path", required=True, type=Path)
    daemon.add_argument("--interval-minutes", required=True, type=int)
    daemon.add_argument("--approval-token")
    daemon.add_argument("--out", type=Path)
    return parser


def plan_main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "msbuild-plan":
        plan = build_msbuild_plan(
            operation=args.operation,
            kb_path=args.kb_path,
            xpz_path=args.xpz_path,
            msbuild_path=args.msbuild_path,
            log_path=args.log_path,
            approval_token=args.approval_token,
            confirm_automatic_import=args.confirm_automatic_import,
            confirm_post_import_build=args.confirm_post_import_build,
            after_import_log=args.after_import_log,
            external_import_confirmed=args.external_import_confirmed,
            object_list=args.object_list,
            include_items=args.include_items,
            exclude_items=args.exclude_items,
            index_path=args.index_path,
            parallel_kb_root=args.parallel_kb_root,
        )
    elif args.command == "msbuild-run":
        plan = build_msbuild_run(
            operation=args.operation,
            kb_path=args.kb_path,
            xpz_path=args.xpz_path,
            working_directory=args.working_directory,
            log_path=args.log_path,
            genexus_dir=args.geneXus_dir,
            msbuild_path=args.msbuild_path,
            execute=args.execute,
            approval_token=args.approval_token,
            backup_confirmed=args.backup_confirmed,
            confirm_automatic_import=args.confirm_automatic_import,
            confirm_post_import_build=args.confirm_post_import_build,
            after_import_log=args.after_import_log,
            external_import_confirmed=args.external_import_confirmed,
            fix=args.fix,
            allow_reorg=args.allow_reorg,
            confirm_reorg=args.confirm_reorg,
            property_name=args.property_name,
            timeout_seconds=args.timeout_seconds,
            object_list=args.object_list,
            include_items=args.include_items,
            exclude_items=args.exclude_items,
            index_path=args.index_path,
            parallel_kb_root=args.parallel_kb_root,
        )
    else:
        plan = build_daemon_plan(
            task_name=args.task_name,
            watch_folder=args.watch_folder,
            script_path=args.script_path,
            log_path=args.log_path,
            interval_minutes=args.interval_minutes,
            approval_token=args.approval_token,
        )

    emit_plan(plan, args.out)
    return 0


if __name__ == "__main__":
    raise SystemExit(plan_main())
