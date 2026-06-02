from __future__ import annotations

import json
import shutil
import subprocess
import sys
import unittest
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
WORKSPACE_TEMP_ROOT = ROOT / "artifacts" / "temporary"
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-xpz-external-{uuid4().hex}"
    temp_dir.mkdir(parents=True, exist_ok=False)
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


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
            include_items=["Procedure:ProcA"],
        )

        self.assertEqual(plan["kind"], "msbuild-import-export")
        self.assertEqual(plan["operation"], "import")
        self.assertTrue(plan["approval"]["approved"])
        self.assertTrue(plan["external_execution_required"])
        self.assertFalse(plan["will_execute"])
        self.assertIn("GeneXus real", plan["handoff"])
        self.assertIn("artifacts/temporary/msbuild-import.json", plan["log_path"])

    def test_msbuild_plan_carries_object_list_package_and_index_context(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_plan

        plan = build_msbuild_plan(
            operation="export",
            kb_path=Path(r"C:\ExternalKb"),
            xpz_path=Path(r"C:\Packages\candidate.xpz"),
            log_path=Path("artifacts/temporary/msbuild-export.json"),
            object_list=["Procedure:ProcA", "WorkWith:WwCustomer"],
            include_items=["Procedure:ProcA"],
            exclude_items=["Theme:Legacy"],
            index_path=Path(r"C:\ParallelKb\KbIntelligence\kb.sqlite"),
            parallel_kb_root=Path(r"C:\ParallelKb"),
        )

        context = plan["requested_context"]
        self.assertEqual(["Procedure:ProcA", "WorkWith:WwCustomer"], context["ObjectList"])
        self.assertEqual(["Procedure:ProcA"], context["IncludeItems"])
        self.assertEqual(["Theme:Legacy"], context["ExcludeItems"])
        self.assertIn("KbIntelligence/kb.sqlite", context["IndexPath"])
        self.assertIn("ParallelKb", context["ParallelKbRoot"])
        self.assertIn("/property:ObjectList=Procedure:ProcA;WorkWith:WwCustomer", plan["command_preview"])

    def test_msbuild_plan_blocks_missing_approval(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_plan

        plan = build_msbuild_plan(
            operation="export",
            kb_path=Path(r"C:\ExternalKb"),
            xpz_path=Path(r"C:\Packages\export.xpz"),
            msbuild_path=Path(r"C:\GeneXus\MSBuild.exe"),
            log_path=Path("artifacts/temporary/msbuild-export.json"),
            object_list=["Procedure:ProcA"],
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

    def test_msbuild_run_dry_run_covers_all_operations_without_runner(self) -> None:
        from utilities.xpz_external_automation import MSBUILD_OPERATIONS, build_msbuild_run

        with make_workspace_tempdir() as temp_dir:
            for operation in sorted(MSBUILD_OPERATIONS):
                payload = build_msbuild_run(
                    operation=operation,
                    kb_path=Path(r"C:\ExternalKb"),
                    working_directory=temp_dir,
                    log_path=temp_dir / f"{operation}.json",
                    xpz_path=Path(r"C:\Packages\candidate.xpz"),
                    object_list=["Procedure:ProcA"] if operation == "export" else [],
                    include_items=["Procedure:ProcA"] if operation in {"import", "import-preview"} else [],
                )
                self.assertEqual(operation, payload["operation"])
                self.assertFalse(payload["will_execute"])
                self.assertEqual("dry-run", payload["execution_mode"])
                self.assertIn("command_preview", payload)

    def test_msbuild_run_dry_run_persists_package_context(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_run

        with make_workspace_tempdir() as temp_dir:
            payload = build_msbuild_run(
                operation="export",
                kb_path=Path(r"C:\ExternalKb"),
                xpz_path=Path(r"C:\Packages\candidate.xpz"),
                working_directory=temp_dir,
                log_path=temp_dir / "export.json",
                object_list=["Procedure:ProcA"],
                include_items=["Procedure:ProcA"],
                exclude_items=["Theme:Legacy"],
                index_path=Path(r"C:\ParallelKb\KbIntelligence\kb.sqlite"),
                parallel_kb_root=Path(r"C:\ParallelKb"),
            )

            self.assertFalse(payload["will_execute"])
            self.assertEqual(["Procedure:ProcA"], payload["requested_context"]["ObjectList"])
            self.assertIn("ParallelKb", payload["requested_context"]["ParallelKbRoot"])
            log_payload = json.loads((temp_dir / "export.json").read_text(encoding="utf-8"))
            self.assertEqual(["Theme:Legacy"], log_payload["requested_context"]["ExcludeItems"])

    def test_msbuild_run_dry_run_emits_permission_cards_default_deny(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_run

        with make_workspace_tempdir() as temp_dir:
            payload = build_msbuild_run(
                operation="import",
                kb_path=Path(r"C:\ExternalKb"),
                xpz_path=Path(r"C:\Packages\candidate.xpz"),
                working_directory=temp_dir,
                log_path=temp_dir / "import.json",
                include_items=["Procedure:ProcA"],
            )

            card_by_id = {card["id"]: card for card in payload["permission_cards"]}
            self.assertEqual("deny", card_by_id["confirm-automatic-import"]["default_response"])
            self.assertFalse(card_by_id["confirm-automatic-import"]["confirmed"])
            self.assertIn("pergunta", card_by_id["confirm-automatic-import"]["prompt_pt"].lower())

    def test_msbuild_plan_blocks_broad_export_without_object_list(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_plan

        with self.assertRaisesRegex(ValueError, "ObjectList"):
            build_msbuild_plan(
                operation="export",
                kb_path=Path(r"C:\ExternalKb"),
                xpz_path=Path(r"C:\Packages\export.xpz"),
                log_path=Path("artifacts/temporary/msbuild-export.json"),
            )

    def test_msbuild_plan_blocks_import_without_explicit_inventory(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_plan

        with self.assertRaisesRegex(ValueError, "IncludeItems"):
            build_msbuild_plan(
                operation="import-preview",
                kb_path=Path(r"C:\ExternalKb"),
                xpz_path=Path(r"C:\Packages\candidate.xpz"),
                log_path=Path("artifacts/temporary/msbuild-import-preview.json"),
            )

    def test_msbuild_exit_code_catalog_classifies_known_codes(self) -> None:
        from utilities.xpz_external_automation import classify_msbuild_exit_code

        classification = classify_msbuild_exit_code(48)

        self.assertEqual(48, classification["exit"])
        self.assertEqual("classificado-build", classification["category"])
        self.assertIn("Categoria B", classification["summary"])

    def test_msbuild_run_blocks_execute_without_token(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_run

        with make_workspace_tempdir() as temp_dir:
            with self.assertRaisesRegex(ValueError, "approval token"):
                build_msbuild_run(
                    operation="probe",
                    kb_path=temp_dir / "Kb",
                    working_directory=temp_dir,
                    log_path=temp_dir / "probe.json",
                    execute=True,
                )

    def test_msbuild_run_blocks_import_without_backup_confirmation(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_msbuild_run

        with make_workspace_tempdir() as temp_dir:
            xpz_path = temp_dir / "candidate.xpz"
            xpz_path.write_text("synthetic", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "backup"):
                build_msbuild_run(
                    operation="import",
                    kb_path=temp_dir / "Kb",
                    xpz_path=xpz_path,
                    working_directory=temp_dir,
                    log_path=temp_dir / "import.json",
                    execute=True,
                    approval_token=APPROVAL_TOKEN,
                    msbuild_path=Path(sys.executable),
                    genexus_dir=temp_dir,
                    include_items=["Procedure:ProcA"],
                    confirm_automatic_import=True,
                )

    def test_msbuild_run_blocks_import_without_explicit_import_confirmation(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_msbuild_run

        with make_workspace_tempdir() as temp_dir:
            kb_path = temp_dir / "Kb"
            kb_path.mkdir()
            xpz_path = temp_dir / "candidate.xpz"
            xpz_path.write_text("synthetic", encoding="utf-8")
            (temp_dir / "Genexus.Tasks.targets").write_text(
                '<Project xmlns="http://schemas.microsoft.com/developer/msbuild/2003"></Project>',
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "automatic import"):
                build_msbuild_run(
                    operation="import",
                    kb_path=kb_path,
                    xpz_path=xpz_path,
                    working_directory=temp_dir,
                    log_path=temp_dir / "import.json",
                    execute=True,
                    approval_token=APPROVAL_TOKEN,
                    backup_confirmed=True,
                    msbuild_path=Path(sys.executable),
                    genexus_dir=temp_dir,
                    include_items=["Procedure:ProcA"],
                )

    def test_msbuild_run_executes_import_with_explicit_confirmation_and_emits_build_card(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_msbuild_run

        calls: list[list[str]] = []

        def fake_runner(command: list[str], timeout_seconds: int) -> subprocess.CompletedProcess[str]:
            calls.append(command)
            return subprocess.CompletedProcess(command, 0, stdout="import ok", stderr="")

        with make_workspace_tempdir() as temp_dir:
            kb_path = temp_dir / "Kb"
            kb_path.mkdir()
            xpz_path = temp_dir / "candidate.xpz"
            xpz_path.write_text("synthetic", encoding="utf-8")
            (temp_dir / "Genexus.Tasks.targets").write_text(
                '<Project xmlns="http://schemas.microsoft.com/developer/msbuild/2003"></Project>',
                encoding="utf-8",
            )

            payload = build_msbuild_run(
                operation="import",
                kb_path=kb_path,
                xpz_path=xpz_path,
                working_directory=temp_dir,
                log_path=temp_dir / "import.json",
                execute=True,
                approval_token=APPROVAL_TOKEN,
                backup_confirmed=True,
                confirm_automatic_import=True,
                msbuild_path=Path(sys.executable),
                genexus_dir=temp_dir,
                include_items=["Procedure:ProcA"],
                runner=fake_runner,
            )

            self.assertTrue(payload["will_execute"])
            self.assertEqual("completed", payload["status"])
            self.assertEqual(1, len(calls))
            self.assertEqual("confirm-post-import-build", payload["next_permission_card"]["id"])
            self.assertFalse(payload["next_permission_card"]["confirmed"])

    def test_msbuild_run_blocks_build_without_post_import_confirmation(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_msbuild_run

        with make_workspace_tempdir() as temp_dir:
            kb_path = temp_dir / "Kb"
            kb_path.mkdir()
            (temp_dir / "Genexus.Tasks.targets").write_text(
                '<Project xmlns="http://schemas.microsoft.com/developer/msbuild/2003"></Project>',
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "post-import build"):
                build_msbuild_run(
                    operation="build-all",
                    kb_path=kb_path,
                    working_directory=temp_dir,
                    log_path=temp_dir / "build.json",
                    execute=True,
                    approval_token=APPROVAL_TOKEN,
                    backup_confirmed=True,
                    msbuild_path=Path(sys.executable),
                    genexus_dir=temp_dir,
                )

    def test_msbuild_run_blocks_build_without_import_evidence(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_msbuild_run

        with make_workspace_tempdir() as temp_dir:
            kb_path = temp_dir / "Kb"
            kb_path.mkdir()
            (temp_dir / "Genexus.Tasks.targets").write_text(
                '<Project xmlns="http://schemas.microsoft.com/developer/msbuild/2003"></Project>',
                encoding="utf-8",
            )

            with self.assertRaisesRegex(ValueError, "import"):
                build_msbuild_run(
                    operation="build-all",
                    kb_path=kb_path,
                    working_directory=temp_dir,
                    log_path=temp_dir / "build.json",
                    execute=True,
                    approval_token=APPROVAL_TOKEN,
                    backup_confirmed=True,
                    confirm_post_import_build=True,
                    msbuild_path=Path(sys.executable),
                    genexus_dir=temp_dir,
                )

    def test_msbuild_run_executes_build_with_valid_after_import_log(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_msbuild_run

        calls: list[list[str]] = []

        def fake_runner(command: list[str], timeout_seconds: int) -> subprocess.CompletedProcess[str]:
            calls.append(command)
            return subprocess.CompletedProcess(command, 0, stdout="build ok", stderr="")

        with make_workspace_tempdir() as temp_dir:
            kb_path = temp_dir / "Kb"
            kb_path.mkdir()
            (temp_dir / "Genexus.Tasks.targets").write_text(
                '<Project xmlns="http://schemas.microsoft.com/developer/msbuild/2003"></Project>',
                encoding="utf-8",
            )
            import_log = temp_dir / "import.json"
            import_log.write_text(
                json.dumps({"operation": "import", "will_execute": True, "status": "completed"}),
                encoding="utf-8",
            )

            payload = build_msbuild_run(
                operation="build-all",
                kb_path=kb_path,
                working_directory=temp_dir,
                log_path=temp_dir / "build.json",
                execute=True,
                approval_token=APPROVAL_TOKEN,
                backup_confirmed=True,
                confirm_post_import_build=True,
                after_import_log=import_log,
                msbuild_path=Path(sys.executable),
                genexus_dir=temp_dir,
                runner=fake_runner,
            )

            self.assertTrue(payload["will_execute"])
            self.assertEqual("completed", payload["status"])
            self.assertEqual(1, len(calls))

    def test_msbuild_run_execute_uses_runner_and_writes_json_log(self) -> None:
        from utilities.xpz_external_automation import APPROVAL_TOKEN, build_msbuild_run

        calls: list[list[str]] = []

        def fake_runner(command: list[str], timeout_seconds: int) -> subprocess.CompletedProcess[str]:
            calls.append(command)
            return subprocess.CompletedProcess(command, 0, stdout="ok from fake msbuild", stderr="")

        with make_workspace_tempdir() as temp_dir:
            kb_path = temp_dir / "Kb"
            kb_path.mkdir()
            (temp_dir / "Genexus.Tasks.targets").write_text(
                '<Project xmlns="http://schemas.microsoft.com/developer/msbuild/2003"></Project>',
                encoding="utf-8",
            )
            log_path = temp_dir / "probe.json"
            payload = build_msbuild_run(
                operation="probe",
                kb_path=kb_path,
                working_directory=temp_dir,
                log_path=log_path,
                execute=True,
                approval_token=APPROVAL_TOKEN,
                msbuild_path=Path(sys.executable),
                genexus_dir=temp_dir,
                runner=fake_runner,
            )

            self.assertTrue(payload["will_execute"])
            self.assertEqual("executed", payload["execution_mode"])
            self.assertEqual(0, payload["exit_code"])
            self.assertEqual(1, len(calls))
            self.assertTrue(log_path.exists())
            log_payload = json.loads(log_path.read_text(encoding="utf-8"))
            self.assertEqual("probe", log_payload["operation"])
            self.assertEqual("ok from fake msbuild", log_payload["stdout"])

    def test_generated_msbuild_projects_contain_operation_tasks(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_project_text

        gene_xus_dir = Path(r"C:\Program Files (x86)\GeneXus\GeneXus18")
        cases = {
            "open": "OpenKnowledgeBase",
            "kb-property": "GetKnowledgeBaseProperty",
            "import-preview": 'PreviewMode="true"',
            "import": 'PreviewMode="false"',
            "export": "<Export",
            "specify-generate": "SpecifyAll",
            "build-all": "BuildAll",
            "consistency": "CheckKnowledgeBase",
        }
        for operation, expected in cases.items():
            project = build_msbuild_project_text(
                operation=operation,
                kb_path=Path(r"C:\ExternalKb"),
                geneXus_dir=gene_xus_dir,
                xpz_path=Path(r"C:\Packages\candidate.xpz"),
                fix=False,
                allow_reorg=False,
                property_name="Name",
                object_list=["Procedure:ProcA"] if operation == "export" else [],
                include_items=["Procedure:ProcA"] if operation in {"import", "import-preview"} else [],
            )
            self.assertIn(expected, project, msg=operation)
            self.assertIn("CloseKnowledgeBase", project, msg=operation)

    def test_generated_msbuild_imports_are_delta_only(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_project_text

        project = build_msbuild_project_text(
            operation="import",
            kb_path=Path(r"C:\ExternalKb"),
            geneXus_dir=Path(r"C:\Program Files (x86)\GeneXus\GeneXus18"),
            xpz_path=Path(r"C:\Packages\candidate.xpz"),
            fix=False,
            allow_reorg=False,
            property_name="Name",
            include_items=["Procedure:ProcA", "Transaction:TrnA"],
            exclude_items=["Theme:Legacy"],
        )

        self.assertIn('ImportKBInformation="false"', project)
        self.assertIn('ImportType="DifferentObject"', project)
        self.assertIn('IncludeItems="$(IncludeItems)"', project)
        self.assertIn('ExcludeItems="$(ExcludeItems)"', project)
        self.assertNotIn('ImportType="AllObjects"', project)

    def test_generated_msbuild_export_is_delta_only(self) -> None:
        from utilities.xpz_external_automation import build_msbuild_project_text

        project = build_msbuild_project_text(
            operation="export",
            kb_path=Path(r"C:\ExternalKb"),
            geneXus_dir=Path(r"C:\Program Files (x86)\GeneXus\GeneXus18"),
            xpz_path=Path(r"C:\Packages\candidate.xpz"),
            fix=False,
            allow_reorg=False,
            property_name="Name",
            object_list=["Procedure:ProcA", "Transaction:TrnA"],
        )

        self.assertIn('Objects="$(ObjectList)"', project)
        self.assertIn('DependencyType="ReferencesTo"', project)
        self.assertIn('ReferenceType="Minimal"', project)
        self.assertIn('ExportKBInfo="false"', project)
        self.assertNotIn('ExportAll="true"', project)


if __name__ == "__main__":
    unittest.main()
