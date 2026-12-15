"""Run the author's catalogue tools against the REPOSITORY state in an audit copy (helper's layout):
`audit-root/spec` = copy of `docs/spec`, `audit-root/doc_examples` = copy of `tests/doc_examples`,
`audit-root/tools` = the author's three files.

    python docs25_author_check.py AUDIT_ROOT BASELINE_ROOT [--write]

Without `--write`: `merge_doc_examples.py --check` only and a report of which catalogue files differ between the
audit copy and the repository afterwards. With `--write`: first `--check`; when it refuses, run the tool without
`--check` (it rewrites the catalogue in the audit copy), then `--check` again, and copy back only
`merge_receipt.json`, `places.tsv`, `transitions.tsv`, `retired.tsv`, `retired_places.tsv` when they changed; `index.tsv`,
`README.md` and `src/` are never taken from the tool (they hold our results): the tool's versions are reported.
"""
import hashlib
import io
import os
import shutil
import subprocess
import sys

REPO = "C:/Nyasha_Planet/LMX"
PY = sys.executable


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest() if os.path.isfile(path) else None


def refresh(dst, src):
    if os.path.isdir(dst):
        shutil.rmtree(dst)
    shutil.copytree(src, dst)


def diff_dirs(a, b):
    out = {}
    for folder, _, files in os.walk(a):
        for name in files:
            full = os.path.join(folder, name)
            rel = os.path.relpath(full, a).replace("\\", "/")
            out[rel] = sha(full)
    other = {}
    for folder, _, files in os.walk(b):
        for name in files:
            full = os.path.join(folder, name)
            other[os.path.relpath(full, b).replace("\\", "/")] = sha(full)
    return sorted(p for p in set(out) | set(other) if out.get(p) != other.get(p))


def main():
    audit, baseline = sys.argv[1], sys.argv[2]
    write = "--write" in sys.argv[3:]
    refresh(os.path.join(audit, "spec"), REPO + "/docs/spec")
    refresh(os.path.join(audit, "doc_examples"), REPO + "/tests/doc_examples")
    tool = os.path.join(audit, "tools", "merge_doc_examples.py")
    def check(label):
        done = subprocess.run([PY, "-I", "-B", tool, audit, "--baseline", baseline, "--check"], capture_output=True, text=True, errors="replace")
        tail = (done.stdout + done.stderr).strip().split("\n")[-3:]
        print("%s: exit %d | %s" % (label, done.returncode, " | ".join(t[:200] for t in tail)))
        return done.returncode
    code = check("merge --check on the repository state")
    if code != 0 and write:
        before = set(diff_dirs(os.path.join(audit, "doc_examples"), REPO + "/tests/doc_examples"))
        done = subprocess.run([PY, "-I", "-B", tool, audit, "--baseline", baseline], capture_output=True, text=True, errors="replace")
        print("merge (write) exit %d | %s" % (done.returncode, (done.stdout + done.stderr).strip().split("\n")[-1][:200]))
        check("merge --check after the rebuild of the audit copy")
        changed = [p for p in diff_dirs(os.path.join(audit, "doc_examples"), REPO + "/tests/doc_examples")]
        for rel in sorted(changed):
            src, dst = os.path.join(audit, "doc_examples", rel), os.path.join(REPO, "tests/doc_examples", rel)
            if rel.split("/")[0] in ("merge_receipt.json", "places.tsv", "transitions.tsv", "retired.tsv", "retired_places.tsv"):
                shutil.copyfile(src, dst)
                print("   copied back: %s" % rel)
            else:
                print("   differs, NOT copied (ours stays): %s" % rel)
    print("spec copy vs repository docs/spec: %d paths differ" % len(diff_dirs(os.path.join(audit, "spec"), REPO + "/docs/spec")))


if __name__ == "__main__":
    main()
