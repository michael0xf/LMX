"""Assemble the guarded package of task 338 (hosted CHECK-only entry of the frontend and the static phase of lmx-dev):
manifest, diffs, apply script, sums. Writes only inside the package folder.

    python assemble_static.py [--sums-only]

Every file under out/ is a row of files.tsv: its base is base/<relative path> (changed file) or absent (new file).
"""
import difflib
import hashlib
import os
import sys
from pathlib import Path

ROOT = Path("C:/Nyasha_Planet/LMX/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121/"
            "w-lmx-dev-static-coder")
APPLY = ROOT.parent / "w21-7-structural-result-coder/apply.py"
PATCHES = {
    "selfbuild/src/l2src/l2_frontend_emit.lm2": "0001-frontend-check-only.patch",
    "tools/lmx_dev/closures.py": "0002-closures.patch",
    "tools/lmx_dev/diagnostics.py": "0003-diagnostics.patch",
    "tools/lmx_dev/runner.py": "0004-runner.patch",
    "tools/lmx_dev/": "0005-service-entry-points-and-docs.patch",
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
    for folder, _, files in os.walk(ROOT):
        for name in files:
            full = Path(folder) / name
            rel = full.relative_to(ROOT).as_posix()
            if rel != "SHA256SUMS" and not rel.startswith("_"):
                rows.append((rel, sha(read(full))))
    rows.sort()
    (ROOT / "SHA256SUMS").write_bytes("".join("%s  %s\n" % (digest, rel) for rel, digest in rows).encode("ascii"))
    return len(rows)


def main():
    if "--sums-only" not in sys.argv:
        out = ROOT / "out"
        files = sorted(p for p in out.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
        rows, patches = [], {}
        for path in files:
            rel = path.relative_to(out).as_posix()
            data = read(path)
            if b"\r" in data or data.startswith(b"\xef\xbb\xbf"):
                raise SystemExit("line hygiene: " + rel)
            if data and not data.endswith(b"\n"):
                raise SystemExit("no final LF: " + rel)
            base = ROOT / "base" / rel
            old = read(base) if base.exists() else b""
            if base.exists() and old == data:
                raise SystemExit("unchanged: " + rel)
            patch_name = next(name for prefix, name in PATCHES.items() if rel.startswith(prefix))
            patches.setdefault(patch_name, b"")
            patches[patch_name] += udiff(old, data, "a/" + rel if old else "/dev/null", "b/" + rel)
            rows.append((rel, sha(old) if old else "-", sha(data)))
        (ROOT / "diff").mkdir(exist_ok=True)
        for old in (ROOT / "diff").glob("*.patch"):
            old.unlink()
        for name, text in sorted(patches.items()):
            (ROOT / "diff" / name).write_bytes(text)
        (ROOT / "files.tsv").write_bytes("".join("%s\t%s\t%s\n" % row for row in rows).encode("ascii"))
        script = read(APPLY).decode("utf-8")
        pairs = (
            ('Apply or check the package "structural call with result" (step 21.7 K3) on an explicit root.',
             'Apply or check the package "hosted CHECK-only entry and the static phase of lmx-dev" (task 338) on an explicit root.'),
            ("The base of a changed file is its content at commit 23b8a1f35 (selfbuild is byte-equal at 0c79ce0e3);",
             "The base of every changed file is its content at commit 66023f0a7 (byte-equal at 9ac4ae598);"),
            ('description="apply or check the 21.7 K3 package on an explicit root"',
             'description="apply or check the 338 static-phase package on an explicit root"'),
        )
        for old, new in pairs:
            if script.count(old) != 1:
                raise SystemExit("apply.py: text not found once: " + old[:50])
            script = script.replace(old, new)
        (ROOT / "apply.py").write_bytes(script.encode("utf-8"))
        print("manifest rows %d" % len(rows))
        for rel, base, new in rows:
            print("%s  %s  %s" % (new, base[:12], rel))
        for name in sorted(patches):
            print("%s  diff/%s" % (sha(read(ROOT / "diff" / name)), name))
        for name in ("files.tsv", "apply.py"):
            print("%s  %s" % (sha(read(ROOT / name)), name))
    print("sums %d; SHA256SUMS %s" % (sums(), sha(read(ROOT / "SHA256SUMS"))))


if __name__ == "__main__":
    main()
