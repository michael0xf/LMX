"""Prepare graph-check fixtures from a baseline probes.py run, before running the candidate.

    python -I -B prepare_graph_rows.py BASELINE_RESULTS_DIR NEW_DIR FAMILY

The unexecuted GRAPH-BEFORE supplies the declarations. Each program writes the global seen
observation. Result and model controls increment calls on entry to the producer or receiving method.
The skipped producer and the rejected typed actual leave calls zero. Two separate demanded calls count twice.
"""
import csv
import hashlib
import re
import sys
from pathlib import Path


CONTROLS = Path(__file__).resolve().parent / "controls"
FAMILIES = {
    "retained": {"retained_pointer", "retained_pointer_identity", "retained_pointer_forms", "retained_pointer_untyped"},
    "result": {"link_result"},
    "result-types": {"link_result_types"},
    "address-result": {"link_address_result"},
    "local-link": {"link_local"},
    "for": {"for_header"},
    "word": {"code_word"},
    "flow-words": {"bare_flow"},
    "model": {"formal_model"},
}

ADDRESS_RESULT_CALLS = {
    "direct": 0, "immediate": 1, "relay": 1, "twice": 2,
    "pointer_cell": 0, "skip": 0, "local": 0, "returned": 1,
}


def set_observation(graph, name, value):
    pattern = rf"^    int: {name} 0$"
    changed, count = re.subn(pattern, f"    int: {name} {value}", graph, flags=re.M)
    if count != 1:
        raise ValueError(f"expected one initial {name} field")
    return changed


def prepare(baseline, out, family):
    entries = []
    with (baseline / "results.tsv").open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source, delimiter="\t"):
            stem = row["source"]
            if stem not in FAMILIES[family] or row["verb"] != "run":
                continue
            short = row["entry"].removeprefix("Case\\")
            if not re.fullmatch(r"[a-z_]+", short) or not re.fullmatch(r"-?[0-9]+", row["expected_seen"]):
                raise ValueError(f"unexpected observation for {stem}")
            data = (CONTROLS / (stem + ".lm3")).read_bytes()
            if hashlib.sha256(data).hexdigest() != row["source_sha256"] or row["input_sha256"] != row["source_sha256"]:
                raise ValueError(f"source differs from baseline: {stem}")
            log = (baseline / f"{stem}-run-{short}.log").read_text(encoding="utf-8-sig")
            before = re.search(r"^GRAPH-BEFORE-BEGIN\n(.*?)^GRAPH-BEFORE-END$", log, re.M | re.S)
            if before is None:
                raise ValueError(f"missing initial graph for {stem} {short}")
            expected = set_observation(before[1], "seen", row["expected_seen"])
            if family in {"result", "result-types", "model"}:
                expected = set_observation(expected, "calls", 0 if short in {"skip", "typed_wrong"} else 1)
            if family == "address-result":
                expected = set_observation(expected, "calls", ADDRESS_RESULT_CALLS[short])
            if family == "local-link":
                expected = set_observation(expected, "calls", int(short == "copy"))
            phase = row["expected_phase"]
            if phase == "ok":
                pin = "0 1 0"
            elif re.fullmatch(r"run-[1-9][0-9]*", phase):
                pin = "1 1 " + phase.removeprefix("run-")
            else:
                raise ValueError(f"unsupported graph-check phase: {phase}")
            entries.append((stem + "_" + short, row["entry"], pin, data, expected))
    if not entries or len({item[0] for item in entries}) != len(entries):
        raise ValueError("missing or duplicate graph-check entries")
    out.mkdir(parents=True, exist_ok=False)
    fixtures = out / "fixtures"
    fixtures.mkdir()
    with (out / "selected.tsv").open("w", encoding="utf-8", newline="") as manifest:
        writer = csv.writer(manifest, delimiter="\t", lineterminator="\n")
        writer.writerow(("name", "kind", "source", "pin", "entry"))
        for name, entry, pin, data, expected in entries:
            (fixtures / (name + ".lm3")).write_bytes(data)
            (fixtures / (name + ".expected")).write_bytes(expected.encode("utf-8"))
            writer.writerow((name, "graph", "tests/graph/" + name + ".lm3", pin, entry))
    print(f"{len(entries)} graph-check fixtures in {out}")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[3] not in FAMILIES:
        sys.exit(__doc__)
    prepare(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3])
