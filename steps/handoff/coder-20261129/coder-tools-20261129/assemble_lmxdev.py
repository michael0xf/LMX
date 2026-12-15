"""Assemble the guarded lmx-dev package (registered producer closures): manifest, diffs, apply script, sums.

    python assemble_lmxdev.py [<package-root>] [--sums-only]

Writes only inside the package folder: files.tsv, diff/, apply.py, SHA256SUMS.
"""
import difflib
import hashlib
import os
import sys
from pathlib import Path

DEFAULT = "C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/w-lmx-dev-pinned-closures-coder"
APPLY = ("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
         "w21-7-structural-result-coder/apply.py")
FILES = (
    ("tools/lmx_dev/closures.py", "0001-closures-module.patch"),
    ("tools/lmx_dev/runner.py", "0002-runner.patch"),
    ("tools/lmx_dev/__main__.py", "0003-cli-and-server.patch"),
    ("tools/lmx_dev/server.py", None),
    ("tools/lmx_dev/tests/test_closures.py", "0004-tests.patch"),
    ("tools/lmx_dev/USAGE.md", "0005-docs.patch"),
    ("tools/lmx_dev/README.md", None),
)
HEAD = "0c79ce0e34b202d6d9ab06c973ab2e780842c69f"
TREE = "7c288a53a01160f1f33f2d825745fbab81e15ab0"


def read(path):
    with open(path, "rb") as handle:
        return handle.read()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def udiff(old, new, a, b):
    lines = difflib.unified_diff(old.decode("utf-8").splitlines(keepends=True), new.decode("utf-8").splitlines(keepends=True),
                                 fromfile=a, tofile=b, n=3)
    return "".join(lines).encode("utf-8")


def sums(root):
    rows = []
    for folder, _, files in os.walk(root):
        for name in files:
            full = Path(folder) / name
            rel = full.relative_to(root).as_posix()
            if rel != "SHA256SUMS" and not rel.startswith("_"):
                rows.append((rel, sha(read(full))))
    rows.sort()
    (root / "SHA256SUMS").write_bytes("".join("%s  %s\n" % (digest, rel) for rel, digest in rows).encode("ascii"))
    return len(rows)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = Path(args[0] if args else DEFAULT).resolve()
    if "--sums-only" not in sys.argv:
        rows, patches = [], {}
        for rel, patch_name in FILES:
            base, new = root / "base" / rel, root / "out" / rel
            old = read(base) if base.exists() else b""
            data = read(new)
            if b"\r" in data or not data.endswith(b"\n"):
                raise SystemExit("line hygiene: " + rel)
            if old == data:
                raise SystemExit("unchanged: " + rel)
            text = udiff(old, data, "a/" + rel if old else "/dev/null", "b/" + rel)
            if patch_name:
                patches[patch_name] = text
            else:
                # Shares the patch of the file before it.
                previous = [p for p in FILES if p[1] is not None][len(patches)] if False else None
                patches[FILES[[f[0] for f in FILES].index(rel) - 1][1]] += text
            rows.append((rel, sha(old) if old else "-", sha(data)))
        (root / "diff").mkdir(exist_ok=True)
        for name, text in sorted(patches.items()):
            (root / "diff" / name).write_bytes(text)
        (root / "files.tsv").write_bytes("".join("%s\t%s\t%s\n" % row for row in rows).encode("ascii"))
        script = read(APPLY).decode("utf-8")
        pairs = (
            ('Apply or check the package "structural call with result" (step 21.7 K3) on an explicit root.',
             'Apply or check the package "registered producer closures" (lmx-dev) on an explicit root.'),
            ("The base of a changed file is its content at commit 23b8a1f35 (selfbuild is byte-equal at 0c79ce0e3);",
             "The base of a changed file is its content at commit %s (tools/lmx_dev tree %s);" % (HEAD, TREE)),
            ('description="apply or check the 21.7 K3 package on an explicit root"',
             'description="apply or check the lmx-dev closures package on an explicit root"'),
        )
        for old, new in pairs:
            if script.count(old) != 1:
                raise SystemExit("apply.py: text not found once: " + old[:50])
            script = script.replace(old, new)
        (root / "apply.py").write_bytes(script.encode("utf-8"))
        print("manifest rows %d; patches %s" % (len(rows), ", ".join(sorted(patches))))
        for rel, base, new in rows:
            print("%s  %s  %s" % (new, base[:12], rel))
        for name in sorted(patches):
            print("%s  diff/%s" % (sha(read(root / "diff" / name)), name))
        print("%s  files.tsv" % sha(read(root / "files.tsv")))
        print("%s  apply.py" % sha(read(root / "apply.py")))
    print("sums %d; SHA256SUMS %s" % (sums(root), sha(read(root / "SHA256SUMS"))))


if __name__ == "__main__":
    main()
