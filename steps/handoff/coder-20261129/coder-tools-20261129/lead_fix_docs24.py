"""Lead's correction of the DOCS24 package tree: drop the stray nested folder, rebuild the manifests on the final
tree, rewrite files.tsv from the real difference between git HEAD and the tree.

    python lead_fix_docs24.py

Writes only inside the helper's working folder (tree/docs/spec manifests, PACKAGE-DOCS24/files.tsv).
"""
import hashlib
import io
import os
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
TZ = REPO / "build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
HELPER = TZ / "edition-20261124/helper"
GENERATOR = TZ / "edition-20261123-2/fable/rebuild_manifests_lf.py"
ROOTS = ("docs/spec", "provenance", "tests/doc_examples")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def head_files():
    out = {}
    listing = subprocess.run(["git", "-C", str(REPO), "ls-tree", "-r", "-z", "HEAD", "--", *ROOTS], capture_output=True, check=True).stdout
    for record in listing.split(b"\0"):
        if record:
            meta, path = record.split(b"\t", 1)
            out[path.decode("utf-8")] = meta.split()[2].decode()
    batch = subprocess.run(["git", "-C", str(REPO), "cat-file", "--batch"], input="\n".join(sorted(set(out.values()))).encode(),
                           capture_output=True, check=True).stdout
    blobs, rest = {}, batch
    while rest.strip():
        head, _, rest = rest.partition(b"\n")
        object_id, kind, size = head.split()
        size = int(size)
        blobs[object_id.decode()] = rest[:size]
        rest = rest[size + 1:]
    return {path: blobs[object_id] for path, object_id in out.items()}


def tree_files():
    out = {}
    for root in ROOTS:
        for folder, _, names in os.walk(HELPER / "tree" / root):
            for name in names:
                path = Path(folder) / name
                if path.suffix == ".pyc" or "__pycache__" in path.parts:
                    continue
                out[path.relative_to(HELPER / "tree").as_posix()] = path
    return out


def main():
    stray = HELPER / "tree/docs/spec/spec"
    if stray.exists():
        shutil.rmtree(stray)
        print("stray folder removed:", stray.as_posix()[len(str(HELPER)) + 1:])
    done = subprocess.run([sys.executable, "-I", str(GENERATOR), str(HELPER / "tree/docs/spec")], capture_output=True, text=True, errors="replace")
    print("manifest generator exit", done.returncode, "|", (done.stdout.strip().splitlines() or [""])[-1][:160])
    if done.returncode:
        print(done.stderr[-600:])
        raise SystemExit(1)
    head, tree = head_files(), tree_files()
    rows = []
    for rel in sorted(set(head) | set(tree)):
        old, new = head.get(rel), tree.get(rel)
        if old is None and new is None:
            continue
        data = new.read_bytes() if new is not None else None
        if old is not None and data is not None and old == data:
            continue
        if old is None:
            rows.append("A\t%s\t-\t%s" % (rel, sha(data)))
        elif data is None:
            rows.append("D\t%s\t%s\t-" % (rel, sha(old)))
        else:
            rows.append("M\t%s\t%s\t%s" % (rel, sha(old), sha(data)))
    text = "\n".join(rows) + "\n"
    (HELPER / "PACKAGE-DOCS24/files.tsv").write_bytes(text.encode("utf-8"))
    print("files.tsv rows %d (M %d, A %d, D %d); sha256 %s" % (
        len(rows), text.count("\nM\t"), text.count("\nA\t"), text.count("\nD\t"), sha(text.encode("utf-8"))[:16]))
    bad = [rel for rel in rows if "/spec/spec/" in rel]
    print("stray rows:", len(bad))


if __name__ == "__main__":
    main()
