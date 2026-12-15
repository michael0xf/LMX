"""Assemble the K4 package: files.tsv (every file under out/), diff/*.patch, SHA256SUMS. Writes only inside the package.

    python assemble_k4.py [--sums-only]
"""
import difflib
import hashlib
import os
import sys
from pathlib import Path

PKG = Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
           "w21-7-k4-graph-caller-coder")
PATCHES = {
    "selfbuild/src/l2src/lmx_graph_run.lm2": "0001-kernel-receiver-call-as-a-value.patch",
    "selfbuild/src/l2src/l2_graph_tool.lm2": "0002-emitter-common-evaluator.patch",
    "selfbuild/inputs.": "0003-repository-input-manifest.patch",
    "selfbuild/tests/graph/bridge_calls_structure.": "0004-witness-structure-call.patch",
    "selfbuild/tests/graph/bridge_explicit_wide.": "0004-witness-structure-call.patch",
    "selfbuild/tests/graph/bridge_reference_store.": "0004-witness-structure-call.patch",
    "selfbuild/tests/graph/bridge_head_once.": "0004-witness-structure-call.patch",
    "selfbuild/tests/graph/bridge_fn_dispatch.": "0005-fixtures-of-the-coder.patch",
    "selfbuild/tests/graph/bridge_local_head.": "0005-fixtures-of-the-coder.patch",
    "selfbuild/tests/graph/bridge_explicit_store.": "0005-fixtures-of-the-coder.patch",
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
        if "__pycache__" in folder:
            continue
        for name in files:
            full = Path(folder) / name
            rel = full.relative_to(PKG).as_posix()
            if rel != "SHA256SUMS":
                rows.append((rel, sha(read(full))))
    rows.sort()
    (PKG / "SHA256SUMS").write_bytes("".join("%s  %s\n" % (digest, rel) for rel, digest in rows).encode("ascii"))
    return len(rows)


def main():
    if "--sums-only" not in sys.argv:
        out = PKG / "out"
        files = sorted(p for p in out.rglob("*") if p.is_file())
        rows, patches = [], {}
        for path in files:
            rel = path.relative_to(out).as_posix()
            data = read(path)
            if b"\r" in data or data.startswith(b"\xef\xbb\xbf"):
                raise SystemExit("line hygiene: " + rel)
            if data and not data.endswith(b"\n"):
                raise SystemExit("no final LF: " + rel)
            base = PKG / "base" / rel
            old = read(base) if base.exists() else b""
            if base.exists() and old == data:
                raise SystemExit("unchanged: " + rel)
            patch_name = next(name for prefix, name in PATCHES.items() if rel.startswith(prefix))
            patches.setdefault(patch_name, b"")
            patches[patch_name] += udiff(old, data, "a/" + rel if old else "/dev/null", "b/" + rel)
            rows.append((rel, sha(old) if old else "-", sha(data)))
        (PKG / "diff").mkdir(exist_ok=True)
        for old in (PKG / "diff").glob("*.patch"):
            old.unlink()
        for name, text in sorted(patches.items()):
            (PKG / "diff" / name).write_bytes(text)
        (PKG / "files.tsv").write_bytes("".join("%s\t%s\t%s\n" % row for row in rows).encode("ascii"))
        print("manifest rows %d" % len(rows))
        for rel, base, new in rows:
            print("%s  %s  %s" % (new[:16], base[:12], rel))
        for name in sorted(patches):
            print("%s  diff/%s" % (sha(read(PKG / "diff" / name))[:16], name))
        for name in ("files.tsv", "apply_k4.py"):
            print("%s  %s" % (sha(read(PKG / name))[:16], name))
    print("sums %d; SHA256SUMS %s" % (sums(), sha(read(PKG / "SHA256SUMS"))[:16]))


if __name__ == "__main__":
    main()
