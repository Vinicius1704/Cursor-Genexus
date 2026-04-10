from __future__ import annotations

import shutil
import textwrap
import unittest
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4


ROOT = Path(__file__).resolve().parents[1]
WORKSPACE_TEMP_ROOT = ROOT / "artefatos" / "temporarios"


@contextmanager
def make_workspace_tempdir():
    WORKSPACE_TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    temp_dir = WORKSPACE_TEMP_ROOT / f"teste-front-matter-{uuid4().hex}"
    temp_dir.mkdir(parents=True, exist_ok=False)
    try:
        yield temp_dir
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


class FrontMatterParserTests(unittest.TestCase):
    def test_parse_front_matter_file_reads_scalars_and_lists(self) -> None:
        from utilitarios.front_matter import parse_front_matter_file

        with make_workspace_tempdir() as temp_dir:
            sample = temp_dir / "sample.md"
            sample.write_text(
                textwrap.dedent(
                    """\
                    ---
                    id: sample
                    stack_profile: generic
                    frameworks:
                      - genexus
                      - gam
                    ---

                    # Body
                    """
                ),
                encoding="utf-8",
            )

            front_matter, body = parse_front_matter_file(sample)

        self.assertEqual(front_matter["id"], "sample")
        self.assertEqual(front_matter["stack_profile"], "generic")
        self.assertEqual(front_matter["frameworks"], ["genexus", "gam"])
        self.assertEqual(body, "# Body")

    def test_parse_front_matter_text_handles_document_without_front_matter(self) -> None:
        from utilitarios.front_matter import parse_front_matter_text

        front_matter, body = parse_front_matter_text("Sem YAML\n\nconteudo")

        self.assertEqual(front_matter, {})
        self.assertEqual(body, "Sem YAML\n\nconteudo")

    def test_front_matter_scalar_rejects_list_values(self) -> None:
        from utilitarios.front_matter import front_matter_scalar

        with self.assertRaises(ValueError):
            front_matter_scalar({"frameworks": ["genexus"]}, "frameworks")

    def test_front_matter_list_coerces_scalar_to_single_item(self) -> None:
        from utilitarios.front_matter import front_matter_list

        self.assertEqual(front_matter_list({"id": "sample"}, "id"), ["sample"])


if __name__ == "__main__":
    unittest.main()
