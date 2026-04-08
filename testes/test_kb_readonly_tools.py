from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
FIXTURES = ROOT / "testes" / "fixtures"
KB_FAKE = FIXTURES / "kb_fake"
KB_MISSING_INDEXES = FIXTURES / "kb_missing_indexes"


class InspectGeneXusKbTests(unittest.TestCase):
    def test_inspect_kb_returns_stable_fields_and_framework_signals(self) -> None:
        from utilitarios.genexus_kb_readonly import inspect_kb

        report = inspect_kb(KB_FAKE)

        self.assertEqual(report["genexus_version"]["product_version"], "18")
        self.assertEqual(report["security"]["integrated_security_level"], "SecurityHigh")
        self.assertEqual(report["design_system"]["active_theme"], "AriesCustom")
        self.assertEqual(report["data_stores"][1]["name"], "GAM")
        self.assertEqual(report["k2b_signals"]["status"]["confidence"], "confirmed")
        self.assertEqual(report["wwp_signals"]["navigation"]["confidence"], "strong_signal")
        self.assertEqual(report["gam_signals"]["data_store"]["confidence"], "confirmed")
        self.assertIn("data001", report["user_controls"]["directories"])
        self.assertIn("ExportWWPedido", {entry["name"] for entry in report["navigation_examples"]["wwp"]})

    def test_inspect_kb_warns_when_indexes_are_missing(self) -> None:
        from utilitarios.genexus_kb_readonly import inspect_kb

        report = inspect_kb(KB_MISSING_INDEXES)

        self.assertIn("nav_objs.xml not found", report["warnings"])
        self.assertIn("iar_objs.xml not found", report["warnings"])

    def test_output_path_inside_kb_is_rejected(self) -> None:
        from utilitarios.genexus_kb_readonly import validate_safe_output_path

        forbidden = KB_FAKE / "report.json"

        with self.assertRaises(ValueError):
            validate_safe_output_path(KB_FAKE, forbidden)

    def test_output_path_outside_allowed_workspace_roots_is_rejected(self) -> None:
        from utilitarios.genexus_kb_readonly import validate_safe_output_path

        forbidden = ROOT / "fora-do-escopo.json"

        with self.assertRaises(ValueError):
            validate_safe_output_path(KB_FAKE, forbidden)


class SearchNavObjectsTests(unittest.TestCase):
    def test_search_nav_objects_filters_by_kind(self) -> None:
        from utilitarios.genexus_kb_readonly import search_nav_objects

        all_matches = search_nav_objects(KB_FAKE, query="Pedido", kind="all")
        wwp_matches = search_nav_objects(KB_FAKE, query="ExportWWPedido", kind="wwp")
        k2b_matches = search_nav_objects(KB_FAKE, query="EventType", kind="k2b")

        self.assertGreaterEqual(len(all_matches), 1)
        self.assertEqual([match["name"] for match in wwp_matches], ["ExportWWPedido"])
        self.assertEqual([match["name"] for match in k2b_matches], ["K2BTools.Notifications.EventTypeParametersWC"])

    def test_search_nav_objects_cli_emits_json(self) -> None:
        result = subprocess.run(
            [
                PYTHON,
                str(ROOT / "utilitarios" / "search_nav_objects.py"),
                str(KB_FAKE),
                "--query",
                "ExportWWPedido",
                "--kind",
                "wwp",
                "--json",
            ],
            capture_output=True,
            text=True,
            check=False,
        )

        self.assertEqual(result.returncode, 0, msg=result.stderr)
        payload = json.loads(result.stdout)
        self.assertEqual(payload["query"], "ExportWWPedido")
        self.assertEqual(payload["kind"], "wwp")
        self.assertEqual(payload["matches"][0]["name"], "ExportWWPedido")


if __name__ == "__main__":
    unittest.main()
