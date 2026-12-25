#!/usr/bin/env python3
"""Tests of relink.py on a small repository built in a temporary folder (run: python3 -B -m unittest -v test_relink)."""
import argparse
import csv
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "relink.py"


def load_relink_module():
    spec = importlib.util.spec_from_file_location("relink_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def write(repo, rel, text):
    path = Path(repo) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def commit(repo, message):
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def commit_tree(repo, tree, message, parent=None):
    cmd = ["git", "-C", str(repo), "commit-tree", tree, "-m", message]
    if parent:
        cmd[4:4] = ["-p", parent]
    return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout.strip()


def snapshot(repo):
    return {str(p.relative_to(repo)): p.read_bytes() for p in Path(repo).rglob("*")
            if p.is_file() and ".git" not in p.parts}


LINK_TEMPLATES = [
    "[a](https://github.com/michael0xf/LMX/blob/{O}/docs/a.md#L1-L2)",          # L1 rule 1 -> N
    "https://github.com/michael0xf/LMX/blob/{O}/docs/b.md#L1",                  # L2 rule 1, path differs: kept
    "github.com/michael0xf/LMX/blob/{O7}/docs/a.md",                           # L3 rule 1, short stays short
    "https://raw.githubusercontent.com/michael0xf/LMX/{O}/docs/a.md",           # L4 raw host, rule 1
    "https://github.com/michael0xf/LMX/commit/{X12}",                           # L5 rule 2, short 12
    "https://github.com/michael0xf/LMX/tree/{P}/docs",                          # L6 rule 3 (11 Dec, then map)
    "https://github.com/michael0xf/LMX/blob/{C}/docs/a.md#L3",                  # L7 rule 4: GitLab
    "https://raw.githubusercontent.com/michael0xf/LMX/{C}/docs/a.md",           # L8 rule 4 raw: GitLab /-/raw/
    "https://github.com/michael0xf/LMX/blob/deadbeef/docs/a.md",                # L9 rule 5: unknown
    "https://github.com/michael0xf/LMX/blob/{O}/docs/a.md.",                    # L10 rule 1, trailing dot kept
    "commit {O} is the old main",                                               # L11 plain text: never changed
    "https://github.com/michael0xf/LMX/blob/{N}/docs/a.md",                     # L12 already new: kept
    "https://github.com/michael0xf/LMX/blob/{O}/docs/gone.md",                  # L13 rule 1, absent at old: blocked
]
EXPECTED_AFTER = [
    "[a](https://github.com/michael0xf/LMX/blob/{N}/docs/a.md#L1-L2)",
    "https://github.com/michael0xf/LMX/blob/{O}/docs/b.md#L1",
    "github.com/michael0xf/LMX/blob/{N7}/docs/a.md",
    "https://raw.githubusercontent.com/michael0xf/LMX/{N}/docs/a.md",
    "https://github.com/michael0xf/LMX/commit/{X2_12}",
    "https://github.com/michael0xf/LMX/tree/{X2}/docs",
    "https://gitlab.com/michael0xf/lmx/-/blob/{CG}/docs/a.md#L3",
    "https://gitlab.com/michael0xf/lmx/-/raw/{CG}/docs/a.md",
    "https://github.com/michael0xf/LMX/blob/deadbeef/docs/a.md",
    "https://github.com/michael0xf/LMX/blob/{N}/docs/a.md.",
    "commit {O} is the old main",
    "https://github.com/michael0xf/LMX/blob/{N}/docs/a.md",
    "https://github.com/michael0xf/LMX/blob/{O}/docs/gone.md",
]


class RelinkTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="relink-test-"))
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        git(self.repo, "config", "user.email", "test@example.invalid")
        git(self.repo, "config", "user.name", "test")
        write(self.repo, "docs/a.md", "alpha one\nalpha two\n")
        write(self.repo, "docs/b.md", "beta\n")
        self.O = commit(self.repo, "old main")
        tree_o = git(self.repo, "rev-parse", self.O + "^{tree}")
        self.X = commit_tree(self.repo, tree_o, "x", self.O)
        self.X2 = commit_tree(self.repo, tree_o, "x2", self.O)
        self.P = commit_tree(self.repo, tree_o, "p")
        self.C = commit_tree(self.repo, tree_o, "c")
        self.CG = commit_tree(self.repo, tree_o, "cg")
        write(self.repo, "docs/b.md", "beta2\n")
        O, X, X2, P, C, CG = self.O, self.X, self.X2, self.P, self.C, self.CG
        values = {"O": O, "O7": O[:7], "X12": X[:12], "X2_12": git(self.repo, "rev-parse", "--short=12", X2),
                  "P": P, "C": C, "CG": CG, "X2": X2}
        write(self.repo, "LMX_blog/entry.md", f"https://github.com/michael0xf/LMX/blob/{O}/docs/a.md\n")
        write(self.repo, "dev/k3-work/x/BASE", f"https://github.com/michael0xf/LMX/blob/{O}/docs/a.md\n")
        write(self.repo, "dev/history_rewrite/RECEIPT-2026-12-11.md",
              f"https://github.com/michael0xf/LMX/blob/{O}/docs/a.md\n")
        write(self.repo, "tests/viewer/reader_routing.test.mjs", f'const ref = "{O}";\nconst p = "docs/a.md";\n')
        write(self.repo, "tests/viewer/source_browser.mjs", f'const PIN = "{O}";\nconst HEADER = "docs/b.md";\n')
        write(self.repo, "docs/core_catalog/bindings/help/coverage.json", f'{{\n  "source_revision": "{O}"\n}}\n')
        self.N = commit(self.repo, "new main")
        self.n7 = git(self.repo, "rev-parse", "--short=7", self.N)
        # the links file comes in a commit of its own, after N: it names N, and the tracked files are scanned
        values["N"] = self.N
        write(self.repo, "docs/links.md", "\n".join(t.format(**values) for t in LINK_TEMPLATES) + "\n")
        commit(self.repo, "links")
        (self.tmp / "report.json").write_text(f'{{"commits": {{"{X}": "{X2}"}}}}\n', encoding="utf-8")
        (self.tmp / "prev.json").write_text(f'{{"commits": {{"{P}": "{X}"}}}}\n', encoding="utf-8")
        (self.tmp / "gitlab.json").write_text(f'{{"commits": {{"{C}": "{CG}"}}}}\n', encoding="utf-8")
        self.report = self.tmp / "report.json"
        self.prev = self.tmp / "prev.json"
        self.gitlab = self.tmp / "gitlab.json"

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_relink(self, *extra):
        cmd = [sys.executable, "-B", str(SCRIPT), str(self.report), self.N,
               "--new-repo", str(self.repo), "--old-repo", str(self.repo), "--old-main", self.O,
               "--gitlab-map", str(self.gitlab), "--prev-map", str(self.prev), *extra]
        return subprocess.run(cmd, capture_output=True, text=True)

    def expected_links(self):
        values = {"N": self.N, "N7": self.n7, "O": self.O, "X2": self.X2,
                  "X2_12": git(self.repo, "rev-parse", "--short=12", self.X2), "CG": self.CG}
        return [t.format(**values) for t in EXPECTED_AFTER]

    def test_dry_run_changes_nothing_and_reports_rules(self):
        before = snapshot(self.repo)
        tsv = self.tmp / "decisions.tsv"
        result = self.run_relink("--report-tsv", str(tsv))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("dry run: nothing was written", result.stdout)
        self.assertEqual(snapshot(self.repo), before)
        with open(tsv, encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        links = {int(r["line"]): r for r in rows if r["kind"] != "pin" and r["file"] == "docs/links.md"}
        self.assertEqual((links[1]["rule"], links[1]["action"], links[1]["check"]), ("1", "change", "same"))
        self.assertEqual((links[2]["rule"], links[2]["action"], links[2]["check"]), ("1", "blocked", "differs"))
        self.assertEqual((links[5]["rule"], links[5]["action"]), ("2", "change"))
        self.assertEqual((links[6]["rule"], links[6]["action"]), ("3", "change"))
        self.assertEqual((links[7]["rule"], links[7]["action"]), ("4", "change"))
        self.assertEqual((links[9]["rule"], links[9]["action"]), ("5", "keep"))
        self.assertEqual((links[12]["rule"], links[12]["action"]), ("0", "keep"))
        self.assertEqual((links[13]["rule"], links[13]["action"], links[13]["check"]), ("1", "blocked", "absent-at-old"))
        self.assertNotIn(11, links)  # plain text is not a link
        pins = {r["file"]: r for r in rows if r["kind"] == "pin"}
        self.assertEqual(pins["tests/viewer/reader_routing.test.mjs"]["action"], "change")
        self.assertEqual(pins["tests/viewer/source_browser.mjs"]["action"], "blocked")
        self.assertEqual(pins["docs/core_catalog/bindings/help/coverage.json"]["action"], "keep")
        skipped = {r["file"]: r["action"] for r in rows if r["action"].startswith("skip")}
        self.assertIn("LMX_blog/entry.md", skipped)
        self.assertIn("dev/k3-work/x/BASE", skipped)
        self.assertIn("dev/history_rewrite/RECEIPT-2026-12-11.md", skipped)

    def test_write_changes_exactly_the_expected_links(self):
        result = self.run_relink("--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        after = (self.repo / "docs/links.md").read_text(encoding="utf-8").splitlines()
        self.assertEqual(after, self.expected_links())
        self.assertIn("docs/a.md", (self.repo / "tests/viewer/reader_routing.test.mjs").read_text())
        self.assertIn(f'const ref = "{self.N}"', (self.repo / "tests/viewer/reader_routing.test.mjs").read_text())
        self.assertIn(f'const PIN = "{self.O}"', (self.repo / "tests/viewer/source_browser.mjs").read_text())
        self.assertIn(f'"{self.O}"', (self.repo / "docs/core_catalog/bindings/help/coverage.json").read_text())
        self.assertIn(self.O, (self.repo / "LMX_blog/entry.md").read_text())
        self.assertIn(self.O, (self.repo / "dev/k3-work/x/BASE").read_text())

    def test_second_write_finds_nothing_to_do(self):
        self.assertEqual(self.run_relink("--write").returncode, 0)
        second = self.run_relink("--write")
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertIn("nothing to write", second.stdout)

    def test_uncommitted_file_stops_the_write(self):
        with open(self.repo / "docs/links.md", "a", encoding="utf-8") as out:
            out.write("local edit\n")
        before = snapshot(self.repo)
        result = self.run_relink("--write")
        self.assertEqual(result.returncode, 3)
        self.assertIn("uncommitted", result.stderr)
        self.assertEqual(snapshot(self.repo), before)

    def test_missing_old_commit_in_old_repo_changes_nothing_under_rule_1(self):
        cmd = [sys.executable, "-B", str(SCRIPT), str(self.report), self.N, "--new-repo", str(self.repo),
               "--old-main", "1" * 40, "--old-repo", str(self.repo)]
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("old repo commit MISSING", result.stdout)

    def test_start_in_a_subfolder_scans_the_whole_checkout(self):
        common = ["--old-repo", str(self.repo), "--old-main", self.O, "--gitlab-map", str(self.gitlab),
                  "--prev-map", str(self.prev)]
        root = subprocess.run([sys.executable, "-B", str(SCRIPT), str(self.report), self.N,
                               "--new-repo", str(self.repo), *common], capture_output=True, text=True)
        sub = subprocess.run([sys.executable, "-B", str(SCRIPT), str(self.report), self.N, *common],
                             capture_output=True, text=True, cwd=str(self.repo / "docs"))
        self.assertEqual(root.returncode, 0, root.stderr)
        self.assertEqual(sub.returncode, 0, sub.stderr)
        files_line = [line for text in (root.stdout, sub.stdout) for line in text.splitlines() if line.startswith("files:")]
        self.assertEqual(len(files_line), 2)
        self.assertEqual(files_line[0], files_line[1])

    def test_dirty_non_ascii_name_stops_the_write(self):
        write(self.repo, "docs/é.md", f"https://github.com/michael0xf/LMX/blob/{self.O}/docs/a.md\n")
        commit(self.repo, "a file with a non-ASCII name")
        with open(self.repo / "docs/é.md", "a", encoding="utf-8") as out:
            out.write("local edit\n")
        before = snapshot(self.repo)
        result = self.run_relink("--write")
        self.assertEqual(result.returncode, 3, result.stdout + result.stderr)
        self.assertEqual(snapshot(self.repo), before)

    def test_file_changed_after_the_scan_is_not_written(self):
        module = load_relink_module()
        args = argparse.Namespace(report=self.report, new_main=self.N, write=True, gitlab_map=self.gitlab,
                                  prev_map=self.prev, old_repo=self.repo, new_repo=self.repo, old_main=self.O,
                                  report_tsv=None, accept_pins_without_paths=False, allow_dirty=True, scan_dir=None,
                                  extra_map=None, gitlab_repo=None)
        relinker = module.Relinker(args)
        relinker.scan_all()
        with open(self.repo / "docs/links.md", "a", encoding="utf-8") as out:
            out.write("a line added after the scan\n")
        before = snapshot(self.repo)
        with self.assertRaises(SystemExit) as caught:
            relinker.apply()
        self.assertEqual(caught.exception.code, 3)
        self.assertEqual(snapshot(self.repo), before)


if __name__ == "__main__":
    unittest.main()
