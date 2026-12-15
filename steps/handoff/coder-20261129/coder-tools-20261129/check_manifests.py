"""Check the four manifests of docs/spec of a repository tree against the tree, and list every file that differs
from the author's final state (HEAD + packet + patch) where that state is available.

    python check_manifests.py REPO_ROOT
"""
import hashlib
import io
import json
import sys
from pathlib import Path


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    spec = Path(sys.argv[1]) / "docs/spec"
    bad = []
    archive = json.loads((spec / "ARCHIVE_MANIFEST.json").read_text(encoding="utf-8-sig"))
    listed = set()
    for entry in archive["files"]:
        rel = entry["path"].replace("spec/", "", 1) if entry["path"].startswith("spec/") else entry["path"]
        listed.add(rel)
        if not (spec / rel).is_file() or sha(spec / rel) != entry["sha256"]:
            bad.append("ARCHIVE " + rel)
    for rel in (spec / "patterns").rglob("*"):
        pass
    number = 0
    for line in io.open(spec / "patterns/MANIFEST.sha256", encoding="utf-8"):
        if "  " not in line.strip():
            continue
        digest, rel = line.strip().split("  ", 1)
        number += 1
        if not (spec / "patterns" / rel.lstrip("*")).is_file() or sha(spec / "patterns" / rel.lstrip("*")) != digest:
            bad.append("patterns/" + rel)
    package = json.loads((spec / "patterns/LMX_Fn_Receivers/MANIFEST.json").read_text(encoding="utf-8-sig"))
    for entry in package["files"]:
        rel = entry["path"]
        target = spec / "patterns/LMX_Fn_Receivers" / rel if not rel.startswith("patterns/") else spec / rel
        if not target.is_file() or sha(target) != entry["sha256"]:
            bad.append("Fn_Receivers/" + rel)
    sbcl = 0
    for line in io.open(spec / "patterns/examples/SBCL_comparison/MANIFEST.sha256", encoding="utf-8"):
        if "  " not in line.strip():
            continue
        digest, rel = line.strip().split("  ", 1)
        sbcl += 1
        if not (spec / "patterns/examples/SBCL_comparison" / rel.lstrip("*")).is_file() or sha(spec / "patterns/examples/SBCL_comparison" / rel.lstrip("*")) != digest:
            bad.append("SBCL/" + rel)
    on_disk = {p.relative_to(spec).as_posix() for p in spec.rglob("*") if p.is_file()}
    print("ARCHIVE entries %d, patterns lines %d, SBCL lines %d, package entries %d | mismatches %d | files on disk not in ARCHIVE: %s" % (
        len(archive["files"]), number, sbcl, len(package["files"]), len(bad), sorted(on_disk - listed - {"ARCHIVE_MANIFEST.json"})))
    for item in bad[:20]:
        print("   ", item)
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
