r"""opus, 2026-11-30: a candidate tree of the leaf writer as a BASE tree with the files of OVERLAY on top
(dev/leaf_writer/opus/PLAN-L1.md: L1.1a + L1.1b, then + L1.2 ...), and inputs.sha256 recomputed for every file the
result holds. A file of the overlay that is not in the published selfbuild/inputs.sha256 is refused (a new file must
be entered by the step that makes it).

opus, 2026-12-02: the step that makes a new file enters it in NEW-FILES.txt at the root of its overlay folder, one
tree-relative path a line (`#` starts a comment). Such a file is accepted and gets a line at the end of the tree's
inputs.sha256; a path listed there but absent from that overlay is refused.

    python -I overlay_tree.py REPO BASE_TREE OUT_TREE OVERLAY...
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

repo, base, out = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
base_stage = Path(os.environ.get("LW_BASE_STAGE", str(repo / "build2" / "opus-s3" / "stage-s3-01")))
overlays = [Path(p) for p in sys.argv[4:]]
if out.exists():
    raise SystemExit("the output tree exists: %s" % out)
shutil.copytree(base, out)
listed = set()
for row in (base / "inputs.sha256").read_text(encoding="utf-8").splitlines():
    if row.strip():
        listed.add(row.split("  ", 1)[1])
new_files = []
for overlay in overlays:
    declared = set()
    entry = overlay / "NEW-FILES.txt"
    if entry.is_file():
        for row in entry.read_text(encoding="utf-8").splitlines():
            row = row.split("#", 1)[0].strip()
            if row:
                if not (overlay / row).is_file():
                    raise SystemExit("NEW-FILES.txt names a file the overlay does not hold: %s (%s)" % (row, overlay))
                declared.add(row)
    for f in sorted(p for p in overlay.rglob("*") if p.is_file()):
        rel = f.relative_to(overlay).as_posix()
        # An executor's notes, tables and lists at the root of its folder are not tree files.
        if "/" not in rel:
            continue
        if rel not in listed:
            if rel not in declared:
                raise SystemExit("not in inputs.sha256: %s (from %s)" % (rel, overlay))
            if rel not in new_files:
                new_files.append(rel)
        (out / rel).parent.mkdir(parents=True, exist_ok=True)
        (out / rel).write_bytes(f.read_bytes())
        print("overlay", rel, hashlib.sha256(f.read_bytes()).hexdigest()[:16])
lines = (out / "inputs.sha256").read_bytes().split(b"\n")
for i, row in enumerate(lines):
    if not row.strip():
        continue
    rel = row.split(b"  ", 1)[1].decode("utf-8")
    p = out / rel
    if p.is_file():
        lines[i] = hashlib.sha256(p.read_bytes()).hexdigest().encode() + b"  " + rel.encode()
    else:
        # opus, 2026-12-02: a file the tree does not hold comes from the base stage the build copies (lw_build.sh,
        # BASE = build2/opus-s3/stage-s3-01), not from today's selfbuild: selfbuild moves on (the Linux bootstrap
        # delivery 3f4d3b265 changed lmx_clock and others), the base stage does not.
        src = base_stage / rel
        if not src.is_file() or hashlib.sha256(src.read_bytes()).hexdigest().encode() != row.split(b"  ", 1)[0]:
            raise SystemExit("base-stage file differs from inputs.sha256 and is not in the tree: %s" % rel)
ends_with_newline = len(lines) > 1 and lines[-1] == b""
if ends_with_newline:
    lines.pop()
for rel in new_files:
    lines.append(hashlib.sha256((out / rel).read_bytes()).hexdigest().encode() + b"  " + rel.encode())
    print("new", rel)
if ends_with_newline:
    lines.append(b"")
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
print(hashlib.sha256((out / "inputs.sha256").read_bytes()).hexdigest()[:16], "inputs.sha256")
