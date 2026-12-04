from hashlib import sha256
from pathlib import Path
import re

root = Path.cwd()
job = root / "build2/sol-scope-audit-6mQIUJ7R"
source = job / "tree-expression-common-operators"
build = root / "build2/opus-lw/sol-expression-operators-20261203-211259"
sonnet = Path("dev/pointer_forms/sonnet")
helper = Path("dev/pointer_forms/helper")
mapping = {
    "src/l2src/p0_parser.lm2": sonnet / "src/l2src/p0_parser.lm2",
    "src/l2src/p0_scan.lm2": sonnet / "s5/src/l2src/p0_scan.lm2",
    "src/l2src/l2_frontend_resolve.lm2": sonnet / "src/l2src/l2_frontend_resolve.lm2",
    "src/l2src/lmx_graph.lm2": sonnet / "s5/src/l2src/lmx_graph.lm2",
    "src/l2src/l2_graph_build.lm2": sonnet / "s5/src/l2src/l2_graph_build.lm2",
    "src/l2src/l2_graph_tool.lm2": sonnet / "s5/src/l2src/l2_graph_tool.lm2",
    "src/l2src/lmx_graph_run.lm2": helper / "s5/src/l2src/lmx_graph_run.lm2",
    "tools/build.lm2": sonnet / "s5/tools/build.lm2",
}
plan = (build / "quick-plan.log").read_text(encoding="utf-8")
checks = {
    path: (before, after)
    for before, after, path in re.findall(r"^([0-9a-f]{64}) -> ([0-9a-f]{64})  (\S+)", plan, re.M)
}
assert checks.keys() == mapping.keys(), checks.keys()
reference = build.parent / "stage-sol-model-head-20261203-201545" / "inputs.sha256"
previous = {path: digest for digest, path in (
    line.split(maxsplit=1) for line in reference.read_text(encoding="utf-8").splitlines() if line
)}
records = []
for path, target in mapping.items():
    _, new = checks[path]
    old = previous[path]
    have = sha256(target.read_bytes()).hexdigest()
    data = (source / path).read_bytes()
    if new != sha256(data).hexdigest() or have not in (old, new):
        raise ValueError(f"Source mismatch for {target}: current {have}; expected {old} or {new}")
    records.append((target, data, new))
for target, data, digest in records:
    target.write_bytes(data)
    print(digest, target.as_posix())

