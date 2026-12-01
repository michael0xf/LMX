"""DOCS25 hygiene: the 22 comparison pages of the Haskell section that the packet adds end with a blank line
(`git diff --check`: "new blank line at EOF"). Remove the blank lines at the end of each (the file keeps one final LF),
rebuild the manifests of docs/spec by the packet generator, and refresh the helper's audit copy.

    python docs25_trim_eof.py LIST [--apply]
"""
import hashlib
import io
import os
import shutil
import subprocess
import sys

REPO = "C:/Nyasha_Planet/LMX"
SPEC = REPO + "/docs/spec"
T = REPO + "/build2/codex_fix250generationchain01/runs/fable-m10-call-forms-20261116-01/fable/tz-20261121"
GENERATOR = T + "/edition-20261123-2/fable/rebuild_manifests_lf.py"
MANIFESTS = ["ARCHIVE_MANIFEST.json", "patterns/MANIFEST.sha256", "patterns/examples/SBCL_comparison/MANIFEST.sha256",
             "patterns/LMX_Fn_Receivers/MANIFEST.json"]


def manifest_files(name):
    """(path relative to docs/spec, sha256) for every entry of a manifest."""
    rows = []
    text = io.open(os.path.join(SPEC, name), encoding="utf-8").read()
    if name.endswith(".sha256"):
        for line in text.split("\n"):
            if line.strip():
                digest, path = line.split(None, 1)
                rows.append((path.strip().lstrip("*"), digest))
    else:
        import json
        data = json.loads(text)
        entries = data.get("files") or data.get("entries") or data
        if isinstance(entries, dict) and "files" in entries:
            entries = entries["files"]
        if isinstance(entries, dict):
            entries = [dict(path=k, **(v if isinstance(v, dict) else {"sha256": v})) for k, v in entries.items()]
        for entry in entries:
            path = entry.get("path") or entry.get("file")
            digest = entry.get("sha256") or entry.get("hash")
            if path and digest:
                rows.append((path.replace("\\", "/"), digest))
    return rows


def verify_manifests(label):
    bad = total = 0
    for name in MANIFESTS:
        for path, digest in manifest_files(name):
            total += 1
            full = os.path.join(SPEC, path)
            if not os.path.isfile(full) or hashlib.sha256(open(full, "rb").read()).hexdigest() != digest:
                bad += 1
                if bad <= 5:
                    print("   manifest entry differs: %s :: %s" % (name, path))
    print("%s: %d manifest entries checked, %d differ from the tree" % (label, total, bad))
    return bad


def main():
    files = [line.strip() for line in io.open(sys.argv[1], encoding="utf-8") if line.strip()]
    assert "--apply" in sys.argv[2:]
    done = []
    for rel in files:
        data = open(os.path.join(REPO, rel), "rb").read()
        stripped = data.rstrip(b"\n") + b"\n"
        assert data != stripped and stripped.endswith(b"\n") and not stripped.endswith(b"\n\n"), rel
        open(os.path.join(REPO, rel), "wb").write(stripped)
        done.append((rel, hashlib.sha256(data).hexdigest(), hashlib.sha256(stripped).hexdigest()))
    print("trimmed %d files" % len(done))
    bad = verify_manifests("before the rebuild")
    out = subprocess.run([sys.executable, "-I", GENERATOR, SPEC], capture_output=True, text=True, errors="replace")
    print("generator exit %d: %s" % (out.returncode, (out.stdout + out.stderr).strip()[-300:]))
    bad = verify_manifests("after the rebuild")
    with io.open(T + "/edition-20261125/lead/eof-trim.tsv", "w", encoding="utf-8", newline="\n") as handle:
        for row in done:
            handle.write("%s\t%s\t%s\n" % row)
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
