"""Prepare 29.11.2 graph rows before executing the first copy candidate.

    python -I -B dev/pointer_forms/codex/p2911/prepare_copy_rows.py [--scalar-presence | --scalar-places | --namespace | --data-arguments | --sources | --nested-sources | --graph-sources | --merge-targets | --parent | --lifetime | --data-result | --explicit-call | --retained | --book-retained] GRAPH NEW_DIRECTORY
"""
import json
from pathlib import Path
import re
import runpy
import sys
import textwrap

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


NAMESPACE_CASES = (
    # Entry, run diagnostic, A.left, Observed.seen, Factory calls.
    ("grouped", 0, 2, 27, 0),
    ("independent_names", 0, 9, 97, 0),
    ("parent", 0, 2, 5, 0),
    ("from_data", 0, 2, 2, 0),
    ("produced", 0, 2, 2, 1),
    ("skipped", 0, 2, 2, 0),
    ("deep", 0, 2, 29, 0),
)


DATA_CASES = (
    # Entry, run diagnostic, Original.x, Observed.seen, Factory calls.
    ("untouched", 0, 3, 12, 0),
    ("defaulted", 0, 3, 3, 1),
    ("supplied", 0, 3, 8, 1),
    ("named", 0, 3, 6, 1),
    ("deep", 0, 3, 39, 0),
    ("one_merge", 5, 3, 0, 0),
)

SOURCE_CASES = (
    # Entry, run diagnostic, Original.x, Observed.seen, Factory calls.
    ("shallow", 0, 3, 3, 0),
    ("kept", 0, 3, 21, 0),
    ("computed", 0, 3, 3, 1),
    ("extra", 5, 3, 0, 1),
    ("deep", 0, 3, 397, 0),
    ("empty_between", 0, 3, 37, 0),
    ("only_one", 5, 3, 0, 0),
    ("deep_computed", 0, 3, 37, 1),
)


SUITES = {
    "--parent": ("copy_parent", "seed", 5, "copy_parent_", (
        ("direct", 0, 5, 5, 0),
        ("by_pointer", 0, 5, 5, 0),
        ("copied", 0, 5, 5, 0),
    )),
    "--lifetime": ("copy_data_lifetime", "x", 3, "copy_life_", (
        ("twice", 0, 3, 38, 2),
        ("skipped", 0, 3, 1, 0),
        ("inspect", 0, 3, 12, 0),
        ("empty", 0, 3, 7, 0),
        ("mixed_defaults", 0, 3, 537, 1),
        ("mixed_position", 0, 3, 123, 1),
        ("mixed_names", 0, 3, 789, 1),
    )),
    "--retained": ("copy_retained_data", "x", 3, "copy_retained_", (
        ("control", 0, 3, 799, 0),
        ("nested", 0, 3, 799, 1),
        ("separate", 0, 3, 38, 2),
        ("pointer_control", 0, 3, 799, 0),
        ("pointer", 0, 3, 799, 1),
    )),
    "--scalar-presence": ("retained_scalar_presence", "seed", 5, "retained_presence_", (
        ("clear_write", 0, 5, 9, 1),
        ("clear_read", 5, 5, 0, 1),
        ("zero", 0, 5, 100, 1),
        ("rejected", 4, 5, 57, 0),
    )),
    "--scalar-places": ("retained_scalar_places", "seed", 5, "retained_scalar_", (
        ("address", 0, 5, 799, 0),
        ("deferred", 0, 5, 555, 1),
        ("supplied", 0, 5, 88, 0),
        ("separate", 0, 5, 85, 1),
        ("wide_control", 0, 5, 0, 0),
        ("wide", 0, 5, 0, 0),
    )),
    "--explicit-call": ("copy_explicit_call", "x", 3, "copy_explicit_", (
        ("control", 0, 3, 4, 0),
        ("control_args", 0, 3, 8, 0),
        ("explicit", 0, 3, 3, 1),
        ("with_args", 0, 3, 8, 1),
    )),
    "--data-result": ("copy_data_result", "x", 3, "copy_return_", (
        ("inspect_result", 0, 3, 12, 0),
        ("returned", 0, 3, 3, 1),
        ("supplied", 0, 3, 8, 1),
        ("inspect_conflict", 0, 3, 13, 0),
        ("duplicate", 2, 3, 0, 1),
    )),
    "--merge-targets": ("merge_shared_targets", "x", 3, "merge_targets_", (
        ("aliases", 0, 3, 883, 0),
        ("reversed", 0, 3, 883, 0),
        ("assigned", 0, 3, 883, 0),
        ("assigned_reversed", 0, 3, 883, 0),
        ("cycle", 0, 3, 887, 0),
    )),
    "--graph-sources": ("copy_graph_sources", "x", 3, "copy_graph_", (
        ("aliases", 0, 8, 88, 0),
        ("loop_control", 0, 3, 7, 0),
        ("loop_copy", 0, 3, 7, 0),
        ("typed_array", 4, 3, 0, 0),
        ("raw_array", 4, 3, 0, 0),
        ("deep_array", 4, 3, 0, 0),
    )),
    "--nested-sources": ("composition_nested_sources", "x", 3, "composition_nested_", (
        ("named", 0, 3, 3, 0),
        ("extra", 5, 3, 0, 0),
        ("deep", 0, 3, 37, 0),
        ("held", 0, 3, 12, 0),
        ("deferred", 0, 3, 3, 1),
    )),
    "--sources": ("composition_sources", "x", 3, "composition_", SOURCE_CASES),
    "receiver": ("shallow_copy", "item", 7, "copy_", CASES),
    "--namespace": ("copy_namespace", "left", 2, "copy_ns_", NAMESPACE_CASES),
    "--data-arguments": ("copy_data_arguments", "x", 3, "copy_args_", DATA_CASES),
}


def book_retained_rows(graph, work, rows, run_graph):
    book = HERE.parents[3] / "docs/spec/examples/data_frames"
    endings = {
        "001_own_and_retained_outer": ("ExplicitMain", "Scope"),
        "011_repeated_argument_binding": ("refused", "SharedArguments"),
    }
    entries = []
    for case in json.loads((book / "cases.json").read_text(encoding="utf-8"))["cases"]:
        if case["id"] not in endings:
            continue
        if case["source_role"] != "DATA_FRAGMENT":
            raise ValueError(f"{case['id']} must be called from an ordinary R0")
        method, owner = endings[case["id"]]
        fragment = (book / case["source"]).read_text(encoding="utf-8").rstrip() + "\n"
        # Close the levels implicitly closed at the source file's EOF before adding the observer.
        fragment += f"    end: {method}\nend: {owner}\n"
        calls = [(item["id"], item["ordinary_call"], item["expected"]) for item in case["observations"]
                 if item["kind"] == "value" and isinstance(item["expected"], int)]
        if owner == "Scope":
            calls.insert(0, ("direct-control", r"Scope\C()", 5))
        for key, call, expected in calls:
            name = "active_" + case["id"][:3] + "_" + key.replace("-", "_")
            source = ("(\n" + textwrap.indent(fragment, "    ") +
                      "    CoreObserved:\n        int: seen 0\n    end: CoreObserved\n)\n"
                      "sub: main ()\n    @: shared node[0]\n"
                      f"    shared\\CoreObserved\\seen := shared\\{call}\nmain()\n").encode("utf-8")
            before = rows["unexecuted_graph"](run_graph, graph, work, name, source)
            [indent] = re.findall(r"^( *)int: seen 0$", before, re.M)
            after = rows["set_observation"](before, "seen", expected, indent=len(indent))
            entries.append((name, "", "0 1 0", source, after))
    return entries


def prepare(graph, destination, suite="receiver"):
    rows = runpy.run_path(str(SHARED / "prepare_graph_rows.py"))
    run_graph = runpy.run_path(str(SHARED / "probes.py"))["run_graph"]
    work = destination / "baseline"
    work.mkdir(parents=True, exist_ok=False)
    if suite == "--book-retained":
        entries = book_retained_rows(graph, work, rows, run_graph)
        rows["write_fixtures"](destination, entries)
        return
    stem, field, start, prefix, cases = SUITES[suite]
    source = (HERE / (stem + ".lm3")).read_bytes()
    before = rows["unexecuted_graph"](run_graph, graph, work, stem, source)
    entries = []
    for entry, code, item, seen, calls in cases:
        expected = rows["set_observation"](before, field, item, initial=start)
        expected = rows["set_observation"](expected, "seen", seen)
        expected = rows["set_observation"](expected, "calls", calls)
        if suite == "--scalar-places" and entry in ("wide_control", "wide"):
            expected = rows["set_observation"](expected, "child_value", 3000000000, type_name="size_t")
            if entry == "wide":
                expected = rows["set_observation"](expected, "outer_value", 3000000000, type_name="size_t")
        pin = f"1 1 {code}" if code else "0 1 0"
        entries.append((prefix + entry, "Case\\" + entry, pin, source, expected))
    rows["write_fixtures"](destination, entries)


if __name__ == "__main__":
    args = sys.argv[1:]
    suite = args.pop(0) if args and args[0].startswith("--") and args[0] in (*SUITES, "--book-retained") else "receiver"
    if len(args) != 2:
        raise SystemExit(__doc__)
    prepare(Path(args[0]).resolve(), Path(args[1]).resolve(), suite)
