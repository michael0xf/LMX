#!/usr/bin/env python3
"""Compile and run a bounded consumer of one generation's actual LMX modules.

No L2 translation, header regeneration, seed fallback or compiler modification
is performed. The supplied stage/backend/libc must belong to the same closure.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import resource
import shutil
import signal
import subprocess
import sys
import time


HERE = Path(__file__).resolve().parent
MODULES = ("lmx_platform", "lmx_clock", "lmx_process_deadline", "lmx_manager_running_lane")
PUBLIC_HEADERS = ("lmx_clock", "lmx_process_deadline", "lmx_manager_running")
EXPIRY_MESSAGE = "the overall close deadline expired with the close still running"


def digest(path: Path) -> str:
    value = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            value.update(block)
    return value.hexdigest()


def executable(spelling: str) -> Path:
    found = shutil.which(spelling)
    if found is None:
        raise ValueError(f"not an executable: {spelling!r}; supply one path/name, without flags")
    # Keep the selected basename/symlink spelling for compiler-driver dispatch.
    return Path(os.path.abspath(found))


def input_snapshot(stage: Path, backend: Path, libc: Path) -> dict[str, str]:
    paths = {HERE / "api.lm1", HERE / "smoke.c", HERE / "run.py", backend, libc}
    for namespace in ("l1src", "l2src"):
        paths.update((stage / "src" / namespace).rglob("*.lm1"))
        paths.update((stage / "headers" / namespace).rglob("*.h"))
    for name in MODULES:
        source = stage / "src" / "l2src" / f"{name}.lm2"
        if source.is_file():
            paths.add(source)
    return {str(path): digest(path) for path in sorted(paths) if path.is_file()}


def child_limits() -> None:
    # The expiry case deliberately aborts. Do not leave a core dump behind.
    resource.setrlimit(resource.RLIMIT_CORE, (0, 0))


def command(name: str, argv: list[str], cwd: Path, output: Path,
            environment: dict[str, str], receipt: dict, timeout: int = 120) -> dict:
    stdout = output / f"{name}.stdout.log"
    stderr = output / f"{name}.stderr.log"
    step = {"name": name, "argv": argv, "cwd": str(cwd), "timeout_seconds": timeout,
            "stdout": stdout.name, "stderr": stderr.name}
    receipt["commands"].append(step)
    began = time.monotonic()
    with stdout.open("wb") as out, stderr.open("wb") as err:
        process = None
        try:
            process = subprocess.Popen(argv, cwd=cwd, env=environment, stdout=out, stderr=err,
                                       start_new_session=True, preexec_fn=child_limits)
            step["returncode"] = process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            step["returncode"] = process.wait()
            step["timed_out"] = True
        except BaseException as error:
            # A new session does not receive the runner's Ctrl-C. Reap only
            # this invocation's child group before propagating interruption.
            if process is not None:
                if process.poll() is None:
                    try:
                        os.killpg(process.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                step["returncode"] = process.wait()
            step["exception"] = type(error).__name__
            raise
        finally:
            step["elapsed_seconds"] = round(time.monotonic() - began, 6)
    print(f"{name}: returncode={step['returncode']} elapsed={step['elapsed_seconds']}s", flush=True)
    return step


def require_success(step: dict) -> None:
    if step["returncode"] != 0 or step.get("timed_out"):
        raise RuntimeError(f"{step['name']} failed; see {step['stdout']} and {step['stderr']}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stage", type=Path, required=True, help="one completed stage with src and headers")
    parser.add_argument("--backend", required=True, help="native l1trans of that closure")
    parser.add_argument("--libc-object", type=Path, required=True, help="l2_libc.o of that closure")
    parser.add_argument("--output", type=Path, required=True, help="new private output directory")
    parser.add_argument("--cc", help="one compiler executable; default LM_CC, CC, then gcc")
    parser.add_argument("--sanitizers", choices=("none", "address,undefined"), default="none")
    parser.add_argument("--check-inputs", action="store_true", help="readiness check only; run no subprocess")
    args = parser.parse_args()
    if sys.platform != "linux":
        parser.error("this contract runner targets Linux")
    stage = args.stage.resolve()
    libc = args.libc_object.resolve()
    output = args.output.resolve()
    backend = executable(args.backend)
    required = [stage / "src" / "l2src" / f"{name}.lm1" for name in MODULES]
    required += [stage / "headers" / "l2src" / f"{name}.lm1.h" for name in PUBLIC_HEADERS]
    required += [libc]
    missing = [str(path) for path in required if not path.is_file()]
    if missing:
        parser.error("generation is incomplete; missing:\n" + "\n".join(missing))
    if args.check_inputs:
        print("RUNTIME_CONTRACT_INPUTS_PRESENT")
        for path in required:
            print(f"{digest(path)}  {path}")
        return 0
    cc = executable(args.cc or os.environ.get("LM_CC") or os.environ.get("CC") or "gcc")
    output.mkdir(parents=True, exist_ok=False)
    receipt = {
        "schema": 1,
        "scope": "generated runtime component C API; not a frontend or full-generation acceptance",
        "stage": str(stage), "backend": str(backend), "libc_object": str(libc),
        "compiler": str(cc), "compiler_sha256": digest(cc),
        "host": {"system": platform.system(), "machine": platform.machine(), "release": platform.release()},
        "sanitizers": args.sanitizers, "commands": [], "result": "NOT_RUN",
        "inputs_sha256": input_snapshot(stage, backend, libc),
        "translation_markers": {
            name: (stage / "src" / "l2src" / f"{name}.lm1").read_text(errors="replace").splitlines()[:3]
            for name in MODULES
        },
    }
    environment = dict(os.environ)
    environment["L2_OS_TARGET"] = "default"
    if args.sanitizers != "none":
        environment["ASAN_OPTIONS"] = "detect_leaks=1:halt_on_error=1"
        environment["UBSAN_OPTIONS"] = "halt_on_error=1:print_stacktrace=1"
    receipt["environment"] = {name: environment[name] for name in
                              ("L2_OS_TARGET", "ASAN_OPTIONS", "UBSAN_OPTIONS") if name in environment}
    api_source = output / "api.lm1"
    api_c = output / "api.c"
    api_object = output / "api.o"
    smoke_object = output / "smoke.o"
    program = output / "runtime-contract"
    shutil.copyfile(HERE / "api.lm1", api_source)
    flags = ["-std=c99", "-D_POSIX_C_SOURCE=200809L", "-D_DEFAULT_SOURCE", "-pthread",
             "-DLMX_OBSERVE_WALK=0", "-fstrict-aliasing", "-Wall", "-Wextra",
             "-Werror=implicit-function-declaration", "-Werror=implicit-int",
             "-Werror=incompatible-pointer-types", "-Werror=discarded-qualifiers",
             "-I", str(stage / "headers")]
    sanitize = [] if args.sanitizers == "none" else ["-fsanitize=" + args.sanitizers, "-fno-omit-frame-pointer"]
    flags += (["-O2"] if not sanitize else ["-O1", "-g"]) + sanitize
    try:
        require_success(command("compiler-version", [str(cc), "--version"], output, output, environment, receipt, 10))
        require_success(command("backend", [str(backend), str(api_source), str(api_c)],
                                stage / "src", output, environment, receipt))
        require_success(command("compile-api", [str(cc), *flags, "-H", "-c", str(api_c), "-o", str(api_object)],
                                output, output, environment, receipt))
        require_success(command("compile-consumer", [str(cc), *flags, "-H", "-c", str(HERE / "smoke.c"), "-o", str(smoke_object)],
                                output, output, environment, receipt))
        require_success(command("link", [str(cc), str(smoke_object), str(api_object), str(libc),
                                         "-pthread", *sanitize, "-o", str(program)],
                                output, output, environment, receipt))
        regular = command("run", [str(program)], output, output, environment, receipt, 15)
        require_success(regular)
        if "RUNTIME_CONTRACT_PASS" not in (output / regular["stdout"]).read_text(errors="replace"):
            raise RuntimeError("consumer returned zero without its completion marker")
        expiry = command("expired-watchdog", [str(program), "--expired-watchdog"],
                         output, output, environment, receipt, 5)
        diagnostic = (output / expiry["stderr"]).read_text(errors="replace")
        if expiry["returncode"] != -signal.SIGABRT or expiry.get("timed_out") or EXPIRY_MESSAGE not in diagnostic:
            raise RuntimeError("expiry did not end with SIGABRT and the real watchdog diagnostic")
        for name in ("run.stderr.log", "expired-watchdog.stderr.log"):
            report = (output / name).read_text(errors="replace")
            if "ERROR: AddressSanitizer" in report or "runtime error:" in report:
                raise RuntimeError(f"sanitizer diagnosis in {name}")
        after = input_snapshot(stage, backend, libc)
        if after != receipt["inputs_sha256"] or digest(cc) != receipt["compiler_sha256"]:
            raise RuntimeError("an input changed while the contract ran")
        receipt["outputs_sha256"] = {path.name: digest(path) for path in
                                      (api_source, api_c, api_object, smoke_object, program)}
        receipt["result"] = "PASS"
    except Exception as error:
        receipt["result"] = "FAIL"
        receipt["error"] = str(error)
        print(f"RUNTIME_CONTRACT_FAIL {error}", file=sys.stderr)
    except BaseException as error:
        receipt["result"] = "INTERRUPTED" if isinstance(error, KeyboardInterrupt) else "FAIL"
        receipt["error"] = type(error).__name__ + ": " + str(error)
        raise
    finally:
        (output / "receipt.json").write_text(json.dumps(receipt, indent=2, ensure_ascii=False) + "\n")
    if receipt["result"] != "PASS":
        return 1
    print(f"RUNTIME_CONTRACT_PASS {output / 'receipt.json'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
