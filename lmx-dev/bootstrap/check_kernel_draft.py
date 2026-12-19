#!/usr/bin/env python3
"""Verify the draft through lmx-dev source checks, then compile and run its LMX tests.

This is temporary verification tooling. The service translation phase executes
neither a C compiler nor LMX; native compilation and execution are separate,
explicit steps of this driver. It never reads src/ or updates a service permit.

Each chosen case is translated on its own: the entry is the case's program
(CASES[name]) through the draft closure of that entry. Translations run one
after another; each translated case is compiled and run in a pool of --jobs
workers (default 1) while the next case is translated (author, 8 Dec:
«приёмку черновика переводить по случаям, а не одной программой на все 18»).
"""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import ctypes
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import re
import shutil
import signal
import subprocess
import sys
from threading import Event
import threading
import time
import uuid


ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "lmx-dev"), str(ROOT / "lmx-dev/bootstrap")]

from c99 import Compiler, PROFILES, native_compiler, native_flags
import atomic_provider
from tools.lmx_dev import slots
from tools.lmx_dev.new_sources import NAME, settings, source_set
from tools.lmx_dev.process import execute
from tools.lmx_dev.runner import Runner, sha, write_json
from tools.lmx_dev.tree_selection import DEFAULT_TREE, KERNEL_TREES, select_tree


CASES = {
    "base": "DraftChecks\\run",
    "physical": "PhysicalCheck\\run",
    "names": "NamesCheck\\run",
    "conversions": "ConversionCheck\\run",
    "lexer": "LexerCheck\\run",
    "literal_typed": "LiteralTypedCheck\\run",
    "parser_output": "ParserOutputCheck\\run",
    "parser_borrowed": "ParserOutputCheck\\borrowed_case\\run",
    "p0_right_tail": "P0RightTailCheck\\run",
    "p0_square_terminal": "P0SquareTerminalCheck\\run",
    "p0_colon": "P0ColonCheck\\run",
    "builder_pair": "BuilderPairCheck\\run",
    "parser_stream": "ParserStreamCheck\\run",
    "parser_set": "ParserSetCheck\\run",
    "parser_service": "ParserServiceCheck\\run",
    "printer": "PrinterCheck\\run",
    "parser_random": "ParserRandomCheck\\run",
    "binding": "BindingCheck\\run",
    "binding_draft": "BindingDraftCheck\\run",
    "expression": "ExpressionCheck\\run",
    "expression_draft": "ExpressionDraftCheck\\run",
    "actual_attempt": "ActualAttemptCheck\\run",
    "lower": "LowerCheck\\run",
    "l1_control_flow": "L1ControlFlowCheck\\run",
    "l1_binding_jump": "L1BindingJumpCheck\\run",
    "lower_control_roundtrip": "LowerControlRoundtripCheck\\run",
    "binding_find_compat": "BindingFindCompatCheck\\run",
    "lower_draft": "LowerDraftCheck\\run",
    "lower_run": "LowerRunCheck\\run",
    "lower_case": "LowerCaseCheck\\run",
    "typing": "TypingCheck\\run",
    "static": "StaticCheck\\run",
    "graph_tables": "GraphTablesCheck\\run",
    "arrays": "ArrayCheck\\run",
    "s3a_machine": "S3aMachineCheck\\run",
    "array_commit": "ArrayCommitCheck\\run",
    "array_snapshot": "ArraySnapshotCheck\\run",
    "array_snapshot_reason": "ArraySnapshotReasonCheck\\run",
    "array_snapshot_oom": "ArraySnapshotOOMCheck\\run",
    "places": "PlacesCheck\\run",
    "mail": "MailCheck\\run",
    "memory": "MemoryCheck\\run",
    "ownership": "OwnershipCheck\\run",
    "name_identity": "NameIdentityCheck\\run",
    "data_contract": "DataContractCheck\\run",
    "names_index": "NamesIndexCheck\\run",
    "registry_check": "RegistryCheck\\run",
    "child": "ChildCheck\\run",
    "callback": "CallbackCheck\\check\\run",
    "running_message": "RunningMessageCheck\\run",
    "thread_leave": "ThreadLeaveCheck\\run",
    "collect_current": "CollectCurrentCheck\\run",
    "running_loop": "RunningLoopCheck\\run",
    "running_reply": "RunningReplyCheck\\run",
    "forms": "FormsCheck\\run",
    "thread": "ThreadCheck\\run",
    "running": "RunningCheck\\run",
    "executor": "ExecutorCheck\\R0",
    "executor_watchdog": "ExecutorCheck\\watchdog\\run",
    "executor_mail": "ExecutorMailCheck\\run",
    "deadline_expiry": "RunningCheck\\expired",
    "c_call_one_actual": "CDoorProbe\\run",
    "l1_graph": "L1GraphCheck\\run",
    "l1_text": "L1TextCheck\\run",
    "l1_state": "L1StateCheck\\run",
    "l1_emit_expr": "L1EmitExprCheck\\run",
    "l1_emit_stmt": "L1EmitStmtCheck\\run",
    "l1_emit_decl": "L1EmitDeclCheck\\run",
    "l1_emit_header": "L1EmitHeaderCheck\\run",
    "l1_receivers": "L1ReceiversCheck\\run",
    "l1_emit_fn": "L1EmitFnCheck\\run",
    "l1_platform": "L1PlatformCheck\\run",
    "l1_unit": "L1UnitCheck\\run",
    "l1_callee": "L1CalleeCheck\\run",
}

# Cases that run lowered only: their sources hold forms the temporary Python bootstrap
# refuses (a path step to an occurrence square, same-named members of one Structure), so
# they stand outside kernel and tests, the ordinary closure, in lmx-dev/kernel-draft/cases,
# and the driver lowers them from their own entry (the route the bracket contract, section 10,
# names for the execution of access).
LOWERED_ONLY = {
    "struct_occurrence": "D\\run",
    "head_occurrence_call": "HeadOccurrenceCheck\\run",
}


def case_entry(name: str) -> str:
    """The entry of a case: an ordinary one from CASES, a lowered-only one from LOWERED_ONLY."""
    if name in CASES:
        return CASES[name]
    if name in LOWERED_ONLY:
        return LOWERED_ONLY[name]
    raise KeyError(name)

# Exit status a case must end with, by the target OS; a case not listed ends normally with 0.  abort() is SIGABRT on
# POSIX and exit status 3 under the MinGW runtime. The probe c_call_one_actual returns 7 (phase C, one C door call).
EXPECTED_EXIT = {
    "deadline_expiry": {"linux": -signal.SIGABRT, "win": 3},
    "c_call_one_actual": {"linux": 7, "win": 7},
}

# Extra C sources and link flags of one case. Only the named case receives them: every other case compiles exactly as before.
# The probe wraps pthread_create, pthread_join and free; those wrappers must not reach any other case.
# Source paths are relative to the tree named by --tree-root (lmx-dev/kernel-3 or lmx-dev/kernel-draft).
# "needs": "gnu-ld" marks a link that TinyCC cannot make (it has no --wrap): under TinyCC the case is not applicable, not failed.
CASE_LINK = {
    "executor_watchdog": {
        "sources": ("tests/watchdog_join.c",),
        "flags": ("-pthread", "-Wl,--wrap=pthread_create,--wrap=pthread_join,--wrap=free"),
        "needs": "gnu-ld",
    },
}

# Cases whose ASAN run also detects leaks (a ptraced host cannot run LeakSanitizer: then this case fails, visibly).
LEAK_CHECKED = ("thread",)

# Cases that ask the host allocator for a size it cannot give and test that the kernel refuses. The contract of the kernel is
# C's: a host allocator may return NULL, and the kernel refuses. ASAN by default (allocator_may_return_null=0) aborts on such
# a size instead of returning NULL, which ends the case before the refusal is seen; here it returns NULL, as malloc does.
REFUSED_ALLOCATION = ("ownership", "array_snapshot", "array_snapshot_reason", "array_snapshot_oom")

# The acceptance source file. It is a source of every case closure, no longer one translated program: the earlier
# dispatcher DraftAcceptance\run that reached all cases at once is not translated any more.
ACCEPTANCE_SOURCE = DEFAULT_TREE + "/tests/acceptance.lm2"
ACCEPTANCE_ENTRY = "DraftAcceptance\\run"
# The service keeps only this many newest run folders while acceptance runs (folders older than that are deleted).
SERVICE_RUNS_KEPT = 60
# The batch translation of all cases of a run, in one service call: seconds (one analysis, then each case).
BATCH_TIMEOUT = 3600
# What one native at work announces at most, in MiB: a compiled check of the pinned TinyCC takes 100 to 400 MiB.
NATIVE_PEAK_MB = 400
DEADLINE_DIAGNOSTIC = "the overall close deadline expired with the close still running"


def draft_modules(tree_root: str = DEFAULT_TREE) -> str:
    """The LMX modules of the draft, kernel and tests, as paths from the root, joined by semicolons (the form gate reads them)."""
    return draft_modules_with_cases(keep_cases=False, tree_root=tree_root)


def draft_modules_with_cases(keep_cases: bool, tree_root: str = DEFAULT_TREE) -> str:
    """The same list, with the lowered-only cases of kernel-draft/cases appended where the caller lowers them."""
    tree = select_tree(ROOT, tree_root)
    draft = tree.path
    directories = ("kernel", "tests", "cases") if keep_cases else ("kernel", "tests")
    modules = []
    for directory in directories:
        actual_directory = tree.member(draft / directory)
        for item in sorted(actual_directory.glob("*.lm2")):
            modules.append(tree.member(item).relative_to(ROOT).as_posix())
    return ";".join(modules)


class MemoryStatus(ctypes.Structure):
    _fields_ = [("dwLength", ctypes.c_ulong), ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong), ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong), ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong), ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong)]


def physical_memory():
    """Total and available physical memory in bytes on Windows; None on other systems."""
    if os.name != "nt":
        return None
    status = MemoryStatus()
    status.dwLength = ctypes.sizeof(MemoryStatus)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
        return None
    return status.ullTotalPhys, status.ullAvailPhys


class MemorySampler:
    """Samples system-wide physical memory while one translation runs (Windows only; None elsewhere)."""

    def __init__(self) -> None:
        self.total = None
        self.lowest_free = None
        self.stop_event = Event()
        self.thread = None

    def sample(self) -> None:
        status = physical_memory()
        if status is None:
            return
        total, free = status
        self.total = total
        self.lowest_free = free if self.lowest_free is None else min(self.lowest_free, free)

    def start(self) -> None:
        if os.name != "nt":
            return
        self.sample()
        self.thread = threading.Thread(target=self.loop, daemon=True)
        self.thread.start()

    def loop(self) -> None:
        while not self.stop_event.wait(0.25):
            self.sample()

    def stop(self) -> dict | None:
        if self.thread is None:
            return None
        self.stop_event.set()
        self.thread.join(10)
        self.sample()
        if self.total is None or self.lowest_free is None:
            return None
        return {"scope": "system-wide physical memory", "samplingSeconds": 0.25,
                "totalMb": round(self.total / 2 ** 20), "lowestFreeMb": round(self.lowest_free / 2 ** 20),
                "peakUsedMb": round((self.total - self.lowest_free) / 2 ** 20)}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def acceptance_peak_mb(args, config: dict) -> int:
    """The peak an acceptance run announces to the slots of the machine, in MiB: --peak-mb where it is given, else the
    greater of its translations and of the natives at work together. The two never overlap in time."""
    peak = getattr(args, "peak_mb", None)
    if peak is not None:
        return peak
    peaks = slots.settings(config)["peaksMb"]
    translations = peaks.get("check:translate", peaks["default"]) * max(1, getattr(args, "translate_jobs", 1))
    natives = NATIVE_PEAK_MB * max(1, getattr(args, "run_jobs", None) or getattr(args, "jobs", 1))
    return max(translations, natives)


def children_peak_rss_mb() -> float | None:
    """Largest peak resident memory of any waited child so far, in MiB (getrusage RUSAGE_CHILDREN; Linux only)."""
    if os.name == "nt":
        return None
    import resource
    return round(resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss / 1024, 1)


def stage_memory(before: float | None, after: float | None, shared: bool = False) -> dict | None:
    """A stage's peak. Exact when the stage raised the child high-water mark; otherwise only an upper bound.

    The mark belongs to all children of this process: with concurrent stages (shared) it is not one stage's peak.
    """
    if before is None or after is None:
        return None
    return {"scope": "children high-water mark (getrusage RUSAGE_CHILDREN, Linux)", "peakRssMb": after,
            "raisedHighWaterMark": after > before, "sharedWithConcurrentStages": shared}


def bootstrap_peak_mb(timings: dict | None) -> float | None:
    """Peak memory of the translator process itself, from its own --timings file (both platforms)."""
    if not isinstance(timings, dict) or timings.get("peakRssBytes") is None:
        return None
    return round(timings["peakRssBytes"] / 2 ** 20, 1)


FUNCTION_START = re.compile(r"^[A-Za-z_].*\) \{$")
ARRAY_START = re.compile(r"^[A-Za-z_].*= \{$")
NUMBER_LINE = re.compile(r"^\s*[-+0-9a-fA-FxX., ]*$")


def c_composition(path: Path) -> dict:
    """Bytes of a translated C file by kind: function bodies, numeric initializer arrays, and the rest.

    A body runs from a column-zero signature to the next column-zero brace; an array runs from a column-zero
    `= {` to the next column-zero `};`. An array counts as numeric when every body line is only numbers.
    """
    data = path.read_bytes()
    lines = data.splitlines(keepends=True)
    kinds = {"bodyBytes": 0, "numericArrayBytes": 0, "restBytes": 0, "functions": 0, "numericArrays": 0}
    index = 0
    while index < len(lines):
        text = lines[index].rstrip(b"\r\n").decode("utf-8", errors="replace")
        if FUNCTION_START.match(text):
            end = index + 1
            while end < len(lines) and lines[end].rstrip(b"\r\n") != b"}":
                end += 1
            if end < len(lines):
                kinds["bodyBytes"] += sum(len(line) for line in lines[index:end + 1])
                kinds["functions"] += 1
                index = end + 1
                continue
        if text.startswith('__asm__(".section .rodata'):
            # a numeric table of graph.py, written as .long data in an __asm__ block: counted as numeric too
            end = index + 1
            while end < len(lines) and not lines[end].startswith(b'    ".text\\n");'):
                end += 1
            if end < len(lines):
                kinds["numericArrayBytes"] += sum(len(line) for line in lines[index:end + 1])
                kinds["numericArrays"] += 1
                index = end + 1
                continue
        if ARRAY_START.match(text):
            end = index + 1
            while end < len(lines) and not lines[end].startswith(b"};"):
                end += 1
            if end < len(lines):
                body = [line.rstrip(b"\r\n").decode("utf-8", errors="replace") for line in lines[index + 1:end]]
                block = sum(len(line) for line in lines[index:end + 1])
                if all(NUMBER_LINE.match(line) for line in body):
                    kinds["numericArrayBytes"] += block
                    kinds["numericArrays"] += 1
                else:
                    kinds["restBytes"] += block
                index = end + 1
                continue
        kinds["restBytes"] += len(lines[index])
        index += 1
    kinds["totalBytes"] = len(data)
    kinds["partsAddUp"] = kinds["bodyBytes"] + kinds["numericArrayBytes"] + kinds["restBytes"] == len(data)
    return kinds


def git_state() -> dict:
    result = {}
    commands = {
        "head": ["git", "rev-parse", "HEAD"],
        "status": ["git", "status", "--short", "--untracked-files=all"],
        "changes": ["git", "diff", "--name-status", "HEAD", "--"],
    }
    for key, argv in commands.items():
        try:
            completed = subprocess.run(argv, cwd=ROOT, stdin=subprocess.DEVNULL,
                                       capture_output=True, text=True, encoding="utf-8",
                                       errors="replace", timeout=15, check=False)
            result[key] = {"argv": argv, "exitCode": completed.returncode,
                           "stdout": completed.stdout.strip(), "stderr": completed.stderr.strip()}
        except (OSError, subprocess.TimeoutExpired) as error:
            result[key] = {"argv": argv, "error": str(error)}
    return result


FIXTURES = {
    r"BindingCheck\run": ("binding-reference.txt",),
    r"ExpressionCheck\run": ("expression-reference.txt",),
    r"FormsCheck\run": ("forms-reference.txt",),
    r"TypingCheck\run": ("typing-reference.txt",),
    r"StaticCheck\run": ("static-reference.txt",),
    r"LexerCheck\run": ("lexer-reference.txt",),
    r"ParserSetCheck\run": ("parser-set-reference.txt",),
    r"PrinterCheck\run": ("parser-set-reference.txt", "parser-stream-reference.txt", "printer-sources.txt"),
    r"ParserStreamCheck\run": ("parser-stream-reference.txt", "parser-stream-long.txt"),
    r"ParserOutputCheck\run": ("parser-output-reference.txt",),
    r"LowerCheck\run": ("lower-reference.txt", "translation-entries.txt", "translation-program.txt", "translation-library.txt"),
    r"LowerRunCheck\run": ("lower-run-reference.txt",),
    r"L1EmitHeaderCheck\run": ("header-p0-input.txt", "header-p0-expected.txt"),
    r"TranslationCheck\run": ("translation-entries.txt", "translation-program.txt", "translation-library.txt"),
}
PARSER_SET_HEADER = re.compile(rb"== (?:[0-9]+ )([0-9]+) ([0-9]+)(?: [0-9]+){6}\n")


def lexer_fixture_paths(data: bytes) -> set[str]:
    """The lexer list stores two eight-digit hashes and a root-relative path per line."""
    paths = set()
    for line in data.splitlines(keepends=True):
        if not line.endswith(b"\n") or len(line) < 20 or line[8:9] != b" " or line[17:18] != b" ":
            raise ValueError("Malformed lexer-reference.txt")
        paths.add(line[18:-1].decode("utf-8"))
    return paths


def parser_set_fixture_paths(data: bytes) -> set[str]:
    """Decode the byte-counted path/expected pairs exactly as ParserSetCheck reads them."""
    at, paths = 0, set()
    while at < len(data):
        match = PARSER_SET_HEADER.match(data, at)
        if match is None:
            raise ValueError("Malformed parser-set-reference.txt header")
        path_bytes, expected_bytes = int(match[1]), int(match[2])
        begin = match.end()
        end = begin + path_bytes + expected_bytes
        if not path_bytes or end > len(data):
            raise ValueError("Malformed parser-set-reference.txt record length")
        paths.add(data[begin:begin + path_bytes].decode("utf-8"))
        at = end
    return paths


def fixture_path(path: Path) -> Path:
    """Follow a fixture's actual path and reject links that leave the checkout."""
    resolved = path.resolve()
    if not resolved.is_relative_to(ROOT):
        raise ValueError(f"Fixture resolves outside the project: {path}")
    return resolved


def inventory(entries: list[str], runner: Runner, target: dict | None = None,
              cwd: Path | None = None, tree_root: str = DEFAULT_TREE) -> tuple[dict, dict]:
    """Take one independent snapshot: enumerate the shared closure and hash each input once."""
    if not entries:
        raise ValueError("A draft inventory needs at least one entry")
    tree = select_tree(ROOT, tree_root)
    draft = tree.path
    source = tree.member(tree.acceptance)
    manifest = tree.member(tree.manifest)
    if source != tree.acceptance or manifest != tree.manifest:
        raise ValueError("The acceptance source and manifest must not be links")
    # The manifest and its source closure do not depend on entry. The entry changes
    # only the request's selected method and the runtime fixtures below.
    request = source_set(ROOT, source, entries[0], target)
    if request["manifest"] != str(tree.manifest):
        raise ValueError("The check must use the selected tree's bootstrap-check.json closure")
    sources = [Path(name) for name in request["sources"]]
    if any(not path.resolve().is_relative_to(draft) for path in sources):
        raise ValueError("The verification closure must stay inside the selected tree")
    producers = sorted((ROOT / "lmx-dev/bootstrap").glob("*.py"))
    producers += sorted((ROOT / "tools/lmx_dev").glob("*.py"))
    watched = {*sources, *producers, ROOT / "lmx-dev/c99.py", Path(request["manifest"]), tree.member(tree.ledger)}
    if runner.config.exists():
        watched.add(runner.config)
    fixture_dir = draft / "tests"
    for entry in entries:
        watched.update(tree.member(fixture_path(fixture_dir / name)) for name in FIXTURES.get(entry, ()))
    # a lowered-only case watches its own source, which no ordinary closure holds
    for name, lowered_entry in LOWERED_ONLY.items():
        if lowered_entry in entries:
            watched.add(tree.member(draft / "cases" / (name + ".lm2")))
    if r"ParserStreamCheck\run" in entries:
        watched.add(fixture_path(ROOT / "tests/parser/current/standalone_fence.lmx"))
        if cwd is not None:
            watched.add(fixture_path(cwd / "parser-stream-absent.lm2"))

    # The two lists are inputs themselves. Reuse their bytes for their own digest
    # and for path discovery, rather than reading them once per case.
    lists = {}
    for name, readers, parse in (
        ("lexer-reference.txt", {r"LexerCheck\run"}, lexer_fixture_paths),
        ("parser-set-reference.txt", {r"ParserSetCheck\run", r"PrinterCheck\run"}, parser_set_fixture_paths),
    ):
        if readers.intersection(entries):
            path = tree.member(fixture_path(fixture_dir / name))
            if path.is_file():
                data = path.read_bytes()
                lists[path] = data
                for relative in parse(data):
                    rel = Path(relative)
                    if rel.is_absolute() or ".." in rel.parts:
                        raise ValueError(f"Fixture list path is not root-relative: {relative}")
                    path = fixture_path(ROOT / rel)
                    for other in KERNEL_TREES:
                        if other != tree.name and path.is_relative_to(ROOT / other):
                            raise ValueError(f"Fixture references a different kernel tree: {relative}")
                    watched.add(path)
    digests = {}
    for path in sorted(watched):
        relative = str(path.relative_to(ROOT))
        if path in lists:
            digests[relative] = hashlib.sha256(lists[path]).hexdigest()
        elif path.is_file():
            digests[relative] = sha(path)
        else:
            # The stream test deliberately opens an absent cwd-relative path.
            # Tracking absence also makes creation/removal visible to stale checks.
            digests[relative] = None
    ledger_name = str(tree.member(tree.ledger).relative_to(ROOT))
    if request.get("treeRoot") not in (None, tree.name) or (
            "ledgerHash" in request and digests[ledger_name] != request["ledgerHash"]):
        raise ValueError("Selected tree or its ledger changed during inventory")
    return request, digests


def source_inventory(entry: str, runner: Runner, target: dict | None = None,
                     cwd: Path | None = None, tree_root: str = DEFAULT_TREE) -> tuple[dict, dict]:
    """Closure request and watched-file digests for one entry point."""
    return inventory([entry], runner, target, cwd, tree_root)


def run_inventory(entries: list[str], runner: Runner, target: dict | None = None,
                  cwd: Path | None = None, tree_root: str = DEFAULT_TREE) -> dict:
    """One digest per unique source, producer or fixture at this snapshot."""
    return inventory(entries, runner, target, cwd, tree_root)[1]


def inventory_hash(inventory: dict) -> str:
    return hashlib.sha256(json.dumps(inventory, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def run_is_stale(before: dict | None, after: dict, cases: list[dict]) -> bool:
    """Preserve a case's detected change even if run-level inputs later return to their prior bytes."""
    return before is None or before != after or any(case.get("stale") is True for case in cases)


def process(argv: list[str], directory: Path, name: str, timeout: float, cancel: Event,
            env: dict | None = None, memory_floor: int = 0) -> dict:
    log = directory / (name + ".log")
    started = time.monotonic()
    state, code = execute(argv, directory, env or dict(os.environ), log, timeout, cancel, memory_floor)
    return {"argv": argv, "cwd": str(directory), "execution": state, "exitCode": code,
            "durationSeconds": round(time.monotonic() - started, 3), "timeoutSeconds": timeout,
            "log": str(log), "logSha256": sha(log), "streams": "stdout and stderr combined"}


def passed(process_result: dict) -> bool:
    return process_result.get("execution") == "completed" and process_result.get("exitCode") == 0


def verified_artifacts(service: dict, request: dict, before: dict, directory: Path) -> dict:
    if (service.get("execution") != "completed" or service.get("result") != "passed"
            or service.get("exitCode") != 0 or service.get("stale") is not False
            or service.get("entry") != request["entry"] or service.get("executesProgram") is not False
            or service.get("closure", {}).get("name") != NAME
            or service.get("dataModel") != request["data_model"] or service.get("targetOs") != request["target_os"]):
        raise ValueError("The service did not return a completed, current Python translation verdict")
    if (sorted(service.get("sourceFiles", [])) != sorted(request["sources"])
            or service.get("sourceManifest") != request["manifest"]
            or service.get("treeRoot") != request.get("treeRoot")
            or service.get("ledgerHash") != request.get("ledgerHash")):
        raise ValueError("The service checked another source closure")
    artifacts = service.get("artifacts", {})
    found = {}
    for filename, digest in artifacts.items():
        path = Path(filename)
        if path.name in ("output.c", "closure.json"):
            if path.name in found or not path.is_file() or sha(path) != digest:
                raise ValueError("A service artifact is missing, duplicated or changed")
            found[path.name] = path
    if set(found) != {"output.c", "closure.json"}:
        raise ValueError("The service did not provide C and its closure manifest")
    closure = json.loads(found["closure.json"].read_bytes())
    if closure.get("format") != "lmx-bootstrap-closure-1" or closure.get("entry") != request["entry"]:
        raise ValueError("The translated closure manifest has another format or entry")
    if closure.get("output_sha256") != sha(found["output.c"]):
        raise ValueError("The generated C does not match its closure manifest")
    if closure.get("build_checks") != []:
        raise ValueError("This verifier cannot skip executed build checks required by the translated closure")
    common = Path(os.path.commonpath([str(Path(path).parent) for path in request["sources"]]))
    actual = {(common / item["path"]).resolve(): item["sha256"] for item in closure["sources"]}
    expected = {Path(path): before[str(Path(path).relative_to(ROOT))] for path in request["sources"]}
    if len(actual) != len(closure["sources"]) or actual != expected:
        raise ValueError("The C manifest does not cover exactly the pinned source bytes")
    receipt = Path(service["receipt"])
    if not receipt.is_file() or json.loads(receipt.read_bytes()) != service:
        raise ValueError("The completed service receipt is missing or changed")
    copies = {}
    for label, origin, name in (("c", found["output.c"], "translated.c"),
                                ("manifest", found["closure.json"], "closure.json"),
                                ("receipt", receipt, "service-receipt.json")):
        destination = directory / name
        shutil.copyfile(origin, destination)
        digest = sha(destination)
        if digest != sha(origin):
            raise ValueError("Copying a verified service artifact changed its bytes")
        if label != "receipt" and digest != artifacts[str(origin)]:
            raise ValueError("A service artifact changed after its receipt was verified")
        if label == "receipt" and json.loads(destination.read_bytes()) != service:
            raise ValueError("The service receipt changed during copying")
        copies[label] = {"path": str(destination), "sha256": digest, "bytes": destination.stat().st_size,
                         "origin": str(origin)}
    return copies


class Ledger:
    """The report is written from several threads: every change to a case goes through one lock."""

    def __init__(self, report: dict, path: Path):
        self.report = report
        self.path = path
        self.lock = threading.Lock()

    def merge(self, case: dict, values: dict) -> None:
        with self.lock:
            case.update(values)
            write_json(self.path, self.report)

    def note(self, key: str, value) -> None:
        """A top-level field of the report, written under the same lock."""
        with self.lock:
            self.report[key] = value
            write_json(self.path, self.report)


def translate_case(work: dict, runner: Runner, target: dict | None, cancel: Event, jobs: int,
                   service: dict | None = None, concurrent_stages: bool = False,
                   tree_root: str = DEFAULT_TREE) -> dict:
    """Translate one case and check what the service returns. Runs in the main thread, one case at a time.

    With `service` (the receipt of the case from the batch translation) nothing is translated here: the receipt is checked
    the same way as the receipt of a single-entry translation.
    """
    entry = work["entry"]
    directory = Path(work["directory"])
    case_request, before_case = source_inventory(entry, runner, target, cwd=directory, tree_root=tree_root)
    work["sourceManifest"] = case_request["manifest"]
    work["sourceFiles"] = case_request["sources"]
    work["inputsBeforeSha256"] = inventory_hash(before_case)
    if service is None:
        print(work["case"] + ": lmx-dev translate (" + entry + ")", flush=True)
        sampler = MemorySampler()
        sampler.start()
        started = time.monotonic()
        try:
            service = runner.run("check:translate", str(select_tree(ROOT, tree_root).acceptance),
                                 cancel=cancel, closure=NAME, entry=entry, target=target,
                                 catalogue=False, keep_runs=SERVICE_RUNS_KEPT, held_lock=True)
        finally:
            peak = sampler.stop()
        seconds = round(time.monotonic() - started, 3)
    else:
        peak = None
        timed = (service.get("timings") or {}).get("seconds", {})
        # the batch gives the case's own total; the single-entry timings have no total, so their phases are added
        seconds = round(timed.get("total", sum(timed.values())), 3)
    timings = service.get("timings")
    work["translation"] = {"entry": entry, "seconds": seconds, "batch": service.get("mode") == "batch",
                           "memory": peak, "memoryIncludesConcurrentStages": jobs > 1 or concurrent_stages,
                           "processPeakRssMb": bootstrap_peak_mb(timings), "bootstrapTimings": timings}
    write_json(directory / "service-result.json", service)
    work["service"] = service
    if service.get("result") != "passed":
        raise ValueError(f"The translation of {entry} was not written: {service.get('message', service.get('result'))}")
    artifacts = verified_artifacts(service, case_request, before_case, directory)
    work["artifacts"] = artifacts
    work["cComposition"] = c_composition(Path(artifacts["c"]["path"]))
    return {"request": case_request, "before": before_case, "artifacts": artifacts}


def case_environment(name: str, sanitizers: bool, keep_cases: bool = False,
                     tree_root: str = DEFAULT_TREE) -> dict:
    variables = {"LMX_KERNEL_TEST_CASE": name, "LMX_KERNEL_TEST_ROOT": str(ROOT),
                 "LMX_KERNEL_TEST_MODULES": draft_modules_with_cases(keep_cases=keep_cases, tree_root=tree_root)}
    if sanitizers:
        asan = ["detect_leaks=" + ("1" if name in LEAK_CHECKED else "0")]
        if name in REFUSED_ALLOCATION:
            asan.append("allocator_may_return_null=1")
        variables["ASAN_OPTIONS"] = ":".join(asan)
        variables["UBSAN_OPTIONS"] = "halt_on_error=1:print_stacktrace=1"
    return variables


def select_compiler(profile: str, cc: str, prefix_args: list[str], required_family: str | None,
                    expected_sha: str | None) -> tuple[Compiler, str]:
    """Resolve one driver and keep the caller's explicit wrapper arguments in its prefix."""
    compiler = native_compiler(profile, cc)
    compiler = compiler._replace(prefix=(*compiler.prefix, *prefix_args))
    if required_family and compiler.family != required_family:
        raise ValueError(f"Expected compiler family {required_family}, got {compiler.family}")
    identity = sha(Path(compiler.driver))
    if expected_sha is not None and identity.lower() != expected_sha.lower():
        raise ValueError("Resolved compiler SHA-256 differs from --compiler-sha256")
    return compiler, identity


def verify_compiler_banner(required_family: str | None, version_text: str) -> None:
    text = version_text.lower()
    if required_family == "tcc" and not any(marker in text for marker in ("tcc version", "tiny c compiler")):
        raise ValueError("The selected compiler did not identify itself as TinyCC")
    if required_family == "gcc" and ("clang" in text or not any(
            marker in text for marker in ("gcc", "free software foundation"))):
        raise ValueError("The selected compiler did not identify itself as GCC")
    if required_family == "clang" and "clang" not in text:
        raise ValueError("The selected compiler did not identify itself as Clang")


def wrap_compiler(compiler: Compiler, wrapper: str | None, wrapper_args: list[str]) -> Compiler:
    """Keep a separately resolved compiler visible behind an explicitly selected wrapper."""
    if wrapper is None:
        if wrapper_args:
            raise ValueError("--wrapper-arg requires --compiler-wrapper")
        return compiler
    resolved = shutil.which(wrapper)
    if not resolved:
        raise ValueError(f"Compiler wrapper not found: {wrapper}")
    path = os.path.abspath(resolved)
    return Compiler(path, compiler.family, (path, *wrapper_args, *compiler.prefix))


def compiler_version_prefix(compiler: Compiler, prefix_args: list[str]) -> tuple[str, ...]:
    """TinyCC refuses -v with compile-only options such as its private -B directory."""
    return compiler.prefix[:-len(prefix_args)] if prefix_args else compiler.prefix


def compiler_identity_error(compiler: Compiler | None, compiler_sha: str | None,
                            underlying: Compiler | None, underlying_sha: str | None) -> str | None:
    for label, selected, expected in (("Compiler driver", compiler, compiler_sha),
                                      ("Underlying compiler", underlying, underlying_sha)):
        if selected is None or expected is None:
            continue
        try:
            if sha(Path(selected.driver)) != expected:
                return f"{label} changed during the run"
        except OSError as error:
            return f"{label} unavailable after the run: {error}"
    return None


def reserved_atomic_define(arguments: list[str]) -> bool:
    """Only the per-unit marker may select the libatomic implementation."""
    name = "LMX_USE_LIBATOMIC"
    for index, argument in enumerate(arguments):
        if argument == "-D" and index + 1 < len(arguments):
            value = arguments[index + 1]
        elif argument.startswith("-D"):
            value = argument[2:]
        else:
            continue
        if value == name or value.startswith(name + "="):
            return True
    return False


def reserved_atomic_link(arguments: list[str]) -> bool:
    """The provider is linked only by per-unit policy, never by an ambiguous user flag."""
    for index, argument in enumerate(arguments):
        if argument == "-latomic" or argument.startswith("-l:libatomic.") or "libatomic.so" in argument:
            return True
        if argument == "-l" and index + 1 < len(arguments) and arguments[index + 1] == "atomic":
            return True
        if argument.startswith("-Wl,"):
            parts = argument[4:].split(",")
            if any(part == "-latomic" or part.startswith("-l:libatomic.") or "libatomic.so" in part
                   or (part == "-l" and i + 1 < len(parts) and parts[i + 1] == "atomic")
                   for i, part in enumerate(parts)):
                return True
    return False


def case_link(name: str) -> dict:
    """The extra C sources and link flags of one case (empty for every case not listed in CASE_LINK)."""
    return CASE_LINK.get(name, {})


class NotApplicableCase(Exception):
    """A case that the compiler cannot build as it is linked: not a failure of the kernel, and not a pass."""


def not_applicable_reason(name: str, family: str) -> str | None:
    """Why a case cannot run with a compiler of this family, or None. TinyCC has no GNU ld --wrap; GCC and Clang are not refused."""
    if case_link(name).get("needs") == "gnu-ld" and family == "tcc":
        return "not applicable: needs GNU ld --wrap (TinyCC has no --wrap)"
    return None


def linked_inventory(name: str, tree_root: str = DEFAULT_TREE) -> dict:
    """SHA-256 of each extra C source of one case, keyed by its path relative to the selected tree."""
    tree = select_tree(ROOT, tree_root).path
    return {path: sha(tree / path) for path in case_link(name).get("sources", ())}


def compile_argv(prefix, compile_flags, c_path, executable, link_flags, name: str, tree_root: str = DEFAULT_TREE) -> list[str]:
    """The compiler command of one case. An ordinary case gets the form it had before CASE_LINK existed."""
    link = case_link(name)
    tree = select_tree(ROOT, tree_root).path
    return [*prefix, *compile_flags, str(c_path), *(str(tree / path) for path in link.get("sources", ())),
            "-o", str(executable), *link_flags, *link.get("flags", ())]


def compile_case(work: dict, ctx: dict, cancel: Event, args, compiler: Compiler, flags: list[str],
                 config: dict, shared: bool) -> None:
    """Compile one case and record the executable that will be checked before running it."""
    name = work["case"]
    reason = not_applicable_reason(name, compiler.family)
    if reason is not None:
        raise NotApplicableCase(reason)
    directory = Path(work["directory"])
    artifacts = ctx["artifacts"]
    executable = directory / ("program.exe" if os.name == "nt" else "program")
    provider = getattr(args, "atomic_provider", None)
    compile_flags, link_flags = list(flags), list(getattr(args, "ldflag", []))
    marker = None
    if compiler.family == "tcc":
        try:
            inspected = atomic_provider.inspect_c(Path(artifacts["c"]["path"]), artifacts["c"].get("sha256"))
        except Exception as error:
            work.update(stale=True, atomicInputError=str(error))
            raise
        marker = inspected["marker"]
        work["atomic"] = {"marker": marker, "sourceSha256": inspected["sha256"]}
        if marker and provider is None:
            raise ValueError("TinyCC C unit uses atomics but no pinned --atomic-library was supplied")
        if provider is not None:
            try:
                atomic_provider.check_provider(provider)
            except Exception as error:
                work.update(stale=True, atomicProviderError=str(error))
                raise
        if marker:
            compile_flags.append("-DLMX_USE_LIBATOMIC=1")
            link_flags.append(provider["path"])
            work["atomic"]["provider"] = provider
    print(name + ": C compilation", flush=True)
    compile_before = children_peak_rss_mb()
    try:
        tree_root = getattr(args, "tree_root", DEFAULT_TREE)
        linked_before = linked_inventory(name, tree_root)
        compilation = process(compile_argv(compiler.prefix, compile_flags, artifacts["c"]["path"], executable, link_flags, name,
                                           tree_root),
                              directory, "compile", args.timeout, cancel,
                              memory_floor=config.get("memory_floor_mb", 0))
    finally:
        if provider is not None:
            try:
                atomic_provider.check_provider(provider)
            except Exception as error:
                work.update(stale=True, atomicProviderError=str(error))
        if compiler.family == "tcc":
            try:
                atomic_provider.inspect_c(Path(artifacts["c"]["path"]), inspected["sha256"])
            except Exception as error:
                work.update(stale=True, atomicInputError=str(error))
    if linked_inventory(name, tree_root) != linked_before:
        work.update(stale=True, linkedSourceError="A linked C source changed during compilation")
        raise ValueError(work["linkedSourceError"])
    work["linkedSources"] = linked_before
    compilation["linkedSources"] = linked_before
    compilation["memory"] = stage_memory(compile_before, children_peak_rss_mb(), shared)
    log_text = Path(compilation["log"]).read_text(encoding="utf-8", errors="replace")
    compilation["warnings"] = sum(1 for line in log_text.splitlines() if "warning:" in line)
    compilation.update(compileFlags=compile_flags, linkFlags=link_flags, atomicMarker=marker)
    work["compilation"] = compilation
    if not passed(compilation) or not executable.is_file():
        raise ValueError("Native C compilation did not complete successfully")
    if work.get("atomicProviderError") or work.get("atomicInputError"):
        raise ValueError("Atomic provider or generated C changed during compilation")
    if compiler.family == "tcc" and (provider is not None or
            (ctx.get("request", {}).get("target_os") == "linux" and
             ctx.get("request", {}).get("data_model") == "lp64")):
        soname = provider["soname"] if provider is not None else "libatomic.so.1"
        work.setdefault("atomic", {})["elf"] = atomic_provider.inspect_elf(executable, soname, marker)
    work["executable"] = {"path": str(executable), "sha256": sha(executable), "bytes": executable.stat().st_size}


def execute_case(work: dict, ctx: dict, runner: Runner, target: dict | None, cancel: Event, args,
                 config: dict, shared: bool) -> None:
    """Check and run the executable compiled for this case."""
    name = work["case"]
    entry = work["entry"]
    directory = Path(work["directory"])
    before_case = ctx["before"]
    target_os = ctx["request"]["target_os"]
    binary = work["executable"]
    executable = Path(binary["path"])
    try:
        try:
            _, current = source_inventory(entry, runner, target, cwd=directory,
                                          tree_root=getattr(args, "tree_root", DEFAULT_TREE))
        except Exception:
            work["stale"] = True
            raise
        try:
            executable_sha = sha(executable)
        except OSError as error:
            work.update(stale=True, inputCheckError=f"Executable unavailable before execution: {error}")
            raise ValueError(work["inputCheckError"]) from error
        if current != before_case or executable_sha != binary["sha256"]:
            work["stale"] = True
            raise ValueError("Source/producer bytes or this case's executable changed before its execution")
        atomic_source = work.get("atomic", {}).get("sourceSha256")
        if atomic_source is not None:
            try:
                atomic_provider.inspect_c(Path(ctx["artifacts"]["c"]["path"]), atomic_source)
            except Exception as error:
                work.update(stale=True, atomicInputError=str(error))
                raise
        native_argv = [str(executable)]
        expected_exit = EXPECTED_EXIT.get(name, {}).get(target_os, 0)
        native_timeout = args.timeout
        if name in EXPECTED_EXIT:
            native_timeout = min(args.timeout, 5.0)
            if os.name != "nt":
                # an expected abort must not leave a core dump
                native_argv = [sys.executable, "-c",
                               "import os,resource,sys; "
                               "resource.setrlimit(resource.RLIMIT_CORE,(0,resource.getrlimit(resource.RLIMIT_CORE)[1])); "
                               "os.execv(sys.argv[1],[sys.argv[1]])", str(executable)]
        work["expectedExitCode"] = expected_exit
        variables = case_environment(name, not args.no_sanitizers, tree_root=getattr(args, "tree_root", DEFAULT_TREE))
        work["environment"] = variables
        environment = {**os.environ, **variables}
        provider = getattr(args, "atomic_provider", None)
        uses_atomic = work.get("atomic", {}).get("marker") is True
        if provider is not None:
            try:
                atomic_provider.check_provider(provider)
                if uses_atomic:
                    environment, receipt = atomic_provider.loader_preflight(executable, provider, directory, environment)
                    work["atomic"]["loaderBefore"] = receipt
            except Exception as error:
                work.update(stale=True, atomicProviderError=str(error))
                raise
        print(name + ": native execution", flush=True)
        execute_before = children_peak_rss_mb()
        try:
            work["execution"] = process(native_argv, directory, "execute", native_timeout, cancel,
                                        env=environment, memory_floor=config.get("memory_floor_mb", 0))
        finally:
            if atomic_source is not None:
                try:
                    atomic_provider.inspect_c(Path(ctx["artifacts"]["c"]["path"]), atomic_source)
                except Exception as error:
                    work.update(stale=True, atomicInputError=str(error))
            if provider is not None:
                try:
                    atomic_provider.check_provider(provider)
                    if uses_atomic:
                        _, receipt = atomic_provider.loader_preflight(executable, provider, directory, environment)
                        work["atomic"]["loaderAfter"] = receipt
                        if receipt != work["atomic"]["loaderBefore"]:
                            raise ValueError("Atomic loader resolution changed during execution")
                except Exception as error:
                    work.update(stale=True, atomicProviderError=str(error))
            try:
                _, after_case = source_inventory(entry, runner, target, cwd=directory,
                                                 tree_root=getattr(args, "tree_root", DEFAULT_TREE))
                work["stale"] = bool(work.get("stale")) or after_case != before_case or sha(executable) != binary["sha256"]
            except Exception as error:
                work.update(stale=True, inputCheckError=str(error))
        work["execution"]["memory"] = stage_memory(execute_before, children_peak_rss_mb(), shared)
        if (work["execution"].get("execution") != "completed"
                or work["execution"].get("exitCode") != expected_exit):
            raise ValueError(f"Native test did not complete with its expected exit {expected_exit}")
        if name == "deadline_expiry":
            output_text = Path(work["execution"]["log"]).read_text(encoding="utf-8", errors="replace")
            if DEADLINE_DIAGNOSTIC not in output_text:
                raise ValueError("Deadline probe aborted without the expected watchdog diagnostic")
            work["deadlineDiagnostic"] = DEADLINE_DIAGNOSTIC
        if work["stale"]:
            raise ValueError("Source/producer bytes or this case's executable changed during this case")
        work["result"] = "passed"
    except Exception as error:
        work.update(result="failed", message=str(error))


def finish_case(work: dict, ctx: dict, runner: Runner, target: dict | None, cancel: Event, args,
                compiler: Compiler, flags: list[str], config: dict, shared: bool) -> None:
    """Compile and run a case in the original shared-pool mode and in lowered checks."""
    try:
        compile_case(work, ctx, cancel, args, compiler, flags, config, shared)
        execute_case(work, ctx, runner, target, cancel, args, config, shared)
    except NotApplicableCase as error:
        work.update(result="notApplicable", message=str(error))
    except Exception as error:
        work.update(result="failed", message=str(error))


def finish_and_record(ledger: Ledger, case: dict, work: dict, ctx: dict, slots: threading.BoundedSemaphore,
                      runner: Runner, target: dict | None, cancel: Event, args, compiler: Compiler, flags: list[str],
                      config: dict, shared: bool) -> None:
    try:
        finish_case(work, ctx, runner, target, cancel, args, compiler, flags, config, shared)
    finally:
        slots.release()
        work["finishedUtc"] = utc_now()
        ledger.merge(case, work)
        print(work["case"] + ": " + work["result"].upper(), flush=True)


def execute_and_record(ledger: Ledger, case: dict, work: dict, ctx: dict, runner: Runner,
                       target: dict | None, cancel: Event, args, config: dict) -> None:
    try:
        execute_case(work, ctx, runner, target, cancel, args, config, shared=True)
    except Exception as error:
        work.update(result="failed", message=str(error))
    finally:
        work["finishedUtc"] = utc_now()
        ledger.merge(case, work)
        print(work["case"] + ": " + work["result"].upper(), flush=True)


def compile_and_queue(ledger: Ledger, case: dict, work: dict, ctx: dict, slots: threading.BoundedSemaphore,
                      execution_pool: ThreadPoolExecutor, runner: Runner, target: dict | None, cancel: Event, args,
                      compiler: Compiler, flags: list[str], config: dict) -> None:
    try:
        compile_case(work, ctx, cancel, args, compiler, flags, config, shared=True)
        ledger.merge(case, work)
        execution_pool.submit(execute_and_record, ledger, case, work, ctx, runner, target, cancel, args, config)
    except NotApplicableCase as error:
        work.update(result="notApplicable", message=str(error), finishedUtc=utc_now())
        ledger.merge(case, work)
        print(work["case"] + ": NOT APPLICABLE", flush=True)
    except Exception as error:
        work.update(result="failed", message=str(error), finishedUtc=utc_now())
        ledger.merge(case, work)
        print(work["case"] + ": FAILED", flush=True)
    finally:
        slots.release()


def run_cases(ledger: Ledger, runner: Runner, target: dict | None, args, config: dict, compiler: Compiler,
              flags: list[str], cancel: Event, output: Path, cases: list[dict]) -> None:
    """Translate the cases, then compile and run them with the selected bounded pools.

    Without run_jobs each worker compiles and executes one case before taking another. With run_jobs, compilation
    and execution use separate pools. The report keeps the order of the cases and each has its own folder.
    """
    shared = args.jobs > 1
    tree_root = getattr(args, "tree_root", DEFAULT_TREE)
    services: dict = {}
    if args.translation == "batch":
        # One analysis for every case of the run (bootstrap.py --batch in the service); the receipts are then checked case
        # by case. Without a verdict the cases are translated one by one, as before, and the report says why.
        pending = [(case["case"], CASES[case["case"]]) for case in cases if not cancel.is_set()]
        summary, receipts = runner.translate_batch(str(select_tree(ROOT, tree_root).acceptance), pending, cancel=cancel, target=target,
                                                   keep_runs=SERVICE_RUNS_KEPT, held_lock=True,
                                                   jobs=args.translate_jobs, timeout=BATCH_TIMEOUT)
        ledger.note("batchTranslation", summary)
        if receipts:
            services = receipts
            ledger.note("translation", {**ledger.report["translation"], "mode": "batch: one analysis for all cases"})
        else:
            ledger.note("translation", {**ledger.report["translation"],
                                        "mode": "per case (the batch gave no verdict: " + str(summary.get("message")) + ")"})
    slots = threading.BoundedSemaphore(args.jobs)
    pool = ThreadPoolExecutor(max_workers=args.jobs, thread_name_prefix="case")
    execution_pool = (ThreadPoolExecutor(max_workers=args.run_jobs, thread_name_prefix="execute")
                      if args.run_jobs is not None else None)
    scheduled = False
    try:
        for case in cases:
            name = case["case"]
            if cancel.is_set():
                ledger.merge(case, {"result": "notRun", "message": "Verification cancelled"})
                continue
            directory = output / name
            directory.mkdir()
            work = {"case": name, "entry": case_entry(name), "directory": str(directory), "result": "notRun",
                    "startedUtc": utc_now()}
            try:
                # With per-case translation, a previously scheduled case may still be compiling or executing,
                # even when the shared pool has only one worker.
                service = services.get(name)
                ctx = translate_case(work, runner, target, cancel, args.jobs, service=service,
                                     concurrent_stages=scheduled and service is None, tree_root=tree_root)
            except Exception as error:
                work.update(result="failed", message=str(error), finishedUtc=utc_now())
                ledger.merge(case, work)
                print(name + ": FAILED", flush=True)
                continue
            ledger.merge(case, work)
            slots.acquire()
            if execution_pool is None:
                pool.submit(finish_and_record, ledger, case, work, ctx, slots, runner, target, cancel, args,
                            compiler, flags, config, shared)
            else:
                pool.submit(compile_and_queue, ledger, case, work, ctx, slots, execution_pool, runner, target,
                            cancel, args, compiler, flags, config)
            scheduled = True
    finally:
        pool.shutdown(wait=True)
        if execution_pool is not None:
            execution_pool.shutdown(wait=True)


def run_lowered(ledger: Ledger, runner: Runner, target: dict | None, args, config: dict, compiler: Compiler,
                flags: list[str], cancel: Event, output: Path, translator: dict, cases: list[dict]) -> None:
    """Reuse the verified translator and compile the C it writes in the slot this run already holds."""
    tree_root = getattr(args, "tree_root", DEFAULT_TREE)
    for case in cases:
        if cancel.is_set():
            ledger.merge(case, {"message": "Verification cancelled", "cancelled": True})
            continue
        name, entry = case["case"], case["entry"]
        directory = output / ("lowered-" + name)
        work = {**case, "directory": str(directory), "startedUtc": utc_now(), "stale": None,
                "compilerFlags": flags, "sanitizers": ledger.report["sanitizers"]["options"]}
        before = None
        lowering_entries = [translator["entry"], entry]
        try:
            directory.mkdir()
            if translator["result"] != "passed":
                raise ValueError("The translator program lower_case did not pass")
            binary = translator["executable"]
            executable = Path(binary["path"])
            _, translator_inputs = source_inventory(translator["entry"], runner, target, tree_root=tree_root)
            try:
                executable_sha = sha(executable)
            except OSError as error:
                work.update(stale=True, translatorCheckError=f"Translator unavailable before lowering: {error}")
                raise ValueError(work["translatorCheckError"]) from error
            if inventory_hash(translator_inputs) != translator["inputsBeforeSha256"] or executable_sha != binary["sha256"]:
                work["stale"] = True
                raise ValueError("The verified translator or its sources changed before lowering")
            request, case_inputs = source_inventory(entry, runner, target, cwd=directory, tree_root=tree_root)
            before = {**translator_inputs, **case_inputs}
            work.update(sourceManifest=request["manifest"], sourceFiles=request["sources"],
                        inputsBeforeSha256=inventory_hash(before), translator=binary,
                        target={"targetOs": request["target_os"], "dataModel": request["data_model"]})
            program = directory / "program.c"
            variables = case_environment("lower_case", not args.no_sanitizers, keep_cases=True, tree_root=tree_root)
            variables.update(LMX_LOWER_ENTRY=entry, LMX_LOWER_OUT=str(program), LMX_LOWER_TARGET=request["target_os"])
            work["loweringEnvironment"] = variables
            environment = {**os.environ, **variables}
            provider = getattr(args, "atomic_provider", None)
            translator_uses_atomic = translator.get("atomic", {}).get("marker") is True
            if translator_uses_atomic and provider is None:
                raise ValueError("The verified translator requires its pinned atomic provider")
            if provider is not None:
                try:
                    atomic_provider.check_provider(provider)
                    if translator_uses_atomic:
                        environment, receipt = atomic_provider.loader_preflight(
                            executable, provider, Path(translator["directory"]), environment)
                        work["translatorAtomic"] = {"loaderBefore": receipt}
                except Exception as error:
                    work.update(stale=True, atomicProviderError=str(error))
                    raise
            print(name + ": lowering by the draft (" + entry + ")", flush=True)
            lowering_before = children_peak_rss_mb()
            try:
                lowering = process([str(executable)], directory, "lowering", args.timeout, cancel,
                                   env=environment, memory_floor=config.get("memory_floor_mb", 0))
            finally:
                try:
                    if sha(executable) != binary["sha256"]:
                        work.update(stale=True, translatorCheckError="Translator executable changed during lowering")
                except OSError as error:
                    work.update(stale=True, translatorCheckError=f"Translator unavailable after lowering: {error}")
                if provider is not None:
                    try:
                        atomic_provider.check_provider(provider)
                        if translator_uses_atomic:
                            _, receipt = atomic_provider.loader_preflight(
                                executable, provider, Path(translator["directory"]), environment)
                            work["translatorAtomic"]["loaderAfter"] = receipt
                            if receipt != work["translatorAtomic"]["loaderBefore"]:
                                raise ValueError("Translator atomic loader resolution changed during lowering")
                    except Exception as error:
                        work.update(stale=True, atomicProviderError=str(error))
            lowering["memory"] = stage_memory(lowering_before, children_peak_rss_mb())
            work["lowering"] = lowering
            if not passed(lowering) or not program.is_file() or program.stat().st_size == 0:
                raise ValueError("The verified translator did not write C successfully")
            if work.get("translatorCheckError"):
                raise ValueError(work["translatorCheckError"])
            if work.get("atomicProviderError"):
                raise ValueError("Atomic provider changed during lowering: " + work["atomicProviderError"])
            c_file = {"path": str(program), "sha256": sha(program), "bytes": program.stat().st_size}
            work["artifacts"] = {"c": c_file}
            work["cComposition"] = c_composition(program)
            ctx = {"request": request, "before": case_inputs, "artifacts": work["artifacts"]}
            finish_case(work, ctx, runner, target, cancel, args, compiler, flags, config, shared=False)
            try:
                artifact_changed = sha(executable) != binary["sha256"] or sha(program) != c_file["sha256"]
            except OSError as error:
                work.update(stale=True, inputCheckError=f"Lowered artifact unavailable after execution: {error}")
                raise ValueError(work["inputCheckError"]) from error
            if artifact_changed:
                work["stale"] = True
                raise ValueError("The translator executable or the generated C changed during the lowered case")
        except Exception as error:
            work.update(result="failed", message=str(error))
        finally:
            if before is not None:
                try:
                    after = run_inventory(lowering_entries, runner, target, cwd=directory, tree_root=tree_root)
                    work.update(inputsAfterSha256=inventory_hash(after), stale=bool(work["stale"]) or before != after)
                    if work["stale"] and work["result"] == "passed":
                        work.update(result="failed", message="Sources or producers changed during the lowered case")
                except Exception as error:
                    work.update(result="failed", stale=True, inputCheckError=str(error))
            work.update(finishedUtc=utc_now(), cancelled=cancel.is_set())
            ledger.merge(case, work)
            print("lowered-" + name + ": " + work["result"].upper(), flush=True)


def selected_case_names(requested: list[str] | None, all_cases: bool, lowered: list[str]) -> list[str]:
    ordinary = list(CASES) if all_cases else requested or []
    if lowered:
        ordinary = ["lower_case", *ordinary]
    return list(dict.fromkeys(ordinary or CASES))


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--tree-root", default=DEFAULT_TREE,
                        help="Repository-relative kernel tree: lmx-dev/kernel-3 (default) or lmx-dev/kernel-draft.")
    cases = parser.add_mutually_exclusive_group()
    cases.add_argument("--case", choices=tuple(CASES), action="append", dest="cases",
                       help="Run a selected program in its own process; repeatable. Each chosen case is translated "
                            "on its own, one after another, through its own draft closure.")
    cases.add_argument("--all-cases", action="store_true",
                       help="Run all ordinary programs, including when --lowered is selected.")
    parser.add_argument("--lowered", choices=tuple({**CASES, **LOWERED_ONLY}), action="append", default=[],
                        help="Run lower_case, then have its verified translator lower NAME and compile and run the C "
                             "it writes with the same native checks. Repeatable.")
    parser.add_argument("--cc", help="C compiler executable or path (default: CC, then cc).")
    parser.add_argument("--require-compiler-family", choices=("tcc", "gcc", "clang"),
                        help="Require --cc and refuse a different compiler family; never fall back.")
    parser.add_argument("--compiler-sha256", help="Require this SHA-256 of the resolved compiler driver.")
    parser.add_argument("--compiler-wrapper", help="Explicit wrapper executable invoked before the compiler.")
    parser.add_argument("--wrapper-sha256", help="Require this SHA-256 of the resolved compiler wrapper.")
    parser.add_argument("--wrapper-arg", action="append", default=[], metavar="ARG",
                        help="Append one wrapper argument before the compiler executable; repeatable.")
    parser.add_argument("--compiler-arg", action="append", default=[], metavar="ARG",
                        help="Append one compile prefix argument, for example --compiler-arg=-B/path. "
                             "The version probe uses the resolved prefix without these arguments.")
    parser.add_argument("--cflag", action="append", default=[], metavar="FLAG",
                        help="Add one explicit compile argument before the C source; repeatable.")
    parser.add_argument("--ldflag", action="append", default=[], metavar="FLAG",
                        help="Add one explicit link argument after the C source and output; repeatable.")
    parser.add_argument("--atomic-library", type=Path,
                        help="Pinned absolute GNU libatomic provider for marked TinyCC C units (Linux LP64 only).")
    parser.add_argument("--atomic-library-sha256", help="Required SHA-256 of the selected atomic provider.")
    profiles = parser.add_mutually_exclusive_group()
    profiles.add_argument("--profile", choices=PROFILES, default="fast",
                          help="fast (default) is the pinned TinyCC route without sanitizers. small is unsanitized and size-oriented. checked uses GCC with ASan and UBSan and is an explicit off-acceptance control.")
    profiles.add_argument("--no-sanitizers", action="store_true", help="Alias for --profile fast.")
    parser.add_argument("--timeout", type=float, default=900,
                        help="Timeout in seconds per native compilation/execution (default: 900).")
    parser.add_argument("--jobs", type=int, default=1,
                        help="Number of workers for compilation and execution together, or for compilation when "
                             "--run-jobs is set (default 1).")
    parser.add_argument("--run-jobs", type=int, metavar="N",
                        help="Use a separate pool of N native executions; --jobs then limits concurrent compilations. "
                             "Without this option, compilation and execution share --jobs workers.")
    parser.add_argument("--translation", choices=("batch", "per-case"), default="batch",
                        help="batch (default): the service analyses the draft once for all cases of the run; per-case: "
                             "one service translation per case, as before.")
    parser.add_argument("--translate-jobs", type=int, default=1, metavar="N",
                        help="with the batch: fork N translation workers after the one analysis (Linux only; default 1).")
    parser.add_argument("--peak-mb", type=int, metavar="N",
                        help="The peak this run announces to the slots of the machine, in MiB. Default: the greater of the "
                             "translations and of the natives at work together.")
    parser.add_argument("--target-os", choices=("linux", "win"),
                        help="Check this target instead of the one in bootstrap-check.json; it must be the host platform "
                             "because the executable is run here. Needs --data-model.")
    parser.add_argument("--data-model", choices=("lp64", "llp64", "ilp32"),
                        help="C data model of the explicit --target-os.")
    parser.add_argument("--config", type=Path, default=ROOT / "build/lmx_dev/config.json",
                        help="Service configuration, including bootstrapSourceChecks.timeout and the slots of the machine.")
    return parser


def main(argv=None) -> int:
    parser = build_argument_parser()
    args = parser.parse_args(argv)
    try:
        tree = select_tree(ROOT, args.tree_root)
    except ValueError as error:
        parser.error(str(error))
    args.tree_root = tree.name
    profile = "fast" if args.no_sanitizers else args.profile
    args.no_sanitizers = profile != "checked"
    if args.require_compiler_family and not args.cc:
        parser.error("--require-compiler-family requires an explicit --cc")
    if (args.wrapper_arg or args.wrapper_sha256 is not None) and not args.compiler_wrapper:
        parser.error("--wrapper-arg and --wrapper-sha256 require --compiler-wrapper")
    for option, digest in (("--compiler-sha256", args.compiler_sha256), ("--wrapper-sha256", args.wrapper_sha256),
                           ("--atomic-library-sha256", args.atomic_library_sha256)):
        if digest is not None and (len(digest) != 64 or any(c not in "0123456789abcdefABCDEF" for c in digest)):
            parser.error(f"{option} must be a 64-digit SHA-256")
    if profile == "checked" and any(flag.startswith("-fno-sanitize=") for flag in
                                    args.wrapper_arg + args.compiler_arg + args.cflag + args.ldflag):
        parser.error("--profile checked cannot disable sanitizers")
    user_compiler_arguments = args.wrapper_arg + args.compiler_arg + args.cflag + args.ldflag
    if args.require_compiler_family == "tcc" and reserved_atomic_define(user_compiler_arguments):
        parser.error("LMX_USE_LIBATOMIC is selected only by the C marker and pinned atomic provider")
    if args.require_compiler_family == "tcc" and reserved_atomic_link(user_compiler_arguments):
        parser.error("GNU libatomic is selected only through --atomic-library and the C marker")
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be a positive finite number")
    if args.jobs < 1:
        parser.error("--jobs must be a positive integer")
    if args.run_jobs is not None and args.run_jobs < 1:
        parser.error("--run-jobs must be a positive integer")
    if args.translate_jobs < 1:
        parser.error("--translate-jobs must be a positive integer")
    if args.translate_jobs > 1 and (os.name == "nt" or not hasattr(os, "fork")):
        parser.error("--translate-jobs above 1 needs fork: this host has none (Linux only)")
    if (args.target_os is None) != (args.data_model is None):
        parser.error("--target-os and --data-model are given together")
    if (args.atomic_library is None) != (args.atomic_library_sha256 is None):
        parser.error("--atomic-library and --atomic-library-sha256 are required together")
    if args.atomic_library is not None and (not args.atomic_library.is_absolute() or os.name == "nt" or
            args.target_os != "linux" or args.data_model != "lp64" or
            args.require_compiler_family != "tcc" or not args.compiler_sha256):
        parser.error("--atomic-library requires an absolute path, pinned TinyCC and explicit Linux LP64 target")
    args.atomic_provider = None
    target = None if args.target_os is None else {"data_model": args.data_model, "target_os": args.target_os}
    if target is not None and (args.target_os == "win") != (os.name == "nt"):
        parser.error("--target-os must name the host platform: the verified executable runs on this host")
    lowered_names = list(dict.fromkeys(args.lowered))
    chosen = selected_case_names(args.cases, args.all_cases, lowered_names)
    covered = list(dict.fromkeys(chosen + lowered_names))
    entries = [case_entry(name) for name in covered]
    run_id = datetime.now(timezone.utc).strftime("verification-%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12]
    output = tree.output / run_id
    output.mkdir(parents=True, exist_ok=False)
    report_path = output / "report.json"
    cancel = Event()
    previous_handlers = {}
    for number in (signal.SIGINT, signal.SIGTERM):
        previous_handlers[number] = signal.getsignal(number)
        signal.signal(number, lambda *_: cancel.set())
    runner = Runner(ROOT, args.config.resolve())
    report = {"format": "lmx-kernel-draft-verification-1", "root": str(ROOT), "treeRoot": tree.name, "runId": run_id,
              "directory": str(output), "startedUtc": utc_now(), "result": "notRun", "stale": None,
              "python": {"executable": sys.executable, "version": sys.version},
              "platform": platform.platform(), "gitBefore": git_state(), "cases": [],
              "translation": {"mode": "per case, one at a time",
                              "rule": "приёмка переводит каждый случай отдельно (автор, 8 декабря)",
                              "source": tree.acceptance.relative_to(ROOT).as_posix()},
              "jobs": {"workers": args.jobs,
                       "translation": "one case after another, in the main thread, through the service",
                       "compileAndExecute": "a pool of workers; the next case is translated while they run",
                       "machineLock": "taken once for the whole run; the service's translations use it held by this process",
                       "startAndEnd": "each case records startedUtc (translation) and finishedUtc; overlaps are visible"},
              "coverage": "Draft component programs, not generation B1/B2/B3 or a self-build.",
              "sanitizers": {"enabled": not args.no_sanitizers,
                             "options": [] if args.no_sanitizers else ["address", "undefined"],
                             "leakCheck": [] if args.no_sanitizers else [name for name in covered if name in LEAK_CHECKED],
                             "refusedAllocation": [] if args.no_sanitizers else [name for name in covered if name in REFUSED_ALLOCATION],
                             "note": "Leaks are detected only in the leakCheck cases; no leak proof is claimed for the others. "
                                     "In the refusedAllocation cases ASAN returns NULL for a size it cannot satisfy, as the host allocator does."}}
    if args.run_jobs is not None:
        report["jobs"].update(executionWorkers=args.run_jobs,
                              compileAndExecute="separate bounded pools: workers compilers and executionWorkers runs")
    for name in chosen:
        report["cases"].append({"case": name, "entry": case_entry(name), "result": "notRun"})
    lowered = [{"case": name, "entry": case_entry(name), "result": "notRun"} for name in lowered_names]
    if lowered:
        report["lowered"] = lowered
    ledger = Ledger(report, report_path)
    before_run = None
    compiler = None
    compiler_sha = None
    underlying = None
    underlying_sha = None
    provider = None
    try:
        first, _ = source_inventory(entries[0], runner, target, tree_root=tree.name)
        report["target"] = {"dataModel": first["data_model"], "targetOs": first["target_os"]}
        before_run = run_inventory(entries, runner, target, tree_root=tree.name)
        report.update(sourceManifest=first["manifest"], inputsBefore=before_run,
                      inputsBeforeSha256=inventory_hash(before_run))
        underlying, underlying_sha = select_compiler(profile, args.cc or os.environ.get("CC", "cc"),
                                                     args.compiler_arg, args.require_compiler_family,
                                                     args.compiler_sha256)
        if underlying.family == "tcc" and (reserved_atomic_define(user_compiler_arguments) or
                                            reserved_atomic_link(user_compiler_arguments)):
            raise ValueError("TinyCC atomic flags are selected only by the C marker and pinned provider")
        compiler = wrap_compiler(underlying, args.compiler_wrapper, args.wrapper_arg)
        compiler_sha = sha(Path(compiler.driver)) if args.compiler_wrapper else underlying_sha
        if args.wrapper_sha256 is not None and compiler_sha.lower() != args.wrapper_sha256.lower():
            raise ValueError("Resolved wrapper SHA-256 differs from --wrapper-sha256")
        flags = native_flags(compiler, profile)
        if compiler.family == "tcc":
            flags += ["-Wall"]
        else:
            if "-g0" not in flags:
                flags.append("-g0")
            flags += ["-Wall", "-Wextra", "-Werror=implicit-function-declaration", "-Wno-unused-function",
                      "-Wno-unused-variable", "-Wno-unused-parameter", "-Wno-unused-but-set-variable"]
        if os.name != "nt":
            flags += ["-pthread"]
        flags += args.cflag
        version_prefix = compiler_version_prefix(compiler, args.compiler_arg)
        version = process([*version_prefix, "-v" if compiler.family == "tcc" else "--version"],
                          output, "compiler-version", 20, cancel)
        if not passed(version):
            raise ValueError("The C compiler did not report its version")
        version_text = Path(version["log"]).read_text(encoding="utf-8", errors="replace")
        verify_compiler_banner(args.require_compiler_family, version_text)
        if args.atomic_library is not None:
            provider = atomic_provider.resolve_provider(args.atomic_library, args.atomic_library_sha256)
            args.atomic_provider = provider
            report["atomicProvider"] = provider
        report["compiler"] = {"path": compiler.driver, "sha256": compiler_sha,
                              "family": compiler.family, "prefix": compiler.prefix, "versionPrefix": version_prefix,
                              "underlying": {"path": underlying.driver, "sha256": underlying_sha,
                                             "prefixIndex": 1 + len(args.wrapper_arg) if args.compiler_wrapper else 0},
                              "profile": profile,
                              "flags": flags, "compileFlags": flags, "linkFlags": args.ldflag,
                              "identityScope": "wrapper and compiler files only; resources named by flags are not hashed",
                              "version": version_text, "versionProcess": version}
        write_json(report_path, report)
        print("Report: " + str(report_path), flush=True)
        config = settings(runner)
        # One slot of the machine for the whole run (tools/lmx_dev/slots.py). The translations take it held by this
        # process, so they announce nothing more and do not wait.
        try:
            slot = slots.admit(slots.settings(config), "acceptance", acceptance_peak_mb(args, config),
                               f"{tree.name} {run_id}", ROOT)
        except slots.Busy as error:
            report["slots"] = {"holders": error.holders, "numbers": error.numbers}  # who holds the machine, with the numbers
            raise RuntimeError(str(error)) from None
        with slot:
            if any(Path(path).exists() for path in config.get("busy_markers", [])):
                raise RuntimeError("The existing docs/timing pipeline marker is present.")
            run_cases(ledger, runner, target, args, config, compiler, flags, cancel, output, report["cases"])
            if lowered:
                run_lowered(ledger, runner, target, args, config, compiler, flags, cancel, output,
                            report["cases"][0], lowered)
    except Exception as error:
        report["message"] = str(error)
    finally:
        try:
            after_run = run_inventory(entries, runner, target, tree_root=tree.name)
            report.update(inputsAfter=after_run, inputsAfterSha256=inventory_hash(after_run),
                          stale=run_is_stale(before_run, after_run, report["cases"] + lowered))
        except Exception as error:
            report.update(stale=True, inputCheckError=str(error))
        compiler_error = compiler_identity_error(compiler, compiler_sha, underlying, underlying_sha)
        if compiler_error:
            report.update(stale=True, compilerCheckError=compiler_error)
        if provider is not None:
            try:
                atomic_provider.check_provider(provider)
            except Exception as error:
                report.update(stale=True, atomicProviderError=str(error))
        report.update(finishedUtc=utc_now(), gitAfter=git_state(), cancelled=cancel.is_set())
        # a case not applicable to this compiler does not fail the run; it stays visible as its own result
        report["result"] = ("passed" if not report["stale"] and not cancel.is_set()
                            and all(case["result"] in ("passed", "notApplicable") for case in report["cases"] + lowered)
                            else "failed")
        write_json(report_path, report)
        for number, handler in previous_handlers.items():
            signal.signal(number, handler)
    print(report["result"].upper() + ": " + str(report_path), flush=True)
    return 130 if cancel.is_set() else (0 if report["result"] == "passed" else 1)


if __name__ == "__main__":
    sys.exit(main())
