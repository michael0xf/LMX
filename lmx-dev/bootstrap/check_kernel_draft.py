#!/usr/bin/env python3
"""Verify the draft through lmx-dev source checks, then compile and run its LMX tests.

This is temporary verification tooling. The service translation phase executes
neither a C compiler nor LMX; native compilation and execution are separate,
explicit steps of this driver. It never reads src/ or updates a service permit.
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shutil
import signal
import subprocess
import sys
from threading import Event
import time
import uuid


ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from tools.lmx_dev.new_sources import NAME, settings, source_set
from tools.lmx_dev.process import execute
from tools.lmx_dev.runner import Runner, machine_lock, sha, write_json


CASES = {
    "base": "DraftChecks\\run",
    "physical": "PhysicalCheck\\run",
    "names": "NamesCheck\\run",
    "lexer": "LexerCheck\\run",
    "parser_output": "ParserOutputCheck\\run",
    "parser_stream": "ParserStreamCheck\\run",
    "parser_set": "ParserSetCheck\\run",
    "graph_tables": "GraphTablesCheck\\run",
    "arrays": "ArrayCheck\\run",
    "places": "PlacesCheck\\run",
    "mail": "MailCheck\\run",
    "memory": "MemoryCheck\\run",
    "ownership": "OwnershipCheck\\run",
    "thread": "ThreadCheck\\run",
    "running": "RunningCheck\\run",
    "executor": "ExecutorCheck\\R0",
    "executor_mail": "ExecutorMailCheck\\run",
    "deadline_expiry": "RunningCheck\\expired",
}

# Exit status a case must end with, by the target OS; a case not listed ends normally with 0.  abort() is SIGABRT on
# POSIX and exit status 3 under the MinGW runtime.
EXPECTED_EXIT = {"deadline_expiry": {"linux": -signal.SIGABRT, "win": 3}}

# Cases whose ASAN run also detects leaks (a ptraced host cannot run LeakSanitizer: then this case fails, visibly).
LEAK_CHECKED = ("thread",)

ACCEPTANCE_ENTRY = "DraftAcceptance\\run"
DEADLINE_DIAGNOSTIC = "the overall close deadline expired with the close still running"


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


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


def source_inventory(selected: str, runner: Runner, target: dict | None = None) -> tuple[dict, dict]:
    draft = ROOT / "lmx-dev/kernel-draft"
    source = draft / "tests/acceptance.lm2"
    request = source_set(ROOT, source, ACCEPTANCE_ENTRY, target)
    if request["manifest"] != str(draft / "bootstrap-check.json"):
        raise ValueError("The draft check must use its explicit bootstrap-check.json closure")
    sources = [Path(name) for name in request["sources"]]
    if any(not path.is_relative_to(draft) for path in sources):
        raise ValueError("The draft verification closure must stay inside lmx-dev/kernel-draft")
    producers = sorted((ROOT / "lmx-dev/bootstrap").glob("*.py"))
    producers += sorted((ROOT / "tools/lmx_dev").glob("*.py"))
    watched = [*sources, *producers, Path(request["manifest"])]
    if runner.config.exists():
        watched.append(runner.config)
    inventory = {str(path.relative_to(ROOT)): sha(path) for path in sorted(set(watched))}
    return request, inventory


def inventory_hash(inventory: dict) -> str:
    return hashlib.sha256(json.dumps(inventory, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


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
            or service.get("sourceManifest") != request["manifest"]):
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
        copies[label] = {"path": str(destination), "sha256": digest, "origin": str(origin)}
    return copies


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=tuple(CASES), action="append", dest="cases",
                        help="Run a selected program in its own process; repeatable. One shared translation checks the complete manifest closure.")
    parser.add_argument("--cc", default=os.environ.get("CC", "cc"),
                        help="One GCC/Clang executable or path (default: CC, then cc); not a shell command.")
    parser.add_argument("--no-sanitizers", action="store_true", help="Disable ASAN/UBSAN; record that reduced coverage.")
    parser.add_argument("--timeout", type=float, default=900,
                        help="Timeout in seconds per native compilation/execution (default: 900).")
    parser.add_argument("--target-os", choices=("linux", "win"),
                        help="Check this target instead of the one in bootstrap-check.json; it must be the host platform "
                             "because the executable is run here. Needs --data-model.")
    parser.add_argument("--data-model", choices=("lp64", "llp64", "ilp32"),
                        help="C data model of the explicit --target-os.")
    parser.add_argument("--config", type=Path, default=ROOT / "build2/lmx_dev/config.json",
                        help="Service configuration, including bootstrapSourceChecks.timeout and the shared machine lock.")
    args = parser.parse_args(argv)
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be a positive finite number")
    if (args.target_os is None) != (args.data_model is None):
        parser.error("--target-os and --data-model are given together")
    target = None if args.target_os is None else {"data_model": args.data_model, "target_os": args.target_os}
    if target is not None and (args.target_os == "win") != (os.name == "nt"):
        parser.error("--target-os must name the host platform: the verified executable runs on this host")
    chosen = list(dict.fromkeys(args.cases or CASES))
    run_id = datetime.now(timezone.utc).strftime("verification-%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12]
    output = ROOT / "build2/kernel-draft" / run_id
    output.mkdir(parents=True, exist_ok=False)
    report_path = output / "report.json"
    cancel = Event()
    previous_handlers = {}
    for number in (signal.SIGINT, signal.SIGTERM):
        previous_handlers[number] = signal.getsignal(number)
        signal.signal(number, lambda *_: cancel.set())
    runner = Runner(ROOT, args.config.resolve())
    report = {"format": "lmx-kernel-draft-verification-1", "root": str(ROOT), "runId": run_id,
              "directory": str(output), "startedUtc": utc_now(), "result": "notRun", "stale": None,
              "python": {"executable": sys.executable, "version": sys.version},
              "platform": platform.platform(), "gitBefore": git_state(), "cases": [],
              "coverage": "Draft component programs, not generation B1/B2/B3 or a self-build.",
              "sanitizers": {"enabled": not args.no_sanitizers,
                             "options": [] if args.no_sanitizers else ["address", "undefined"],
                             "leakCheck": [] if args.no_sanitizers else [name for name in chosen if name in LEAK_CHECKED],
                             "note": "Leaks are detected only in the leakCheck cases; no leak proof is claimed for the others."}}
    for name in chosen:
        report["cases"].append({"case": name, "entry": CASES[name], "result": "notRun"})
    before = None
    try:
        request, before = source_inventory(chosen[0], runner, target)
        report["target"] = {"dataModel": request["data_model"], "targetOs": request["target_os"]}
        report.update(sourceManifest=request["manifest"], sourceFiles=request["sources"],
                      inputsBefore=before, inputsBeforeSha256=inventory_hash(before))
        compiler = shutil.which(args.cc)
        if compiler is None:
            raise ValueError("--cc/CC must name an available GCC/Clang executable, without shell arguments")
        compiler = str(Path(compiler).resolve())
        version = process([compiler, "--version"], output, "compiler-version", 20, cancel)
        if not passed(version):
            raise ValueError("The C compiler did not report its version")
        version_text = Path(version["log"]).read_text(encoding="utf-8", errors="replace")
        if (not any(marker in version_text.lower() for marker in ("gcc", "clang", "free software foundation"))
                or Path(compiler).stem.lower() in ("cl", "clang-cl")):
            raise ValueError("This verifier uses GCC/Clang command-line flags; MSVC/clang-cl are not supported")
        report["compiler"] = {"path": compiler, "sha256": sha(Path(compiler)), "version": version_text,
                              "versionProcess": version}
        write_json(report_path, report)
        print("Report: " + str(report_path), flush=True)
        directory = output / "build"
        directory.mkdir()
        print("all: lmx-dev translate", flush=True)
        service = runner.run("check:translate", str(ROOT / "lmx-dev/kernel-draft/tests/acceptance.lm2"),
                             cancel=cancel, closure=NAME, entry=ACCEPTANCE_ENTRY, target=target)
        write_json(directory / "service-result.json", service)
        report["service"] = service
        artifacts = verified_artifacts(service, request, before, directory)
        report["artifacts"] = artifacts
        executable = directory / ("program.exe" if os.name == "nt" else "program")
        flags = ["-std=c99", "-O0", "-g0", "-Wall", "-Wextra", "-Werror=implicit-function-declaration",
                 "-Wno-unused-function", "-Wno-unused-variable", "-Wno-unused-parameter", "-Wno-unused-but-set-variable"]
        if os.name != "nt":
            flags += ["-pthread"]
        if not args.no_sanitizers:
            flags += ["-fsanitize=address,undefined", "-fno-sanitize-recover=all", "-fno-omit-frame-pointer"]
        config = settings(runner)
        with machine_lock(Path(config["lock"]), [Path(path) for path in config.get("busy_markers", [])]):
            print("all: C compilation", flush=True)
            compilation = process([compiler, *flags, artifacts["c"]["path"], "-o", str(executable)],
                                  directory, "compile", args.timeout, cancel,
                                  memory_floor=config.get("memory_floor_mb", 0))
            report["compilation"] = compilation
            if not passed(compilation) or not executable.is_file():
                raise ValueError("Native C compilation did not complete successfully")
            binary = {"path": str(executable), "sha256": sha(executable)}
            report["executable"] = binary
        for case in report["cases"]:
            if cancel.is_set():
                case.update(result="notRun", message="Verification cancelled")
                continue
            name = case["case"]
            directory = output / name
            directory.mkdir()
            case["directory"] = str(directory)
            case["executable"] = binary
            case["dispatcher"] = ACCEPTANCE_ENTRY
            try:
                _, current = source_inventory(name, runner, target)
                if current != before or sha(executable) != binary["sha256"]:
                    raise ValueError("Source/producer bytes or the shared executable changed before this case")
                environment = dict(os.environ)
                environment["LMX_KERNEL_TEST_CASE"] = name
                environment["LMX_KERNEL_TEST_ROOT"] = str(ROOT)
                if not args.no_sanitizers:
                    environment["ASAN_OPTIONS"] = "detect_leaks=" + ("1" if name in LEAK_CHECKED else "0")
                    environment["UBSAN_OPTIONS"] = "halt_on_error=1:print_stacktrace=1"
                native_argv = [str(executable)]
                expected_exit = EXPECTED_EXIT.get(name, {}).get(request["target_os"], 0)
                native_timeout = args.timeout
                if name in EXPECTED_EXIT:
                    native_timeout = min(args.timeout, 5.0)
                    if os.name != "nt":
                        # an expected abort must not leave a core dump
                        native_argv = [sys.executable, "-c",
                                       "import os,resource,sys; "
                                       "resource.setrlimit(resource.RLIMIT_CORE,(0,resource.getrlimit(resource.RLIMIT_CORE)[1])); "
                                       "os.execv(sys.argv[1],[sys.argv[1]])", str(executable)]
                case["expectedExitCode"] = expected_exit
                case["environment"] = {"LMX_KERNEL_TEST_CASE": name, "LMX_KERNEL_TEST_ROOT": str(ROOT)}
                with machine_lock(Path(config["lock"]), [Path(path) for path in config.get("busy_markers", [])]):
                    print(name + ": native execution", flush=True)
                    case["execution"] = process(native_argv, directory, "execute", native_timeout, cancel,
                                                env=environment, memory_floor=config.get("memory_floor_mb", 0))
                if (case["execution"].get("execution") != "completed"
                        or case["execution"].get("exitCode") != expected_exit):
                    raise ValueError(f"Native test did not complete with its expected exit {expected_exit}")
                if name == "deadline_expiry":
                    output_text = Path(case["execution"]["log"]).read_text(encoding="utf-8", errors="replace")
                    if DEADLINE_DIAGNOSTIC not in output_text:
                        raise ValueError("Deadline probe aborted without the expected watchdog diagnostic")
                    case["deadlineDiagnostic"] = DEADLINE_DIAGNOSTIC
                _, current = source_inventory(name, runner, target)
                if current != before or sha(executable) != binary["sha256"]:
                    raise ValueError("Source/producer bytes or the shared executable changed during this case")
                case["result"] = "passed"
            except Exception as error:
                case.update(result="failed", message=str(error))
            write_json(report_path, report)
            print(name + ": " + case["result"].upper(), flush=True)
    except Exception as error:
        report["message"] = str(error)
    finally:
        try:
            _, after = source_inventory(chosen[0], runner)
            report.update(inputsAfter=after, inputsAfterSha256=inventory_hash(after), stale=before != after)
        except Exception as error:
            report.update(stale=True, inputCheckError=str(error))
        report.update(finishedUtc=utc_now(), gitAfter=git_state(), cancelled=cancel.is_set())
        report["result"] = ("passed" if not report["stale"] and not cancel.is_set()
                            and all(case["result"] == "passed" for case in report["cases"]) else "failed")
        write_json(report_path, report)
        for number, handler in previous_handlers.items():
            signal.signal(number, handler)
    print(report["result"].upper() + ": " + str(report_path), flush=True)
    return 130 if cancel.is_set() else (0 if report["result"] == "passed" else 1)


if __name__ == "__main__":
    sys.exit(main())
