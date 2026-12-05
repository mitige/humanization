"""Tests for scripts/humanize_check.py. Standard library only.

    python3 -m unittest discover -s tests
"""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "humanize_check.py"

spec = importlib.util.spec_from_file_location("humanize_check", SCRIPT)
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


class TempFiles(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)

    def write(self, name, text):
        path = Path(self.directory.name) / name
        path.write_text(text, encoding="utf-8")
        return str(path)


class ExtractTests(unittest.TestCase):
    def test_categories_are_separated(self):
        text = (
            "Costs fell 41% between March and August 2025, per https://example.test/report.\n"
            "See [the demo](https://example.test/demo) and `fernhill report ttflw`.\n\n"
            "```sh\nfernhill report --cohort 2025-03\n```\n\n"
            'Maya Okafor said: "We stopped sending the checklist and started sending the first task."\n'
        )
        found = checker.extract(text)
        self.assertIn("41%", found["number or id"])
        self.assertIn("https://example.test/report", found["url"])
        self.assertIn("https://example.test/demo", found["link target"])
        self.assertIn("`fernhill report ttflw`", found["code span"])
        self.assertIn("```sh\nfernhill report --cohort 2025-03\n```", found["code block"])
        self.assertIn("We stopped sending the checklist and started sending the first task.", found["quotation"])

    def test_heading_numbers_are_kept_apart(self):
        found = checker.extract("## 1. First fix\n\nA 34-item checklist.\n")
        self.assertEqual(set(found["heading number"]), {"1"})
        self.assertEqual(set(found["number or id"]), {"34-item"})


class PreserveTests(TempFiles):
    def test_identical_files_pass(self):
        path = self.write("a.md", "The median fell from 41 days to 19 days in 2025.\n")
        result = run("preserve", path, path)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("result: ok", result.stdout)

    def test_dropped_number_fails(self):
        original = self.write("a.md", "Time to first workflow fell 41% across 23 customers.\n")
        revised = self.write("b.md", "Time to first workflow fell across customers.\n")
        result = run("preserve", original, revised)
        self.assertEqual(result.returncode, 1)
        self.assertIn("MISSING from revision", result.stdout)
        self.assertIn("41%", result.stdout)
        self.assertIn("23", result.stdout)

    def test_changed_number_is_missing_and_new(self):
        original = self.write("a.md", "Officials logged 58% of admins in 2025.\n")
        revised = self.write("b.md", "Officials logged 85% of admins in 2025.\n")
        result = run("preserve", original, revised, "--json")
        report = json.loads(result.stdout)
        self.assertFalse(report["ok"])
        self.assertIn("58%", [item["item"] for item in report["missing"]])
        self.assertIn("85%", [item["item"] for item in report["new"]])

    def test_digits_match_across_inflection(self):
        original = self.write("a.md", "Customers receive a 34-item checklist on day one, and 312 admins answered.\n")
        revised = self.write("b.md", "Customers receive a checklist of 34 items on day one, and 312 admins answered.\n")
        result = run("preserve", original, revised)
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_heading_ordinals_warn_without_failing(self):
        original = self.write("a.md", "## 1. First fix\n\n## 2. Second fix\n\nText that stays.\n")
        revised = self.write("b.md", "## First fix\n\n## Second fix\n\nText that stays.\n")
        result = run("preserve", original, revised)
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("numbers dropped from headings", result.stdout)

    def test_new_item_fails_only_when_strict(self):
        original = self.write("a.md", "The report covers onboarding and the first week.\n")
        revised = self.write("b.md", "The report covers onboarding, the first week, and 12 interviews.\n")
        self.assertEqual(run("preserve", original, revised).returncode, 0)
        self.assertEqual(run("preserve", original, revised, "--strict").returncode, 1)

    def test_length_ratio_warns(self):
        original = self.write("a.md", "one two three four five six seven eight nine ten " * 20 + "\n")
        revised = self.write("b.md", "one two three four five six seven eight nine ten\n")
        result = run("preserve", original, revised)
        self.assertIn("outside 0.6-1.4", result.stdout)

    def test_missing_file_exits_three(self):
        self.assertEqual(run("preserve", "/nonexistent/a.md", "/nonexistent/b.md").returncode, 3)


class ShapeTests(TempFiles):
    TIDY = (
        "# How to Cut Onboarding Time in Half\n\n"
        "In today's fast-paced market, onboarding is more important than ever. In this post, we'll cover why it stalls.\n\n"
        "## Why Onboarding Stalls\n\n"
        "Traditional approaches rely on long checklists. It's worth noting that this plays a crucial role.\n\n"
        "- Customers get a 34-item checklist.\n\n"
        "## Conclusion\n\n"
        "In conclusion, structured onboarding saves time.\n"
    )

    def test_tidy_draft_is_flagged(self):
        path = self.write("tidy.md", self.TIDY)
        result = run("shape", path)
        self.assertEqual(result.returncode, 0)
        for cue in ["flow announced", "legacy-versus-modern framing", "summary or conclusion stage", "closing restatement"]:
            self.assertIn(cue, result.stdout)
        self.assertIn("formulaic title", result.stdout)
        self.assertIn("stakes escalation", result.stdout)
        self.assertIn("It's worth noting", result.stdout)

    def test_fail_on_structural(self):
        self.assertEqual(run("shape", self.write("tidy.md", self.TIDY), "--fail-on-structural").returncode, 2)
        clean = self.write("clean.md", "# Onboarding\n\n## What changed\n\nThe median fell from 41 days to 19 days.\n")
        self.assertEqual(run("shape", clean, "--fail-on-structural").returncode, 0)

    def test_quoted_examples_are_exempt(self):
        path = self.write(
            "quoted.md",
            "# Notes\n\n"
            "The paper's example of the shape is \"In this post, we'll cover why onboarding stalls, three fixes, and how to measure it.\"\n",
        )
        result = run("shape", path, "--json")
        report = json.loads(result.stdout)
        self.assertFalse([item for item in report["structural"] if "flow announced" in item["cue"]])

    def test_json_and_exit_code_on_missing_file(self):
        self.assertEqual(run("shape", "/nonexistent/a.md").returncode, 3)


class RepositoryTests(unittest.TestCase):
    def test_examples_pass_preservation(self):
        result = run("preserve", str(ROOT / "examples" / "before.md"), str(ROOT / "examples" / "after.md"))
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_docs_have_no_strong_structural_cues(self):
        docs = [ROOT / "README.md"] + sorted((ROOT / "docs").glob("*.md"))
        for path in docs:
            with self.subTest(path=path.name):
                self.assertEqual(run("shape", str(path), "--fail-on-structural").returncode, 0)


if __name__ == "__main__":
    unittest.main()
