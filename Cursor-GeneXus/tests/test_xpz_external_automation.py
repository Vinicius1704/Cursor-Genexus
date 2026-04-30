from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


class XpzExternalAutomationPlanTests(unittest.TestCase):
    def test_msbuild_plan_is_explicit_and_never_executes(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_msbuild_plan

        plan = build_msbuild_plan(
            operation="import",
            kb_path=Path(r"C:\ExternalKb"),
            xpz_path=Path(r"C:\Packages\candidate.xpz"),
            msbuild_path=Path(r"C:\GeneXus\MSBuild.exe"),
            log_path=Path("artifacts/temporary/msbuild-import.json"),
            approval_token=APPROVAL_TOKEN,
        )

        self.assertEqual(plan["kind"], "msbuild-import-export")
        self.assertEqual(plan["operation"], "import")
        self.assertTrue(plan["approval"]["approved"])
        self.assertTrue(plan["external_execution_required"])
        self.assertFalse(plan["will_execute"])
        self.assertIn("GeneXus real", plan["handoff"])
        self.assertIn("artifacts/temporary/msbuild-import.json", plan["log_path"])

    def test_msbuild_plan_blocks_missing_approval(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_plan

        plan = build_msbuild_plan(
            operation="export",
            kb_path=Path(r"C:\ExternalKb"),
            xpz_path=Path(r"C:\Packages\export.xpz"),
            msbuild_path=Path(r"C:\GeneXus\MSBuild.exe"),
            log_path=Path("artifacts/temporary/msbuild-export.json"),
        )

        self.assertFalse(plan["approval"]["approved"])
        self.assertEqual(plan["status"], "blocked-pending-explicit-approval")
        self.assertFalse(plan["will_execute"])

    def test_daemon_plan_is_preview_only_and_never_registers_task(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_daemon_plan

        plan = build_daemon_plan(
            task_name="CursorGeneXusXpzWatch",
            watch_folder=Path(r"C:\IncomingXpz"),
            script_path=Path(r"C:\Automation\Update-KbFromXpz.ps1"),
            log_path=Path("artifacts/temporary/xpz-watch.json"),
            interval_minutes=15,
            approval_token=APPROVAL_TOKEN,
        )

        self.assertEqual(plan["kind"], "xpz-daemon")
        self.assertEqual(plan["task_name"], "CursorGeneXusXpzWatch")
        self.assertTrue(plan["approval"]["approved"])
        self.assertTrue(plan["external_execution_required"])
        self.assertFalse(plan["will_register_task"])
        self.assertEqual(plan["status"], "external-registration-plan-ready")
        self.assertIn("Task Scheduler", plan["handoff"])

    def test_cli_emits_json_plan(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilities" / "xpz_external_automation.py"),
                "msbuild-plan",
                "--operation",
                "probe",
                "--kb-path",
                r"C:\ExternalKb",
                "--msbuild-path",
                r"C:\GeneXus\MSBuild.exe",
                "--log-path",
                "artifacts/temporary/probe.json",
            ],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["operation"], "probe")
        self.assertFalse(payload["will_execute"])


if __name__ == "__main__":
    unittest.main()
