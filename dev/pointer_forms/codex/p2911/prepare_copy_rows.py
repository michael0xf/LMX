"""Prepare 29.11.2 graph rows before executing the first copy candidate.

    python -I -B dev/pointer_forms/codex/p2911/prepare_copy_rows.py GRAPH NEW_DIRECTORY
"""
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
SHARED = HERE.parent / "p2912"
CASES = (
    # Entry, run diagnostic, Source.item, Observed.seen, Factory calls.
    ("address", 0, 7, 7, 0),
    ("fields", 0, 7, 7, 0),
    ("shared", 0, 9, 9, 0),
    ("replace_slot", 0, 7, 74, 0),
    ("empty", 0, 7, 37, 0),
    ("computed", 0, 7, 7, 1),
    ("no_source", 5, 7, 0, 0),
    ("extra", 5, 7, 0, 0),
    ("scalar", 4, 7, 0, 0),
    ("skipped", 0, 7, 7, 0),
    ("expanded", 0, 7, 7, 0),
    ("empty_link", 5, 7, 0, 0),
    ("two_links", 5, 7, 0, 0),
)


def prepare(graph, destination):
    rows = runpy.run_path(str(SHARED / "prepare_graph_rows.py"))
    run_graph = runpy.run_path(str(SHARED / "probes.py"))["run_graph"]
    work = destination / "baseline"
    work.mkdir(parents=True, exist_ok=False)
    source = (HERE / "shallow_copy.lm3").read_bytes()
    before = rows["unexecuted_graph"](run_graph, graph, work, "shallow_copy", source)
    entries = []
    for entry, code, item, seen, calls in CASES:
        expected = rows["set_observation"](before, "item", item, initial=7)
        expected = rows["set_observation"](expected, "seen", seen)
        expected = rows["set_observation"](expected, "calls", calls)
        pin = f"1 1 {code}" if code else "0 1 0"
        entries.append(("copy_" + entry, "Case\\" + entry, pin, source, expected))
    rows["write_fixtures"](destination, entries)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    prepare(Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve())
