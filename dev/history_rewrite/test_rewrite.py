import gzip
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from rewrite import CUTOFF, git, inventory, leaves, refs, run, write_object


class HistoryFixture(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.repo = self.root / "original.git"
        self.repo.mkdir()
        git(self.repo, "init", "--bare", "--initial-branch=main")
        self.environment = patch.dict("rewrite.ENV", {
            "GIT_AUTHOR_NAME": "Fixture Author", "GIT_AUTHOR_EMAIL": "author@example.com",
            "GIT_COMMITTER_NAME": "Fixture Committer", "GIT_COMMITTER_EMAIL": "committer@example.com",
        })
        self.environment.start()
        self.addCleanup(self.environment.stop)
        self.old_blob = write_object(self.repo, "blob", gzip.compress(b"old", mtime=0))
        self.current_blob = write_object(self.repo, "blob", gzip.compress(b"current", mtime=0))
        self.old = self.commit("pre-cutoff", CUTOFF - 50, [], self.old_blob, "old.gz")
        self.first = self.commit("boundary", CUTOFF, [self.old], self.old_blob, "old.gz")
        self.side = self.commit("side", CUTOFF + 1, [self.old], self.current_blob, "same.gz")
        self.middle = self.commit("early date", CUTOFF - 1, [self.first], self.old_blob, "old.gz")
        self.second = self.commit("rename", CUTOFF + 2, [self.middle], self.old_blob, "renamed.gz", True)
        self.main = self.commit("merge", CUTOFF + 3, [self.second, self.side], self.current_blob, "new.gz")
        git(self.repo, "update-ref", "refs/heads/main", self.main)
        git(self.repo, "update-ref", "refs/heads/side", self.side)
        git(self.repo, "update-ref", "refs/heads/old", self.old)
        git(self.repo, "update-ref", "refs/heads/inverted", self.middle)
        git(self.repo, "update-ref", "refs/pull/1/head", self.old)
        git(self.repo, "update-ref", "refs/tags/light", self.first)
        self.tag = write_object(self.repo, "tag",
            f"object {self.main}\ntype commit\ntag annotated\n"
            f"tagger Fixture <fixture@example.com> {CUTOFF} +0000\n\nAnnotated\n".encode())
        git(self.repo, "update-ref", "refs/tags/annotated", self.tag)
        self.manifest = {self.old_blob: {
            "paths": ["old.gz", "renamed.gz"], "evidence": "gzip",
            "uses": [{"path": "old.gz", "mode": "100644", "commits": [self.old, self.first, self.middle]},
                     {"path": "renamed.gz", "mode": "100644", "commits": [self.second]}],
        }}

    def commit(self, message, time, parents, blob, filename, executable=False):
        text = write_object(self.repo, "blob", message.encode())
        mode = "100755" if executable else "100644"
        entries = f"{mode} blob {text}\tkeep.txt\n100644 blob {blob}\t{filename}\n"
        tree = git(self.repo, "mktree", data=entries.encode()).decode().strip()
        parent_headers = "".join(f"parent {parent}\n" for parent in parents)
        raw = (f"tree {tree}\n{parent_headers}author Fixture <fixture@example.com> {CUTOFF - 500} +0300\n"
               f"committer Fixture <fixture@example.com> {time} -0300\n\n{message}\n")
        return write_object(self.repo, "commit", raw.encode())

    def candidate(self, mode):
        output = self.root / mode
        before = refs(self.repo)
        run(self.repo, output, mode, self.manifest, self.main, before)
        self.assertEqual(refs(self.repo), before)
        return output / "candidate.git", json.loads((output / "report.json").read_text())

    def test_date_and_binary(self):
        candidate, report = self.candidate("date-binary")
        mapping = report["commits"]
        self.assertEqual(set(mapping), {self.first, self.side, self.second, self.main})
        self.assertEqual(report["dropped_frontiers"][self.middle], [self.first])
        self.assertEqual(report["refs"]["refs/heads/inverted"]["new"], mapping[self.first])
        self.assertIsNone(report["refs"]["refs/heads/old"]["new"])
        self.assertEqual(report["read_only_refs"], {"refs/pull/1/head": self.old})
        self.assertEqual(git(candidate, "show", "-s", "--format=%P", mapping[self.main]).decode().split(),
                         [mapping[self.second], mapping[self.side]])
        self.assertEqual(git(candidate, "show", "-s", "--format=%P", mapping[self.second]).decode().split(),
                         [mapping[self.first]])
        self.assertEqual(list(leaves(candidate, mapping[self.second])), [b"keep.txt"])
        self.assertTrue(leaves(candidate, mapping[self.second])[b"keep.txt"].startswith(b"100755"))
        self.assertIn(b"same.gz", leaves(candidate, mapping[self.side]))
        self.assertEqual(leaves(candidate, mapping[self.main]), leaves(self.repo, self.main))
        self.assertEqual(git(candidate, "rev-parse", "annotated^{commit}").decode().strip(), mapping[self.main])

    def test_binary_only(self):
        candidate, report = self.candidate("binary-only")
        self.assertEqual(len(report["commits"]), 6)
        self.assertEqual(leaves(candidate, report["N"]), leaves(self.repo, self.main))
        self.assertIn("refs/heads/old", refs(candidate))

    def test_inventory_uses_content_and_records_both_paths(self):
        result = inventory(self.repo, self.main, refs(self.repo), "date-binary")
        self.assertEqual(set(result), {self.old_blob})
        self.assertEqual(result[self.old_blob]["paths"], self.manifest[self.old_blob]["paths"])
        self.assertEqual(result[self.old_blob]["evidence"], "gzip")

    def test_reject_protected_blob(self):
        with self.assertRaisesRegex(ValueError, "protected"):
            run(self.repo, self.root / "bad", "date-binary",
                {self.current_blob: {"paths": ["new.gz"], "uses": [{"path": "new.gz", "mode": "100644", "commits": [self.main]}], "evidence": "gzip"}}, self.main)

    def test_forged_gzip_evidence_does_not_delete_text(self):
        before = refs(self.repo)
        text_oid = leaves(self.repo, self.first)[b"keep.txt"].split()[2].decode()
        manifest = {text_oid: {
            "paths": ["keep.txt"], "evidence": "gzip",
            "uses": [{"path": "keep.txt", "mode": "100644", "commits": [self.first]}],
        }}
        output = self.root / "forged"
        with self.assertRaisesRegex(ValueError, "Binary evidence does not match blob content"):
            run(self.repo, output, "date-binary", manifest, self.main, before)
        self.assertEqual(refs(self.repo), before)
        self.assertFalse(output.exists())

    def test_reject_unlisted_alias(self):
        self.manifest[self.old_blob]["paths"].remove("renamed.gz")
        self.manifest[self.old_blob]["uses"].pop()
        with self.assertRaisesRegex(ValueError, "unapproved binary use"):
            self.candidate("date-binary")

    def test_same_path_and_mode_in_unapproved_commit_is_protected(self):
        alias = self.commit("unapproved use", CUTOFF + 4, [self.second], self.old_blob, "renamed.gz")
        git(self.repo, "update-ref", "refs/heads/alias", alias)
        with self.assertRaisesRegex(ValueError, "unapproved binary use"):
            self.candidate("date-binary")

    def test_old_merge_tip_with_two_retained_parents_gets_conflict_report(self):
        old_merge = self.commit("backdated merge", CUTOFF - 2, [self.first, self.side],
                                self.old_blob, "old.gz")
        git(self.repo, "update-ref", "refs/heads/backdated-merge", old_merge)
        with self.assertRaisesRegex(ValueError, "ref frontiers"):
            self.candidate("date-binary")
        report = json.loads((self.root / "date-binary/conflicts.json").read_text())
        self.assertEqual(report["ref_conflicts"], [{
            "ref": "refs/heads/backdated-merge", "old": old_merge, "tip": old_merge,
            "frontier": [self.first, self.side],
        }])

    def test_same_blob_at_nonallowlisted_path_is_protected(self):
        alias = self.commit("historical text use", CUTOFF + 4, [self.first], self.old_blob, "keep.md")
        git(self.repo, "update-ref", "refs/heads/text-alias", alias)
        proposed = inventory(self.repo, self.main, refs(self.repo), "date-binary")
        self.assertEqual(proposed[self.old_blob]["blocked_uses"], [{"path": "keep.md", "mode": "100644", "commits": [alias]}])
        with self.assertRaisesRegex(ValueError, "unapproved binary use"):
            self.candidate("date-binary")
        report = json.loads((self.root / "date-binary/conflicts.json").read_text())
        self.assertEqual(report["binary_conflicts"], [{
            "oid": self.old_blob, "path": "keep.md", "mode": "100644", "commits": [alias],
        }])


if __name__ == "__main__":
    unittest.main()
