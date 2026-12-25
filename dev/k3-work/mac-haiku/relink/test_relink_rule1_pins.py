#!/usr/bin/env python3
"""Tests of rule 1 (old main -> N after the byte check) and of the pinned places (PINS, pin_verdict) of
relink.py. Each test builds its own small repository in a temporary folder and runs relink.py as a subprocess
with the arguments of the real run (run: python3 -B test_relink_rule1_pins.py -v)."""
import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "relink.py"
BASE = "https://github.com/michael0xf/LMX"
LINKS = "docs/links.md"
PIN_A = "tests/viewer/reader_routing.test.mjs"  # PINS entry, JS_PIN
PIN_B = "tests/viewer/source_browser.mjs"       # PINS entry, JS_PIN
PIN_C = "tests/viewer/source_links.test.mjs"    # PINS entry, JS_PIN


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


def git_try(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True)


def new_repo(path):
    path.mkdir(parents=True)
    git(path, "init", "-q")
    git(path, "config", "user.email", "test@example.invalid")
    git(path, "config", "user.name", "test")
    git(path, "config", "commit.gpgsign", "false")
    return path


def write(repo, rel, text):
    path = Path(repo) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def commit_all(repo, message):
    # --allow-empty: a new main may hold the same tree as the old one (rule 1 on a root tree)
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "--allow-empty", "-m", message)
    return git(repo, "rev-parse", "HEAD")


def snapshot(repo):
    return {str(p.relative_to(repo)): p.read_bytes() for p in Path(repo).rglob("*")
            if p.is_file() and ".git" not in p.parts}


class Rule1PinsTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="relink-rule1-pins-"))
        self.repo = new_repo(self.tmp / "repo")
        self.report = self.tmp / "report.json"
        self.report.write_text('{"commits": {}}\n', encoding="utf-8")
        self.runs = 0

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def build(self, old, new, links, pins=None):
        """old: files at the old main. new: changes for N (None deletes a file). pins: files that name the old main
        ({O} is replaced); they go into the commit N, since a file cannot name its own commit. links: lines of
        docs/links.md, committed after N; {BASE}, {O}, {O7}, {N}, {N7} are replaced."""
        for rel, text in old.items():
            write(self.repo, rel, text)
        self.O = commit_all(self.repo, "old main")
        for rel, text in new.items():
            if text is None:
                (self.repo / rel).unlink()
            else:
                write(self.repo, rel, text)
        for rel, text in (pins or {}).items():
            write(self.repo, rel, text.replace("{O}", self.O))
        self.N = commit_all(self.repo, "new main")
        self.N7 = git(self.repo, "rev-parse", "--short=7", self.N)
        body = "\n".join(links)
        for key, value in (("{BASE}", BASE), ("{O7}", self.O[:7]), ("{O}", self.O),
                           ("{N7}", self.N7), ("{N}", self.N)):
            body = body.replace(key, value)
        write(self.repo, LINKS, body + "\n")
        commit_all(self.repo, "links")

    def relink(self, *extra, old_repo=None):
        self.runs += 1
        tsv = self.tmp / f"decisions-{self.runs}.tsv"
        cmd = [sys.executable, "-B", str(SCRIPT), str(self.report), self.N,
               "--new-repo", str(self.repo), "--old-repo", str(old_repo or self.repo),
               "--old-main", self.O, "--report-tsv", str(tsv), *extra]
        result = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        with open(tsv, encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle, delimiter="\t"))
        return result, rows

    def read(self, rel):
        return (self.repo / rel).read_text(encoding="utf-8")

    @staticmethod
    def links_of(rows):
        return sorted((r for r in rows if r["kind"] != "pin"), key=lambda r: int(r["line"]))

    @staticmethod
    def pins_of(rows):
        return {r["file"]: r for r in rows if r["kind"] == "pin"}

    # --- rule 1: the byte check on blob, tree and commit links ---------------------------------

    def test_01_blob_identical_at_old_and_new_is_changed(self):
        self.build(old={"docs/a.md": "alpha\n", "docs/b.md": "beta\n"}, new={"docs/b.md": "beta2\n"},
                   links=["{BASE}/blob/{O}/docs/a.md"])
        result, rows = self.relink("--write")
        self.assertEqual([(r["rule"], r["check"], r["action"]) for r in self.links_of(rows)],
                         [("1", "same", "change")], result.stdout)
        self.assertEqual(self.read(LINKS), f"{BASE}/blob/{self.N}/docs/a.md\n")

    def test_02_blob_that_differs_is_blocked(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={"docs/a.md": "alpha changed\n"},
                   links=["{BASE}/blob/{O}/docs/a.md"])
        before = snapshot(self.repo)
        result, rows = self.relink("--write")
        self.assertEqual([(r["check"], r["action"]) for r in self.links_of(rows)],
                         [("differs", "blocked")], result.stdout)
        self.assertEqual(snapshot(self.repo), before)

    def test_03_file_absent_at_old_is_not_changed(self):
        # the script's label for this case is "blocked" (the docstring says "kept"); either way the file stays
        self.build(old={"docs/a.md": "alpha\n"}, new={"docs/new.md": "fresh\n"},
                   links=["{BASE}/blob/{O}/docs/new.md"])
        before = snapshot(self.repo)
        result, rows = self.relink("--write")
        self.assertEqual([(r["check"], r["action"]) for r in self.links_of(rows)],
                         [("absent-at-old", "blocked")], result.stdout)
        self.assertEqual(snapshot(self.repo), before)

    def test_04_file_absent_at_new_is_blocked(self):
        self.build(old={"docs/a.md": "alpha\n", "docs/gone.md": "gone\n"}, new={"docs/gone.md": None},
                   links=["{BASE}/blob/{O}/docs/gone.md"])
        before = snapshot(self.repo)
        result, rows = self.relink("--write")
        self.assertEqual([(r["check"], r["action"]) for r in self.links_of(rows)],
                         [("absent-at-new", "blocked")], result.stdout)
        self.assertEqual(snapshot(self.repo), before)

    def test_05_root_tree_link_is_changed_when_root_trees_are_equal(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={}, links=["{BASE}/tree/{O}"])
        result, rows = self.relink("--write")
        self.assertEqual([(r["kind"], r["check"], r["action"]) for r in self.links_of(rows)],
                         [("tree", "same", "change")], result.stdout)
        self.assertEqual(self.read(LINKS), f"{BASE}/tree/{self.N}\n")

    def test_06_root_tree_link_is_blocked_when_root_trees_differ_but_subtree_is_same(self):
        # the root tree gets a new root-level file; docs/ is unchanged, so only the subtree link may change
        self.build(old={"docs/a.md": "alpha\n"}, new={"README.md": "root file\n"},
                   links=["{BASE}/tree/{O}", "{BASE}/tree/{O}/docs"])
        result, rows = self.relink("--write")
        self.assertEqual([(r["check"], r["action"]) for r in self.links_of(rows)],
                         [("differs", "blocked"), ("same", "change")], result.stdout)
        self.assertEqual(self.read(LINKS), f"{BASE}/tree/{self.O}\n{BASE}/tree/{self.N}/docs\n")

    def test_07_commit_link_to_old_main_is_blocked_because_it_has_no_path(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={"docs/b.md": "x\n"}, links=["{BASE}/commit/{O}"])
        before = snapshot(self.repo)
        result, rows = self.relink("--write")
        self.assertEqual([(r["kind"], r["check"], r["action"]) for r in self.links_of(rows)],
                         [("commit", "no-path", "blocked")], result.stdout)
        self.assertEqual(snapshot(self.repo), before)

    def test_08_seven_char_abbreviation_stays_seven_and_is_unique(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={"docs/b.md": "beta2\n"},
                   links=["{BASE}/blob/{O7}/docs/a.md"])
        result, rows = self.relink("--write")
        self.assertEqual([(r["token"], r["check"], r["action"]) for r in self.links_of(rows)],
                         [(self.O[:7], "same", "change")], result.stdout)
        self.assertEqual(len(self.N7), 7)
        resolved = git_try(self.repo, "rev-parse", "-q", "--verify", self.N7 + "^{commit}")
        self.assertEqual((resolved.returncode, resolved.stdout.strip()), (0, self.N),
                         "the new 7-character form does not resolve uniquely to N")
        self.assertEqual(self.read(LINKS), f"{BASE}/blob/{self.N7}/docs/a.md\n")

    def test_09_old_commit_missing_from_old_repo_changes_nothing(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={"docs/b.md": "beta2\n"},
                   links=["{BASE}/blob/{O}/docs/a.md", "{BASE}/tree/{O}"],
                   pins={PIN_A: 'const ref = "{O}";\nconst p = "docs/a.md";\n'})
        other = new_repo(self.tmp / "other")
        write(other, "unrelated.txt", "x\n")
        commit_all(other, "unrelated")
        before = snapshot(self.repo)
        result, rows = self.relink("--write", old_repo=other)
        self.assertIn("old repo commit MISSING", result.stdout)
        self.assertEqual([(r["check"], r["action"]) for r in self.links_of(rows)],
                         [("old-commit-missing", "blocked"), ("old-commit-missing", "blocked")], result.stdout)
        pin = self.pins_of(rows)[PIN_A]
        self.assertEqual((pin["check"], pin["action"]), ("blocked", "blocked"), result.stdout)
        self.assertEqual(snapshot(self.repo), before)

    # --- rule 1: how the path is read from the link -----------------------------------------

    def test_10_anchor_and_query_are_kept_and_the_path_is_compared(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={"docs/b.md": "x\n"},
                   links=["{BASE}/blob/{O}/docs/a.md#L10-L20", "{BASE}/blob/{O}/docs/a.md?plain=1"])
        result, rows = self.relink("--write")
        self.assertEqual([(r["check"], r["action"]) for r in self.links_of(rows)],
                         [("same", "change"), ("same", "change")], result.stdout)
        self.assertEqual(self.read(LINKS), f"{BASE}/blob/{self.N}/docs/a.md#L10-L20\n"
                                           f"{BASE}/blob/{self.N}/docs/a.md?plain=1\n")

    def test_11_percent_encoded_space_in_path_is_decoded_for_the_check(self):
        self.build(old={"docs/my file.md": "spaced\n", "docs/b.md": "beta\n"}, new={"docs/b.md": "beta2\n"},
                   links=["{BASE}/blob/{O}/docs/my%20file.md"])
        result, rows = self.relink("--write")
        self.assertEqual([(r["check"], r["action"]) for r in self.links_of(rows)],
                         [("same", "change")], result.stdout)
        self.assertEqual(self.read(LINKS), f"{BASE}/blob/{self.N}/docs/my%20file.md\n")

    def test_12_full_stop_after_a_link_is_kept(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={},
                   links=["See {BASE}/blob/{O}/docs/a.md.", "{BASE}/tree/{O}."])
        result, rows = self.relink("--write")
        self.assertEqual([(r["check"], r["action"]) for r in self.links_of(rows)],
                         [("same", "change"), ("same", "change")], result.stdout)
        self.assertEqual(self.read(LINKS), f"See {BASE}/blob/{self.N}/docs/a.md.\n{BASE}/tree/{self.N}.\n")

    def test_13_percent_encoded_hash_in_path_is_decoded_before_the_check(self):
        # the file is docs/c#.md at both commits; GitHub writes it as c%23.md. Expected: changed.
        self.build(old={"docs/c#.md": "hash\n", "docs/b.md": "beta\n"}, new={"docs/b.md": "beta2\n"},
                   links=["{BASE}/blob/{O}/docs/c%23.md"])
        result, rows = self.relink("--write")
        self.assertEqual([(r["rule"], r["check"], r["action"]) for r in self.links_of(rows)],
                         [("1", "same", "change")], result.stdout)
        self.assertEqual(self.read(LINKS), f"{BASE}/blob/{self.N}/docs/c%23.md\n")

    # --- pinned places: PINS and pin_verdict ------------------------------------------------

    def test_14_let_and_var_pins_are_changed_like_const(self):
        self.build(old={"docs/a.md": "alpha\n", "docs/b.md": "beta\n"}, new={},
                   links=["no links here"],
                   pins={PIN_A: 'let ref = "{O}";\nconst p = "docs/a.md";\n',
                         PIN_B: 'var PIN = "{O}";\nconst HEADER = "docs/b.md";\n'})
        result, rows = self.relink("--write")
        pins = self.pins_of(rows)
        self.assertEqual((pins[PIN_A]["check"], pins[PIN_A]["action"]), ("changed", "change"), result.stdout)
        self.assertEqual((pins[PIN_B]["check"], pins[PIN_B]["action"]), ("changed", "change"), result.stdout)
        self.assertEqual(self.read(PIN_A), f'let ref = "{self.N}";\nconst p = "docs/a.md";\n')
        self.assertEqual(self.read(PIN_B), f'var PIN = "{self.N}";\nconst HEADER = "docs/b.md";\n')

    def test_15_two_pins_in_one_file_are_both_changed(self):
        self.build(old={"docs/a.md": "alpha\n", "docs/b.md": "beta\n"}, new={"docs/b.md": "beta2\n"},
                   links=["no links here"],
                   pins={PIN_C: 'const ref = "{O}";\nconst PIN = "{O}";\nconst p = "docs/a.md";\n'})
        result, rows = self.relink("--write")
        pins = [r for r in rows if r["kind"] == "pin"]
        self.assertEqual([(r["check"], r["action"]) for r in pins],
                         [("changed", "change"), ("changed", "change")], result.stdout)
        self.assertEqual(self.read(PIN_C),
                         f'const ref = "{self.N}";\nconst PIN = "{self.N}";\nconst p = "docs/a.md";\n')

    def test_16_pin_whose_named_path_differs_is_blocked_with_or_without_the_flag(self):
        self.build(old={"docs/a.md": "alpha\n", "docs/b.md": "beta\n"}, new={"docs/b.md": "beta2\n"},
                   links=["no links here"],
                   pins={PIN_B: 'const PIN = "{O}";\nconst HEADER = "docs/b.md";\n'})
        before = snapshot(self.repo)
        for extra in ([], ["--accept-pins-without-paths"]):
            with self.subTest(flags=extra):
                result, rows = self.relink("--write", *extra)
                pin = self.pins_of(rows)[PIN_B]
                self.assertEqual((pin["check"], pin["action"]), ("blocked", "blocked"), result.stdout)
                self.assertEqual(snapshot(self.repo), before)

    def test_17_pin_with_no_path_is_kept_without_the_flag(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={}, links=["no links here"],
                   pins={PIN_A: 'const ref = "{O}";\nconst label = "hello world";\n'})
        before = snapshot(self.repo)
        result, rows = self.relink("--write")
        pin = self.pins_of(rows)[PIN_A]
        self.assertEqual((pin["check"], pin["action"]), ("keep", "keep"), result.stdout)
        self.assertEqual(snapshot(self.repo), before)

    def test_18_pin_with_no_path_is_changed_only_with_the_flag(self):
        self.build(old={"docs/a.md": "alpha\n"}, new={}, links=["no links here"],
                   pins={PIN_A: 'const ref = "{O}";\nconst label = "hello world";\n'})
        result, rows = self.relink("--write", "--accept-pins-without-paths")
        pin = self.pins_of(rows)[PIN_A]
        self.assertEqual((pin["check"], pin["action"]), ("changed", "change"), result.stdout)
        self.assertEqual(self.read(PIN_A), f'const ref = "{self.N}";\nconst label = "hello world";\n')

    def test_19_pin_naming_a_path_missing_at_old_is_blocked(self):
        # the rule says a path missing on one side is kept; pin_verdict drops literals absent at the old commit
        self.build(old={"docs/a.md": "alpha\n"}, new={"docs/only-new.md": "fresh\n"}, links=["no links here"],
                   pins={PIN_C: 'const ref = "{O}";\nconst p = "docs/a.md";\nconst q = "docs/only-new.md";\n'})
        before = snapshot(self.repo)
        result, rows = self.relink("--write")
        pin = self.pins_of(rows)[PIN_C]
        self.assertEqual(pin["action"], "blocked", result.stdout)
        self.assertEqual(snapshot(self.repo), before)

    def test_20_pin_naming_a_path_with_a_space_that_differs_is_blocked(self):
        # pin_verdict skips every literal that contains a space; the path "docs/my file.md" differs
        self.build(old={"docs/a.md": "alpha\n", "docs/my file.md": "one\n"}, new={"docs/my file.md": "two\n"},
                   links=["no links here"],
                   pins={PIN_C: 'const ref = "{O}";\nconst p = "docs/a.md";\nconst q = "docs/my file.md";\n'})
        before = snapshot(self.repo)
        result, rows = self.relink("--write")
        pin = self.pins_of(rows)[PIN_C]
        self.assertEqual(pin["action"], "blocked", result.stdout)
        self.assertEqual(snapshot(self.repo), before)


if __name__ == "__main__":
    unittest.main()
