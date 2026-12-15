"""Rebuild the five historical merge fixtures with explicit whole sources.

    python -I -B prepare_merge_migrations.py BUILT_STAGE GRAPH_EXE NEW_DIRECTORY
"""
import argparse
import csv
import hashlib
import re
import runpy
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SHARED = HERE.parent / "p2912"
BASELINE = ROOT / "steps/witnesses/opus-2912-link-arrays-20261203/c5source1-wide.tsv"
CLONE_FUNCTION = (("merge(f1)", "merge(@f1 ())"),)
EDITS = {
    "defined_call_body": CLONE_FUNCTION,
    "descriptor": ((r"merge(f2\data;", r"merge(@(f2\data);"),),
    "merge_callable": CLONE_FUNCTION,
    "merge_recursion": CLONE_FUNCTION,
    "merge_repeat": (
        ("merge(M; N; M)", "merge(@M; @N; @M)"),
        ("merge(N; M; N)", "merge(@N; @M; @N)"),
    ),
}
OBSERVED = re.compile(r"^    Observed:\n.*?^    end: Observed\n", re.M | re.S)


def observed(graph):
    matches = OBSERVED.findall(graph)
    if len(matches) != 1:
        raise ValueError("Expected one Observed group in the graph")
    return matches[0]


def prepare(stage, graph, destination):
    with BASELINE.open(encoding="utf-8") as file:
        prior = {row["program"]: row for row in csv.DictReader(file, delimiter="\t")}
    rows = runpy.run_path(str(SHARED / "prepare_graph_rows.py"))
    run_graph = runpy.run_path(str(SHARED / "probes.py"))["run_graph"]
    work = destination / "baseline"
    destination.mkdir(parents=True, exist_ok=False)
    work.mkdir()
    entries = []
    for name, edits in EDITS.items():
        baseline = prior[name]
        if baseline["input"] != "stage" or baseline["c5source1_reviewed"] != "PASS":
            raise ValueError(f"{name} has no passing original receipt")
        source = (stage / f"tests/graph/{name}.lm3").read_bytes()
        golden = (stage / f"tests/graph/{name}.expected").read_bytes()
        if (hashlib.sha256(source).hexdigest() != baseline["source_sha256"]
                or hashlib.sha256(golden).hexdigest() != baseline["expected_sha256"]):
            raise ValueError(f"{name} differs from the recorded original")
        old_graph = rows["unexecuted_graph"](run_graph, graph, work, name + "_old", source)
        expected = golden.decode("utf-8")
        outputs = observed(expected)
        if old_graph.replace(observed(old_graph), outputs, 1) != expected:
            raise ValueError(f"{name} changes fields outside Observed")
        updated = source.decode("utf-8")
        for old, new in edits:
            if sum(line.count(old) for line in updated.splitlines() if not line.lstrip().startswith("#")) != 1:
                raise ValueError(f"{name} must contain one executable occurrence of {old}")
            updated = updated.replace(old, new)
        data = updated.encode("utf-8")
        new_graph = rows["unexecuted_graph"](run_graph, graph, work, name + "_new", data)
        if observed(new_graph) != observed(old_graph):
            raise ValueError(f"{name} changed the original observation declarations")
        entries.append((name, "", "0 1 0", data, new_graph.replace(observed(old_graph), outputs, 1)))
    rows["write_fixtures"](destination, entries)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=Path)
    parser.add_argument("graph", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    prepare(args.stage.resolve(), args.graph.resolve(), args.destination.resolve())
