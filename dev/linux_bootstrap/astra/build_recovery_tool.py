#!/usr/bin/env python3
"""Build the maintained tool methods with an explicitly supplied historical seed.

This is the recorded recovery hop, not the production build entry. The machine
methods are the maintained ones. Only their input spelling is projected into the
frozen seed's dialect; their strings, comments and algorithm bodies are retained.
The only C entry scaffold calls the existing tool_main function directly.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "seed_recovery"))
from seed_spelling import normalize
from seed_target import select_os

FLAGS = ["-std=c99", "-Wall", "-Wextra", "-Wpedantic",
         "-Werror=incompatible-pointer-types", "-Werror=discarded-qualifiers",
         "-Werror=implicit-function-declaration", "-Werror=implicit-int",
         "-D_POSIX_C_SOURCE=200809L", "-D_DEFAULT_SOURCE", "-pthread"]


class CommandInterrupted(KeyboardInterrupt):
    def __init__(self, signum: int):
        self.signum = signum
        super().__init__(f"interrupted by {signal.Signals(signum).name}")


def file_state(path: Path) -> dict:
    """Evidence collection must not hide the command's original failure."""
    path = Path(path).absolute()
    result = {"path": str(path)}
    try:
        before = path.stat()
        if not path.is_file():
            return dict(result, exists=True, kind="not-a-file")
        value = hashlib.sha256()
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1024 * 1024), b""):
                value.update(chunk)
        after = path.stat()
        return dict(result, exists=True, bytes=after.st_size, sha256=value.hexdigest(),
                    changed_while_hashing=(before.st_ino, before.st_size, before.st_mtime_ns) !=
                    (after.st_ino, after.st_size, after.st_mtime_ns))
    except FileNotFoundError:
        return dict(result, exists=False)
    except OSError as exc:
        return dict(result, error=f"{type(exc).__name__}: {exc}")


def file_states(paths) -> list[dict]:
    return [file_state(p) for p in sorted({Path(p).absolute() for p in paths})]


def write_receipt(path: Path, note: dict) -> None:
    """Keep the last complete record readable even if a later write is stopped."""
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                         prefix=path.name + ".", suffix=".tmp", delete=False) as handle:
            temporary = Path(handle.name)
            json.dump(note, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def _cleanup_group(process: subprocess.Popen) -> dict:
    note = {"signals": [], "reaped_descendants": [], "errors": []}
    def present():
        try:
            os.killpg(process.pid, 0)
            return True
        except ProcessLookupError:
            return False
    def drain():
        process.poll()  # Reap the leader through Popen before waitpid(-pgid).
        if process.returncode is not None:
            while True:
                try:
                    pid, status = os.waitpid(-process.pid, os.WNOHANG)
                except ChildProcessError:
                    break
                if pid == 0:
                    break
                note["reaped_descendants"].append({"pid": pid, "exit": os.waitstatus_to_exitcode(status)})
    try:
        drain()
        for signum, grace in ((signal.SIGTERM, 1.0), (signal.SIGKILL, 2.0)):
            if not present():
                break
            try:
                os.killpg(process.pid, signum)
                note["signals"].append(signal.Signals(signum).name)
            except ProcessLookupError:
                pass
            until = time.monotonic() + grace
            while time.monotonic() < until:
                drain()
                if not present():
                    break
                time.sleep(0.02)
        process.wait(timeout=2)
        drain()
        note.update(leader_reaped=True, group_gone=not present())
        if not note["group_gone"]:
            note["errors"].append("process group still exists after SIGKILL")
    except (OSError, subprocess.TimeoutExpired) as exc:
        note["errors"].append(f"{type(exc).__name__}: {exc}")
    return note


def run_recorded(command: list[str], *, cwd: Path, env: dict, log: Path,
                 note: dict, publish, inputs=(), outputs=(), expected: int = 0,
                 timeout: float | None = None, kill_leaf_on_parent_death: bool = False) -> int:
    """Run one Linux bootstrap command; always record and clean its own group.

    SIGTERM matters here: the maintained builder can stop the adapter while its
    producer is in a separate session. Defer signals during spawn/cleanup so no
    signal can strand a just-created child or interrupt the final receipt.
    Only a known leaf producer may opt into Linux PDEATHSIG; it cannot cover a
    process tree or write a final receipt when the wrapper itself is SIGKILLed.
    """
    process = None
    prior_handlers, received = {}, []
    armed = False
    pending_interrupt = None
    subreaper = None
    started = time.monotonic()
    executable = Path(command[0])
    if not executable.is_absolute():
        executable = Path(shutil.which(command[0], path=env.get("PATH")) or cwd / executable)
    inputs, outputs = [executable, *inputs], list(outputs)
    note.update(status="STARTING", argv=command, cwd=str(cwd), expected_exit=expected,
                timeout_seconds=timeout, started_unix=time.time(), log=str(log),
                leaf_parent_death_signal="SIGKILL" if kill_leaf_on_parent_death else None)
    def interrupted(signum, frame):
        received.append(signum)
        if armed:
            raise CommandInterrupted(signum)
    try:
        for signum in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
            prior_handlers[signum] = signal.signal(signum, interrupted)
        note["hashes_before"] = {"inputs": file_states(inputs), "outputs": file_states(outputs)}
        publish()
        if received:
            raise CommandInterrupted(received[0])
        if sys.platform.startswith("linux"):
            libc, previous = ctypes.CDLL(None, use_errno=True), ctypes.c_int()
            if libc.prctl(37, ctypes.byref(previous), 0, 0, 0) != 0:  # GET_CHILD_SUBREAPER
                raise OSError(ctypes.get_errno(), "PR_GET_CHILD_SUBREAPER")
            if libc.prctl(36, 1, 0, 0, 0) != 0:  # SET_CHILD_SUBREAPER
                raise OSError(ctypes.get_errno(), "PR_SET_CHILD_SUBREAPER")
            subreaper = (libc, previous.value)
            note["subreaper_previous"] = previous.value
        child_setup = None
        if kill_leaf_on_parent_death:
            if subreaper is None:
                raise ValueError("leaf parent-death protection requires Linux prctl")
            parent_pid = os.getpid()
            def child_setup():
                if libc.prctl(1, signal.SIGKILL, 0, 0, 0) != 0:  # PR_SET_PDEATHSIG
                    raise OSError(ctypes.get_errno(), "PR_SET_PDEATHSIG")
                # The parent may have died between fork and prctl.
                if os.getppid() != parent_pid:
                    os.kill(os.getpid(), signal.SIGKILL)
        with log.open("wb") as handle:
            process = subprocess.Popen(command, cwd=cwd, env=env, stdout=handle,
                                       stderr=subprocess.STDOUT, start_new_session=True,
                                       preexec_fn=child_setup)
            note.update(status="RUNNING", pid=process.pid, pgid=process.pid)
            publish()
            armed = True
            if received:
                raise CommandInterrupted(received[0])
            code = process.wait(timeout=timeout)
            armed = False
        note.update(status="SUCCEEDED" if code == expected else "FAILED", exit=code)
    except BaseException as exc:
        if isinstance(exc, KeyboardInterrupt):
            signum = getattr(exc, "signum", signal.SIGINT)
            note.update(status="INTERRUPTED", signal=signal.Signals(signum).name,
                        wrapper_exit=128 + signum)
        elif isinstance(exc, subprocess.TimeoutExpired):
            note.update(status="TIMEOUT", wrapper_exit=124)
        else:
            note["status"] = "LAUNCH_ERROR" if process is None else "ERROR"
        note.update(error_type=type(exc).__name__, error=str(exc))
        raise
    finally:
        armed = False
        if process is not None:
            note["cleanup"] = _cleanup_group(process)
            note["exit"] = process.returncode
        if subreaper is not None:
            libc, previous = subreaper
            note["subreaper_restored"] = libc.prctl(36, previous, 0, 0, 0) == 0
        if received and note["status"] in ("SUCCEEDED", "FAILED"):
            pending_interrupt = CommandInterrupted(received[0])
            note.update(status="INTERRUPTED", signal=signal.Signals(received[0]).name,
                        wrapper_exit=128 + received[0], error_type="CommandInterrupted",
                        error=str(pending_interrupt))
        note.update(seconds=round(time.monotonic() - started, 3), finished_unix=time.time(),
                    received_signals=[signal.Signals(s).name for s in received])
        note["hashes_after"] = {"inputs": file_states(inputs), "outputs": file_states(outputs)}
        note["log_state"] = file_state(log)
        cleanup_failed = bool(note.get("cleanup", {}).get("errors")) or note.get("subreaper_restored") is False
        if cleanup_failed and note["status"] in ("SUCCEEDED", "FAILED"):
            note["status"] = "CLEANUP_ERROR"
        try:
            publish()
        finally:
            for signum, previous in prior_handlers.items():
                signal.signal(signum, previous)
    if cleanup_failed:
        raise RuntimeError("command process-group cleanup failed; inspect its receipt")
    if pending_interrupt is not None:
        raise pending_interrupt
    return code


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--cc", default=os.environ.get("LM_CC") or os.environ.get("CC") or "gcc")
    ap.add_argument("--producer", type=Path,
                    help="Explicit optimized executable built from this seed's unchanged generated C")
    ap.add_argument("--stop-after-translation", action="store_true")
    ap.add_argument("--bootstrap-driver", action="store_true",
                    help="Build only the maintained recipe closure with the small recovery C entry")
    ap.add_argument("--seed-runtime", action="store_true",
                    help="Explicit initial P0 runtime recipe; exposes seed-runtime, never build-runtime")
    ap.add_argument("--command-timeout", type=float, default=900,
                    help="Per-command deadline in seconds (default 900; 0 disables it)")
    args = ap.parse_args()
    if not math.isfinite(args.command_timeout) or args.command_timeout < 0:
        ap.error("--command-timeout must be a finite nonnegative number")
    if args.seed_runtime and not args.bootstrap_driver:
        ap.error("--seed-runtime requires --bootstrap-driver; ordinary tool recipes stay unchanged")
    seed = args.seed.resolve()
    producer = (args.producer or seed / "l2trans").resolve(strict=True)
    out = args.out.resolve()
    cc = shutil.which(args.cc)
    if cc is None:
        ap.error("C compiler not found: " + args.cc)
    out.mkdir(parents=True, exist_ok=False)
    src = out / "src"
    logs = out / "logs"
    headers = out / "headers"
    for p in (src / "l2src", src / "l1src", src / "tools", logs, headers / "l2src"):
        p.mkdir(parents=True, exist_ok=True)
    receipt = {"scope": "recovery tool, standalone machine entry", "status": "PREPARING", "commands": [],
               "projections": [], "L2_OS_TARGET": "default", "cc": cc,
               "producer": str(producer), "command_timeout_seconds": args.command_timeout or None}
    def file_note(path: Path):
        return file_state(path)
    def publish():
        write_receipt(out / "receipt.json", receipt)
    env = os.environ.copy()
    env["L2_OS_TARGET"] = "default"
    env["LM_CC"] = cc

    def run(label: str, command: list[str], expected: int = 0, inputs=(), outputs=()):
        log = logs / (label + ".log")
        command_note = {"label": label}
        receipt["commands"].append(command_note)
        receipt["status"] = "RUNNING"
        code = run_recorded(command, cwd=src, env=env, log=log, note=command_note,
                            publish=publish, inputs=inputs, outputs=outputs, expected=expected,
                            timeout=args.command_timeout or None)
        print(label + ": " + str(code), flush=True)
        if code != expected:
            print(log.read_text(errors="replace")[-6000:], flush=True)
            raise RuntimeError(f"{label} failed; {log}")

    try:
        publish()
        receipt["producer_sha256"] = hashlib.sha256(producer.read_bytes()).hexdigest()
        receipt["frozen_tools"] = [file_note(Path(cc)), file_note(seed / "l1trans"),
                                   file_note(seed / "l2_libc.c")]
        run("compiler_version", [cc, "--version"])
        receipt["compiler_version"] = (logs / "compiler_version.log").read_text(errors="replace")
        helper_paths = [Path(__file__), Path(__file__).with_name("seed_target.py"),
                        Path(__file__).with_name("seed_driver_closure.py"),
                        Path(__file__).resolve().parents[1] / "seed_recovery/seed_spelling.py",
                        Path(__file__).resolve().parents[1] / "seed_recovery/seed_runtime_recipe.py"]
        helper_snapshot = out / "helpers"
        helper_snapshot.mkdir()
        receipt["helpers"] = []
        for helper in helper_paths:
            shutil.copyfile(helper, helper_snapshot / helper.name)
            receipt["helpers"].append(file_note(helper))
        # Read the actual maintained bld_self part order. An unknown recipe shape
        # refuses here; an independently maintained list cannot silently drift.
        recipe = (ROOT / "selfbuild/tools/build.lm2").read_text()
        body = recipe.split("fn: bld_self ", 1)[1].split("end: bld_self", 1)[0]
        rows = re.findall(r'a\[o \+ (\d+)\] := txt_path\((tools|src), "([^"\n]+)"\)', body)
        rows = sorted((int(index), area, path) for index, area, path in rows if 6 <= int(index) <= 40)
        if [index for index, _, _ in rows] != list(range(6, 41)):
            raise ValueError("The maintained bld_self input list changed; inspect it before recovery")
        parts = []
        joined = []
        line = 1
        receipt["joined_parts"] = []
        for _, area, logical in rows:
            original = ROOT / "selfbuild" / ("tools" if area == "tools" else "src") / logical
            target = src / ("tools" if area == "tools" else "") / logical
            text = original.read_bytes().decode("utf-8")
            if args.seed_runtime and logical == "build.lm2" and area == "tools":
                from seed_runtime_recipe import project_build
                text, receipt["runtime_recipe"], patch = project_build(text)
                (out / "seed-runtime-recipe.patch").write_text(patch)
            if args.seed_runtime and not args.bootstrap_driver and logical == "lmxtool_methods.lm2" and area == "tools":
                from seed_runtime_recipe import project_cli
                text, receipt["runtime_cli"], patch = project_cli(text)
                (out / "seed-runtime-cli.patch").write_text(patch)
            projected, note = normalize(text, str(original.relative_to(ROOT)))
            projected, selections = select_os(projected)
            note["os_selection"] = selections
            note["selected_sha256"] = hashlib.sha256(projected.encode()).hexdigest()
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(projected.encode("utf-8"))
            receipt["projections"].append(note)
            parts.append(str(target))
            label = "# Recovery part: " + str(original.relative_to(ROOT)) + "\n"
            receipt["joined_parts"].append({"source": str(original.relative_to(ROOT)),
                                             "first_line": line + 1,
                                             "source_lines": projected.count("\n") + (not projected.endswith("\n"))})
            chunk = label + projected + "\n\n"
            joined.append(chunk)
            line += chunk.count("\n")
        for path in ("l1src/libc_abi.lm1",):
            shutil.copyfile(seed / "src" / path, src / path)
        methods = src / "l2src/lmxtool_methods.lm1"
        header = src / "l2src/lmxtool_methods.h.lm1"
        # The historical frontend rejects include/os directives in additional
        # parts. These maintained machine parts share one unit; preserve their
        # recipe order in one root, with exact per-part line mappings above.
        root_source = src / "lmxtool_recovery.lm2"
        joined_text = "".join(joined)
        exports = ["tool_main"]
        if args.bootstrap_driver:
            from seed_driver_closure import select, ROOTS
            joined_text, receipt["driver_closure"] = select(joined_text)
            receipt["scope"] = "recovery driver, maintained recipe closure and standalone entry"
            exports = list(ROOTS)
        root_source.write_text(joined_text)
        machine_args = [arg for name in exports for arg in ("--machine", name)]
        run("tool_l2", [str(producer), "--library", *machine_args,
                        "--header", str(header), str(root_source), str(methods)],
            inputs=[p for p in src.rglob("*") if p.is_file()], outputs=[header, methods])
        if not args.stop_after_translation:
            run("tool_header", [str(seed / "l1trans"), str(header), str(headers / "l2src/lmxtool_methods.lm1.h")],
                inputs=[header], outputs=[headers / "l2src/lmxtool_methods.lm1.h"])
            run("tool_c", [str(seed / "l1trans"), str(methods), str(out / "lmxtool_methods.c")],
                inputs=[p for p in src.rglob("*") if p.is_file()], outputs=[out / "lmxtool_methods.c"])
            entry = out / "entry.c"
            if args.bootstrap_driver:
                from seed_driver_closure import ENTRY
                scaffold = ENTRY
                if args.seed_runtime:
                    scaffold = scaffold.replace('"build-runtime"', '"seed-runtime"')
                    scaffold = scaffold.replace("build-frontend/build-runtime", "build-frontend/seed-runtime")
                entry.write_text(scaffold)
            else:
                entry.write_text("int tool_main(char **, int);\nint main(int argc, char **argv) { return tool_main(argv, argc); }\n")
            run("tool_cc", [cc, *FLAGS, "-O0", "-I", str(headers), "-I", str(src),
                            str(out / "lmxtool_methods.c"), str(seed / "l2_libc.c"), str(entry),
                            "-o", str(out / "lmxtool")],
                inputs=[out / "lmxtool_methods.c", seed / "l2_libc.c", entry,
                        *[p for p in headers.rglob("*") if p.is_file()]], outputs=[out / "lmxtool"])
            run("tool_usage", [str(out / "lmxtool")], expected=2)
        receipt["status"] = "RECOVERY_TOOL_TRANSLATED" if args.stop_after_translation else "RECOVERY_TOOL_BUILT"
        if args.bootstrap_driver and not args.stop_after_translation:
            receipt["status"] = "RECOVERY_DRIVER_BUILT"
        return 0
    except KeyboardInterrupt as exc:
        signum = getattr(exc, "signum", signal.SIGINT)
        receipt.update(status="INTERRUPTED", signal=signal.Signals(signum).name, error=str(exc))
        print(str(exc), flush=True)
        return 128 + signum
    except subprocess.TimeoutExpired as exc:
        receipt.update(status="TIMEOUT", error=str(exc))
        print(str(exc), flush=True)
        return 124
    except Exception as exc:
        receipt.update(status="BLOCKED", error=str(exc))
        print(str(exc), flush=True)
        return 1
    finally:
        receipt["inputs"] = [dict(file_note(p), path=str(p.relative_to(src)))
                             for p in sorted(src.rglob("*")) if p.is_file()]
        artifact_paths = [out / "entry.c", out / "lmxtool_methods.c", out / "lmxtool",
                          headers / "l2src/lmxtool_methods.lm1.h"]
        receipt["artifacts"] = [file_note(p) for p in artifact_paths if p.is_file()]
        publish()


if __name__ == "__main__":
    raise SystemExit(main())
