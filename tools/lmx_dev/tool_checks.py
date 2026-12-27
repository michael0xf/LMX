"""check:static and check:translate of the sources under src/ and lmx-dev/ by the kernel's own tool, in WSL under Windows and
on the machine itself on Linux and macOS (host.py).

The one command of the tool (recipe, folder of the components, program file, folder of the product) runs on the folder
prepare_case.sh makes; nothing of the checked source is compiled or run. Static and translate are one run, because the tool calls
sys.compile once: static keeps no C, translate keeps the C, the text and the list of the sources in the folder of the run. The
tool is the seed's (tool_check_wsl.sh). The verdict is the tool's exit, never the presence of a C file: 0 passed; 9 the parser
refused (file and line; a form the Reader does not write yet is unavailable, not a refusal); 11 is refused, with the rule in words
and its place; 15 is notTranslated, with the note's name and its place: a form that this kernel does not translate yet (a returned
local is legal and still 15); every other exit is notRun with the tool's own line.
"""
from __future__ import annotations

import os
from pathlib import Path
import re
import time
import uuid

from . import host, native_syntax, new_sources
from .process import execute

NAME = "kernel-tool"
PHASES = {"static": "kernel tool translation (the C is not kept)", "translate": "kernel tool C translation"}
KERNEL3 = "lmx-dev/kernel-3"
SCRIPT = "tools/lmx_dev/tool_check_wsl.sh"
SCRIPTS = ("tools/lmx_dev/tool_check_wsl.sh", "tools/lmx_dev/prepare_case.sh", "tools/lmx_dev/prepare_program.sh",
           "tools/lmx_dev/host.sh")
SUFFIXES = (".lm2", ".lm3", ".lmx")
TIMEOUT = 960.0
PLACE = re.compile(r"^(.*?):(\d+): (.*)$")
TOOL_EXIT = re.compile(r"^tool: exit (\d+)")
NOTE = "a form is not written yet: "  # how the tool words a note of the walk, an entry of `unwritten` (kernel/walk.lm2)
NOT_TRANSLATED = "the translator does not take this yet: a form of the text is not written in this kernel"


def selected(root: Path, operation: str, file: str | None, closure: str) -> bool:
    if operation.removeprefix("check:") not in PHASES:
        return False
    if closure:
        return closure == NAME
    return new_sources.selected(root, file, "")


def diagnostics(text: str, told: int, root: Path, source: Path, entry: str) -> list[dict]:
    """What the tool said of a refused text: at 9 the lines `path:line: message`, at 11 and 15 the rule or the note and the
    place line by line."""
    def named(path: str) -> str:
        part, _, rest = path.partition("/")
        if part == "kernel":
            return f"{KERNEL3}/kernel/{rest}"
        if part == "test":
            return (source.parent / rest).relative_to(root).as_posix()
        if path == "program.lm2":
            return "the program file of the entry" if entry else source.relative_to(root).as_posix()
        return path

    found = []
    for line in (row.rstrip("\r") for row in text.split("\n")):
        if not line.strip() or TOOL_EXIT.match(line):
            continue
        place = PLACE.match(line) if told == 9 else None
        if place:
            found.append({"file": named(place.group(1)), "line": int(place.group(2)), "message": place.group(3)})
        elif told in (11, 15) and line.startswith(NOTE):
            found.append({"note": line[len(NOTE):], "message": line})
        elif told in (11, 15) and found and "place" not in found[-1] and line.startswith(("in ", "at ")):
            found[-1]["place"] = line  # where the note stands, as the tool says it
        else:
            found.append({"message": line})
    return found[:50]


def watched(root: Path, source: Path) -> list[Path]:
    paths = set((root / KERNEL3 / "kernel").glob("*.lm2")) | set(source.parent.glob("*.lm2")) | {source}
    paths |= {root / name for name in SCRIPTS}
    return sorted(path for path in paths if path.is_file())


def run(runner, operation: str, file: str, cancel, entry: str, keep_runs: int | None = None,
        held_lock: bool = False) -> dict:
    """One check by the kernel's tool."""
    from .runner import Unavailable, refusal, sha, snapshot, write_json
    root = runner.root
    phase = operation.removeprefix("check:")
    result = {"operation": operation, "execution": "unavailable", "result": "notRun", "achievedPhase": None,
              "stale": None, "executesProgram": False, "diagnostics": []}
    run_dir = None
    config = None
    try:
        source = (root / file).resolve()
        if not source.is_relative_to(root) or not source.is_file():
            raise ValueError("file must be an existing file inside the project")
        if source.suffix.lower() not in SUFFIXES:
            raise Unavailable("The kernel's tool reads .lm2, .lm3 and .lmx sources only")
        if entry and not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*(\\[A-Za-z_][A-Za-z0-9_]*)*", entry):
            raise ValueError("entry must be a method path")
        if not (root / SCRIPT).is_file():
            raise Unavailable("The check script of the kernel's tool is missing: " + SCRIPT)
        config = new_sources.settings(runner)
        key = new_sources.work_key(root, [str(source)], entry, NAME)
        slot = new_sources.run_slot(config, operation, held_lock, entry, root, key=key, folders=[Path(config["runs"])])
        with slot:
            if any(Path(p).exists() for p in config.get("busy_markers", [])):
                raise Unavailable("The existing docs/timing pipeline marker is present.")
            run_dir = Path(config["runs"]).resolve() / (time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12])
            run_dir.mkdir(parents=True)
            watch = watched(root, source)
            before = snapshot(watch)
            write_json(run_dir / "inputs-before.json", before)
            argv = host.command("sh", host.path(root / SCRIPT), host.path(root), host.path(source), host.path(run_dir),
                                phase, entry)
            # the process runner starts a program by its full path
            found = host.found(argv)
            if found is None:
                raise Unavailable(f"{argv[0]} is not found on this machine: the kernel's tool cannot be started")
            argv = found
            result.update(runId=run_dir.name, runDirectory=str(run_dir), receipt=str(run_dir / "receipt.json"),
                          log=str(run_dir / "output.log"), entry=entry, slot=slot.number, workKey=key,
                          sourceFiles=[str(source)], argv=argv, cwd=str(root),
                          inputSnapshot=str(run_dir / "inputs-before.json"),
                          closure={"name": NAME, "role": "kernel", "selection": "automatic"})
            write_json(run_dir / "receipt.json", dict(result, execution="running", result="indeterminate"))
            started = time.monotonic()
            observer = slot.observer()
            state, code = execute(argv, root, dict(os.environ), run_dir / "output.log", TIMEOUT, cancel,
                                  config.get("memory_floor_mb", 0), observer)
            result.update(execution=state, result="indeterminate", peakRssMiB=observer.peak_mb,
                          durationSeconds=round(time.monotonic() - started, 3))
            if state == "completed":
                answer(result, code, run_dir, root, source, entry, phase, sha)
            after = snapshot(watch)
            write_json(run_dir / "inputs-after.json", after)
            result["stale"] = before != after or watched(root, source) != watch
            if result["stale"]:
                result.update(result="indeterminate", message="Inputs changed during this run; not a verdict on the current tree.")
    except Unavailable as error:
        result.update(message=str(error), **refusal(error))
    except KeyboardInterrupt:
        result.update(execution="cancelled", result="indeterminate", message="Interrupted; owned process tree terminated")
    except Exception as error:
        result.update(execution="protocolError", result="indeterminate", message=str(error))
    finally:
        if run_dir:
            write_json(run_dir / "receipt.json", result)
            keep = keep_runs if keep_runs is not None else config["_keep_runs"]
            if keep is not None:
                new_sources.prune_runs(Path(config["runs"]), keep, run_dir.name)
    return result


def answer(result: dict, code: int, run_dir: Path, root: Path, source: Path, entry: str, phase: str, sha) -> None:
    """The verdict of a finished run of the script, from the tool's exit it wrote."""
    log = (run_dir / "output.log").read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n").strip()
    if code == 20 or code == 3:
        result.update(execution="unavailable", result="notRun", message=log[-600:] or f"exit {code}")
        return
    told = {}
    try:
        for line in (run_dir / "result.txt").read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n"):
            name, _, value = line.partition("=")
            told[name] = value
        tool_exit = int(told["tool_exit"])
    except (OSError, KeyError, ValueError):
        result.update(execution="protocolError", message=log[-600:] or f"the check script answered nothing, exit {code}")
        return
    said = (run_dir / "tool.out").read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")
    seed = root / "seed/linux/lmx.c"
    result.update(exitCode=tool_exit, toolSha256=told.get("tool_sha256"),
                  producer=sha(seed) if seed.is_file() else told.get("tool_sha256"))
    if code != 0:
        result.update(execution="protocolError", message=log[-600:] or f"exit {code}")
    elif tool_exit == 0 and told.get("c_sha256"):
        result.update(result="passed", achievedPhase=PHASES[phase], cSha256=told["c_sha256"])
        if phase == "translate":
            result["artifacts"] = {str(run_dir / name): sha(run_dir / name)
                                   for name in ("output.c", "output.lmx", "closure.txt")}
    elif tool_exit == 9:
        found = diagnostics(said, tool_exit, root, source, entry)
        if any(entry.get("message", "").startswith("form not written yet") for entry in found):
            # the Reader's code 99: the text is not called wrong because the Reader is not finished
            result.update(execution="unavailable", result="notRun", message=native_syntax.NOT_WRITTEN, diagnostics=found)
        else:
            result.update(result="refused", diagnostics=found)
    elif tool_exit == 11:
        result.update(result="refused", diagnostics=diagnostics(said, tool_exit, root, source, entry))
    elif tool_exit == 15:
        # neither a refusal (the text is legal) nor unavailable (a real error may stand under it): its own status, never passed
        result.update(result="notTranslated", message=NOT_TRANSLATED,
                      diagnostics=diagnostics(said, tool_exit, root, source, entry))
    else:
        lines = [line for line in said.split("\n") if line.strip()]
        result.update(result="notRun", message=" / ".join(lines[:3])[:600] or f"the tool ended with {tool_exit} and said nothing")
        if tool_exit == 124:
            result["execution"] = "timeout"
        elif tool_exit >= 128:
            result["execution"] = "crash"
