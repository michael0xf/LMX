"""Batch translation: the sources are analysed once, then each entry is validated and compiled (acceptance speed, step 2).

A single-entry run analyses all sources with its entry (completion.prepare_roles marks what the entry reaches and the call-tree
rule follows it), so the analysis is repeated for every case. The analysis depends on the entry only through the split of the
methods into `program.methods` (reached from the entry, the ones that are compiled) and `program.code_only` (the rest): every
other fact of the analysed program is the same for every entry. Here the analysis runs once without an entry and records, for
each block, what the call-tree rule follows (the targets it marks and the DATA it consumes). For an entry, `reached` is the
closure of that record, which is what the call-tree rule marks for that entry; `select` gives the program that split, and
the entry is typed and proven (validate_entry, with --check-flow) and the Backend runs on it as they run after a single-entry analysis. The output of every entry is byte for
byte the output of the single-entry run (tests/test_batch.py, and --verify-single on a real run).

A program that needs a role that depends on the entry (a block without CODE that a caller gives the method role) is not
analysed once: BatchUnsupported, and the single-entry runs stay the way to translate it.

For a worker that forks: `analyse_once` returns one analysed Program; after a fork `translate` can be called for any entry of
the list on the child's copy. Without a fork the entries follow one another on the same Program (`select` sets the split anew).
"""

from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import sys
import time

from compiler import Backend, ensure_typed
from model import BatchUnsupported, Program, Scope, analyze, resolve
from numeric import NumericABI
from syntax import BootstrapError


class Laps:
    """Seconds per phase, added to the dict it is given (None: only measured)."""

    def __init__(self, seconds: dict | None):
        self.seconds = {} if seconds is None else seconds
        self._mark = time.perf_counter()

    def lap(self, name: str) -> None:
        now = time.perf_counter()
        self.seconds[name] = self.seconds.get(name, 0.0) + (now - self._mark)
        self._mark = now


class Record:
    """What the call-tree rule follows, per block, from one analysis without an entry."""

    def __init__(self):
        # a method or a DATA block -> the blocks it marks as methods (calls, `@` references, typed references), in the order met
        self.edges: dict[Scope, dict[Scope, None]] = {}
        # a method -> the blocks it consumes: the DATA its paths name and its owners
        self.consumes: dict[Scope, list[Scope]] = {}
        # a DATA block whose initializers are refused -> the refusal, which an entry that consumes the block gets
        self.data_errors: dict[Scope, Exception] = {}

    def edge(self, caller: Scope, target: Scope) -> None:
        self.edges.setdefault(caller, {})[target] = None


def analyse_once(sources: list[tuple[str, str]], abi: NumericABI, target_os: str | None) -> Program:
    """The program of all sources analysed once, with every block that holds CODE a method that no entry reaches yet."""
    return analyze(sources, abi=abi, entry=None, target_os=target_os, record=Record())


def prepare(program: Program) -> None:
    """The one typing of the program (every method, reached or not), before the first entry and, for a worker that forks, before
    the fork. A refusal leaves the program as it was, and each entry then meets it itself."""
    try:
        ensure_typed(program)
    except (BootstrapError, ValueError):
        program.typed = False
        program.results.clear()


def reached(program: Program, entry: Scope) -> set[Scope]:
    """The methods the call-tree rule marks for `entry`: the entry, what its code marks, and what the initializers of the DATA
    it consumes mark, until nothing more is added."""
    record = program.record
    seen = {entry}
    consumed: set[Scope] = set()
    queue = [entry]
    while queue:
        scope = queue.pop()
        for target in record.edges.get(scope, ()):
            if target not in seen:
                seen.add(target)
                queue.append(target)
        for block in record.consumes.get(scope, ()):
            if block in consumed:
                continue
            consumed.add(block)
            if block.is_method:
                continue
            error = record.data_errors.get(block)
            if error is not None:
                raise error
            for target in record.edges.get(block, ()):
                if target not in seen:
                    seen.add(target)
                    queue.append(target)
    return seen


def select(program: Program, entry: Scope) -> None:
    """Give the program the split a single-entry analysis of `entry` gives it, in program order."""
    seen = reached(program, entry)
    program.methods = [scope for scope in program.all_methods if scope in seen]
    program.code_only = {scope for scope in program.all_methods if scope not in seen}


def find_entry(program: Program, name: str) -> Scope:
    """The one method that the written entry names."""
    entries = []
    for root in program.roots:
        try:
            found = resolve(root, name, program)
            if isinstance(found, Scope) and found.is_method and found not in entries:
                entries.append(found)
        except (BootstrapError, KeyError, ValueError):
            continue
    if not entries:
        raise ValueError(f"entry is not a supported method body: {name}")
    if len(entries) != 1:
        raise ValueError(f"entry is ambiguous; name its package explicitly: {name}")
    return entries[0]


def closure_manifest(program: Program, abi: NumericABI, target_os: str | None, source_hashes: list[dict], entry: Scope,
                     result: str) -> dict:
    return {
        "format": "lmx-bootstrap-closure-1",
        "entry": "\\".join(entry.path),
        "data_model": abi.name,
        "target_os": target_os,
        "sources": source_hashes,
        "c_headers": sorted(set(program.includes)),
        "build_checks": [],
        "build_check_policy": "reject forms requiring execution before C publication",
        "output_sha256": hashlib.sha256(result.encode("utf-8")).hexdigest(),
    }


def translate(program: Program, abi: NumericABI, target_os: str | None, source_hashes: list[dict], name: str,
              observe: list[str], seconds: dict | None = None, check_flow: bool = False) -> tuple[Scope, str, dict]:
    """One entry of the analysed program: the entry, its C and its closure manifest. `seconds`, where given, receives the seconds of
    each phase under the keys of bootstrap.py --timings (resolve, validateEntry, compile, manifest). The entry is typed and taken as
    proven (what validate_entry ends with); the flow analysis runs first only with `check_flow` (--check-flow): it keeps its callee
    facts from entry to entry (flow.FlowMemory) unless `program.flow_memory` is False (--flow-memory off): then each entry starts
    with none, as a single-entry run does."""
    phases = Laps(seconds)
    entry = find_entry(program, name)
    select(program, entry)
    phases.lap("resolve")
    if check_flow:
        from flow import FlowMemory, validate_entry
        if program.flow_memory is None:
            program.flow_memory = FlowMemory()
        try:
            validate_entry(program, entry, program.flow_memory or None)
        except BaseException:
            # a refusal leaves facts of a region half walked (a leaf proof in progress): the next entry starts with none
            if program.flow_memory:
                program.flow_memory = FlowMemory()
            raise
    else:
        ensure_typed(program)
        program.frame_proof_entries.add(entry)
    phases.lap("validateEntry")
    result = Backend(program, abi).compile(entry, observe)
    phases.lap("compile")
    manifest = closure_manifest(program, abi, target_os, source_hashes, entry, result)
    phases.lap("manifest")
    return entry, result, manifest


def read_items(path: Path) -> list[dict]:
    items = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(items, list) or not items:
        raise ValueError("a batch file is a non-empty JSON list of {case, entry, output, manifest}")
    seen = set()
    for item in items:
        if not isinstance(item, dict) or not isinstance(item.get("entry"), str) or not isinstance(item.get("output"), str):
            raise ValueError("every batch item needs an entry and an output path")
        for key in ("output", "manifest"):
            if item.get(key) is not None:
                resolved = Path(item[key]).resolve()
                if resolved in seen:
                    raise ValueError(f"batch outputs must have distinct paths: {item[key]}")
                seen.add(resolved)
    return items


def run_batch(args, input_files, publish, Phases, peak_rss) -> int:
    """bootstrap.py --batch FILE: the analysis once, then each item in the order of the file. One JSON line per event on stdout:
    the analysis, each case (ok or the refusal; a refused case does not stop the batch), the end. Exit 0 where every case was
    written, 1 where a case was refused, 3 where the program needs an analysis per entry (BatchUnsupported)."""
    try:
        items = read_items(args.batch)
        phases = Phases()
        files = input_files(args.inputs)
        outputs = [Path(item[key]).resolve() for item in items for key in ("output", "manifest") if item.get(key)]
        if any(path in files for path in outputs):
            raise ValueError("Outputs must not replace inputs")
        common_parent = Path(os.path.commonpath([path.parent for path in files]))
        sources = [(path.relative_to(common_parent).as_posix(), path.read_text(encoding="utf-8-sig")) for path in files]
        source_hashes = [{"path": path.relative_to(common_parent).as_posix(), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                         for path in files]
        phases.lap("read")
        abi = NumericABI.for_model(args.data_model)
        try:
            program = analyse_once(sources, abi, args.target_os)
        except BatchUnsupported as error:
            print(json.dumps({"event": "unsupported", "message": str(error)}), flush=True)
            return 3
        phases.lap("analyze")
        if args.flow_memory == "off":
            program.flow_memory = False
        prepare(program)
        phases.lap("typing")
        peak, method = peak_rss()
        print(json.dumps({"event": "analysis", "flowMemory": args.flow_memory, "sourceFiles": len(files), "seconds": {name: round(value, 6) for name, value in phases.seconds.items()},
                          "peakRssBytes": peak, "peakRssMethod": method}), flush=True)
    except (BootstrapError, ValueError, OSError) as error:
        print(f"bootstrap: {error}", file=sys.stderr)
        return 1
    failed = 0
    for number, item in enumerate(items):
        case = item.get("case", item["entry"])
        seconds: dict = {}
        started = time.perf_counter()
        line = {"event": "case", "case": case, "entry": item["entry"], "flowMemory": args.flow_memory}
        try:
            entry, result, manifest = translate(program, abi, args.target_os, source_hashes, item["entry"], item.get("observe", []),
                                                seconds, getattr(args, "check_flow", False))
            written = time.perf_counter()
            publish(Path(item["output"]), result)
            if item.get("manifest"):
                publish(Path(item["manifest"]), json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
            seconds["write"] = time.perf_counter() - written
            line.update(ok=True, outputBytes=len(result.encode("utf-8")))
            if args.verify_single and number < args.verify_single:
                line["verified"] = verify_single(sources, abi, args.target_os, source_hashes, item, result, manifest, getattr(args, "check_flow", False))
        except (BootstrapError, ValueError, OSError) as error:
            failed += 1
            line.update(ok=False, message=str(error))
            # a refusal inside the typing of the program leaves it half typed: the next entry types it again
            program.typed = False
            program.results.clear()
        peak, _ = peak_rss()
        seconds["total"] = time.perf_counter() - started
        line.update(seconds={name: round(value, 6) for name, value in seconds.items()}, peakRssBytes=peak)
        print(json.dumps(line), flush=True)
        if line.get("verified") is False:
            return 1
    print(json.dumps({"event": "done", "cases": len(items), "failed": failed, "flowMemory": args.flow_memory}), flush=True)
    return 1 if failed else 0


def verify_single(sources, abi, target_os, source_hashes, item: dict, result: str, manifest: dict, check_flow: bool = False) -> bool:
    """The check against the single-entry way: analyse with the entry and compile; the C and the manifest must be equal."""
    program = analyze(sources, abi=abi, entry=item["entry"], target_os=target_os)
    entry = find_entry(program, item["entry"])
    if check_flow:
        from flow import validate_entry
        validate_entry(program, entry)
    else:
        ensure_typed(program)
        program.frame_proof_entries.add(entry)
    single = Backend(program, abi).compile(entry, item.get("observe", []))
    return single == result and closure_manifest(program, abi, target_os, source_hashes, entry, single) == manifest
