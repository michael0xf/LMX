"""The native syntax check of lmx-dev/ and src/ by the kernel-3 parser.

check:syntax for an .lm2 file under lmx-dev/ or src/ is answered by SyntaxCheck\\run (lmx-dev/kernel-3/tests/syntax_check.lm2),
built as a native program. It parses the file with the kernel's own parser and prints a refusal as `line:column: message`
(exit 2); it exits 0 when the file is accepted and 1 when it cannot be checked.

The binary is trusted only while its pin matches. The pin (build/lmx_dev/syntax_check_kernel3.pin.json) fingerprints the
translation closure of the entry (the files the bootstrap read for it, as its closure manifest lists them) and the translator.
A changed or missing file gives the state "stale" or "missing": the answer says so, and the Python bootstrap answers as before,
labelled with that state. Running the binary takes no machine lock; the rebuild does, because it translates and compiles.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import time
from pathlib import Path
from threading import Event

ENTRY = "lmx-dev/kernel-3/tests/syntax_check.lm2"
ENTRY_NAME = "SyntaxCheck\\run"
PRODUCER = "kernel-3 parser (native)"
FALLBACK_PRODUCER = "Python bootstrap syntax"
BUILD_DIR = "build/lmx_dev"
EXE = "syntax_check_kernel3.exe"
PIN = "syntax_check_kernel3.pin.json"
ROUTE_PREFIXES = ("lmx-dev/", "src/")
DEFAULT_CC = "C:/Qt/Tools/mingw1310_64/bin/gcc"
DIAGNOSTIC = re.compile(r"^(\d+):(\d+): (.*)$")


def applies(file: str) -> bool:
    """True for the sources the native route answers: .lm2 files under lmx-dev/ or src/."""
    normal = file.replace("\\", "/")
    if normal.startswith("./"):
        normal = normal[2:]
    return normal.startswith(ROUTE_PREFIXES) and normal.endswith(".lm2")


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def translator_hash(root: Path) -> str:
    """The digest of the bootstrap translator's files, as the bootstrap route records it (bootstrapProducerSha256)."""
    bootstrap = root / "lmx-dev/bootstrap"
    hashes = {path.relative_to(root).as_posix(): _sha(path) for path in sorted(bootstrap.glob("*.py"))}
    return hashlib.sha256(json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def fingerprint(root: Path, closure: list[str], translator: str) -> str:
    """One digest over the closure files (repository-relative paths, raw bytes) and the translator digest."""
    digest = hashlib.sha256()
    for rel in sorted(closure):
        digest.update(rel.encode("utf-8") + b"\n")
        digest.update(bytes.fromhex(_sha(root / rel)))
    digest.update(b"translator " + translator.encode("ascii"))
    return digest.hexdigest()


def status(root: Path) -> dict:
    """The state of the native checker: fresh (its pin matches), stale (the closure or the translator changed) or missing."""
    exe = root / BUILD_DIR / EXE
    pin_path = root / BUILD_DIR / PIN
    if not exe.is_file() or not pin_path.is_file():
        return {"state": "missing", "producer": FALLBACK_PRODUCER, "nativeProducer": PRODUCER,
                "reason": "no pinned binary: run `python -m tools.lmx_dev rebuild-syntax`"}
    try:
        pin = json.loads(pin_path.read_text(encoding="utf-8"))
        current = fingerprint(root, pin["closure"], translator_hash(root))
    except (OSError, KeyError, ValueError):
        return {"state": "stale", "producer": FALLBACK_PRODUCER, "nativeProducer": PRODUCER,
                "reason": "the pin or a file of its closure cannot be read"}
    if current != pin.get("fingerprint"):
        return {"state": "stale", "producer": FALLBACK_PRODUCER, "nativeProducer": PRODUCER,
                "reason": "a file of the closure or the translator changed after the build"}
    return {"state": "fresh", "producer": PRODUCER, "exe": str(exe), "builtAt": pin.get("built"),
            "runId": pin.get("runId")}


def route(root: Path, operation: str, file: str | None) -> dict | None:
    """The native state of a check:syntax request, or None where the native route does not apply."""
    if operation != "check:syntax" or not file or not applies(file):
        return None
    return status(root)


def parse_line(line: str) -> dict:
    match = DIAGNOSTIC.match(line)
    if match:
        return {"line": int(match.group(1)), "column": int(match.group(2)), "message": match.group(3)}
    return {"text": line}


def check(root: Path, file: str, state: dict, runner=subprocess.run, timeout: float = 300.0) -> dict:
    """Run the pinned checker on one file. Exit 0 accepted, 2 rejected by the parser, anything else unavailable."""
    result = {"operation": "check:syntax", "file": file.replace("\\", "/"), "producer": PRODUCER,
              "execution": "completed", "syntax": None, "result": "notRun", "diagnostics": [], "exitCode": None,
              "executesProgram": False}
    source = (root / file).resolve()
    if not source.is_file():
        result.update(execution="unavailable", reason="the file does not exist")
        return result
    env = dict(os.environ, LMX_SYNTAX_FILE=str(source))
    try:
        done = runner([state["exe"]], env=env, capture_output=True, text=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        result.update(execution="unavailable", reason=f"the native check ran over {timeout:.0f} s")
        return result
    result["exitCode"] = done.returncode
    if done.returncode == 0:
        result.update(syntax="accepted", result="passed")
    elif done.returncode == 2:
        result.update(syntax="rejected", result="refused")
    else:
        result.update(execution="unavailable", reason=(done.stdout + done.stderr).strip()[-400:] or
                      f"exit {done.returncode}")
    result["diagnostics"] = [parse_line(line) for line in done.stdout.splitlines() if line.strip()]
    return result


def rebuild(runner, cc: str = DEFAULT_CC) -> dict:
    """Translate the entry with the bootstrap (it publishes C and the closure of the entry), compile the C with the C compiler,
    and write the pin. The machine lock is held for the whole rebuild; the check itself takes none."""
    from .new_sources import run as bootstrap_run, settings
    from .runner import machine_lock

    root = runner.root
    config = settings(runner)
    markers = [Path(p) for p in config.get("busy_markers", [])]
    build = root / BUILD_DIR
    build.mkdir(parents=True, exist_ok=True)
    with machine_lock(Path(config["lock"]), markers):
        translated = bootstrap_run(runner, "check:translate", ENTRY, Event(), "", ENTRY_NAME, None, False, None, True)
        if translated.get("result") != "passed":
            raise RuntimeError(f"the translation of the entry did not pass: {translated.get('result')}")
        run_dir = Path(translated["runDirectory"])
        closure = json.loads((run_dir / "closure.json").read_text(encoding="utf-8"))
        request = json.loads((run_dir / "request.json").read_text(encoding="utf-8"))
        mapping = request["sourceMapping"]
        files = sorted({mapping[item["path"]] for item in closure["sources"]})
        exe = build / EXE
        tmp_exe = build / (EXE + ".tmp")
        compiled = subprocess.run([cc, "-std=c99", "-O0", "-g0", str(run_dir / "output.c"), "-o", str(tmp_exe)],
                                  capture_output=True, text=True, timeout=900, check=False)
        if compiled.returncode != 0:
            raise RuntimeError("the C compiler refused the translated entry: " + compiled.stderr[-800:])
        os.replace(tmp_exe, exe)
        translator = translator_hash(root)
        pin = {"format": "lmx-syntax-pin-1", "entry": ENTRY, "entryName": ENTRY_NAME, "producer": PRODUCER,
               "exe": EXE, "compiler": cc, "runId": run_dir.name, "closure": files, "translator": translator,
               "fingerprint": fingerprint(root, files, translator), "built": time.strftime("%Y-%m-%dT%H:%M:%S")}
        tmp_pin = build / (PIN + ".tmp")
        tmp_pin.write_text(json.dumps(pin, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp_pin, build / PIN)
    return {"built": True, "producer": PRODUCER, "exe": str(exe), "pin": str(build / PIN),
            "closureFiles": len(files), "runId": run_dir.name}
