"""Tests for scripts/generate_concept_map.py (stdlib unittest only).

Run from the repository root:
    python3 -m unittest discover -s tests -v
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT = REPO_ROOT / "scripts" / "generate_concept_map.py"
sys.path.insert(0, str(REPO_ROOT / "scripts"))
import generate_concept_map as gen  # noqa: E402


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


class ConceptMapTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        write(self.root / "README.md",
              "# Blockchain Concepts\n\nIntro.\n\n## Contents\n\nold\n")
        write(self.root / "01-foundations/01-blockchain/README.md",
              "## What is a Blockchain? (Basics) [v1]\n\nBody.\n")
        write(self.root / "01-foundations/02-nodes/README.md",
              "# Blockchain Nodes\n\nBody.\n")
        write(self.root / "03-execution/02-accounts/README.md",
              "# Ethereum Accounts\n")
        write(self.root / "03-execution/02-accounts/01-multisig/README.md",
              "# Multisig Contracts\n")
        write(self.root / "assets/logo/README.md", "# Not a lesson\n")

    def tearDown(self):
        self.tmp.cleanup()

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--root", str(self.root), *args],
            capture_output=True, text=True)

    def readme(self):
        return (self.root / "README.md").read_text(encoding="utf-8")

    def test_scan_builds_tree_and_titles(self):
        sections = gen.scan(self.root)
        self.assertEqual([s.name for s in sections],
                         ["01-foundations", "03-execution"])
        self.assertEqual(sections[0].title, "Foundations")
        # H2 title fallback, H1 title, nested sub-lesson.
        self.assertEqual(sections[0].children[0].title,
                         "What is a Blockchain? (Basics) [v1]")
        self.assertEqual(sections[0].children[1].title, "Blockchain Nodes")
        accounts = sections[1].children[0]
        self.assertEqual([c.title for c in accounts.children],
                         ["Multisig Contracts"])

    def test_diagram_nodes_edges_clicks_and_escaping(self):
        diagram = gen.render_diagram(gen.scan(self.root))
        self.assertIn("flowchart LR", diagram)
        self.assertIn('root["Blockchain Concepts"]:::root', diagram)
        self.assertIn("01 · Foundations", diagram)
        self.assertIn("root -->", diagram)
        self.assertIn('click ', diagram)
        self.assertIn('"https://github.com/0xSix9/Blockchain-Concepts/blob/main/01-foundations/01-blockchain/README.md"', diagram)
        self.assertIn(
            '"https://github.com/0xSix9/Blockchain-Concepts/blob/main/03-execution/02-accounts/01-multisig/README.md"', diagram)
        # Parentheses/brackets in labels are entity-escaped for Mermaid.
        self.assertIn("#40;Basics#41;", diagram)
        self.assertIn("#91;v1#93;", diagram)
        self.assertNotIn("Not a lesson", diagram)

    def test_contents_nested_list(self):
        contents = gen.render_contents(gen.scan(self.root))
        self.assertIn("### 01 · Foundations", contents)
        self.assertIn(
            "- [02 · Blockchain Nodes](01-foundations/02-nodes/README.md)",
            contents)
        self.assertIn(
            "  - [Multisig Contracts]"
            "(03-execution/02-accounts/01-multisig/README.md)",
            contents)

    def test_update_inserts_markers_and_is_idempotent(self):
        first = self.run_cli()
        self.assertEqual(first.returncode, 0, first.stderr)
        text = self.readme()
        self.assertIn(gen.CONCEPT_START, text)
        self.assertIn(gen.CONTENTS_START, text)
        self.assertNotIn("\nold\n", text)
        second = self.run_cli()
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertEqual(self.readme(), text)

    def test_check_mode(self):
        self.assertEqual(self.run_cli("--check").returncode, 1)
        self.assertEqual(self.run_cli().returncode, 0)
        self.assertEqual(self.run_cli("--check").returncode, 0)

    def test_new_lesson_appears_after_rerun(self):
        self.assertEqual(self.run_cli().returncode, 0)
        write(self.root / "01-foundations/03-hash/README.md",
              "# Hash Functions\n")
        self.assertEqual(self.run_cli("--check").returncode, 1)
        self.assertEqual(self.run_cli().returncode, 0)
        text = self.readme()
        self.assertIn("Hash Functions", text)
        self.assertIn("01-foundations/03-hash/README.md", text)
        self.assertEqual(self.run_cli("--check").returncode, 0)


if __name__ == "__main__":
    unittest.main()
