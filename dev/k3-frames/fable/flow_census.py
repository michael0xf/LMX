"""Where the bootstrap's `analyze` and `validateEntry` spend their work for one entry (FLOW-COST-1216.md).

    python -B flow_census.py ENTRY FILE_OR_DIRECTORY... [--data-model lp64] [--target-os linux] [--output OUT.json]

It runs the bootstrap's own analyze, typing and validate_entry, unchanged, with counters put around a few functions from
outside. No C is written. It prints one JSON object:

    seconds      analyze (and prepare_roles in it), typing, flow
    roles        how often prepare_roles read one statement again
    functions    calls, own seconds and, where a function walks the whole state, the cells it walked
    regions      the regions the memo holds, and how many would be left if two regions that differ only in
                   activations: the numbers of foreign activations (the address of a caller's local)
                   places:      also which foreign place it is (its name), where space and TYPE are the same
                   owners:      whether an owner without fields was active
                   all:         places and owners
                 were one; `methods` is the least possible, one region for each method
    recursive    the regions that the memo keeps as recursive, and those of them whose whole cycle lies inside
"""

import argparse
import collections
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "lmx-dev" / "bootstrap"))

import completion  # noqa: E402
import flow  # noqa: E402
import model  # noqa: E402
from bootstrap import input_files  # noqa: E402
from compiler import ensure_typed  # noqa: E402
from numeric import NumericABI  # noqa: E402

COUNTS = collections.defaultdict(lambda: [0, 0.0, 0])     # name -> calls, own seconds, cells walked
OPEN: list[float] = []                                    # the seconds of the counted functions inside the open ones


def counted(owner, name, cells=None):
    original = getattr(owner, name)

    def wrapper(*args, **kwargs):
        row = COUNTS[name]
        row[0] += 1
        if cells is not None:
            row[2] += cells(*args)
        OPEN.append(0.0)
        started = time.perf_counter()
        try:
            return original(*args, **kwargs)
        finally:
            spent = time.perf_counter() - started
            row[1] += spent - OPEN.pop()
            if OPEN:
                OPEN[-1] += spent

    setattr(owner, name, wrapper)


def count_roles(report):
    """The statements that prepare_roles reads, and how many different ones they are."""
    inside = [False]
    seen = {"codeStatements": collections.Counter(), "declarations": collections.Counter()}
    reject, declaration, prepare = model._reject_receiver, model.declaration, completion.prepare_roles

    def rejecting(stmt, scope=None):
        if inside[0]:
            seen["codeStatements"][id(stmt)] += 1
        return reject(stmt, scope)

    def declaring(stmt, *args, **kwargs):
        if inside[0]:
            seen["declarations"][id(stmt)] += 1
        return declaration(stmt, *args, **kwargs)

    def preparing(*args, **kwargs):
        inside[0] = True
        started = time.perf_counter()
        try:
            return prepare(*args, **kwargs)
        finally:
            inside[0] = False
            report["seconds"]["prepareRoles"] = round(time.perf_counter() - started, 3)
            for name, counter in seen.items():
                report["roles"][name] = {"reads": sum(counter.values()), "different": len(counter),
                                         "mostForOne": max(counter.values(), default=0)}

    model._reject_receiver, model.declaration, completion.prepare_roles = rejecting, declaring, preparing


def foreign_place(symbol):
    return isinstance(symbol, tuple) and len(symbol) == 5 and symbol[0] == "P" and symbol[3][0] == "raw"


def renamed(symbol, numbers, places):
    """The symbol with each foreign activation (with `places`: each foreign place) replaced by the order in which it is met."""
    if places and foreign_place(symbol):
        return ("foreign", numbers.setdefault(symbol, len(numbers)), symbol[1], symbol[2].type)
    if isinstance(symbol, tuple):
        if len(symbol) == 2 and symbol[0] == "raw":
            return ("foreign", numbers.setdefault(symbol[1], len(numbers)))
        return tuple(renamed(part, numbers, places) for part in symbol)
    if isinstance(symbol, frozenset):
        return frozenset(renamed(part, numbers, places) for part in symbol)
    return symbol


def blind(symbol, places):
    """A text of the symbol without what `renamed` replaces, to order a footprint by."""
    if places and foreign_place(symbol):
        return "#" + symbol[1] + repr(symbol[2].type)
    if isinstance(symbol, tuple):
        if len(symbol) == 2 and symbol[0] == "raw":
            return "#"
        return "(" + " ".join(blind(part, places) for part in symbol) + ")"
    if isinstance(symbol, frozenset):
        return "{" + " ".join(sorted(blind(part, places) for part in symbol)) + "}"
    if symbol is None or isinstance(symbol, (str, int, bool)):
        return repr(symbol)
    return type(symbol).__name__ + str(id(symbol))


class Names:
    """What is needed of each entry of a footprint, kept once: the memo shares equal entries, so there are few."""

    def __init__(self, places):
        self.places = places
        self.kept: dict = {}      # id of an entry -> its text for the order, whether something in it is renamed, the entry

    def of(self, entry):
        found = self.kept.get(id(entry))
        if found is None:
            text = blind(entry, self.places)
            found = self.kept[id(entry)] = (text, "#" in text, entry)
        return found


def region_key(memo, names, owners):
    """A number for the region: two regions with one number would be one. Where the order by `blind` has ties, regions can stay
    apart that renaming would join, so the counts are upper bounds."""
    if names is None:
        footprint = frozenset(memo.footprint)
    else:
        numbers: dict = {}
        footprint = tuple(renamed(entry, numbers, names.places) if foreign else entry
                          for _, foreign, entry in sorted(map(names.of, memo.footprint), key=lambda found: found[0]))
    return hash((footprint, frozenset((owner, symbol) for owner, symbol in memo.owners if not owners or owner.fields)))


def census(memory):
    activations, places = Names(False), Names(True)
    ways = {"now": (None, False), "activations": (activations, False), "places": (places, False), "owners": (None, True),
            "all": (places, True)}
    totals = collections.Counter()
    by_target = collections.defaultdict(collections.Counter)
    targets = set()
    for (target, _shape), groups in memory.free.items():
        targets.add(target)
        memos = [memo for _, _, entries in groups.values() for found in entries.values() for memo in found]
        for name, way in ways.items():
            left = len({region_key(memo, *way) for memo in memos})
            totals[name] += left
            by_target[target][name] += left
    kept = [memo for states in memory.memo.values() for found in states.values() for memo in found]
    recursive = [memo for memo in kept if memo.recursive]
    closed = [memo for memo in recursive if not any(on_stack for _, on_stack in memo.deps)]
    most = sorted(by_target.items(), key=lambda item: -item[1]["now"])[:25]
    return ({**totals, "methods": len(targets)},
            {"kept": len(kept), "recursive": len(recursive), "closed": len(closed),
             "methods": len({target for target, states in memory.memo.items() if states})},
            [{"method": "\\".join(target.path), **counter} for target, counter in most])


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("entry")
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--data-model", default="lp64")
    parser.add_argument("--target-os", default="linux")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    files = input_files(args.inputs)
    sources = [(path.as_posix(), path.read_text(encoding="utf-8-sig")) for path in files]
    report: dict = {"entry": args.entry, "sourceFiles": len(files), "seconds": {}, "roles": {}}
    count_roles(report)
    started = time.perf_counter()
    program = model.analyze(sources, abi=NumericABI.for_model(args.data_model), entry=args.entry, target_os=args.target_os)
    report["seconds"]["analyze"] = round(time.perf_counter() - started, 3)
    entry = next(found for found in (root_entry(root, args.entry, program) for root in program.roots) if found is not None)
    started = time.perf_counter()
    ensure_typed(program)
    report["seconds"]["typing"] = round(time.perf_counter() - started, 3)
    state_cells = lambda self, target, state, *rest: len(state.cells)  # noqa: E731
    counted(flow._Analysis, "call_state", state_cells)
    counted(flow._Analysis, "retire", lambda self, state, *rest: len(state.cells))
    counted(flow._Analysis, "_memo_begin", lambda self, target, context, state, key: len(state.cells))
    counted(flow._Analysis, "_memo_store", lambda self, recorder, state, *rest: len(state.cells))
    counted(flow._Analysis, "meet", lambda self, states: sum(len(state.cells) for state in states))
    counted(flow.State, "fork", lambda self: len(self.cells))
    for name in ("_free_find", "_memo_find", "_memo_apply", "signature_targets", "native_leaf_inputs", "context", "call"):
        counted(flow._Analysis, name)
    memory = flow.FlowMemory()
    started = time.perf_counter()
    try:
        flow.validate_entry(program, entry, memory)
        report["verdict"] = "accepted"
    except model.BootstrapError as error:
        report["verdict"] = str(error)
    report["seconds"]["flow"] = round(time.perf_counter() - started, 3)
    report["functions"] = {name: {"calls": calls, "ownSeconds": round(spent, 3), **({"cells": cells} if cells else {})}
                           for name, (calls, spent, cells) in sorted(COUNTS.items(), key=lambda item: -item[1][1])}
    report["memo"] = {name: value for name, value in flow.MEMO_REPORT.items() if name != "mismatchLog"}
    report["regions"], report["recursive"], report["mostRegions"] = census(memory)
    text = json.dumps(report, ensure_ascii=False, indent=1)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8", newline="\n")
    print(text)


def root_entry(root, name, program):
    try:
        found = model.resolve(root, name, program)
    except model.BootstrapError:
        return None
    return found if isinstance(found, model.Scope) and found.is_method else None


if __name__ == "__main__":
    main()
