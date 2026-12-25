#!/usr/bin/env python3
"""Parsing and file-handling tests of relink.py: URL_RE, TAIL_RE, path_of, scan_all and apply.

Each test builds its own git repository in a folder made by tempfile.mkdtemp(), runs relink.py as a
subprocess with the arguments of the real run (--old-repo, --new-repo, --old-main, --gitlab-map,
--prev-map, --report-tsv), and checks the outcome. Only the temporary folders are written.
Run: python3 -B test_relink_parsing.py -v
A failing test is a finding: relink.py itself is not changed here.
"""
import csv
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "relink.py"
URL = "https://github.com/michael0xf/LMX"
CUT = "c" * 40     # a commit cut from GitHub: rule 4, found in the GitLab map
CUT_GL = "d" * 40  # the same commit on the GitLab branch
# no GIT_* variable from the caller may point git at another repository
CLEAN_ENV = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True,
                            encoding="utf-8", env=CLEAN_ENV)
    return result.stdout.strip()


def put(root, rel, value):
    """Write one file: str (UTF-8), bytes as they are, or ("symlink", target)."""
    path = Path(root) / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(value, tuple):
        os.symlink(value[1], path)
    elif isinstance(value, str):
        path.write_bytes(value.encode("utf-8"))
    else:
        path.write_bytes(value)


def snapshot(root):
    """All files and symlinks under root, except .git: path -> bytes, or ("symlink", target)."""
    root = Path(root)
    out = {}
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if ".git" in rel.parts:
            continue
        if path.is_symlink():
            out[str(rel)] = ("symlink", os.readlink(path))
        elif path.is_file():
            out[str(rel)] = path.read_bytes()
    return out


class RelinkParsingTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="relink-parse-"))
        self.repo = self.tmp / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        for key, value in (("user.email", "test@example.invalid"), ("user.name", "test"),
                           ("commit.gpgsign", "false"), ("core.autocrlf", "false"),
                           ("core.hooksPath", str(self.tmp / "no-hooks"))):
            git(self.repo, "config", key, value)
        (self.tmp / "report.json").write_text('{"commits": {}}\n', encoding="utf-8")
        (self.tmp / "prev.json").write_text('{"commits": {}}\n', encoding="utf-8")
        (self.tmp / "gitlab.json").write_text(json.dumps({"commits": {CUT: CUT_GL}}) + "\n", encoding="utf-8")
        self.O = ""
        self.N = ""

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    # --- building the repository -------------------------------------------------------

    def commit(self, files, message):
        for rel, value in files.items():
            put(self.repo, rel, value)
        git(self.repo, "add", "-A")
        git(self.repo, "commit", "-q", "--no-verify", "-m", message)
        return git(self.repo, "rev-parse", "HEAD")

    def old_main(self, files):
        self.O = self.commit(files, "old main")
        return self.O

    def new_main(self, files):
        self.N = self.commit(files, "new main")
        return self.N

    # --- running and reading -----------------------------------------------------------

    def relink(self, *extra):
        cmd = [sys.executable, "-B", str(SCRIPT), str(self.tmp / "report.json"), self.N,
               "--new-repo", str(self.repo), "--old-repo", str(self.repo), "--old-main", self.O,
               "--gitlab-map", str(self.tmp / "gitlab.json"), "--prev-map", str(self.tmp / "prev.json"),
               "--report-tsv", str(self.tmp / "decisions.tsv"), *extra]
        return subprocess.run(cmd, capture_output=True, encoding="utf-8", errors="replace", env=CLEAN_ENV)

    def read(self, rel):
        return (self.repo / rel).read_bytes()

    def decisions(self, rel):
        path = self.tmp / "decisions.tsv"
        if not path.exists():
            return "  (no decisions file)"
        with open(path, encoding="utf-8") as handle:
            rows = [r for r in csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)
                    if r["file"] == rel]
        if not rows:
            return "  (no rows for this file)"
        return "\n".join(f"  line {r['line']} kind {r['kind']} rule {r['rule']} action {r['action']} "
                         f"check {r['check']} reason {r['reason']}" for r in rows)

    def context(self, result, rel):
        summary = [line for line in result.stdout.splitlines() if line.startswith(("URL links", "files:"))]
        return (f"exit {result.returncode}; " + " | ".join(summary) + "\n"
                f"stderr: {result.stderr.strip()[:300]}\n"
                f"decisions for {rel}:\n{self.decisions(rel)}")

    def assert_written(self, rel, expected, result):
        self.assertEqual(result.returncode, 0, self.context(result, rel))
        self.assertEqual(self.read(rel), expected, self.context(result, rel))

    # --- tests of link parsing ---------------------------------------------------------

    def test_01_two_links_on_one_line_both_change(self):
        """Two links on one line: each is found and changed; the text between them stays."""
        O = self.old_main({"docs/a.md": "alpha\n", "docs/b.md": "beta\n"})
        text = f"see {URL}/blob/{O}/docs/a.md and {URL}/blob/{O}/docs/b.md end\n"
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_02_link_inside_fenced_code_block_is_changed(self):
        """No markdown parser: a link inside a fenced block is changed like any other text (as designed)."""
        O = self.old_main({"docs/a.md": "alpha\n"})
        text = f"```text\n{URL}/blob/{O}/docs/a.md\n```\n"
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_03_reference_definition_angle_brackets_and_href_change(self):
        """A reference-style definition at the start of a line, a <...> link and an href="..." link."""
        O = self.old_main({"docs/a.md": "alpha\n"})
        text = (f"[x]: {URL}/blob/{O}/docs/a.md\n"
                f"<{URL}/blob/{O}/docs/a.md>\n"
                f'<a href="{URL}/blob/{O}/docs/a.md">x</a>\n')
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_04_gitlab_output_keeps_scheme_and_drops_www(self):
        """Rule 4 (cut commit, GitLab map): the output keeps http://, https:// or no scheme, and drops www."""
        O = self.old_main({"docs/a.md": "alpha\n"})
        cases = [
            (f"http://www.github.com/michael0xf/LMX/blob/{CUT}/docs/a.md#L1",
             f"http://gitlab.com/michael0xf/lmx/-/blob/{CUT_GL}/docs/a.md#L1"),
            (f"https://www.github.com/michael0xf/LMX/commit/{CUT}",
             f"https://gitlab.com/michael0xf/lmx/-/commit/{CUT_GL}"),
            (f"github.com/michael0xf/LMX/tree/{CUT}/docs",
             f"gitlab.com/michael0xf/lmx/-/tree/{CUT_GL}/docs"),
            (f"https://raw.githubusercontent.com/michael0xf/LMX/{CUT}/docs/a.md",
             f"https://gitlab.com/michael0xf/lmx/-/raw/{CUT_GL}/docs/a.md"),
            (f"http://github.com/michael0xf/LMX/raw/{CUT}/docs/a.md",
             f"http://gitlab.com/michael0xf/lmx/-/raw/{CUT_GL}/docs/a.md"),
        ]
        self.new_main({"docs/links.md": "".join(src + "\n" for src, _ in cases)})
        result = self.relink("--write")
        self.assert_written("docs/links.md", "".join(dst + "\n" for _, dst in cases).encode(), result)

    def test_05_github_output_keeps_the_typed_scheme_and_www(self):
        """Rule 1 (GitHub output): the typed scheme, host case and www prefix stay; only the SHA changes."""
        O = self.old_main({"docs/a.md": "alpha\n", "docs/b.md": "beta\n"})
        lines = [f"http://www.github.com/michael0xf/LMX/blob/{O}/docs/a.md",
                 f"www.github.com/michael0xf/LMX/blob/{O}/docs/b.md",
                 f"HTTPS://GITHUB.COM/michael0xf/LMX/blob/{O}/docs/a.md"]
        text = "".join(line + "\n" for line in lines)
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_06_upper_case_full_and_short_sha_are_matched(self):
        """Matched case-insensitively; the replacement is the new SHA in lower case (full, and 7 characters)."""
        O = self.old_main({"docs/a.md": "alpha\n", "docs/b.md": "beta\n"})
        text = f"{URL}/blob/{O.upper()}/docs/a.md\n{URL}/blob/{O[:7].upper()}/docs/b.md\n"
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        n7 = git(self.repo, "rev-parse", "--short=7", self.N)
        expected = f"{URL}/blob/{self.N}/docs/a.md\n{URL}/blob/{n7}/docs/b.md\n"
        self.assert_written("docs/links.md", expected.encode(), result)

    def test_07_crlf_line_endings_are_kept(self):
        """The replaced text stops before \\r (not in the link class), so CRLF survives byte for byte."""
        O = self.old_main({"docs/a.md": "alpha\n", "docs/b.md": "beta\n"})
        data = f"first {URL}/blob/{O}/docs/a.md\r\nsecond {URL}/blob/{O}/docs/b.md\r\n".encode("utf-8")
        self.new_main({"docs/links.md": data})
        result = self.relink("--write")
        self.assert_written("docs/links.md", data.replace(O.encode(), self.N.encode()), result)

    def test_08_nul_after_the_first_8000_bytes_means_text(self):
        """Binary is decided by the first 8000 bytes, as git does: links after a later NUL are changed."""
        O = self.old_main({"docs/a.md": "alpha\n", "docs/b.md": "beta\n"})
        data = (f"top {URL}/blob/{O}/docs/a.md\n".encode("utf-8") + b"x" * 8500 + b"\n\0\n"
                + f"end {URL}/blob/{O}/docs/b.md\n".encode("utf-8"))
        self.new_main({"docs/big.md": data})
        result = self.relink("--write")
        self.assertIn("binary 0;", result.stdout, self.context(result, "docs/big.md"))
        self.assert_written("docs/big.md", data.replace(O.encode(), self.N.encode()), result)

    def test_09_nul_in_the_first_bytes_skips_the_file_as_binary(self):
        """A NUL in the first 8000 bytes: the file is counted as binary and its links are not read."""
        O = self.old_main({"docs/a.md": "alpha\n"})
        binary = b"\0\x01 " + f"{URL}/blob/{O}/docs/a.md\n".encode("utf-8")
        self.new_main({"docs/data.md": binary, "docs/links.md": f"{URL}/blob/{O}/docs/a.md\n"})
        result = self.relink("--write")
        self.assertIn("binary 1;", result.stdout, self.context(result, "docs/data.md"))
        self.assertEqual(self.read("docs/data.md"), binary, self.context(result, "docs/data.md"))
        self.assert_written("docs/links.md", f"{URL}/blob/{self.N}/docs/a.md\n".encode("utf-8"), result)

    def test_10_names_with_spaces_and_non_ascii_are_scanned_and_linked(self):
        """File names with a space and with Cyrillic letters; links use %20, raw UTF-8 and %-encoding."""
        O = self.old_main({"docs/my notes.md": "spaces\n", "docs/файл.md": "unicode\n"})
        encoded = urllib.parse.quote("docs/файл.md")
        text = (f"{URL}/blob/{O}/docs/my%20notes.md\n"
                f"{URL}/blob/{O}/docs/файл.md\n"
                f"{URL}/blob/{O}/{encoded}\n")
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_11_tracked_symlinks_are_not_followed(self):
        """Symlinks are skipped: the target outside the repo is untouched, and each symlink stays a symlink."""
        O = self.old_main({"docs/real.md": "alpha\n"})
        outside = self.tmp / "outside.md"
        outside_text = f"{URL}/blob/{O}/docs/real.md\n"
        outside.write_text(outside_text, encoding="utf-8")
        links = f"{URL}/blob/{O}/docs/real.md\n"
        self.new_main({
            "docs/links.md": links,
            "docs/alias.md": ("symlink", "real.md"),
            "docs/alias_links.md": ("symlink", "links.md"),
            "docs/outside_link.md": ("symlink", str(outside)),
        })
        result = self.relink("--write")
        self.assert_written("docs/links.md", links.replace(O, self.N).encode(), result)
        self.assertEqual(outside.read_text(encoding="utf-8"), outside_text, "the file outside the repo changed")
        for rel, target in (("docs/alias.md", "real.md"), ("docs/alias_links.md", "links.md"),
                            ("docs/outside_link.md", str(outside))):
            self.assertTrue((self.repo / rel).is_symlink(), f"{rel} is no longer a symlink")
            self.assertEqual(os.readlink(self.repo / rel), target, rel)

    def test_12_link_at_the_end_of_a_file_without_newline(self):
        """The last link of a file with no final newline is changed, and no newline is added."""
        O = self.old_main({"docs/a.md": "alpha\n"})
        text = f"intro\n{URL}/blob/{O}/docs/a.md"
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_13_adjacent_links_with_brackets_or_angles_both_change(self):
        """[a](...)[b](...) and <...><...>: no space between the links, both are changed."""
        O = self.old_main({"docs/a.md": "alpha\n", "docs/b.md": "beta\n"})
        text = (f"[a]({URL}/blob/{O}/docs/a.md)[b]({URL}/blob/{O}/docs/b.md)\n"
                f"<{URL}/blob/{O}/docs/a.md><{URL}/blob/{O}/docs/b.md>\n")
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_14_adjacent_links_joined_by_a_comma_both_change(self):
        """Two bare URLs joined by a comma. Unsure whether such text occurs. Certain: the second URL is
        swallowed by the first match (the path class allows commas) and is never counted."""
        O = self.old_main({"docs/a.md": "alpha\n", "docs/b.md": "beta\n"})
        text = f"{URL}/blob/{O}/docs/a.md,{URL}/blob/{O}/docs/b.md\n"
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_15_sha_followed_by_a_letter_or_more_hex_is_not_matched(self):
        """No partial match: a SHA run followed by a letter or by more hex digits is not a link.
        The last line is a positive control: a plain blob link with the same SHA is changed."""
        O = self.old_main({"docs/a.md": "alpha\n", "docs/b.md": "beta\n"})
        lines = [f"{URL}/commit/{O}z",
                 f"{URL}/commit/{O[:12]}x",
                 f"{URL}/commit/{O}{O[:5]}",
                 f"{URL}/blob/{O[:7]}q/docs/a.md",
                 f"{URL}/blob/{O}G/docs/a.md",
                 f"{URL}/blob/{O}/docs/b.md"]
        self.new_main({"docs/links.md": "".join(line + "\n" for line in lines)})
        result = self.relink("--write")
        expected = "".join(line + "\n" for line in lines[:-1]) + lines[-1].replace(O, self.N) + "\n"
        self.assert_written("docs/links.md", expected.encode(), result)

    def test_16_path_with_parentheses_is_relinked_when_the_file_is_identical(self):
        """The regex stops at '(', so the path checked is 'docs/paren'. The named file 'docs/paren(1).md'
        is identical at both commits, so rule 1 should change the link."""
        O = self.old_main({"docs/paren(1).md": "paren\n"})
        text = f"{URL}/blob/{O}/docs/paren(1).md#L1\n"
        self.new_main({"docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.replace(O, self.N).encode(), result)

    def test_17_path_with_parentheses_is_not_checked_as_a_truncated_path(self):
        """'docs/paren' is identical at both commits but 'docs/paren(1).md' differs. Rule 1 must keep the link."""
        O = self.old_main({"docs/paren": "same\n", "docs/paren(1).md": "old\n"})
        text = f"{URL}/blob/{O}/docs/paren(1).md\n"
        self.new_main({"docs/paren(1).md": "new\n", "docs/links.md": text})
        result = self.relink("--write")
        self.assert_written("docs/links.md", text.encode(), result)

    # --- tests of file handling in apply ----------------------------------------------

    def test_18_write_refuses_when_a_tracked_file_has_uncommitted_changes(self):
        """Exit 3 and nothing written at all, including the clean file that also has a link."""
        O = self.old_main({"docs/a.md": "alpha\n"})
        self.new_main({"docs/links.md": f"{URL}/blob/{O}/docs/a.md\n",
                       "docs/other.md": f"{URL}/blob/{O}/docs/a.md\n"})
        with open(self.repo / "docs/other.md", "a", encoding="utf-8") as handle:
            handle.write("local edit\n")
        before = snapshot(self.repo)
        result = self.relink("--write")
        self.assertEqual(result.returncode, 3, self.context(result, "docs/other.md"))
        self.assertIn("docs/other.md", result.stderr, self.context(result, "docs/other.md"))
        self.assertEqual(snapshot(self.repo), before, "something was written although the write was refused")

    def test_19_write_refuses_a_dirty_file_with_a_non_ascii_name(self):
        """git status --porcelain quotes non-ASCII names in octal, so the dirty set may not match the path.
        Expected: exit 3, as for an ASCII name."""
        O = self.old_main({"docs/a.md": "alpha\n"})
        self.new_main({"docs/файл.md": f"{URL}/blob/{O}/docs/a.md\n"})
        with open(self.repo / "docs/файл.md", "a", encoding="utf-8") as handle:
            handle.write("local edit\n")
        before = snapshot(self.repo)
        result = self.relink("--write")
        self.assertEqual(result.returncode, 3, self.context(result, "docs/файл.md"))
        self.assertEqual(snapshot(self.repo), before, "the dirty non-ASCII file was written")

    def test_20_write_with_scan_dir_is_refused_with_exit_2(self):
        """--scan-dir reads another folder; apply() must refuse --write with it and write nothing."""
        O = self.old_main({"docs/a.md": "alpha\n"})
        links = f"{URL}/blob/{O}/docs/a.md\n"
        self.new_main({"docs/links.md": links})
        put(self.tmp / "scan", "docs/links.md", links)
        before = snapshot(self.repo)
        result = self.relink("--write", "--scan-dir", str(self.tmp / "scan"))
        self.assertEqual(result.returncode, 2, self.context(result, "docs/links.md"))
        self.assertIn("--write changes the checkout itself", result.stderr, self.context(result, "docs/links.md"))
        self.assertEqual(snapshot(self.repo), before)


if __name__ == "__main__":
    unittest.main()
