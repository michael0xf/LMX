"""Assemble the package of the two small fixes (plan 29.3, д1 and д2): files.tsv (the changed files under out/),
diff/*.patch, SHA256SUMS. Writes only inside the package.

    python assemble_sf12.py [--sums-only]

An unchanged file under out/ (the listing of the inputs) is not a row: its copies are removed from base/ and out/.
"""
import difflib
import hashlib
import os
import sys
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
PKG = (REPO / "build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
       "w21-7-smallfix-12-coder")
PATCHES = {
    "selfbuild/src/l2src/lmx_graph.lm2": "0001-printer-null-data-reference.patch",
    "selfbuild/tests/graph/checks_pointer_nulled_path.expected": "0001-printer-null-data-reference.patch",
    "selfbuild/src/l2src/lmx_graph_run.lm2": "0002-launch-named-field-without-formal.patch",
    "selfbuild/inputs.": "0003-repository-input-manifest.patch",
    "selfbuild/tests/graph/launch_": "0004-control-rows-of-the-binding.patch",
}


def read(path):
    with open(path, "rb") as handle:
        return handle.read()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def udiff(old, new, a, b):
    lines = difflib.unified_diff(old.decode("utf-8").splitlines(keepends=True), new.decode("utf-8").splitlines(keepends=True),
                                 fromfile=a, tofile=b, n=3)
    return "".join(lines).encode("utf-8")


def sums():
    rows = []
    for folder, _, files in os.walk(PKG):
        for name in files:
            full = Path(folder) / name
            rel = full.relative_to(PKG).as_posix()
            if rel != "SHA256SUMS" and not rel.startswith(("probes/", "runs/")) and "__pycache__" not in folder:
                rows.append((rel, sha(read(full))))
    rows.sort()
    (PKG / "SHA256SUMS").write_bytes("".join("%s  %s\n" % (digest, rel) for rel, digest in rows).encode("ascii"))
    return len(rows)


def main():
    if "--sums-only" not in sys.argv:
        out = PKG / "out"
        files = sorted(p for p in out.rglob("*") if p.is_file())
        rows, patches, unchanged = [], {}, []
        for path in files:
            rel = path.relative_to(out).as_posix()
            data = read(path)
            if b"\r" in data or data.startswith(b"\xef\xbb\xbf"):
                raise SystemExit("line hygiene: " + rel)
            if data and not data.endswith(b"\n"):
                raise SystemExit("no final LF: " + rel)
            # every file of out/ is the repository tree's
            if read(REPO / rel) != data:
                raise SystemExit("differs from the tree: " + rel)
            base = PKG / "base" / rel
            old = read(base) if base.exists() else b""
            if base.exists() and old == data:
                unchanged.append(rel)
                continue
            patch_name = next(name for prefix, name in PATCHES.items() if rel.startswith(prefix))
            patches.setdefault(patch_name, b"")
            patches[patch_name] += udiff(old, data, "a/" + rel if old else "/dev/null", "b/" + rel)
            rows.append((rel, sha(old) if base.exists() else "-", sha(data)))
        (PKG / "diff").mkdir(exist_ok=True)
        for old in (PKG / "diff").glob("*.patch"):
            old.unlink()
        for name, text in sorted(patches.items()):
            (PKG / "diff" / name).write_bytes(text)
        (PKG / "files.tsv").write_bytes("".join("%s\t%s\t%s\n" % row for row in rows).encode("ascii"))
        print("manifest rows %d; unchanged (not rows): %s" % (len(rows), " ".join(unchanged)))
        for rel, base, new in rows:
            print("%s  %s  %s" % (new[:16], base[:12], rel))
        for name in sorted(patches):
            print("%s  diff/%s" % (sha(read(PKG / "diff" / name))[:16], name))
        print("%s  files.tsv" % sha(read(PKG / "files.tsv"))[:16])
    print("sums %d; SHA256SUMS %s" % (sums(), sha(read(PKG / "SHA256SUMS"))[:16]))


if __name__ == "__main__":
    main()
