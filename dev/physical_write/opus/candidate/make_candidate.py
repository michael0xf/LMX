"""opus, 2026-11-30: the input tree of the physical-write candidate (plan v3 §21.18): the files the candidate's stage
takes over the S3 stage (as the S2 candidates did), with inputs.sha256 for all of them.
- src/l2src/lmx_graph_run.lm2, lmx_graph.lm2, l2_graph_tool.lm2: pieces 1-6, dev/physical_write/opus/kernel/tree
  (make_pw.py);
- src/l2src/l2_graph_build.lm2: the published builder (cacc5edb), which the S3 stage does not have;
- tools/build.lm2 and tests/dyn/{graph_fn_data_typed,graph_mutation,graph_scalar_working}.lm2: pieces 7-8, Sonnet,
  dev/physical_write/sonnet/pieces78 (0e9fbe27d);
- tests/graph/{checks_reference_path_int_takes_structure,checks_reference_path_structure_takes_int,
  uninit_reference_visibility}.expected: the new expectations of rows a, b and c (Fable 9.7),
  dev/physical_write/opus/expectations;
- inputs.sha256: the published one with the rows of these files.

    python -I make_candidate.py REPO OUT_DIR
"""
import hashlib
import sys
from pathlib import Path

repo, out = Path(sys.argv[1]), Path(sys.argv[2])
K = repo / "dev/physical_write/opus/kernel/tree"
S = repo / "dev/physical_write/sonnet/pieces78"
E = repo / "dev/physical_write/opus/expectations"
FILES = {
    "src/l2src/lmx_graph_run.lm2": K / "src/l2src/lmx_graph_run.lm2",
    "src/l2src/lmx_graph.lm2": K / "src/l2src/lmx_graph.lm2",
    "src/l2src/l2_graph_tool.lm2": K / "src/l2src/l2_graph_tool.lm2",
    "src/l2src/l2_graph_build.lm2": repo / "selfbuild/src/l2src/l2_graph_build.lm2",
    "tools/build.lm2": S / "tools/build.lm2",
    "tests/dyn/graph_fn_data_typed.lm2": S / "tests/dyn/graph_fn_data_typed.lm2",
    "tests/dyn/graph_mutation.lm2": S / "tests/dyn/graph_mutation.lm2",
    "tests/dyn/graph_scalar_working.lm2": S / "tests/dyn/graph_scalar_working.lm2",
    "tests/graph/checks_reference_path_int_takes_structure.expected":
        E / "tests/graph/checks_reference_path_int_takes_structure.expected",
    "tests/graph/checks_reference_path_structure_takes_int.expected":
        E / "tests/graph/checks_reference_path_structure_takes_int.expected",
    "tests/graph/uninit_reference_visibility.expected": E / "tests/graph/uninit_reference_visibility.expected",
}
for rel, src in FILES.items():
    dst = out / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_bytes(src.read_bytes())
lines = (repo / "selfbuild/inputs.sha256").read_bytes().split(b"\n")
done = set()
for i, row in enumerate(lines):
    for rel in FILES:
        if row.endswith(b"  " + rel.encode()):
            lines[i] = hashlib.sha256((out / rel).read_bytes()).hexdigest().encode() + b"  " + rel.encode()
            done.add(rel)
missing = set(FILES) - done
if missing:
    raise SystemExit("inputs.sha256: no row for %s" % sorted(missing))
(out / "inputs.sha256").write_bytes(b"\n".join(lines))
for rel in list(FILES) + ["inputs.sha256"]:
    print(hashlib.sha256((out / rel).read_bytes()).hexdigest()[:16], rel)
