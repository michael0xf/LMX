"""Checks of the new LMX source tree by the temporary Python bootstrap.

This is a source-only route. It never grants a legacy compiler permit, runs a C
compiler, or executes LMX. Each run takes a slot of the machine and is admitted by memory (slots.py); it does not wait
for the legacy pipeline. The catalogue it may write keeps its own exclusive lock.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import time
import uuid

from . import slots
from .process import available_memory_mb, execute
from .tree_selection import DRAFT_TREE, tree_for_source

# How long a run whose verdict stands waits for the catalogue's exclusive lock before it reports the catalogue busy.
CATALOGUE_WAIT_SECONDS = 30.0

# The folder name written by run(): UTC second, then twelve hex digits. Lexical order is chronological.
RUN_FOLDER = re.compile(r"^\d{8}-\d{6}-[0-9a-f]{12}$")


NAME = "python-bootstrap"
MANIFEST = "bootstrap-check.json"
PHASES = {
    "syntax": "Python bootstrap syntax",
    "static": "Python bootstrap validation (C lowering in memory)",
    "translate": "Python bootstrap C translation",
}


def selected(root: Path, file: str | None, closure: str) -> bool:
    if closure:
        return closure == NAME
    if not file:
        return False
    source = (root / file).resolve()
    return any(source.is_relative_to(root / part) for part in ("src", "lmx-dev"))


def source_set(root: Path, source: Path, entry: str = "", target: dict | None = None,
               manifest_override: Path | None = None) -> dict:
    root = Path(root).resolve()
    source = Path(os.path.abspath(root / source))
    tree = tree_for_source(root, source)
    source = source.resolve()
    if not source.is_relative_to(root) or not source.is_file():
        raise ValueError("file must be an existing file inside the project")
    if source.suffix.lower() != ".lm2":
        raise ValueError("The temporary Python bootstrap supports .lm2 sources only")
    if manifest_override is None:
        manifest = next((directory / MANIFEST for directory in (source.parent, *source.parent.parents)
                         if directory.is_relative_to(root) and (directory / MANIFEST).is_file()), None)
    else:
        manifest = Path(os.path.abspath(root / manifest_override))
        if (manifest.name != MANIFEST or not manifest.is_file()
                or not manifest.is_relative_to(root) or not manifest.resolve().is_relative_to(root)):
            raise ValueError("Selected bootstrap-check manifest must be an in-project file")
    data = {}
    arguments = [source]
    if manifest:
        if not manifest.resolve().is_relative_to(root):
            raise ValueError("bootstrap-check manifest must be inside the project")
        if tree is not None and (manifest != tree.manifest or manifest.resolve() != tree.manifest):
            raise ValueError("Kernel source must use its selected tree's bootstrap-check manifest")
        data = json.loads(manifest.read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict) or data.get("format") != "lmx-bootstrap-check-1":
            raise ValueError("Unsupported bootstrap-check manifest format")
        extra = set(data) - {"format", "inputs", "entry", "data_model", "targetOs"}
        if extra:
            raise ValueError("Unknown bootstrap-check fields: " + ", ".join(sorted(extra)))
        inputs = data.get("inputs")
        if not isinstance(inputs, list) or not inputs or not all(isinstance(item, str) and item for item in inputs):
            raise ValueError("bootstrap-check inputs must be a nonempty list of relative paths")
        if any(Path(item).is_absolute() for item in inputs):
            raise ValueError("bootstrap-check inputs are relative to their manifest")
        arguments = [(manifest.parent / item).resolve() for item in inputs]
    files = set()
    for path in arguments:
        if (not path.is_relative_to(root) or not path.exists()
                or tree is not None and not path.is_relative_to(tree.path)):
            raise ValueError("bootstrap-check input must exist inside the project: " + str(path))
        candidates = sorted(path.rglob("*.lm2")) if path.is_dir() else [path]
        for item in candidates:
            actual = item.resolve()
            if (not actual.is_relative_to(root) or not actual.is_file() or actual.suffix.lower() != ".lm2"
                    or tree is not None and not actual.is_relative_to(tree.path)):
                raise ValueError("bootstrap-check input is not an in-project .lm2 file: " + str(item))
            files.add(actual)
    if source not in files:
        raise ValueError("The selected source is not part of its bootstrap-check manifest")
    chosen = entry or data.get("entry", "")
    if manifest and ("data_model" not in data or "targetOs" not in data):
        raise ValueError("bootstrap-check needs an explicit data_model and targetOs; the host never decides them")
    # A single source outside any manifest is checked for the project's primary target.
    model = data.get("data_model", "lp64")
    target_os = data.get("targetOs", "linux")
    if target is not None:
        # One check against another explicit target (for example the short Windows build); the manifest keeps the
        # project's primary target and the host still decides nothing.
        if set(target) != {"data_model", "target_os"}:
            raise ValueError("an explicit check target names data_model and target_os together")
        model, target_os = target["data_model"], target["target_os"]
    if not isinstance(chosen, str) or "\0" in chosen:
        raise ValueError("bootstrap-check entry must be a method path")
    if model not in ("lp64", "llp64", "ilp32"):
        raise ValueError("Unsupported bootstrap-check data_model")
    if target_os not in ("linux", "win"):
        raise ValueError("Unsupported bootstrap-check targetOs")
    result = {"sources": [str(path) for path in sorted(files)], "entry": chosen,
            "data_model": model, "target_os": target_os, "manifest": str(manifest) if manifest else None,
            "inputs": [str(path) for path in arguments]}
    if tree is not None:
        if manifest != tree.manifest and (manifest is not None or tree.name == DRAFT_TREE):
            raise ValueError("Kernel source needs its selected tree's bootstrap-check manifest")
        ledger = tree.member(tree.ledger)
        try:
            ledger_hash = hashlib.sha256(ledger.read_bytes()).hexdigest()
        except FileNotFoundError:
            ledger_hash = None
        result.update(treeRoot=tree.name, ledger=str(ledger), ledgerHash=ledger_hash)
    return result


def settings(runner) -> dict:
    if runner.config.exists():
        config = runner.load()
        options = config.get("bootstrapSourceChecks", {})
        if not isinstance(options, dict):
            raise ValueError("bootstrapSourceChecks must be an object")
        if options.get("enabled", True) is not True:
            from .runner import Unavailable
            raise Unavailable("Python bootstrap source checks are disabled in the service configuration")
        keep = options.get("keepRuns", 3)
        if keep is not None and (type(keep) is not int or keep < 1):
            raise ValueError("bootstrapSourceChecks.keepRuns must be a positive integer or null (unlimited)")
        return dict(config, _bootstrap_timeout=options.get("timeout", 300), _keep_runs=keep)
    return {"lock": str(runner.root / "build/lmx_dev/machine.lock.d"),
            "runs": str(runner.root / "build/lmx_dev/runs"), "busy_markers": [],
            "memory_start_mb": 0, "memory_floor_mb": 0, "_bootstrap_timeout": 300, "_keep_runs": 3, "slots": {}}


# How many of the newest run folders have their receipt read for the expected peak of a work.
RECEIPTS_READ = 40


def work_key(root: Path, sources, entry: str, *what) -> str:
    """What identifies the work of a run for its expected peak: the repository-relative sources, the entry and what else
    changes the memory the work takes (the catalogue export, the jobs of a batch, the tree of the graph routes)."""
    names = sorted(path.relative_to(root).as_posix() if path.is_absolute() else path.as_posix()
                   for path in (Path(source) for source in sources))
    # what is not there names nothing: a work asked without its catalogue has the key of the plain work
    told = [part for part in what if part != ""]
    return hashlib.sha256(json.dumps([names, entry, *told], separators=(",", ":")).encode()).hexdigest()[:16]


def measured_peak(receipt: dict) -> int | None:
    """The peak of one receipt, in MiB: the translator's own measure (timings.peakRssBytes), else the service's sampling of
    the worker tree (peakRssMiB); None where the receipt has neither."""
    exact = (receipt.get("timings") or {}).get("peakRssBytes") if isinstance(receipt.get("timings"), dict) else None
    if type(exact) is int and exact > 0:
        return -(-exact // (1024 * 1024))
    sampled = receipt.get("peakRssMiB")
    return sampled if type(sampled) is int and sampled > 0 else None


def expected_peak_mb(folders: list[Path], key: str, default: int) -> int:
    """The peak a run of a work announces to the slots: the greatest its own receipts measured for the same work
    (receipt.workKey), rounded up to 16 MiB; the default where the work has no receipt of a completed run yet. The receipts
    are those of the newest run folders: single runs beside the cases of a batch."""
    best = None
    for folder in folders:
        try:
            receipts = sorted((path for path in folder.glob("*/receipt.json") if RUN_FOLDER.match(path.parent.name)),
                              key=lambda path: path.parent.name)[-RECEIPTS_READ:]
            receipts += sorted(path for path in folder.glob("*/*/service-receipt.json") if RUN_FOLDER.match(path.parents[1].name))
        except OSError:
            continue
        for path in receipts:
            try:
                receipt = json.loads(path.read_bytes())
            except (OSError, ValueError):
                continue  # a receipt being written or gone
            if not isinstance(receipt, dict) or receipt.get("workKey") != key or receipt.get("execution") != "completed":
                continue
            peak = measured_peak(receipt)
            if peak is not None:
                best = peak if best is None else max(best, peak)
    return -(-best // 16) * 16 if best else default


def run_slot(config: dict, operation: str, held_lock: bool, detail: str = "", root: Path | None = None,
             jobs: int = 1, key: str | None = None, folders: list[Path] | None = None):
    """The slot of one run (slots.py): the one this process holds for its whole run when `held_lock`, else a new one.
    The peak it announces is the one its own receipts measured for the work (`key`, read in `folders`), else the
    configuration's peak of the operation, times the workers of a batch. A run that may not start now is refused with
    NotAdmitted: the reason slots.py names, with the holders and the numbers."""
    from .runner import NotAdmitted
    slot_settings = slots.settings(config)
    try:
        if held_lock:
            return slots.held(slot_settings)
        peaks = slot_settings["peaksMb"]
        peak = peaks.get(operation, peaks["default"]) * jobs
        if key is not None:
            peak = expected_peak_mb(folders or [], key, peak)
        return slots.admit(slot_settings, operation, peak, detail, root)
    except slots.Busy as error:
        raise NotAdmitted(error) from None


def native_slot(config: Path, root: Path, operation: str, detail: str, held_lock: bool = False):
    """The slot of a check by the native checker: one source, or the fences of a page. It needs nothing of the service
    configuration but its slots, so the configuration is read for them alone: a file that is no configuration leaves
    the defaults. A run that may not start now is refused with NotAdmitted."""
    from .runner import NotAdmitted
    try:
        data = json.loads(config.read_bytes()) if config.exists() else {}
    except (OSError, ValueError):
        data = {}
    try:
        found = slots.settings(data if isinstance(data, dict) else {})
        if held_lock:
            return slots.held(found)
        return slots.admit(found, operation, found["peaksMb"].get(operation, found["peaksMb"]["default"]), detail, root)
    except slots.Busy as error:
        raise NotAdmitted(error) from None


def prune_runs(runs: Path, keep: int, current: str) -> list[str]:
    """Delete completed folders older than the newest keep, after a final receipt.

    Missing, unreadable or running receipts and the current folder are retained.
    A run created before its receipt is safe: it is skipped as unreadable until
    the owning request finishes.
    """
    try:
        root = runs.resolve(strict=True)
        entries = list(runs.iterdir())
    except OSError:
        return []
    folders = []
    for path in entries:
        if not RUN_FOLDER.match(path.name) or not path.is_dir() or path.is_symlink():
            continue
        is_junction = getattr(path, "is_junction", None)
        if is_junction is not None and is_junction():
            continue
        try:
            if path.resolve(strict=True).parent == root:
                folders.append(path)
        except OSError:
            continue
    folders.sort(key=lambda path: path.name)
    removed = []
    for folder in folders[:max(0, len(folders) - keep)]:
        if folder.name == current:
            continue
        try:
            state = json.loads((folder / "receipt.json").read_bytes()).get("execution")
        except (OSError, ValueError, AttributeError):
            continue
        if state in (None, "running"):
            continue
        try:
            shutil.rmtree(folder)
        except OSError as error:
            print(f"runs: could not delete {folder.name}: {error}", file=sys.stderr)
            continue
        removed.append(folder.name)
    return removed


def status(runner) -> dict:
    """What answers check_file for the sources under src/ and lmx-dev/: the native checker and the kernel's own tool; and the
    temporary bootstrap while it lasts."""
    from . import native_syntax, tool_checks
    producer = runner.root / "lmx-dev/bootstrap/bootstrap.py"
    seed = runner.root / "seed/linux/lmx.c"
    answer = {"name": tool_checks.NAME, "automaticRoots": ["src/", "lmx-dev/"],
              "producer": "the kernel's own tool in WSL: compiled from " + ("seed/linux/lmx.c" if seed.is_file()
                                                                           else native_syntax.TOOL + " (the checkout has no seed)"),
              "configured": (runner.root / tool_checks.SCRIPT).is_file(),
              "legacyPermitRequired": False, "executesProgram": False,
              "phases": dict({"syntax": "native kernel-3 checker"}, **tool_checks.PHASES),
              # the native kernel-3 checker answers check:syntax of every .lm2, .lm3 and .lmx source of the repository while
              # its pin is fresh (native_syntax.py); the JavaScript parser of lmx-dev/js-parser is the highlighter of the site
              "defaultSyntax": "the native kernel-3 checker for every .lm2, .lm3 and .lmx source of the repository; "
                               "outside a fresh pin this route answers no syntax",
              # what the pin records, read without starting anything: the state of the binary in the VM is asked by a check
              "nativeSyntax": native_syntax.pin_status(runner.root),
              "coverage": "The forms the kernel's Reader and tool write today; no execution, and a pass is not runtime admission.",
              "bootstrap": {"name": NAME, "producer": str(producer), "configured": producer.is_file(), "phases": PHASES,
                            "selectedBy": 'closure="python-bootstrap", an explicit target, or catalogue_build',
                            "coverage": "The temporary bootstrap subset, not the complete language or a kernel self-build."}}
    try:
        config = settings(runner)
        answer.update(lock=config.get("lock"), pipelineBusy=bool(config.get("lock")) and Path(config["lock"]).exists(),
                      slots=slots.status(slots.settings(config)))
    except Exception as error:
        answer.update(configured=False, reason=str(error))
    return answer


def run(runner, operation: str, file: str, cancel, closure: str, entry: str, target: dict | None = None,
        catalogue: bool = False, keep_runs: int | None = None, held_lock: bool = False) -> dict:
    """One check by the Python bootstrap. A translation writes its C and its closure manifest; it writes the source
    catalogue (the whole graph of the closure, most of the memory of such a run) only when `catalogue` is asked:
    catalogue_build is the route that writes it."""
    from .runner import Unavailable, refusal, sha, snapshot, write_json
    result = {"operation": operation, "execution": "unavailable", "result": "notRun",
              "achievedPhase": None, "stale": None, "executesProgram": False}
    run_dir = None
    config = None
    try:
        phase = operation.removeprefix("check:")
        if phase not in PHASES:
            raise Unavailable("The Python bootstrap route supports source checks only")
        source = runner.root / file
        if source.suffix.lower() != ".lm2":
            raise Unavailable("The temporary Python bootstrap supports .lm2 sources only")
        request = source_set(runner.root, source, entry, target)
        if phase != "syntax" and not request["entry"]:
            raise Unavailable("This phase needs an entry in bootstrap-check.json or the explicit entry argument; "
                              "the service does not guess an application entry")
        bootstrap = runner.root / "lmx-dev/bootstrap"
        if not (bootstrap / "bootstrap.py").is_file():
            raise Unavailable("The temporary Python bootstrap translator is missing")
        config = settings(runner)
        key = work_key(runner.root, request["sources"], request["entry"], "catalogue" if catalogue else "")
        slot = run_slot(config, operation, held_lock, request["entry"], runner.root, key=key, folders=[Path(config["runs"])])
        with slot:
            if any(Path(p).exists() for p in config.get("busy_markers", [])):
                raise Unavailable("The existing docs/timing pipeline marker is present.")
            if runner.config.exists():
                if config.get("_loadedHash") != sha(runner.config):
                    raise Unavailable("Service configuration changed before the source check; retry on the current configuration")
            elif config.get("_loadedHash"):
                raise Unavailable("Service configuration disappeared before the source check")
            # Re-read after taking the slot; an edited manifest is never silently
            # combined with an earlier source list.
            request = source_set(runner.root, source, entry, target)
            available = available_memory_mb()
            if available is not None and available < config.get("memory_start_mb", 0):
                raise Unavailable(f"Insufficient available RAM/commit: {available} MiB")
            run_dir = Path(config["runs"]) / (time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12])
            run_dir.mkdir(parents=True)
            producer_files = sorted(bootstrap.glob("*.py")) + sorted(Path(__file__).parent.glob("*.py"))
            producer_hashes = {str(path): sha(path) for path in producer_files}
            effective = hashlib.sha256(json.dumps(producer_hashes, sort_keys=True).encode()).hexdigest()
            bootstrap_hashes = {path.relative_to(runner.root).as_posix(): sha(path)
                                for path in sorted(bootstrap.glob("*.py"))}
            bootstrap_hash = hashlib.sha256(json.dumps(bootstrap_hashes, sort_keys=True,
                                                       separators=(",", ":")).encode()).hexdigest()
            result.update(runId=run_dir.name, runDirectory=str(run_dir), receipt=str(run_dir / "receipt.json"),
                          log=str(run_dir / "output.log"), entry=request["entry"], slot=slot.number, workKey=key,
                          dataModel=request["data_model"], targetOs=request["target_os"],
                          sourceFiles=request["sources"], sourceManifest=request["manifest"],
                          bootstrapProducerSha256=bootstrap_hash,
                          closure={"name": NAME, "role": "bootstrap", "selection": "explicit" if closure else "automatic",
                                   "effectiveHash": effective, "producers": producer_hashes,
                                   "permit": "source-only route; legacy compiler permit unchanged"})
            if "treeRoot" in request:
                result.update(treeRoot=request["treeRoot"], ledgerHash=request["ledgerHash"])
            watch = [Path(p) for p in request["sources"]] + producer_files
            if "ledger" in request:
                watch.append(Path(request["ledger"]))
            if request["manifest"]:
                watch.append(Path(request["manifest"]))
            if runner.config.exists():
                watch.append(runner.config)
            before = snapshot(watch)
            write_json(run_dir / "inputs-before.json", before)
            common = Path(os.path.commonpath([Path(path).parent for path in request["sources"]]))
            request.update(sourceMapping={Path(path).relative_to(common).as_posix():
                                          Path(path).relative_to(runner.root).as_posix() for path in request["sources"]},
                           sourceHashes={Path(path).relative_to(runner.root).as_posix(): sha(Path(path))
                                         for path in request["sources"]},
                           producer=bootstrap_hash, producerHashes=bootstrap_hashes,
                           timings_output=str(run_dir / "timings.json"))
            if catalogue:
                # The source graph export and its SQLite ingest serve development tools only; acceptance turns it off.
                request["catalogue_output"] = str(run_dir / "catalogue.json")
            request.update(root=str(runner.root), phase=phase, output=str(run_dir / "output.c"),
                           output_manifest=str(run_dir / "closure.json"), report=str(run_dir / "validation.json"))
            request_path = run_dir / "request.json"
            write_json(request_path, request)
            argv = [sys.executable, "-B", str(Path(__file__).with_name("bootstrap_worker.py")), str(request_path)]
            env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
            result.update(argv=argv, cwd=str(runner.root), catalogueExport=catalogue,
                          inputSnapshot=str(run_dir / "inputs-before.json"),
                          inputCoverage="All listed source files, closure manifest, bootstrap and service Python modules; "
                                        "source membership and hashes are checked again after the run.")
            write_json(run_dir / "receipt.json", dict(result, execution="running", result="indeterminate"))
            started = time.monotonic()
            observer = slot.observer()
            state, code = execute(argv, runner.root, env, run_dir / "output.log", config["_bootstrap_timeout"],
                                  cancel, config.get("memory_floor_mb", 0), observer)
            result.update(execution=state, exitCode=code, result="indeterminate", peakRssMiB=observer.peak_mb,
                          durationSeconds=round(time.monotonic() - started, 3))
            timings_path = run_dir / "timings.json"
            if phase == "translate" and timings_path.is_file():
                result["timings"] = json.loads(timings_path.read_bytes())
            report_path = run_dir / "validation.json"
            if state == "completed":
                if code not in (0, 1, 3) or not report_path.is_file():
                    result.update(execution="crash" if code < 0 else "protocolError",
                                  message="Bootstrap checker did not produce a completed validation report")
                else:
                    report = json.loads(report_path.read_bytes())
                    expected = {0: "passed", 1: "rejected", 3: "notRun"}[code]
                    if report.get("format") != "lmx-bootstrap-validation-1" or report.get("result") != expected:
                        raise ValueError("Bootstrap report contradicts its process exit")
                    result.update({key: value for key, value in report.items() if key != "format"})
                    for diagnostic in result.get("diagnostics", []):
                        file = diagnostic.get("file")
                        if file in request["sourceMapping"]:
                            diagnostic["file"] = request["sourceMapping"][file]
                    if code == 0:
                        result["achievedPhase"] = PHASES[phase]
                        if phase == "translate":
                            result["artifacts"] = {str(run_dir / name): sha(run_dir / name)
                                                   for name in ("output.c", "closure.json")}
                    if code == 3:
                        result["execution"] = "unavailable"
            after = snapshot(watch)
            write_json(run_dir / "inputs-after.json", after)
            try:
                latest = source_set(runner.root, source, entry, target)
                result["stale"] = (before != after or latest["sources"] != request["sources"]
                                   or latest["entry"] != request["entry"] or latest["data_model"] != request["data_model"]
                                   or latest["target_os"] != request["target_os"]
                                   or latest.get("treeRoot") != request.get("treeRoot")
                                   or latest.get("ledgerHash") != request.get("ledgerHash"))
            except (OSError, ValueError):
                result["stale"] = True
            if result["stale"]:
                result.update(result="indeterminate", message="Inputs changed during this run; not a verdict on the current tree.")
            elif state == "completed" and result.get("result") in ("passed", "rejected") and catalogue:
                export = Path(request["catalogue_output"])
                if export.is_file():
                    from .graph_tools import GraphTools
                    # The catalogue is one shared result and keeps its own exclusive lock. A translation whose verdict
                    # stands does not fail because the catalogue is being written: the state of the catalogue is reported
                    # beside the verdict.
                    try:
                        result["catalogue"] = GraphTools(runner.root, runner.config).ingest_export(
                            export, dict(request, catalogueResult=result["result"]))
                    except Unavailable as error:
                        result["catalogue"] = {"result": "busy", "message": str(error)}
    except Unavailable as error:
        result.update(message=str(error), **refusal(error))
    except KeyboardInterrupt:
        result.update(execution="cancelled", result="indeterminate", message="Interrupted; owned process tree terminated")
    except Exception as error:
        result.update(execution="protocolError", result="indeterminate", message=str(error))
    finally:
        if run_dir:
            write_json(run_dir / "receipt.json", result)
            # Only after this run's receipt is final: older folders go, never a folder of a run in progress.
            keep = keep_runs if keep_runs is not None else config["_keep_runs"]
            if keep is not None:
                prune_runs(Path(config["runs"]), keep, run_dir.name)
    return result


def read_events(path: Path) -> list[dict]:
    """The JSON event lines of a batch run. A line that is not JSON is an error of the run, raised to the caller."""
    return [json.loads(text) for text in path.read_text(encoding="utf-8").splitlines() if text.strip()]


def case_requests(runner, source: Path, cases: list[tuple[str, str]], target: dict | None) -> dict:
    """The closure request of each case. One batch analyses one closure: every case must name the same sources and models."""
    from .runner import Unavailable
    requests = {case: source_set(runner.root, source, entry, target) for case, entry in cases}
    first = requests[cases[0][0]]
    for case, entry in cases:
        request = requests[case]
        if request["entry"] != entry:
            raise Unavailable(f"{case}: the entry of the closure is {request['entry']}, not {entry}")
        if (request["sources"], request["manifest"], request["data_model"], request["target_os"], request.get("treeRoot"), request.get("ledgerHash")) != (
                first["sources"], first["manifest"], first["data_model"], first["target_os"], first.get("treeRoot"), first.get("ledgerHash")):
            raise Unavailable("the batch needs one closure: the cases name different sources, data models or targets")
    return requests


def case_receipt(summary: dict, case: str, entry: str, directory: Path, event: dict | None, stale: bool,
                 analysis: dict | None, work_key_of_entry: str | None = None) -> dict:
    """The receipt of one case of a batch: the same fields run() gives a single entry, with the case's own verdict, and
    the work key of a single run of that entry (`work_key_of_entry`)."""
    from .runner import sha
    receipt = {key: summary[key] for key in ("operation", "mode", "jobs", "runId", "runDirectory", "log", "dataModel",
                                             "targetOs", "sourceFiles", "sourceManifest", "bootstrapProducerSha256",
                                             "closure", "argv", "cwd", "inputSnapshot", "inputCoverage")}
    if work_key_of_entry is not None:
        receipt["workKey"] = work_key_of_entry
    for key in ("treeRoot", "ledgerHash"):
        if key in summary:
            receipt[key] = summary[key]
    output, manifest = directory / "output.c", directory / "closure.json"
    receipt.update(case=case, entry=entry, execution="completed", exitCode=1, stale=stale, executesProgram=False,
                   achievedPhase=None, receipt=str(directory / "service-receipt.json"), caseDirectory=str(directory),
                   timings={"batch": True, "seconds": (event or {}).get("seconds", {}),
                            "peakRssBytes": (event or {}).get("peakRssBytes"),
                            "analysisSeconds": (analysis or {}).get("seconds")})
    if stale:
        receipt.update(result="indeterminate", message="Inputs changed during this run; not a verdict on the current tree.")
    elif event is None:
        receipt.update(result="indeterminate", message="The batch wrote no event for this case.")
    elif event.get("ok") is not True:
        receipt.update(result="rejected", message=str(event.get("message", "refused")))
    elif not (output.is_file() and manifest.is_file()):
        receipt.update(result="indeterminate", message="The batch reported this case written, but its files are missing.")
    else:
        receipt.update(result="passed", exitCode=0, achievedPhase=PHASES["translate"],
                       artifacts={str(output): sha(output), str(manifest): sha(manifest)})
    return receipt


def run_batch(runner, file: str, cancel, cases: list[tuple[str, str]], target: dict | None = None,
              keep_runs: int | None = None, held_lock: bool = False, jobs: int = 1,
              timeout: float | None = None) -> tuple[dict, dict]:
    """Translate every case of a run in one process: the sources are analysed once (bootstrap.py --batch), and each case
    is written with a receipt of the kind run() gives a single entry. Returns (the run's summary, the receipts by case).
    The receipts are empty when the batch gave no verdict; the summary then says why, and the caller translates the cases
    one by one. Nothing is deleted during the run; the run's folder is pruned after its receipts are final, as in run()."""
    from .runner import Unavailable, refusal, sha, snapshot, write_json
    summary = {"operation": "check:translate", "mode": "batch", "jobs": jobs, "execution": "unavailable",
               "result": "notRun", "achievedPhase": None, "stale": None, "executesProgram": False}
    receipts: dict[str, dict] = {}
    run_dir = None
    config = None
    try:
        if not cases:
            raise Unavailable("No case to translate.")
        if jobs < 1:
            raise Unavailable("jobs must be at least 1")
        source = runner.root / file
        if source.suffix.lower() != ".lm2":
            raise Unavailable("The temporary Python bootstrap supports .lm2 sources only")
        bootstrap = runner.root / "lmx-dev/bootstrap"
        if not (bootstrap / "bootstrap.py").is_file():
            raise Unavailable("The temporary Python bootstrap translator is missing")
        config = settings(runner)
        # the work of the batch for its expected peak: one closure, its cases and its workers
        first_source = source_set(runner.root, source, cases[0][1], target)
        key = work_key(runner.root, first_source["sources"], "batch", jobs, sorted(entry for _case, entry in cases))
        slot = run_slot(config, "check:translate", held_lock, f"batch of {len(cases)} cases", runner.root, jobs, key=key,
                        folders=[Path(config["runs"])])
        with slot:
            if any(Path(p).exists() for p in config.get("busy_markers", [])):
                raise Unavailable("The existing docs/timing pipeline marker is present.")
            if runner.config.exists():
                if config.get("_loadedHash") != sha(runner.config):
                    raise Unavailable("Service configuration changed before the source check; retry on the current configuration")
            elif config.get("_loadedHash"):
                raise Unavailable("Service configuration disappeared before the source check")
            requests = case_requests(runner, source, cases, target)
            first = requests[cases[0][0]]
            available = available_memory_mb()
            if available is not None and available < config.get("memory_start_mb", 0):
                raise Unavailable(f"Insufficient available RAM/commit: {available} MiB")
            run_dir = Path(config["runs"]) / (time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12])
            run_dir.mkdir(parents=True)
            producer_files = sorted(bootstrap.glob("*.py")) + sorted(Path(__file__).parent.glob("*.py"))
            producer_hashes = {str(path): sha(path) for path in producer_files}
            effective = hashlib.sha256(json.dumps(producer_hashes, sort_keys=True).encode()).hexdigest()
            bootstrap_hashes = {path.relative_to(runner.root).as_posix(): sha(path)
                                for path in sorted(bootstrap.glob("*.py"))}
            bootstrap_hash = hashlib.sha256(json.dumps(bootstrap_hashes, sort_keys=True,
                                                       separators=(",", ":")).encode()).hexdigest()
            summary.update(runId=run_dir.name, runDirectory=str(run_dir), receipt=str(run_dir / "receipt.json"),
                           log=str(run_dir / "output.log"), cases=[case for case, _ in cases], slot=slot.number, workKey=key,
                           dataModel=first["data_model"], targetOs=first["target_os"],
                           sourceFiles=first["sources"], sourceManifest=first["manifest"],
                           bootstrapProducerSha256=bootstrap_hash,
                           closure={"name": NAME, "role": "bootstrap", "selection": "explicit",
                                    "effectiveHash": effective, "producers": producer_hashes,
                                    "permit": "source-only route; legacy compiler permit unchanged"})
            if "treeRoot" in first:
                summary.update(treeRoot=first["treeRoot"], ledgerHash=first["ledgerHash"])
            watch = [Path(p) for p in first["sources"]] + producer_files
            if "ledger" in first:
                watch.append(Path(first["ledger"]))
            if first["manifest"]:
                watch.append(Path(first["manifest"]))
            if runner.config.exists():
                watch.append(runner.config)
            before = snapshot(watch)
            write_json(run_dir / "inputs-before.json", before)
            common = Path(os.path.commonpath([Path(path).parent for path in first["sources"]]))
            items = []
            for case, entry in cases:
                directory = run_dir / case
                directory.mkdir()
                items.append({"case": case, "entry": entry, "output": str(directory / "output.c"),
                              "manifest": str(directory / "closure.json")})
            batch_file = run_dir / "batch.json"
            write_json(batch_file, items)
            request = {"sourceMapping": {Path(path).relative_to(common).as_posix():
                                         Path(path).relative_to(runner.root).as_posix() for path in first["sources"]},
                       "sourceHashes": {Path(path).relative_to(runner.root).as_posix(): sha(Path(path))
                                        for path in first["sources"]},
                       "producer": bootstrap_hash, "producerHashes": bootstrap_hashes,
                       "root": str(runner.root), "phase": "translate", "sources": first["sources"],
                       "batch": True, "batch_file": str(batch_file), "events": str(run_dir / "events.jsonl"),
                       "report": str(run_dir / "validation.json"),
                       "jobs": jobs, "data_model": first["data_model"], "target_os": first["target_os"]}
            request_path = run_dir / "request.json"
            write_json(request_path, request)
            argv = [sys.executable, "-B", str(Path(__file__).with_name("bootstrap_worker.py")), str(request_path)]
            env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
            summary.update(argv=argv, cwd=str(runner.root), inputSnapshot=str(run_dir / "inputs-before.json"),
                           inputCoverage="All listed source files, closure manifest, bootstrap and service Python modules; "
                                         "source membership and hashes are checked again after the run.")
            write_json(run_dir / "receipt.json", dict(summary, execution="running", result="indeterminate"))
            started = time.monotonic()
            observer = slot.observer()
            state, code = execute(argv, runner.root, env, run_dir / "output.log",
                                  timeout or config["_bootstrap_timeout"], cancel, config.get("memory_floor_mb", 0), observer)
            summary.update(execution=state, exitCode=code, result="indeterminate", peakRssMiB=observer.peak_mb,
                           durationSeconds=round(time.monotonic() - started, 3))
            events_path = run_dir / "events.jsonl"
            events = read_events(events_path) if events_path.is_file() else []
            analysis = next((event for event in events if event.get("event") == "analysis"), None)
            unsupported = next((event for event in events if event.get("event") == "unsupported"), None)
            if unsupported is not None or code == 3:
                summary.update(execution="unavailable", result="notRun",
                               message=(unsupported or {}).get("message", "The program needs one analysis per entry."))
            else:
                if state != "completed" or code not in (0, 1) or analysis is None:
                    summary["message"] = f"The batch did not give a verdict (exit {code}, {state})."
                summary["analysis"] = analysis
                after = snapshot(watch)
                write_json(run_dir / "inputs-after.json", after)
                try:
                    latest = source_set(runner.root, source, cases[0][1], target)
                    stale = (before != after or latest["sources"] != first["sources"]
                             or latest["entry"] != first["entry"] or latest["data_model"] != first["data_model"]
                             or latest["target_os"] != first["target_os"]
                             or latest.get("treeRoot") != first.get("treeRoot")
                             or latest.get("ledgerHash") != first.get("ledgerHash"))
                except (OSError, ValueError):
                    stale = True
                summary["stale"] = stale
                done = next((event for event in events if event.get("event") == "done"), None)
                # the exit status must say what the events say: 1 exactly when a case was refused
                consistent = done is not None and code == (1 if done.get("failed") else 0)
                if state == "completed" and not consistent:
                    summary["message"] = f"The batch exit ({code}) contradicts its events; no verdict."
                verdict = state == "completed" and consistent and analysis is not None
                if verdict:
                    by_case = {event["case"]: event for event in events if event.get("event") == "case"}
                    for case, entry in cases:
                        directory = run_dir / case
                        # a case is also the work of a single run of its entry: its receipt lets that run learn its peak
                        receipt = case_receipt(summary, case, entry, directory, by_case.get(case), stale, analysis,
                                               work_key(runner.root, first["sources"], entry, ""))
                        write_json(directory / "service-receipt.json", receipt)
                        receipts[case] = receipt
                    summary["result"] = "passed" if all(r["result"] == "passed" for r in receipts.values()) else "rejected"
    except Unavailable as error:
        summary.update(message=str(error), **refusal(error))
    except KeyboardInterrupt:
        summary.update(execution="cancelled", result="indeterminate", message="Interrupted; owned process tree terminated")
    except Exception as error:
        summary.update(execution="protocolError", result="indeterminate", message=str(error))
    finally:
        if run_dir:
            write_json(run_dir / "receipt.json", summary)
            keep = keep_runs if keep_runs is not None else (config or {}).get("_keep_runs")
            if keep is not None:
                prune_runs(Path(config["runs"]), keep, run_dir.name)
    return summary, receipts
