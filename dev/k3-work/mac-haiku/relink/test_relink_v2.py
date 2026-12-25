#!/usr/bin/env python3
"""Tests of the options added for speed and review (relink.py, version 2): the plain-text count is off unless
--count-plain, --scan-rev reads the same decisions as the checkout, --go-list allows named lines in a skipped
journal, --preview shows the line before and after, --progress writes every 1000 links.
Each test builds a small repository in a temporary folder. Run: python3 -B test_relink_v2.py -v"""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "relink.py"


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True).stdout.strip()


def write(path, text, binary=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    if binary:
        path.write_bytes(text)
    else:
        path.write_text(text, encoding="utf-8")


def make_repo(root):
    """Old main (OLD) and the new main N (C2) above it. Links point at OLD; html/a.md is the same at both commits."""
    repo = root / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "config", "user.email", "test@example.invalid")
    git(repo, "config", "user.name", "test")
    write(repo / "html/a.md", "# a\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "old")
    old = git(repo, "rev-parse", "HEAD")
    write(repo / "html/link.md", f"see https://github.com/michael0xf/LMX/blob/{old}/html/a.md#x here\n")
    write(repo / "LMX_blog/j.md", f"[entry](https://github.com/michael0xf/LMX/blob/{old}/html/a.md)\n")
    write(repo / "docs/core_catalog/bindings/help/coverage.json", f'{{"source_revision": "{old}"}}\n')
    write(repo / "notes.md", f"plain text commit {old}, not a link\n")
    write(repo / "bin.dat", b"\x00\x01\x02" + bytes(range(3, 40)), binary=True)
    write(repo / "html/many.md", "".join(
        f"row {i} https://github.com/michael0xf/LMX/blob/{old}/html/a.md\n" for i in range(1200)))
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", "new")
    new = git(repo, "rev-parse", "HEAD")
    report = root / "report.json"
    report.write_text(json.dumps({"commits": {}, "N": new}), encoding="utf-8")
    return repo, old, new, report


def load_script():
    spec = importlib.util.spec_from_file_location("relink_v2_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run(report, repo, old, extra):
    args = [sys.executable, "-B", str(SCRIPT), str(report), "--old-main", old,
            "--old-repo", str(repo), "--new-repo", str(repo), *extra]
    return subprocess.run(args, capture_output=True, text=True)


def rows(tsv):
    lines = Path(tsv).read_text(encoding="utf-8").splitlines()
    head = lines[0].split("\t")
    return [dict(zip(head, line.split("\t"))) for line in lines[1:]]


class RelinkVersion2(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.repo, self.old, self.new, self.report = make_repo(self.root)
        git(self.repo, "checkout", "-q", self.new)

    def tearDown(self):
        self.tmp.cleanup()

    def test_01_plain_count_is_off_by_default(self):
        result = run(self.report, self.repo, self.old, ["--report-tsv", str(self.root / "d.tsv")])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("plain-text SHAs: not counted (add --count-plain)", result.stdout)
        self.assertNotIn("plain-text SHAs kept", result.stdout)

    def test_02_plain_count_on_request_counts_only_the_plain_sha(self):
        result = run(self.report, self.repo, self.old, ["--count-plain"])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("plain-text SHAs kept (not links, not pins): 1 in 1 files", result.stdout)
        self.assertIn("notes.md", result.stdout)

    def test_03_links_and_skips_as_expected(self):
        tsv = self.root / "d.tsv"
        result = run(self.report, self.repo, self.old, ["--report-tsv", str(tsv)])
        self.assertEqual(result.returncode, 0, result.stderr)
        decisions = {(r["file"], r["line"]): r for r in rows(tsv)}
        link = decisions[("html/link.md", "1")]
        self.assertEqual((link["rule"], link["action"], link["target"]), ("1", "change", self.new))
        journal = decisions[("LMX_blog/j.md", "1")]
        self.assertEqual(journal["action"], "skip: author's journal LMX_blog")
        pin = [r for r in rows(tsv) if r["kind"] == "pin"][0]
        self.assertEqual((pin["file"], pin["rule"], pin["action"]), ("docs/core_catalog/bindings/help/coverage.json", "1", "keep"))
        self.assertFalse(any(r["file"] == "notes.md" for r in rows(tsv)))

    def test_04_scan_rev_gives_the_same_decisions_as_the_checkout(self):
        by_checkout = self.root / "checkout.tsv"
        by_tree = self.root / "tree.tsv"
        self.assertEqual(run(self.report, self.repo, self.old, ["--report-tsv", str(by_checkout)]).returncode, 0)
        result = run(self.report, self.repo, self.old,
                     ["--scan-rev", self.new, "--scan-repo", str(self.repo), "--report-tsv", str(by_tree)])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("read from commit", result.stdout)
        self.assertEqual(by_checkout.read_bytes(), by_tree.read_bytes())

    def test_05_go_list_lets_a_named_line_of_the_journal_change(self):
        go = self.root / "go.txt"
        go.write_text("# the blog's lines the author allowed\nLMX_blog/j.md:1\n", encoding="utf-8")
        tsv = self.root / "d.tsv"
        result = run(self.report, self.repo, self.old, ["--go-list", str(go), "--report-tsv", str(tsv)])
        self.assertEqual(result.returncode, 0, result.stderr)
        journal = [r for r in rows(tsv) if r["file"] == "LMX_blog/j.md"][0]
        self.assertEqual((journal["rule"], journal["action"]), ("1", "change"))

    def test_06_preview_shows_the_line_before_and_after(self):
        preview = self.root / "preview.txt"
        result = run(self.report, self.repo, self.old, ["--preview", str(preview)])
        self.assertEqual(result.returncode, 0, result.stderr)
        text = preview.read_text(encoding="utf-8")
        self.assertIn("== LMX_blog/j.md:1", text)
        before = [l for l in text.splitlines() if l.startswith("before: ") and "LMX_blog" not in l][0]
        after = [l for l in text.splitlines() if l.startswith("after:  ")][0]
        self.assertIn(self.old, before)
        self.assertIn(self.new, after)
        self.assertNotIn(self.old, after)

    def test_08_finder_records_are_skipped_and_the_scripts_are_not(self):
        module = load_script()
        self.assertIsNotNone(module.skip_reason("dev/k3-work/mac-finder/LMX-BLOG-LINK-FORMS-20261225.tsv"))
        self.assertIsNotNone(module.skip_reason("dev/k3-work/mac-finder/LMX-BLOG-LINK-FORMS-20261225.md"))
        self.assertIsNotNone(module.skip_reason("dev/k3-work/mac-finder/COMMIT-LINKS.tsv"))
        self.assertIsNone(module.skip_reason("dev/k3-work/mac-haiku/relink/relink.py"))

    def test_07_progress_writes_every_thousand_links(self):
        progress = self.root / "progress.txt"
        result = run(self.report, self.repo, self.old, ["--progress", str(progress)])
        self.assertEqual(result.returncode, 0, result.stderr)
        text = progress.read_text(encoding="utf-8")
        self.assertIn("1000 links,", text)
        self.assertIn("done: ", text)


if __name__ == "__main__":
    unittest.main()
