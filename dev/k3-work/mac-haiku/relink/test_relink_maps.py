#!/usr/bin/env python3
"""Tests of relink.py's maps and classification: rules 2 to 5, dropped_frontiers, gone, and N from the report.

Each test builds its own small repository in a temporary folder and runs relink.py as a subprocess with the
arguments of the real run (--new-repo, --old-main, --prev-map, --gitlab-map, --report-tsv). Nothing is written
outside the temporary folders. Run: python3 -B test_relink_maps.py -v
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "relink.py"
GH = "https://github.com/michael0xf/LMX"
GL = "https://gitlab.com/michael0xf/lmx/-/"
LINKS = "docs/links.md"
DEFAULT = object()


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def write(repo, rel, text):
    path = Path(repo) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def fake(label):
    """A well-formed SHA that no commit of the temporary repositories has."""
    return hashlib.sha1(label.encode("utf-8")).hexdigest()


class MapTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="relink-maps-"))
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        git(self.repo, "config", "user.email", "test@example.invalid")
        git(self.repo, "config", "user.name", "test")
        git(self.repo, "config", "commit.gpgsign", "false")
        git(self.repo, "config", "core.hooksPath", "/dev/null")
        write(self.repo, "docs/a.md", "alpha\n")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "-m", "old main")
        self.O = git(self.repo, "rev-parse", "HEAD")
        self.tree = git(self.repo, "rev-parse", self.O + "^{tree}")
        self.N = self.mk("new main", self.O)
        self.A2 = self.mk("new a2")
        self.A3 = self.mk("new a3")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def mk(self, label, parent=None):
        """A commit with the old main's tree; the message makes each SHA distinct."""
        cmd = ["git", "-C", str(self.repo), "commit-tree"]
        if parent:
            cmd += ["-p", parent]
        cmd += [self.tree, "-m", label]
        return subprocess.run(cmd, check=True, capture_output=True, text=True).stdout.strip()

    def set_links(self, lines):
        """Commit docs/links.md with one link per line: line n is lines[n - 1]."""
        write(self.repo, LINKS, "\n".join(lines) + "\n")
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "--allow-empty", "-m", "links")

    def links(self):
        return (self.repo / LINKS).read_text(encoding="utf-8").splitlines()

    def rows(self):
        """The TSV rows of the last run that are links in docs/links.md, keyed by line number."""
        lines = (self.tmp / "decisions.tsv").read_text(encoding="utf-8").splitlines()
        header = lines[0].split("\t")
        out = {}
        for text in lines[1:]:
            row = dict(zip(header, text.split("\t")))
            if row["file"] == LINKS and row["kind"] != "pin":
                out[int(row["line"])] = row
        return out

    def run_relink(self, report, *extra, n=DEFAULT, prev=None, gitlab=None):
        """Run relink.py as the real run does. n=None leaves N out, so N comes from the report."""
        if n is DEFAULT:
            n = self.N
        report_path = self.tmp / "report.json"
        report_path.write_text(json.dumps(report), encoding="utf-8")
        cmd = [sys.executable, "-B", str(SCRIPT), str(report_path)]
        if n is not None:
            cmd.append(n)
        cmd += ["--new-repo", str(self.repo), "--old-main", self.O,
                "--report-tsv", str(self.tmp / "decisions.tsv")]
        if prev is not None:
            prev_path = self.tmp / "prev.json"
            prev_path.write_text(json.dumps({"commits": prev}), encoding="utf-8")
            cmd += ["--prev-map", str(prev_path)]
        if gitlab is not None:
            gitlab_path = self.tmp / "gitlab.json"
            gitlab_path.write_text(json.dumps({"commits": gitlab}), encoding="utf-8")
            cmd += ["--gitlab-map", str(gitlab_path)]
        cmd += list(extra)
        return subprocess.run(cmd, capture_output=True, text=True)


class RelinkMapsTest(MapTestCase):

    # rule 2: a SHA in the report's commits

    def test_full_sha_in_report_is_replaced_by_its_new_sha(self):
        old = self.mk("old a")
        self.set_links([f"{GH}/commit/{old}"])
        result = self.run_relink({"N": self.N, "commits": {old: self.A2}}, "--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        row = self.rows()[1]
        self.assertEqual((row["rule"], row["action"], row["target"]), ("2", "change", self.A2))
        self.assertEqual(self.links(), [f"{GH}/commit/{self.A2}"])

    def test_short_sha_in_report_stays_short_and_resolves_in_new_repo(self):
        old = self.mk("old a")
        self.set_links([f"{GH}/commit/{old[:9]}", f"{GH}/blob/{old[:12]}/docs/a.md"])
        result = self.run_relink({"N": self.N, "commits": {old: self.A2}}, "--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        new9 = git(self.repo, "rev-parse", "--short=9", self.A2)
        new12 = git(self.repo, "rev-parse", "--short=12", self.A2)
        self.assertEqual(self.links(), [f"{GH}/commit/{new9}", f"{GH}/blob/{new12}/docs/a.md"])
        for token in (new9, new12):
            self.assertEqual(git(self.repo, "rev-parse", "--verify", token + "^{commit}"), self.A2)
        rows = self.rows()
        self.assertEqual([(rows[i]["rule"], rows[i]["action"], rows[i]["full"]) for i in (1, 2)],
                         [("2", "change", old), ("2", "change", old)])

    def test_short_sha_matching_two_keys_is_ambiguous_and_kept(self):
        key1 = "a1b2c3d" + "0" * 33
        key2 = "a1b2c3d" + "1" * 33
        self.set_links([f"{GH}/commit/a1b2c3d"])
        before = self.links()
        result = self.run_relink({"N": self.N, "commits": {key1: self.A2, key2: self.A3}}, "--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        row = self.rows()[1]
        self.assertEqual((row["rule"], row["action"], row["reason"]), ("5", "keep", "ambiguous"))
        self.assertEqual(self.links(), before)

    # N: from the report, or from the argument, which must agree

    def test_n_is_read_from_report_when_omitted(self):
        old = self.mk("old a")
        self.set_links([f"{GH}/commit/{old}", f"{GH}/commit/{self.N}"])
        report = {"N": self.N, "commits": {old: self.A2}}
        result = self.run_relink(report, n=None)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.splitlines()[0], f"N {self.N}")
        rows = self.rows()
        self.assertEqual((rows[1]["rule"], rows[1]["action"]), ("2", "change"))
        self.assertEqual((rows[2]["rule"], rows[2]["action"]), ("0", "keep"))
        upper = self.run_relink(report, n=self.N.upper())
        self.assertEqual(upper.returncode, 0, upper.stderr)
        self.assertEqual(upper.stdout.splitlines()[0], f"N {self.N}")

    def test_n_given_different_from_report_n_exits_2(self):
        self.set_links([f"{GH}/commit/{self.N}"])
        before = self.links()
        result = self.run_relink({"N": self.N, "commits": {}}, "--write", n=self.A2)
        self.assertEqual(result.returncode, 2)
        self.assertIn("differs", result.stderr)
        self.assertEqual(self.links(), before)

    def test_report_without_n_and_no_argument_exits_2(self):
        self.set_links([f"{GH}/commit/{self.N}"])
        result = self.run_relink({"commits": {}}, n=None)
        self.assertEqual(result.returncode, 2)
        self.assertIn("must be a full 40-hex", result.stderr)

    # rule 3: a SHA in --prev-map (11 December), then the report

    def test_prev_map_sha_whose_11dec_sha_is_in_report_is_rule_3(self):
        orig = self.mk("orig p")
        dec11 = self.mk("11-Dec y")
        self.set_links([f"{GH}/commit/{orig}", f"{GH}/tree/{orig[:10]}/docs"])
        result = self.run_relink({"N": self.N, "commits": {dec11: self.A2}}, "--write", prev={orig: dec11})
        self.assertEqual(result.returncode, 0, result.stderr)
        short10 = git(self.repo, "rev-parse", "--short=10", self.A2)
        self.assertEqual(self.links(), [f"{GH}/commit/{self.A2}", f"{GH}/tree/{short10}/docs"])
        rows = self.rows()
        self.assertEqual([(rows[i]["rule"], rows[i]["action"], rows[i]["target"]) for i in (1, 2)],
                         [("3", "change", self.A2), ("3", "change", self.A2)])

    # rule 4: a cut commit with a GitLab entry

    def test_prev_map_sha_cut_but_in_gitlab_map_gets_gitlab_link(self):
        orig = self.mk("orig p")
        dec11 = self.mk("11-Dec y")  # cut: null in the report
        gl = self.mk("gitlab y")
        self.set_links([f"{GH}/blob/{orig}/docs/a.md#L3", f"{GH}/blob/{orig[:8]}/docs/a.md"])
        result = self.run_relink({"N": self.N, "commits": {dec11: None}}, "--write",
                                 prev={orig: dec11}, gitlab={dec11: gl})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.links(), [f"{GL}blob/{gl}/docs/a.md#L3", f"{GL}blob/{gl}/docs/a.md"])
        rows = self.rows()
        self.assertEqual([(rows[i]["rule"], rows[i]["action"], rows[i]["target"]) for i in (1, 2)],
                         [("4", "change", gl), ("4", "change", gl)])

    def test_commit_in_report_and_gitlab_map_takes_rule_2(self):
        old = self.mk("old a")
        gl = self.mk("gitlab a")
        self.set_links([f"{GH}/commit/{old}", f"{GH}/commit/{old[:8]}"])
        result = self.run_relink({"N": self.N, "commits": {old: self.A2}}, "--write", gitlab={old: gl})
        self.assertEqual(result.returncode, 0, result.stderr)
        short8 = git(self.repo, "rev-parse", "--short=8", self.A2)
        self.assertEqual(self.links(), [f"{GH}/commit/{self.A2}", f"{GH}/commit/{short8}"])
        rows = self.rows()
        self.assertEqual([(rows[i]["rule"], rows[i]["target"]) for i in (1, 2)],
                         [("2", self.A2), ("2", self.A2)])

    # dropped_frontiers and gone

    def test_dropped_frontier_without_gitlab_entry_is_kept_and_called_cut(self):
        cut = self.mk("cut d")
        links = [f"{GH}/commit/{cut}", f"{GH}/blob/{cut[:7]}/docs/a.md"]
        for label, gitlab in (("no GitLab entry", None), ("GitLab entry is null", {cut: None})):
            with self.subTest(gitlab=label):
                self.set_links(links)
                before = self.links()
                result = self.run_relink({"N": self.N, "commits": {}, "dropped_frontiers": {cut: []}},
                                         "--write", gitlab=gitlab)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(self.links(), before)
                rows = self.rows()
                for i in (1, 2):
                    self.assertEqual((rows[i]["rule"], rows[i]["action"]), ("5", "keep"))
                    self.assertIn("cut", rows[i]["reason"])
                    self.assertEqual(rows[i]["full"], cut)

    def test_dropped_frontier_with_gitlab_entry_gives_full_gitlab_sha_for_every_link_kind(self):
        cut = self.mk("cut d")
        gl = self.mk("gitlab d")
        self.set_links([
            f"{GH}/blob/{cut[:10]}/docs/a.md#L2-L4",
            f"{GH}/tree/{cut[:10]}/docs",
            f"{GH}/commit/{cut[:7]}",
            f"{GH}/raw/{cut[:7]}/docs/a.md",
            f"https://raw.githubusercontent.com/michael0xf/LMX/{cut}/docs/a.md",
        ])
        result = self.run_relink({"N": self.N, "commits": {}, "dropped_frontiers": {cut: []}},
                                 "--write", gitlab={cut: gl})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.links(), [
            f"{GL}blob/{gl}/docs/a.md#L2-L4",
            f"{GL}tree/{gl}/docs",
            f"{GL}commit/{gl}",
            f"{GL}raw/{gl}/docs/a.md",
            f"{GL}raw/{gl}/docs/a.md",
        ])
        rows = self.rows()
        for i in range(1, 6):
            self.assertEqual((rows[i]["rule"], rows[i]["action"], rows[i]["full"], rows[i]["target"]),
                             ("4", "change", cut, gl))

    def test_gone_commit_with_gitlab_entry_is_rule_4_and_without_is_cut(self):
        gone1, gone2 = fake("gone-1"), fake("gone-2")
        gl1 = fake("gitlab-of-gone-1")
        self.set_links([f"{GH}/blob/{gone1}/docs/a.md", f"{GH}/commit/{gone2[:10]}"])
        result = self.run_relink({"N": self.N, "commits": {}, "gone": [gone1, gone2]},
                                 "--write", gitlab={gone1: gl1})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.links(), [f"{GL}blob/{gl1}/docs/a.md", f"{GH}/commit/{gone2[:10]}"])
        rows = self.rows()
        self.assertEqual((rows[1]["rule"], rows[1]["action"]), ("4", "change"))
        self.assertEqual((rows[2]["rule"], rows[2]["action"], rows[2]["full"]), ("5", "keep", gone2))
        self.assertIn("cut", rows[2]["reason"])

    # report values that are null, and links that are already new

    def test_report_null_value_is_cut_and_never_a_new_sha(self):
        cut = self.mk("null c")
        self.set_links([f"{GH}/commit/{cut}", f"{GH}/commit/{cut[:9]}"])
        before = self.links()
        result = self.run_relink({"N": self.N, "commits": {cut: None}}, "--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.links(), before)
        self.assertIn("nothing to write", result.stdout)
        rows = self.rows()
        for i in (1, 2):
            self.assertEqual((rows[i]["rule"], rows[i]["action"], rows[i]["target"]), ("5", "keep", ""))

    def test_report_null_value_reason_says_cut(self):
        cut = self.mk("null c")
        self.set_links([f"{GH}/commit/{cut}"])
        result = self.run_relink({"N": self.N, "commits": {cut: None}})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("cut", self.rows()[1]["reason"])

    def test_links_already_at_n_or_at_a_report_value_are_kept(self):
        old = self.mk("old a")
        self.set_links([f"{GH}/commit/{self.N}", f"{GH}/commit/{self.N[:10]}",
                        f"{GH}/commit/{self.A2}", f"{GH}/blob/{self.A2[:9]}/docs/a.md"])
        before = self.links()
        result = self.run_relink({"N": self.N, "commits": {old: self.A2}}, "--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.links(), before)
        self.assertIn("nothing to write", result.stdout)
        rows = self.rows()
        self.assertEqual([(rows[i]["rule"], rows[i]["action"], rows[i]["target"]) for i in (1, 2, 3, 4)],
                         [("0", "keep", self.N), ("0", "keep", self.N),
                          ("0", "keep", self.A2), ("0", "keep", self.A2)])

    def test_second_write_finds_nothing_to_write(self):
        old = self.mk("old a")
        orig = self.mk("orig p")
        orig2 = self.mk("orig p2")
        dec11 = self.mk("11-Dec y")
        dec11b = self.mk("11-Dec y2")
        gl = self.mk("gitlab y2")
        cut = self.mk("cut d")
        self.set_links([f"{GH}/commit/{old}", f"{GH}/blob/{orig[:9]}/docs/a.md", f"{GH}/tree/{orig2}/docs",
                        f"{GH}/commit/{cut[:7]}", f"{GH}/commit/{self.N}"])
        report = {"N": self.N, "commits": {old: self.A2, dec11: self.A3, dec11b: None},
                  "dropped_frontiers": {cut: []}}
        prev, gitlab = {orig: dec11, orig2: dec11b}, {dec11b: gl}
        first = self.run_relink(report, "--write", prev=prev, gitlab=gitlab)
        self.assertEqual(first.returncode, 0, first.stderr)
        short9 = git(self.repo, "rev-parse", "--short=9", self.A3)
        self.assertEqual(self.links(), [f"{GH}/commit/{self.A2}", f"{GH}/blob/{short9}/docs/a.md",
                                         f"{GL}tree/{gl}/docs", f"{GH}/commit/{cut[:7]}",
                                         f"{GH}/commit/{self.N}"])
        once = self.links()
        second = self.run_relink(report, "--write", prev=prev, gitlab=gitlab)
        self.assertEqual(second.returncode, 0, second.stderr)
        self.assertIn("nothing to write", second.stdout)
        self.assertEqual(self.links(), once)

    # found nowhere

    def test_sha_found_nowhere_is_kept_and_reported_unknown(self):
        nowhere = fake("nowhere")
        self.set_links([f"{GH}/blob/{nowhere}/docs/a.md", f"{GH}/commit/{nowhere[:7]}"])
        before = self.links()
        result = self.run_relink({"N": self.N, "commits": {}}, "--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.links(), before)
        rows = self.rows()
        for i in (1, 2):
            self.assertEqual((rows[i]["rule"], rows[i]["action"], rows[i]["reason"]), ("5", "keep", "unknown"))

    def test_prev_map_sha_whose_11dec_sha_is_nowhere_is_kept(self):
        orig = self.mk("orig p")
        dec11 = fake("11-Dec nowhere")
        self.set_links([f"{GH}/commit/{orig}", f"{GH}/commit/{orig[:8]}"])
        before = self.links()
        result = self.run_relink({"N": self.N, "commits": {}}, "--write", prev={orig: dec11})
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.links(), before)
        rows = self.rows()
        for i in (1, 2):
            self.assertEqual((rows[i]["rule"], rows[i]["action"]), ("5", "keep"))

    def test_report_value_absent_from_new_repo_does_not_rewrite_the_link(self):
        old = self.mk("old a")
        absent = fake("absent from the new repository")
        self.set_links([f"{GH}/commit/{old[:9]}", f"{GH}/commit/{old}"])
        before = self.links()
        result = self.run_relink({"N": self.N, "commits": {old: absent}}, "--write")
        self.assertEqual(result.returncode, 0, result.stderr)
        after = self.links()
        with self.subTest("short link"):
            self.assertEqual(after[0], before[0])
        with self.subTest("full link"):
            self.assertEqual(after[1], before[1])


if __name__ == "__main__":
    unittest.main()
