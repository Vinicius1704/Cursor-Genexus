#!/usr/bin/env python3
"""Plan controlled external XPZ automation without executing it."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

try:
    from .workspace_contracts import validate_workspace_output_path, write_text_file
except ImportError:
    from workspace_contracts import validate_workspace_output_path, write_text_file


APPROVAL_TOKEN = "I_ACCEPT_EXTERNAL_GENEXUS_EXECUTION"
MSBUILD_OPERATIONS = {"probe", "import", "export"}


def normalize_plan_path(path: Path | str | None) -> str:
    if path is None:
        return ""
    return str(path).replace("\\", "/")


def approval_payload(approval_token: str | None) -> dict[str, Any]:
    approved = approval_token == APPROVAL_TOKEN
    return {
        "approved": approved,
        "required_token": APPROVAL_TOKEN,
        "provided": bool(approval_token),
    }


def build_msbuild_plan(
    *,
    operation: str,
    kb_path: Path,
    xpz_path: Path | None = None,
    msbuild_path: Path | None = None,
    log_path: Path,
    approval_token: str | None = None,
) -> dict[str, Any]:
    normalized_operation = operation.strip().lower()
    if normalized_operation not in MSBUILD_OPERATIONS:
        allowed = ", ".join(sorted(MSBUILD_OPERATIONS))
        raise ValueError(f"Unsupported MSBuild operation '{operation}'. Expected one of: {allowed}.")
    if normalized_operation in {"import", "export"} and xpz_path is None:
        raise ValueError(f"MSBuild {normalized_operation} plan requires an explicit XPZ path.")

    approval = approval_payload(approval_token)
    status = "external-execution-plan-ready" if approval["approved"] else "blocked-pending-explicit-approval"
    command_parts = [
        "MSBuild.exe",
        f"/target:{normalized_operation}",
        f"/property:KnowledgeBase={normalize_plan_path(kb_path)}",
        f"/property:LogPath={normalize_plan_path(log_path)}",
    ]
    if xpz_path is not None:
        command_parts.append(f"/property:XpzPath={normalize_plan_path(xpz_path)}")
    if msbuild_path is not None:
        command_parts[0] = normalize_plan_path(msbuild_path)

    return {
        "kind": "msbuild-import-export",
        "operation": normalized_operation,
        "status": status,
        "external_execution_required": True,
        "will_execute": False,
        "approval": approval,
        "kb_path": normalize_plan_path(kb_path),
        "xpz_path": normalize_plan_path(xpz_path),
        "msbuild_path": normalize_plan_path(msbuild_path),
        "log_path": normalize_plan_path(log_path),
        "command_preview": command_parts,
        "handoff": "Execute manually in a reviewed GeneXus real environment only after backup, approval, logs, import/specification/build checks, and workspace gates.",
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


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Generate safe XPZ external automation plans without executing GeneXus, MSBuild, or Task Scheduler.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    msbuild = subparsers.add_parser("msbuild-plan", help="Generate a reviewed MSBuild/headless import-export plan.")
    msbuild.add_argument("--operation", required=True, choices=sorted(MSBUILD_OPERATIONS))
    msbuild.add_argument("--kb-path", required=True, type=Path)
    msbuild.add_argument("--xpz-path", type=Path)
    msbuild.add_argument("--msbuild-path", type=Path)
    msbuild.add_argument("--log-path", required=True, type=Path)
    msbuild.add_argument("--approval-token")
    msbuild.add_argument("--out", type=Path)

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
