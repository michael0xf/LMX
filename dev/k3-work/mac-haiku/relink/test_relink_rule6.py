#!/usr/bin/env python3
"""Rule 6 of relink.py: a commit that no map knows is linked to its GitLab commit (the map from resolve_unmapped.py)
when the file at the link's path is the same object in both commits. Run: python3 -B test_relink_rule6.py -v"""
import csv
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "relink.py"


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


class Rule6Test(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="relink-rule6-"))
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        self.gl = self.tmp / "gitlab"
        self.gl.mkdir()
        for folder in (self.repo, self.gl):
            git(folder, "init", "-q")
            git(folder, "config", "user.email", "test@example.invalid")
            git(folder, "config", "user.name", "test")
        # the old history: O is the old main, Q and P are commits no map knows
        write(self.repo, "docs/x.md", "alpha\n")
        write(self.repo, "docs/y.md", "beta\n")
        self.O = commit(self.repo, "old main")
        write(self.repo, "docs/only-q.md", "q\n")
        self.Q = commit(self.repo, "unknown commit Q")
        git(self.repo, "checkout", "-q", self.O)
        write(self.repo, "docs/z.md", "z1\n")
        self.P = commit(self.repo, "unknown commit P")
        git(self.repo, "checkout", "-q", self.O)
        write(self.repo, "docs/y.md", "beta2\n")
        self.N = commit(self.repo, "new main")
        # GitLab: G1 mirrors Q's files that the links name (x and only-q); G2 mirrors P with x changed, z the same
        write(self.gl, "docs/x.md", "alpha\n")
        write(self.gl, "docs/only-q.md", "q\n")
        self.G1 = commit(self.gl, "gitlab of Q")
        write(self.gl, "docs/x.md", "gitlab x\n")
        write(self.gl, "docs/z.md", "z1\n")
        self.G2 = commit(self.gl, "gitlab of P")
        # the links live in a tracked file of the checkout
        write(self.repo, "docs/links.md", "\n".join([
            f"https://github.com/michael0xf/LMX/blob/{self.Q}/docs/x.md",               # 1 same: changed
            f"https://github.com/michael0xf/LMX/blob/{self.Q}/docs/only-q.md",          # 2 same: changed
            f"https://github.com/michael0xf/LMX/blob/{self.Q}/docs/y.md",               # 3 absent at GitLab: kept
            f"https://github.com/michael0xf/LMX/blob/{self.P}/docs/x.md",               # 4 differs: kept
            f"https://github.com/michael0xf/LMX/blob/{self.P}/docs/z.md",               # 5 same: changed
            f"https://github.com/michael0xf/LMX/blob/{self.Q[:12]}/docs/only-q.md",     # 6 short SHA: changed
            f"https://github.com/michael0xf/LMX/commit/{self.Q}",                       # 7 commit link: no path, kept
            "https://github.com/michael0xf/LMX/blob/0123456789ab/docs/x.md",           # 8 the stub: kept
        ]) + "\n")
        commit(self.repo, "links")
        (self.tmp / "report.json").write_text('{"commits": {}}\n', encoding="utf-8")
        (self.tmp / "gitlab-map.json").write_text('{"commits": {}}\n', encoding="utf-8")
        (self.tmp / "extra.json").write_text(json.dumps({"commits": {self.Q: self.G1, self.P: self.G2}}), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def run_relink(self, *extra):
        cmd = [sys.executable, "-B", str(SCRIPT), str(self.tmp / "report.json"), self.N,
               "--new-repo", str(self.repo), "--old-repo", str(self.repo), "--old-main", self.O,
               "--gitlab-map", str(self.tmp / "gitlab-map.json"), "--extra-map", str(self.tmp / "extra.json"),
               "--gitlab-repo", str(self.gl), *extra]
        return subprocess.run(cmd, capture_output=True, text=True)

    def test_each_link_gets_its_rule_6_outcome(self):
        tsv = self.tmp / "decisions.tsv"
        result = self.run_relink("--report-tsv", str(tsv))
        self.assertEqual(result.returncode, 0, result.stderr)
        with open(tsv, encoding="utf-8") as handle:
            rows = {int(r["line"]): r for r in csv.DictReader(handle, delimiter="\t") if r["file"] == "docs/links.md"}
        self.assertEqual((rows[1]["rule"], rows[1]["action"], rows[1]["check"]), ("6", "change", "same"))
        self.assertEqual((rows[2]["rule"], rows[2]["action"], rows[2]["check"]), ("6", "change", "same"))
        self.assertEqual((rows[3]["rule"], rows[3]["action"], rows[3]["check"]), ("6", "blocked", "absent-at-new"))
        self.assertEqual((rows[4]["rule"], rows[4]["action"], rows[4]["check"]), ("6", "blocked", "differs"))
        self.assertEqual((rows[5]["rule"], rows[5]["action"], rows[5]["check"]), ("6", "change", "same"))
        self.assertEqual((rows[6]["rule"], rows[6]["action"], rows[6]["target"]), ("6", "change", self.G1))
        self.assertEqual((rows[7]["rule"], rows[7]["action"], rows[7]["check"]), ("6", "blocked", "no-path"))
        self.assertEqual((rows[8]["rule"], rows[8]["action"]), ("5", "keep"))

    def test_write_changes_only_the_checked_links(self):
        result = self.run_relink("--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        after = (self.repo / "docs/links.md").read_text(encoding="utf-8").splitlines()
        gitlab = "https://gitlab.com/michael0xf/lmx/-/blob"
        self.assertEqual(after[0], f"{gitlab}/{self.G1}/docs/x.md")
        self.assertEqual(after[1], f"{gitlab}/{self.G1}/docs/only-q.md")
        self.assertEqual(after[2], f"https://github.com/michael0xf/LMX/blob/{self.Q}/docs/y.md")
        self.assertEqual(after[3], f"https://github.com/michael0xf/LMX/blob/{self.P}/docs/x.md")
        self.assertEqual(after[4], f"{gitlab}/{self.G2}/docs/z.md")
        self.assertEqual(after[5], f"{gitlab}/{self.G1}/docs/only-q.md")
        self.assertEqual(after[6], f"https://github.com/michael0xf/LMX/commit/{self.Q}")
        self.assertEqual(after[7], "https://github.com/michael0xf/LMX/blob/0123456789ab/docs/x.md")

    def test_without_the_gitlab_repository_rule_6_keeps_everything(self):
        cmd = [sys.executable, "-B", str(SCRIPT), str(self.tmp / "report.json"), self.N, "--new-repo", str(self.repo),
               "--old-repo", str(self.repo), "--old-main", self.O, "--extra-map", str(self.tmp / "extra.json")]
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("nothing was written", result.stdout)
        self.assertNotIn("written:", result.stdout)


    def test_relative_literal_in_a_pinned_file_does_not_crash(self):
        # a relative path in a pinned file used to end the batch process (git: "relative path syntax ..."); now it is skipped
        write(self.repo, "tests/viewer/reader_routing.test.mjs", f'const ref = "{self.O}";\nconst r = "../docs/x.md";\n')
        commit(self.repo, "pin with a relative literal")
        result = self.run_relink()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("BrokenPipeError", result.stderr)


if __name__ == "__main__":
    unittest.main()
