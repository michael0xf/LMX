"""The lead's independent verification of the DOCS25 merge: build "theirs" (HEAD + the packet journal, byte for byte,
in a temp folder outside the repository) and compare it with the tree helper delivered.

    python verify_docs25.py HEAD_COMMIT HELPER_TREE OUT_DIR

Writes OUT_DIR/theirs (docs/spec, tests/doc_examples from HEAD, the journal applied) and prints:
- the baseline (HEAD against the journal's `before`),
- the comparison by classes: equal / only in helper's tree / only in theirs / different, with the list of the
  different and added paths (they must all be intentional edits reported by helper).
`provenance` is compared separately against HEAD: only semantics-book.md may differ.
"""
import hashlib
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PACKET = REPO / "docs/tasks/25-Nov-2026"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def file_sha(path):
    return sha(Path(path).read_bytes()) if Path(path).is_file() else None


def mapping(rel):
    if rel.startswith("spec/"):
        return "docs/" + rel
    if rel.startswith("doc_examples/"):
        return "tests/" + rel
    return None


def tree_files(root, subs):
    out = {}
    for sub in subs:
        base = Path(root) / sub
        if not base.is_dir():
            continue
        for folder, _, files in os.walk(base):
            for name in files:
                full = Path(folder) / name
                out[full.relative_to(root).as_posix()] = file_sha(full)
    return out


def main():
    head, helper_tree, out = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    if out.exists():
        raise SystemExit("exists: " + str(out))
    out.mkdir(parents=True)
    theirs = out / "theirs"
    theirs.mkdir()
    archive = subprocess.run(["git", "-C", str(REPO), "archive", head, "docs/spec", "tests/doc_examples", "provenance"],
                             capture_output=True, check=True).stdout
    with tempfile.NamedTemporaryFile(suffix=".tar", delete=False) as handle:
        handle.write(archive)
        name = handle.name
    with tarfile.open(name) as tar:
        tar.extractall(theirs, filter="data")
    os.unlink(name)
    manifest = json.loads((PACKET / "CHANGES_2026-11-24.json").read_text(encoding="utf-8"))
    base_equal = base_diff = absent_added = present_added = 0
    for row in manifest["files"]:
        rel = mapping(row["path"])
        if rel is None:
            continue
        mine = file_sha(theirs / rel)
        if row["change"] == "deleted":
            if mine == row.get("before_sha256"):
                base_equal += 1
            else:
                base_diff += 1
                print("BASE DIFFERS (deleted): " + rel)
        elif row["change"] == "modified":
            if mine == row.get("before_sha256"):
                base_equal += 1
            else:
                base_diff += 1
                print("BASE DIFFERS (modified): " + rel)
        else:
            if mine is None:
                absent_added += 1
            else:
                present_added += 1
                print("ADDED ALREADY PRESENT: " + rel)
    print("baseline: %d equal, %d differ; added: %d absent, %d present" % (base_equal, base_diff, absent_added, present_added))
    applied = 0
    for row in manifest["files"]:
        rel = mapping(row["path"])
        if rel is None:
            continue
        target = theirs / rel
        if row["change"] == "deleted":
            target.unlink()
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil_copy = (PACKET / row["path"]).read_bytes()
            if sha(shutil_copy) != row.get("after_sha256"):
                raise SystemExit("packet hash mismatch: " + row["path"])
            target.write_bytes(shutil_copy)
        applied += 1
    print("journal applied to theirs: %d paths" % applied)
    theirs_files = tree_files(theirs, ["docs/spec", "tests/doc_examples"])
    helper_files = tree_files(helper_tree, ["docs/spec", "tests/doc_examples"])
    both = sorted(set(theirs_files) & set(helper_files))
    equal = [p for p in both if theirs_files[p] == helper_files[p]]
    different = [p for p in both if theirs_files[p] != helper_files[p]]
    only_helper = sorted(set(helper_files) - set(theirs_files))
    only_theirs = sorted(set(theirs_files) - set(helper_files))
    print("files: theirs %d, helper %d; equal %d, different %d, only helper %d, only theirs %d" % (
        len(theirs_files), len(helper_files), len(equal), len(different), len(only_helper), len(only_theirs)))
    with io.open(out / "compare.tsv", "w", encoding="utf-8", newline="\n") as handle:
        for p in different:
            handle.write("different\t%s\t%s\t%s\n" % (p, theirs_files[p][:16], helper_files[p][:16]))
        for p in only_helper:
            handle.write("only-helper\t%s\t-\t%s\n" % (p, helper_files[p][:16]))
        for p in only_theirs:
            handle.write("only-theirs\t%s\t%s\t-\n" % (p, theirs_files[p][:16]))
    for p in different:
        print("  different   %s  %s -> %s" % (p, theirs_files[p][:12], helper_files[p][:12]))
    for p in only_helper:
        print("  only helper %s" % p)
    for p in only_theirs:
        print("  only theirs %s" % p)
    # provenance against HEAD
    head_prov = tree_files(theirs, ["provenance"])
    helper_prov = tree_files(helper_tree, ["provenance"])
    for p in sorted(set(head_prov) | set(helper_prov)):
        if head_prov.get(p) != helper_prov.get(p):
            print("  provenance differs: %s  %s -> %s" % (p, (head_prov.get(p) or "-")[:12], (helper_prov.get(p) or "-")[:12]))


if __name__ == "__main__":
    main()
