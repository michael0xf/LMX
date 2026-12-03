"""Prepare graph-check fixtures from a baseline probes.py run, before running the candidate.

    python -I -B prepare_graph_rows.py BASELINE_RESULTS_DIR NEW_DIR FAMILY
    python -I -B prepare_graph_rows.py --typed-links GRAPH_C5INT4 GRAPH_C5LOCAL5 NEW_DIR
    python -I -B prepare_graph_rows.py --raw-addresses GRAPH_C5FORM1 GRAPH_C5ARR1 NEW_DIR
    python -I -B prepare_graph_rows.py --live-addresses GRAPH_C5FORM1 GRAPH_C5ARR1 NEW_DIR
    python -I -B prepare_graph_rows.py --stream GRAPH_C5LOCAL5 NEW_DIR
    python -I -B prepare_graph_rows.py --stream-edges GRAPH_C5DIR2 NEW_DIR
    python -I -B prepare_graph_rows.py --stream-scope GRAPH_C5STREAM3 NEW_DIR
    python -I -B prepare_graph_rows.py --operators GRAPH_C5DIR2 NEW_DIR
    python -I -B prepare_graph_rows.py --operator-shapes GRAPH_C5STREAM3 NEW_DIR
    python -I -B prepare_graph_rows.py --operator-priority GRAPH_C5STREAM3 NEW_DIR
    python -I -B prepare_graph_rows.py --operator-consumption GRAPH_C5JOINT2 NEW_DIR
    python -I -B prepare_graph_rows.py --operator-links GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --operator-link-boundaries GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --operator-actuals GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --operator-actual-boundaries GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --indexed-operators GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --actual-effects GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --coordinates GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --pointer-index GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --pointer-index-boundaries GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --canonical-splice GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --canonical-links GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --compound-numeric GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --priority-query GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --array-result GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --array-result-discard GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --group-data GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --compound-places GRAPH NEW_DIR
    python -I -B prepare_graph_rows.py --declaration-forms GRAPH MIGRATED_SOURCE NEW_DIR
    python -I -B prepare_graph_rows.py --deref-places GRAPH_C5DIR2 NEW_DIR
    python -I -B prepare_graph_rows.py --deref-addresses GRAPH_C5FORM1 GRAPH_C5ARR1 NEW_DIR

The unexecuted GRAPH-BEFORE supplies the declarations. Each program writes the global seen
observation. Result and model controls increment calls on entry to the producer or receiving method.
The skipped producer and the rejected typed actual leave calls zero. Two separate demanded calls count twice.
"""
import csv
import hashlib
import json
import re
import runpy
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

# Phase, final seen, receiver/producer calls, and (for formals) separate producer calls.
ARRAY_CASES = {
    "pair": ("ok", 3, 0), "from_calls": ("ok", 3, 2), "skipped": ("ok", 1, 0),
    "wrong_element": ("run-4", 0, 1), "wrong_count": ("run-4", 0, 0),
    "empty": ("ok", 37, 0), "fixed": ("ok", 37, 0), "set": ("ok", 7, 0),
    "mixed": ("ok", 3, 1), "rect": ("ok", 3, 0), "ragged": ("run-4", 0, 0),
    "skip_invalid": ("ok", 1, 0),
}

FORMAL_CASES = {
    "explicit": ("ok", 7, 1, 0), "held": ("ok", 7, 1, 0), "computed": ("ok", 7, 1, 1),
    "zero": ("run-4", 0, 0, 0), "invalid": ("run-4", 0, 0, 0),
    "named": ("ok", 7, 1, 0), "ordinary": ("run-4", 0, 0, 0),
    "fallback": ("ok", 7, 0, 0), "default_supplied": ("ok", 7, 0, 0),
    "default_computed": ("ok", 7, 0, 1), "default_replaced": ("ok", 7, 0, 0),
}


RAW_ARRAY_CASES = {
    "open_zero": ("ok", 37, 0), "literal": ("ok", 7, 0), "copy": ("ok", 7, 0),
    "from_call": ("ok", 7, 1), "from_name": ("ok", 7, 0), "preserve": ("ok", 89, 0),
    "view": ("ok", 7, 0), "wrong_count": ("run-4", 0, 0), "wrong_element": ("run-4", 0, 0),
    "raw_pointer": ("run-4", 0, 0), "reverse": ("run-4", 0, 0), "wrong_input": ("run-4", 0, 0),
    "missing_address": ("run-4", 0, 0),
}

STREAM_CASES = {
    "plain": (1274, 0, 0), "middle": (1274, 0, 0), "computed": (1274, 2, 1),
    "ordered": (1274, 123, 1), "nested": (1274, 0, 0), "empty": (1274, 0, 0),
    "twice": (2727, 22, 2), "named": (1274, 0, 0), "skipped": (1, 0, 0),
}

# Each tuple is the required run diagnostic and the final seen value. No producer is called.
STREAM_SCOPE = {
    "nested": (0, (1274, 0)), "math": (0, (1374, 0)), "produced": (0, (1674, 1)),
    "restore": (0, (1283, 0)), "missing": (3, (0, 0)), "caller": (0, (1984, 0)),
}
STREAM_EDGES = {
    "held": (0, 1274), "repeated": (0, 2727), "scope": (0, 1274),
    "address": (0, 2), "pointer": (0, 2), "suffix": (0, 1274), "empty_named": (0, 1274),
    "unknown": (5, 0), "duplicate": (5, 0), "displaced": (5, 0),
}

OPERATOR_CASES = {
    "explicit": (5, 1, 0), "literal": (5, 1, 0), "computed": (5, 1, 1),
    "prefix": (-3, 1, 0), "suffix": (8, 1, 0), "precedence": (14, 1, 0),
    "right_group": (234, 1, 0), "builtin": (14, 0, 0), "skipped": (1, 0, 0),
}

# Run diagnostic, observation, RHS calls, Model.x, and whether Box.p was rebound to Other.x.
DEREF_PLACES = {
    "typed": (0, 6, 0, 6, False), "plain": (0, 6, 0, 6, False),
    "address": (0, 3, 0, 7, True), "selected": (0, 63, 1, 6, True),
    "moved": (0, 63, 1, 6, True), "null": (2, 0, 0, 7, False),
    "nonpointer": (2, 0, 0, 7, False), "skipped": (0, 1, 0, 7, False),
}


def set_observation(graph, name, value, *, indent=4, initial=0, type_name="int"):
    field = " " * indent + f"{type_name}: {name} "
    changed, count = re.subn("^" + re.escape(field + str(initial)) + "$", field + str(value), graph, flags=re.M)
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
    out.mkdir(parents=True, exist_ok=False)
    write_fixtures(out, entries)


def write_fixtures(out, entries):
    if not entries or len({item[0] for item in entries}) != len(entries):
        raise ValueError("missing or duplicate graph-check entries")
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


def split_programs(source, cases):
    # One rejected declaration at build time must not hide another case.
    text = (CONTROLS / source).read_text(encoding="utf-8")
    prefix, body = text.split("\nCase:\n")
    methods = list(re.finditer(r"^    ([a-z_]+):\n", body, re.M))
    if [method[1] for method in methods] != list(cases):
        raise ValueError(f"{source}: method names differ from expectations")
    for i, method in enumerate(methods):
        end = methods[i + 1].start() if i + 1 < len(methods) else len(body)
        yield method[1], (prefix + "\nCase:\n" + body[method.start():end]).encode("utf-8")


def unexecuted_graph(run_graph, tool, work, stem, data):
    source = work / (stem + ".lm3")
    source.write_bytes(data)
    log, phase, _ = run_graph(tool, work, "check", source, "")
    (work / (stem + ".log")).write_bytes(log.encode("utf-8"))
    before = re.search(r"^GRAPH-BEFORE-BEGIN\n(.*?)^GRAPH-BEFORE-END$", log, re.M | re.S)
    if phase != "ok" or before is None:
        raise ValueError(f"{stem}: baseline graph check returned {phase}")
    return before[1]


def prepare_coordinates(tool, out):
    run_graph = runpy.run_path(str(CONTROLS.parent / "probes.py"))["run_graph"]
    work = out / "baseline"
    work.mkdir(parents=True, exist_ok=False)
    entries = []
    vectors = {
        "rank_two": (0, 5, 0), "rank_three": (0, 5, 0), "linear": (0, 5, 0),
        "residual": (0, 5, 0), "write": (0, 8, 0), "effects": (0, 5, 12),
        "carry": (0, 5, 0), "negative": (7, 0, 0), "cross_negative": (0, 3, 0),
        "beyond": (7, 0, 0), "overflow": (7, 0, 0),
    }
    shapes = {
        "inner_open": (0, 5, 0), "ambiguous": (4, 0, 0), "partial": (4, 0, 0),
        "flat_write": (0, 8, 1), "refused_write": (7, 0, 0),
    }
    for family, effects, cases in (("rect_indices", "order", vectors), ("rect_index_shapes", "calls", shapes)):
        for name, data in split_programs(family + ".lm3", cases):
            stem = "coordinate_" + name
            before = unexecuted_graph(run_graph, tool, work, stem, data)
            code, seen, count = cases[name]
            expected = set_observation(set_observation(before, "seen", seen), effects, count)
            if name in {"write", "flat_write"}:
                old = "[7 3 5 9]"
                if expected.count(old) != 1:
                    raise ValueError(f"{stem}: expected one initialized physical Array")
                expected = expected.replace(old, "[7 3 8 9]")
            entries.append((stem, "Case\\" + name, f"1 1 {code}" if code else "0 1 0", data, expected))
    write_fixtures(out, entries)


def prepare_canonical_links(tool, out):
    probes = runpy.run_path(str(CONTROLS.parent / "probes.py"))
    directory = probes["LINKS"]
    cases = json.loads((directory / "expectations.pending.json").read_text(encoding="utf-8"))["cases"]
    by_id = {case["id"].split("_", 1)[0]: case for case in cases}
    calls = {"002": 1, "003": 1, "010": 0}
    work = out / "baseline"
    work.mkdir(parents=True, exist_ok=False)
    entries = []
    for number in ("001", "002", "003", "004", "009", "010"):
        case = by_id[number]
        name = "canonical_link_" + number
        source = probes["capture_result"](directory / case["source"], case["expected"]["entry"])
        graph = unexecuted_graph(probes["run_graph"], tool, work, name, source)
        expected = set_observation(graph, "seen", case["expected"]["result"], initial=99)
        if number in calls:
            expected = set_observation(expected, "calls", calls[number])
        entries.append((name, r"Observed\capture", "0 1 0", source, expected))
    write_fixtures(out, entries)


def prepare_canonical_splice(tool, out):
    probes = runpy.run_path(str(CONTROLS.parent / "probes.py"))
    directory = probes["LINKS"]
    expectations = json.loads((directory / "expectations.pending.json").read_text(encoding="utf-8"))
    case, = (entry for entry in expectations["cases"] if entry["id"] == "002_computed_splice_once")
    source = probes["capture_result"](directory / case["source"], case["expected"]["entry"])
    short = rb"node\calls += 1"
    if source.count(short) != 1:
        raise ValueError("expected the single counter increment in canonical 002")
    work = out / "baseline"
    work.mkdir(parents=True, exist_ok=False)
    cases = (("canonical", short), ("node_long", rb"node\calls := node\calls + 1"),
             ("data_named", rb"Factory\calls := Factory\calls + 1"), ("data_short", rb"Factory\calls += 1"))
    entries = []
    for name, increment in cases:
        stem = "canonical_splice_" + name
        data = source.replace(short, increment)
        graph = unexecuted_graph(probes["run_graph"], tool, work, stem, data)
        expected = set_observation(graph, "seen", case["expected"]["result"], initial=99)
        expected = set_observation(expected, "calls", 1)
        entries.append((stem, r"Observed\capture", "0 1 0", data, expected))
    write_fixtures(out, entries)


def prepare_compound_numeric(tool, out):
    run_graph = runpy.run_path(str(CONTROLS.parent / "probes.py"))["run_graph"]
    work = out / "baseline"
    work.mkdir(parents=True, exist_ok=False)
    # phase, returned observation, stored x, stored y, RHS calls
    cases = {
        "local": (0, 9, 6, 2, 0), "through_pointer": (0, 9, 9, 2, 0),
        "old_value": (0, 11, 11, 2, 1), "result": (0, 10, 9, 2, 0),
        "immediate": (0, 10, 9, 2, 0), "right": (0, 12, 12, 6, 0),
        "skipped": (0, 0, 6, 2, 0), "unknown": (3, 0, 6, 2, 0),
        "failed": (6, 0, 6, 2, 0), "overflow": (6, 0, 2147483647, 2, 0),
        "operation": None,
    }
    operations = {
        "add": ("+=", 9), "subtract": ("-=", 3), "multiply": ("*=", 18),
        "divide": ("/=", 2), "remainder": ("%=", 0), "shift_left": ("<<=", 48),
        "shift_right": (">>=", 0), "and": ("&=", 2), "or": ("|=", 7),
        "xor": ("^=", 5), "power": ("**=", 216),
    }
    entries = []

    def pin(name, entry, data, outcome):
        phase, seen, x, y, calls = outcome
        stem = "compound_numeric_" + name
        graph = unexecuted_graph(run_graph, tool, work, stem, data)
        for field, value, initial in (("seen", seen, 0), ("x", x, 6), ("y", y, 2), ("calls", calls, 0)):
            graph = set_observation(graph, field, value, initial=initial)
        entries.append((stem, "Case\\" + entry, f"1 1 {phase}" if phase else "0 1 0", data, graph))

    for name, data in split_programs("compound_numeric_place.lm3", cases):
        if name != "operation":
            pin(name, name, data, cases[name])
            continue
        operation = rb"Observed\x += 3"
        if data.count(operation) != 1:
            raise ValueError("expected one selected operation in the numeric control")
        for label, (spelling, value) in operations.items():
            source = data.replace(operation, rb"Observed\x " + spelling.encode() + b" 3")
            pin(label, name, source, (0, value, value, 2, 0))
    write_fixtures(out, entries)


def prepare_compound_places(tool, out):
    run_graph = runpy.run_path(str(CONTROLS.parent / "probes.py"))["run_graph"]
    work = out / "baseline"
    work.mkdir(parents=True, exist_ok=False)
    entries = []
    # Each 1 in order is an index selection, each 2 an RHS evaluation.
    # Repeating the selector in the source must remain visible even when the final array agrees.
    cases = {"compound": (0, 87, 12, 1), "once": (0, 87, 12, 1),
             "repeated": (0, 87, 112, 1), "bounds": (7, 0, 1, 2)}
    for name, data in split_programs("compound_index_place.lm3", cases):
        stem = "compound_place_" + name
        graph = unexecuted_graph(run_graph, tool, work, stem, data)
        answer, seen, order, at = cases[name]
        for field, value in (("seen", seen), ("order", order), ("at", at)):
            graph = set_observation(graph, field, value)
        cells = "cells [3 7]"
        if graph.count(cells) != 1:
            raise ValueError(f"{stem}: expected one initialized physical Array")
        if answer == 0:
            graph = graph.replace(cells, "cells [8 7]")
        entries.append((stem, "Case\\" + name, f"1 1 {answer}" if answer else "0 1 0", data, graph))
    write_fixtures(out, entries)


def prepare_declaration_forms(tool, migrated, out):
    run_graph = runpy.run_path(str(CONTROLS.parent / "probes.py"))["run_graph"]
    original = migrated.read_bytes()
    call = b"h(it := int(it 5); y := 4)"
    if original.count(call) != 1 or b"fn: h (@Any: it; int: y 0)" not in original:
        raise ValueError("expected the reviewed declarg_outer_name_literal_length source")
    work = out / "baseline"
    work.mkdir(parents=True, exist_ok=False)
    cases = [
        ("named", "it := int(it 5)", 6),
        ("group", "it := (int(it 5))", 5),
        ("nested", "it := ((int(it 5)))", 5),
        ("positional", "int(it 5)", 6),
        ("positional_group", "(int(it 5))", 5),
        ("computed", "it := int(it producer())", 6),
    ]
    entries = []
    for name, argument, length_plus_four in cases:
        stem = "decl_form_" + name
        data = original.replace(call, f"h({argument}; y := 4)".encode())
        expected = unexecuted_graph(run_graph, tool, work, stem, data)
        if name == "named":
            # Use the physical declaration printed in the positional case. The
            # outer label selects the input and adds no group to its value.
            old = "(h (:= it ((int it 5))) (:= y 4))"
            new = "(h (:= it (int it 5)) (:= y 4))"
            if expected.count(old) + expected.count(new) != 1:
                raise ValueError("unexpected named declaration in baseline Graph print")
            expected = expected.replace(old, new)
        expected = set_observation(expected, "seen", length_plus_four, indent=8)
        entries.append((stem, "", "0 1 0", data, expected))
    write_fixtures(out, entries)


def prepare_stream(tool, out, *, edges=False):
    if edges:
        cases = [(name, code, (seen, 0)) for name, (code, seen) in STREAM_EDGES.items()]
        prepare_observations(tool, out, "link_stream_edges", "link_stream_edge_", ("seen", "calls"), cases)
    else:
        cases = [(name, 0, values) for name, values in STREAM_CASES.items()]
        prepare_observations(tool, out, "link_stream", "link_stream_", ("seen", "order", "calls"), cases)


def prepare_observations(tool, out, source, prefix, fields, cases):
    run_graph = runpy.run_path(str(CONTROLS.parent / "probes.py"))["run_graph"]
    work = out / "baseline"
    work.mkdir(parents=True)
    data = (CONTROLS / (source + ".lm3")).read_bytes()
    before = unexecuted_graph(run_graph, tool, work, source, data)
    entries = []
    for name, code, values in cases:
        expected = before
        for field, value in zip(fields, values, strict=True):
            expected = set_observation(expected, field, value)
        pin = f"1 1 {code}" if code else "0 1 0"
        entries.append((prefix + name, "Case\\" + name, pin, data, expected))
    write_fixtures(out, entries)


def prepare_deref_places(tool, out):
    run_graph = runpy.run_path(str(CONTROLS.parent / "probes.py"))["run_graph"]
    work = out / "baseline"
    work.mkdir(parents=True)
    data = (CONTROLS / "deref_place.lm3").read_bytes()
    # The earlier Graph prints a raw word in a unary destination. Ask it to print a compound
    # destination in the same statement, then substitute the ordinary unary expression tree.
    surrogate = data.decode("utf-8")
    printed = {}
    for i, name in enumerate((r"Box\p", "held", "pp", "value", "p")):
        stand_in = f"placeWitness\\field{i}"
        surrogate, count = re.subn(r"^( *)\\" + re.escape(name) + " :=", lambda m: m[1] + stand_in + " :=", surrogate, flags=re.M)
        if not count:
            raise ValueError(f"missing unary destination {name}")
        child = r"(Box \ p)" if name == r"Box\p" else name
        printed[f"(placeWitness \\ field{i})"] = (f"(\\ {child})", count)
    before = unexecuted_graph(run_graph, tool, work, "deref_place", surrogate.encode("utf-8"))
    for old, (new, count) in printed.items():
        if before.count(old) != count:
            raise ValueError(f"unexpected number of printed destinations: {old}")
        before = before.replace(old, new)
    box = r"Box: (@int p (@ (Model \ x)))"
    model = "Model:\n    int: x 7\n"
    if before.count(box) != 1 or before.count(model) != 1:
        raise ValueError("missing original physical fields")
    entries = []
    for name, (code, seen, calls, x, rebound) in DEREF_PLACES.items():
        expected = set_observation(set_observation(before, "seen", seen), "calls", calls)
        expected = expected.replace(model, f"Model:\n    int: x {x}\n")
        if rebound:
            expected = expected.replace(box, "Box:\n    @int: p @(Other\\x)\nend: Box")
        pin = f"1 1 {code}" if code else "0 1 0"
        entries.append(("deref_place_" + name, "Case\\" + name, pin, data, expected))
    write_fixtures(out, entries)


def prepare_raw_arrays(formal, array, out, *, deferred=False, deref=False):
    run_graph = runpy.run_path(str(CONTROLS.parent / "probes.py"))["run_graph"]
    work = out / "baseline"
    work.mkdir(parents=True)
    entries = []
    for name, program in split_programs("link_raw_array.lm3", RAW_ARRAY_CASES):
        stem = "link_raw_" + name
        # Each formerly rejected declaration gets its own process. Keep the original entry "run".
        data = program.replace(("\nCase:\n    " + name + ":\n").encode(), b"\nCase:\n    run:\n")
        literal = b"[]@: dest ["
        if literal in data:
            if data.count(literal) != 1:
                raise ValueError(f"{stem}: ambiguous declaration")
            witness = data.replace(literal, b"[]lmx: dest [")
            indexed = b" dest[0]\n"
            reads = witness.count(indexed) if deferred else 0
            if reads:
                # An unreached computed declaration has no element address at graph construction.
                # A fresh unresolved name makes the reference printer retain precisely that expression.
                witness = witness.replace(indexed, b" unresolvedArray[0]\n")
            printed = unexecuted_graph(run_graph, array, work, stem, witness)
            if reads:
                if printed.count("unresolvedArray") != reads:
                    raise ValueError(f"{stem}: missing deferred element")
                printed = printed.replace("unresolvedArray", "dest")
            if printed.count("[]lmx") != 1:
                raise ValueError(f"{stem}: missing printed type")
            expected = printed.replace("[]lmx", "[]@")
        else:
            expected = unexecuted_graph(run_graph, formal, work, stem, data)
        phase, seen, made = RAW_ARRAY_CASES[name]
        expected = set_observation(set_observation(expected, "seen", seen), "made", made)
        if name == "preserve":
            if deref:
                for pointer in ("old", "now"):
                    word = f":=: \\{pointer} "
                    if expected.count(word) != 1:
                        raise ValueError(f"{stem}: missing unary destination {pointer}")
                    expected = expected.replace(word, f":=: (\\ {pointer}) ")
            for old, new in ((7, 8), (3, 9)):
                field = f"    int: x {old}\n"
                if expected.count(field) != 1:
                    raise ValueError(f"{stem}: missing pointed-to field")
                expected = expected.replace(field, f"    int: x {new}\n")
        pin = "0 1 0" if phase == "ok" else "1 1 " + phase.removeprefix("run-")
        entries.append((stem, "Case\\run", pin, data, expected))
    write_fixtures(out, entries)


def prepare_typed_links(early, local, out):
    run_graph = runpy.run_path(str(CONTROLS.parent / "probes.py"))["run_graph"]
    out.mkdir(parents=True, exist_ok=False)
    work = out / "baseline"
    work.mkdir()
    entries = []
    # c5int4 retains the written link literal. c5local5 prints the physical fixed/empty
    # Array descriptor and typed DATA formals. Only the unexecuted graph supplies the layout.
    programs = [
        ("link_array", name, data, local if name in {"fixed", "empty", "set"} else early, ARRAY_CASES[name])
        for name, data in split_programs("link_array.lm3", ARRAY_CASES)
    ]
    formal = (CONTROLS / "link_formal.lm3").read_bytes()
    programs.extend(("link_formal", name, formal, local, expected) for name, expected in FORMAL_CASES.items())
    for family, name, data, graph, (phase, *values) in programs:
        stem = family + "_" + name
        expected = unexecuted_graph(run_graph, graph, work, stem, data)
        fields = ("seen", "calls", "made") if family == "link_formal" else ("seen", "calls")
        for field, value in zip(fields, values, strict=True):
            expected = set_observation(expected, field, value)
        if family == "link_array" and name == "set":
            # The indexed store updates this physical element as well as the observation.
            if expected.count("refs [0]") != 1:
                raise ValueError(f"{stem}: missing baseline element")
            expected = expected.replace("refs [0]", "refs [@First]")
        pin = "0 1 0" if phase == "ok" else "1 1 " + phase.removeprefix("run-")
        entries.append((stem, "Case\\" + name, pin, data, expected))
    write_fixtures(out, entries)


if __name__ == "__main__":
    if len(sys.argv) == 5 and sys.argv[1] == "--typed-links":
        prepare_typed_links(*(Path(value).resolve() for value in sys.argv[2:]))
    elif len(sys.argv) == 4 and sys.argv[1] == "--stream-scope":
        cases = [(name, code, values) for name, (code, values) in STREAM_SCOPE.items()]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), "link_stream_scope",
                             "link_scope_", ("seen", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--coordinates":
        prepare_coordinates(*(Path(value).resolve() for value in sys.argv[2:]))
    elif len(sys.argv) == 4 and sys.argv[1] == "--pointer-index":
        cases = [
            ("direct", 0, (8, 1)), ("target", 0, (8, 0)), ("direct_bounds", 7, (3, 0)),
            ("fixed_read", 0, (3, 0)), ("open_read", 0, (5, 0)), ("write_alias", 0, (88, 1)),
            ("rectangle", 0, (5, 0)), ("bounds", 7, (3, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "pointer_array_index", "pointer_index_", ("seen", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--pointer-index-boundaries":
        cases = [
            ("sequential", 0, (3, 1)), ("rebind_control", 0, (1, 1)), ("direct_address", 0, (3, 0)),
            ("direct_compound", 0, (8, 0)), ("defended", 4, (3, 0)), ("address", 0, (3, 0)),
            ("compound", 0, (8, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "pointer_array_boundary", "pointer_boundary_", ("seen", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--canonical-splice":
        prepare_canonical_splice(*(Path(value).resolve() for value in sys.argv[2:]))
    elif len(sys.argv) == 4 and sys.argv[1] == "--canonical-links":
        prepare_canonical_links(*(Path(value).resolve() for value in sys.argv[2:]))
    elif len(sys.argv) == 4 and sys.argv[1] == "--compound-numeric":
        prepare_compound_numeric(*(Path(value).resolve() for value in sys.argv[2:]))
    elif len(sys.argv) == 4 and sys.argv[1] == "--compound-places":
        prepare_compound_places(*(Path(value).resolve() for value in sys.argv[2:]))
    elif len(sys.argv) == 4 and sys.argv[1] == "--operator-consumption":
        cases = [("explicit", 0, (9, 1, 0, 9)), ("unused", 0, (3, 1, 0, 0)),
                 ("twice", 0, (14, 1, 1, 0)), ("destination", 0, (9, 1, 0, 9)),
                 ("argument", 0, (9, 1, 0, 9)), ("skipped", 0, (0, 0, 0, 0))]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), "link_operator_consumption",
                             "link_consumption_", ("seen", "calls", "reads", "place"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--operator-links":
        cases = [("static", 0, (5, 1, 0)), ("nested", 0, (5, 1, 0)), ("empty", 0, (5, 1, 0)),
                 ("computed_value", 0, (5, 1, 1)), ("computed_operator_field", 0, (5, 1, 1)),
                 ("unused", 0, (2, 1, 0)), ("skipped", 0, (0, 0, 0))]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), "operator_link_occurrence",
                             "operator_link_", ("seen", "calls", "made"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--operator-link-boundaries":
        cases = [
            ("lexical", 0, (5, 1, 0)), ("repeated", 0, (6, 1, 0)),
            ("long_chain", 0, (16, 5, 0)), ("two_calls", 0, (6, 1, 2)),
            ("unused_right", 0, (2, 1, 0)), ("unused_left", 0, (4, 1, 0)),
            ("skipped", 0, (0, 0, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "operator_link_boundaries", "operator_boundary_", ("seen", "calls", "made"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--operator-actuals":
        cases = [
            ("single", 0, (5, 1, 0)), ("grouped", 0, (5, 1, 0)),
            ("middle", 0, (759, 1, 0)), ("named", 0, (759, 1, 0)),
            ("from_link", 0, (5, 1, 0)), ("computed", 0, (5, 1, 1)),
            ("unknown", 5, (0, 0, 0)), ("skipped", 0, (0, 0, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "operator_actuals", "operator_actual_", ("seen", "calls", "made"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--actual-effects":
        cases = [
            ("ordinary", 0, (73, 12, 0)), ("empty", 0, (73, 12, 0)),
            ("hidden_left", 0, (3, 2, 1)), ("held_left", 0, (3, 0, 1)), ("skipped", 0, (0, 0, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "operator_actual_effects", "actual_effect_", ("seen", "order", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--indexed-operators":
        cases = [
            ("direct", 0, (5, 1, 0)), ("held", 0, (5, 1, 0)), ("computed", 0, (5, 1, 1)),
            ("value", 0, (5, 1, 1)), ("unused", 0, (2, 1, 0)), ("argument", 0, (5, 1, 1)),
            ("skipped", 0, (0, 0, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "operator_indexed_links", "indexed_operator_", ("seen", "calls", "reads"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--operator-actual-boundaries":
        cases = [
            ("prior_refusal", 4, (0, 0, 0)), ("unknown_tail", 5, (0, 1, 0)),
            ("named_source", 0, (759, 0, 1)), ("mixed_source", 0, (759, 1, 1)),
            ("plain", 0, (759, 0, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "operator_actual_boundaries", "actual_boundary_", ("seen", "calls", "made"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--group-data":
        cases = [
            ("named", 0, (234, 1)), ("spaced", 0, (234, 1)), ("compact", 0, (234, 1)),
            ("compact_count", 0, (2, 1)), ("named_count", 0, (2, 1)), ("direct", 0, (34, 0)),
            ("outside", 7, (0, 0)), ("skipped", 0, (0, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "operator_group_data", "group_data_", ("seen", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--array-result-discard":
        cases = [("value", 0, (9, 1)), ("pointer", 4, (0, 1)), ("wrong_element", 4, (0, 1))]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "array_result_discard", "discard_array_", ("seen", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--array-result":
        cases = [
            ("direct", 0, (1, 1)), ("sized", 0, (2, 1)), ("wrong_element", 4, (0, 1)),
            ("wrong_extent", 4, (0, 1)), ("pointer_value", 4, (0, 1)), ("round", 5, (0, 0)),
            ("typed_query", 0, (100, 1)), ("pointer_source", 0, (1, 1)),
            ("pointer_query", 0, (100, 1)), ("skipped", 0, (0, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "array_result_type", "array_result_", ("seen", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--priority-query":
        cases = [
            ("plus", 0, (100, 0)), ("minus", 0, (100, 0)), ("times", 0, (110, 0)),
            ("power", 0, (131, 0)), ("named", 0, (100, 0)), ("stored", 0, (100, 0)),
            ("computed", 0, (100, 1)), ("user", 0, (120, 0)), ("quoted", 3, (0, 0)),
            ("nul", 3, (0, 0)), ("missing", 3, (0, 0)), ("unsuitable", 4, (0, 0)),
            ("wrong_type", 4, (0, 0)), ("two", 5, (0, 0)),
        ]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(),
                             "operator_priority_query", "priority_query_", ("seen", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--operator-priority":
        outcomes = {"lower": (14, 1, 0), "higher": (20, 1, 0), "right": (14, 1, 0),
                    "left": (20, 1, 0), "computed": (20, 1, 1), "lazy": (0, 0, 0), "ordinary": (14, 0, 0)}
        cases = [(name, 0, values) for name, values in outcomes.items()]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), "link_operator_priority",
                             "link_priority_", ("seen", "calls", "made"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--operator-shapes":
        cases = [(name, 0, (1274, 1)) for name in ("plain", "missing", "mutable", "depth", "sides")]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), "link_operator_shape",
                             "link_shape_", ("seen", "calls"), cases)
    elif len(sys.argv) == 4 and sys.argv[1] == "--operators":
        cases = [(name, 0, values) for name, values in OPERATOR_CASES.items()]
        prepare_observations(Path(sys.argv[2]).resolve(), Path(sys.argv[3]).resolve(), "link_operator", "link_operator_",
                             ("seen", "calls", "made"), cases)
    elif len(sys.argv) == 5 and sys.argv[1] == "--declaration-forms":
        prepare_declaration_forms(*(Path(value).resolve() for value in sys.argv[2:]))
    elif len(sys.argv) == 4 and sys.argv[1] == "--deref-places":
        prepare_deref_places(*(Path(value).resolve() for value in sys.argv[2:]))
    elif len(sys.argv) == 5 and sys.argv[1] in {"--raw-addresses", "--live-addresses", "--deref-addresses"}:
        prepare_raw_arrays(*(Path(value).resolve() for value in sys.argv[2:]), deferred=sys.argv[1] != "--raw-addresses",
                           deref=sys.argv[1] == "--deref-addresses")
    elif len(sys.argv) == 4 and sys.argv[1] in {"--stream", "--stream-edges"}:
        prepare_stream(*(Path(value).resolve() for value in sys.argv[2:]), edges=sys.argv[1] == "--stream-edges")
    elif len(sys.argv) == 4 and sys.argv[3] in FAMILIES:
        prepare(Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3])
    else:
        sys.exit(__doc__)
