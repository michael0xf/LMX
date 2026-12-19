"""The native syntax check of every LMX source of the repository by the kernel-3 parser.

check:syntax for any .lm2, .lm3 or .lmx file of the repository, wherever it lies, is answered by SyntaxCheck\\run
(lmx-dev/kernel-3/tests/syntax_check.lm2), a native program built on WSL by the pinned TinyCC 0.9.27 with the flags of the
kernel natives (REPORT-T-20261211, lines 64-74; AGENT_RULES, #tinycc-only). The binary sits at a fixed path in the VM. The
check runs it through `wsl.exe -d Ubuntu --exec env LMX_SYNTAX_FILE=<path in WSL> <binary>`, the path of the file in the VM
(/mnt/<drive>/...): the program opens that file, parses it with the kernel's parser alone, and prints a refusal as
`line:column: message` (exit 2). It exits 0 when the file is accepted and 1 when it cannot be checked. The LMX fences of
Markdown documents go through the same checker, a whole page of them in one call (doc_examples.py, check_many).

The JavaScript parser of lmx-dev/js-parser is the site's highlighter and answers nothing here.

The route is trusted only while its pin matches. The pin (build/lmx_dev/syntax_check_kernel3.pin.json) records the SHA-256 of the
binary, of the compiler and of libatomic, the source commit, and the fingerprint of the translation closure and the translator.
When the pin is missing or does not match, check:syntax answers "native route unavailable" with the state. No other route answers
in its place.

The build has three phases. The second runs on WSL and is started by the coordinator; this code never starts it:
  1. python -m tools.lmx_dev rebuild-syntax          translate the entry and write the request (a slot for the translation;
                                                      the exclusive lock of the build, one for the machine)
  2. wsl.exe -d Ubuntu -- sh <repo>/tools/lmx_dev/syntax_build_wsl.sh <request directory, as /mnt/c/...>
                                                      compile with the pinned tcc, write result.txt
  3. python -m tools.lmx_dev rebuild-syntax --finish  check the result against the request, write the pin
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import time
import uuid
from pathlib import Path, PurePosixPath
from threading import Event

ENTRY = "lmx-dev/kernel-3/tests/syntax_check.lm2"
ENTRY_NAME = "SyntaxCheck\\run"
PRODUCER = "kernel-3 parser (native)"
# the first line of the native answer names the producer that decided it (kernel-3 reader, or P0 where the reader writes no form yet)
PRODUCER_LINE = "producer: "
NATIVE_UNAVAILABLE = "native route unavailable"
BUILD_DIR = "build/lmx_dev"
REQUEST_DIR = "syntax-build"
PIN = "syntax_check_kernel3.pin.json"
PIN_FORMAT = "lmx-syntax-pin-3"
# The translation's sources: the kernel-3 bootstrap-check manifest lists them; names resolve over the whole list.
CHECK_MANIFEST = "lmx-dev/kernel-3/bootstrap-check.json"
CHECK_FORMAT = "lmx-bootstrap-check-1"
WSL_BUILD_SCRIPT = "tools/lmx_dev/syntax_build_wsl.sh"
WSL_MANY_SCRIPT = "tools/lmx_dev/syntax_many_wsl.sh"
ROUTE_SUFFIXES = (".lm2", ".lm3", ".lmx")
DIAGNOSTIC = re.compile(r"^(\d+):(\d+): (.*)$")
SHA256 = re.compile(r"^[0-9a-f]{64}$")
MANY_TIMEOUT = 600.0

# The WSL side: the pinned TinyCC 0.9.27 (Ubuntu 22.04, LP64) and the flags of the kernel natives (REPORT-T-20261211, lines 64-74).
WSL = "wsl.exe"
DISTRO = "Ubuntu"
TCC = "/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/bin/tcc"
TCC_SHA256 = "fb07d3c3d5d2ee7fbc5821dbe870c7651aea8f41dc38c089c5dcbb266f62ba89"
TCC_LIBDIR = "/home/mtk/.local/opt/lmx-tcc-jammy/root/usr/lib/x86_64-linux-gnu/tcc"
LIBATOMIC = "/usr/lib/x86_64-linux-gnu/libatomic.so.1.2.0"
LIBATOMIC_SHA256 = "d4a3c900a38ad280bb34003fbf8326fff53229d4bc4fc368bd48783b74680a36"
# The generated C takes the libatomic builtins only with LMX_USE_LIBATOMIC (without it, it uses the GNU-family builtins, which tcc lacks);
# the kernel natives set both flags.
CFLAGS = "-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
LDFLAGS = "-pthread"
BINARY = "/opt/apps/lmx-syntax/syntax_check_kernel3"

# The binary's SHA-256 is read in the VM once per pin (one sha256sum through wsl.exe), then kept for the process.
_VERIFIED: dict[str, bool] = {}


def applies(file: str) -> bool:
    """True for the sources the native route answers: every .lm2, .lm3 and .lmx file named inside the repository, wherever it
    lies. An absolute name or one that leaves the repository is not a source of it: the runner refuses it by its own rule."""
    normal = file.replace("\\", "/")
    if normal.startswith("./"):
        normal = normal[2:]
    parts = PurePosixPath(normal).parts
    if normal.startswith("/") or ":" in normal or ".." in parts or normal.endswith("/"):
        return False
    return normal.lower().endswith(ROUTE_SUFFIXES)


def _sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def translator_hash(root: Path) -> str:
    """The digest of the bootstrap translator's files, as the bootstrap route records it (bootstrapProducerSha256)."""
    bootstrap = root / "lmx-dev/bootstrap"
    hashes = {path.relative_to(root).as_posix(): _sha(path) for path in sorted(bootstrap.glob("*.py"))}
    return hashlib.sha256(json.dumps(hashes, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def input_paths(root: Path) -> list[str]:
    """The repository-relative source FILES of the translation. The kernel-3 bootstrap-check manifest names files and
    directories; a directory gives every .lm2 file under it (rglob, as the bootstrap reads it). Sorted. A listed input that
    does not exist is an error, not an empty list."""
    manifest = root / CHECK_MANIFEST
    data = json.loads(manifest.read_text(encoding="utf-8-sig"))
    if not isinstance(data, dict) or data.get("format") != CHECK_FORMAT:
        raise ValueError("unsupported bootstrap-check manifest format")
    base = manifest.parent.resolve()
    top = root.resolve()
    files: set[str] = set()
    for item in data["inputs"]:
        path = (base / item).resolve()
        if not path.exists():
            raise ValueError(f"bootstrap-check input is missing: {item}")
        candidates = sorted(path.rglob("*.lm2")) if path.is_dir() else [path]
        for candidate in candidates:
            if candidate.is_file():
                files.add(candidate.resolve().relative_to(top).as_posix())
    return sorted(files)


def fingerprint(root: Path, closure: list[str], translator: str, inputs: list[str]) -> str:
    """One digest over the listed files (the files the translation reached: repository-relative paths, raw bytes) and the translator digest."""
    digest = hashlib.sha256()
    for rel in sorted(inputs):
        digest.update(b"input " + rel.encode("utf-8") + b"\n")
    for rel in sorted(closure):
        digest.update(rel.encode("utf-8") + b"\n")
        digest.update(bytes.fromhex(_sha(root / rel)))
    digest.update(b"translator " + translator.encode("ascii"))
    return digest.hexdigest()


def wsl_path(windows: Path | str) -> str:
    """The /mnt path of a Windows path with a drive letter (the WSL build reads the request through it)."""
    match = re.match(r"^([A-Za-z]):[/\\](.*)$", str(windows))
    if not match:
        raise ValueError(f"not a Windows path with a drive letter: {windows}")
    return f"/mnt/{match.group(1).lower()}/{match.group(2).replace(chr(92), '/')}"


def source_commit(root: Path) -> str:
    done = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
    return done.stdout.strip()


def _unavailable(state: str, reason: str) -> dict:
    return {"state": state, "producer": NATIVE_UNAVAILABLE, "reason": reason}


def _binary_matches(pin: dict, runner) -> bool:
    expected = pin.get("binarySha256", "")
    if expected not in _VERIFIED:
        done = runner([WSL, "-d", DISTRO, "--exec", "sha256sum", BINARY], capture_output=True, text=True, timeout=60, check=False)
        words = _text(done.stdout).split() if done.returncode == 0 else []
        _VERIFIED[expected] = bool(words) and words[0] == expected
    return _VERIFIED[expected]


def status(root: Path, runner=subprocess.run) -> dict:
    """The state of the native route: fresh, stale or missing.

    The promise of a fresh pin: no reached file, no input of the translation (its list, added, removed or renamed) and no
    translator file changed since the build. The checker reads text exactly as the sources say; the positions in the binary's
    own traces may be stale, because an edit outside the reached files shifts them and changes no answer of the checker.
    """
    pin_path = root / BUILD_DIR / PIN
    if not pin_path.is_file():
        return _unavailable("missing", "no pin: run `python -m tools.lmx_dev rebuild-syntax`, its WSL phase, then `--finish`")
    try:
        pin = json.loads(pin_path.read_text(encoding="utf-8"))
        if pin.get("format") != PIN_FORMAT:
            return _unavailable("stale", "the pin is of an older format: rebuild the checker")
        try:
            inputs = input_paths(root)
        except ValueError as error:
            return _unavailable("stale", f"the input list cannot be read: {error}")
        if inputs != sorted(pin["inputs"]):
            return _unavailable("stale", "the input list of the bootstrap-check manifest changed: a file was added, removed or renamed")
        current = fingerprint(root, pin["closure"], translator_hash(root), pin["inputs"])
    except (OSError, KeyError, ValueError):
        return _unavailable("stale", "the pin or a file of its closure cannot be read")
    if current != pin.get("fingerprint"):
        return _unavailable("stale", "a file of the closure or the translator changed after the build")
    if not _binary_matches(pin, runner):
        return _unavailable("stale", "the binary in the VM does not have the SHA-256 of the pin")
    return {"state": "fresh", "producer": PRODUCER, "binary": BINARY, "binarySha256": pin["binarySha256"],
            "sourceCommit": pin.get("sourceCommit"), "builtAt": pin.get("built"), "runId": pin.get("runId")}


def pin_status(root: Path) -> dict:
    """What the pin records and whether the files it names are still the ones on disk, read without running anything:
    for the status of the service, which starts no program. The binary in the VM is not compared here; status() does that."""
    path = root / BUILD_DIR / PIN
    if not path.is_file():
        return {"pin": "missing"}
    try:
        pin = json.loads(path.read_text(encoding="utf-8"))
        inputs = input_paths(root)
        matched = (pin.get("format") == PIN_FORMAT and inputs == sorted(pin["inputs"])
                   and fingerprint(root, pin["closure"], pin.get("translator") or "", inputs) == pin.get("fingerprint"))
    except (OSError, KeyError, TypeError, ValueError):
        return {"pin": "unreadable"}
    return {"pin": "present", "filesMatch": matched, "binarySha256": pin.get("binarySha256"),
            "sourceCommit": pin.get("sourceCommit"), "built": pin.get("built")}


def route(root: Path, operation: str, file: str | None, runner=subprocess.run) -> dict | None:
    """The native state of a check:syntax request, or None where the native route does not apply."""
    if operation != "check:syntax" or not file or not applies(file):
        return None
    return status(root, runner)


def unavailable(file: str, state: dict) -> dict:
    """The answer when the native route cannot be used: labelled, and no other route answers in its place."""
    return {"operation": "check:syntax", "file": file.replace("\\", "/"), "producer": NATIVE_UNAVAILABLE,
            "execution": "unavailable", "syntax": None, "result": "notRun", "diagnostics": [], "exitCode": None,
            "executesProgram": False, "reason": f"{NATIVE_UNAVAILABLE} ({state['state']}): {state['reason']}",
            "nativeSyntax": state}


def parse_line(line: str) -> dict:
    match = DIAGNOSTIC.match(line)
    if match:
        return {"line": int(match.group(1)), "column": int(match.group(2)), "message": match.group(3)}
    return {"text": line}


def _text(value) -> str:
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace")
    return value or ""


def check(root: Path, file: str, state: dict, runner=subprocess.run, timeout: float = 300.0) -> dict:
    """Run the pinned checker on one file through wsl.exe --exec, with the file's path in the VM. Exit 0 accepted, 2 refused by the parser;
    any other exit, or no answer in time, is unavailable. A state that is not fresh runs nothing."""
    if state.get("state") != "fresh":
        return unavailable(file, state)
    result = {"operation": "check:syntax", "file": file.replace("\\", "/"), "producer": PRODUCER,
              "execution": "completed", "syntax": None, "result": "notRun", "diagnostics": [], "exitCode": None,
              "executesProgram": False}
    source = (root / file).resolve()
    if not source.is_relative_to(root.resolve()) or not source.is_file():
        result.update(execution="unavailable", reason="the file is not a file inside the repository")
        return result
    argv = [WSL, "-d", DISTRO, "--exec", "env", f"LMX_SYNTAX_FILE={wsl_path(source)}", BINARY]
    try:
        done = runner(argv, capture_output=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        result.update(execution="unavailable", reason=f"the native check ran over {timeout:.0f} s")
        return result
    stdout, stderr = _text(done.stdout), _text(done.stderr)
    result["exitCode"] = done.returncode
    if done.returncode == 0:
        result.update(syntax="accepted", result="passed")
    elif done.returncode == 2:
        result.update(syntax="rejected", result="refused")
    else:
        result.update(execution="unavailable", reason=(stdout + stderr).strip()[-400:] or f"exit {done.returncode}")
    lines = [line for line in stdout.splitlines() if line.strip()]
    producers = [line[len(PRODUCER_LINE):] for line in lines if line.startswith(PRODUCER_LINE)]
    if producers:
        result["producer"] = producers[0]
    result["diagnostics"] = [parse_line(line) for line in lines if not line.startswith(PRODUCER_LINE)]
    return result


MANY_HEAD = re.compile(r"^### (\d+) (-?\d+)$")


def check_many(root: Path, files: list[Path], state: dict, runner=subprocess.run,
               timeout: float = MANY_TIMEOUT) -> dict:
    """Run the pinned checker on many files in one call into the VM: the exit code, the producer and the diagnostics of each,
    in the order of `files` (execution "completed", results), or why none ran (execution "unavailable", reason).

    `files` lie inside the repository and were written by the caller (the fences of a page, doc_examples.py). They are named
    in a list file beside them, so that a path with a space is one path, and syntax_many_wsl.sh runs the checker over the list
    after comparing the binary with the pinned SHA-256. A state that is not fresh runs nothing."""
    answer: dict = {"execution": "unavailable", "results": [], "reason": None}
    if state.get("state") != "fresh":
        answer["reason"] = f"{NATIVE_UNAVAILABLE} ({state['state']}): {state['reason']}"
        return answer
    if not files:
        answer["execution"] = "completed"
        return answer
    listing = files[0].parent / "files.txt"
    listing.write_text("".join(wsl_path(path) + "\n" for path in files), encoding="utf-8", newline="\n")
    argv = [WSL, "-d", DISTRO, "--exec", "sh", wsl_path(root / WSL_MANY_SCRIPT), wsl_path(listing),
            state["binarySha256"]]
    try:
        done = runner(argv, capture_output=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        answer["reason"] = f"the native check of {len(files)} files ran over {timeout:.0f} s"
        return answer
    stdout, stderr = _text(done.stdout), _text(done.stderr)
    if done.returncode != 0:
        answer["reason"] = (stderr.strip() or stdout.strip())[-400:] or f"exit {done.returncode}"
        return answer
    results, lines = [], None
    for line in stdout.split("\n"):
        head = MANY_HEAD.match(line)
        if head is not None:
            lines = []
            results.append({"number": int(head.group(1)), "exitCode": int(head.group(2)), "lines": lines})
        elif lines is not None and line.strip():
            lines.append(line.rstrip("\r"))
    if len(results) != len(files) or [row["number"] for row in results] != list(range(1, len(files) + 1)):
        answer["reason"] = (f"the native check answered for {len(results)} of {len(files)} files: "
                            + stdout.strip()[-300:])
        return answer
    for row in results:
        producers = [line[len(PRODUCER_LINE):] for line in row["lines"] if line.startswith(PRODUCER_LINE)]
        row["producer"] = producers[0] if producers else PRODUCER
        row["diagnostics"] = [parse_line(line) for line in row["lines"] if not line.startswith(PRODUCER_LINE)]
    answer.update(execution="completed", results=results)
    return answer


def write_request(root: Path, c_file: Path, closure: list[str], commit: str) -> dict:
    """Phase 1 (Windows): the translated C of the entry, the request for the WSL build, and the fields the pin will record."""
    translator = translator_hash(root)
    request_id = uuid.uuid4().hex
    directory = root / BUILD_DIR / REQUEST_DIR
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "output.c").write_bytes(c_file.read_bytes())
    env = {"request_id": request_id, "source_commit": commit, "binary": BINARY, "out_dir": BINARY.rsplit("/", 1)[0],
           "tcc": TCC, "tcc_sha256": TCC_SHA256, "tcc_libdir": TCC_LIBDIR, "libatomic": LIBATOMIC,
           "libatomic_sha256": LIBATOMIC_SHA256, "cflags": CFLAGS, "ldflags": LDFLAGS}
    (directory / "request.env").write_text("".join(f"{key}={value}\n" for key, value in env.items()),
                                           encoding="utf-8", newline="\n")
    inputs = input_paths(root)
    record = {"requestId": request_id, "entry": ENTRY, "entryName": ENTRY_NAME, "closure": closure, "inputs": inputs,
              "translator": translator, "fingerprint": fingerprint(root, closure, translator, inputs), "sourceCommit": commit,
              "created": time.strftime("%Y-%m-%dT%H:%M:%S")}
    (directory / "request.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n")
    return {"built": False, "phase": "request", "requestDirectory": str(directory), "requestId": request_id,
            "wslCommand": [WSL, "-d", DISTRO, "--exec", "sh", wsl_path(root / WSL_BUILD_SCRIPT), wsl_path(directory)],
            "next": "run wslCommand, then: python -m tools.lmx_dev rebuild-syntax --finish"}


def reached_files(run_dir: Path) -> list[str]:
    """The repository-relative files the translation reached (closure.reached.json, written beside closure.json by the
    bootstrap), mapped through the request's sourceMapping. Every reached name must be a source of the translation."""
    closure = json.loads((run_dir / "closure.json").read_text(encoding="utf-8"))
    reached = json.loads((run_dir / "closure.reached.json").read_text(encoding="utf-8"))
    bootstrap_request = json.loads((run_dir / "request.json").read_text(encoding="utf-8"))
    mapping = bootstrap_request["sourceMapping"]
    names = reached["sources"]
    if not set(names) <= {item["path"] for item in closure["sources"]}:
        raise RuntimeError("the reached files are not all sources of the translation")
    return sorted({mapping[name] for name in names})


def translated_files(run_dir: Path) -> list[str]:
    """The repository-relative files the translation read: the sources of its closure.json, mapped through the request's sourceMapping."""
    closure = json.loads((run_dir / "closure.json").read_text(encoding="utf-8"))
    mapping = json.loads((run_dir / "request.json").read_text(encoding="utf-8"))["sourceMapping"]
    return sorted(mapping[item["path"]] for item in closure["sources"])


def rebuild(runner) -> dict:
    """Phase 1: translate the entry with the bootstrap (it publishes the C and the closure of the entry) and write the request.
    The translation takes a slot of the machine like any source check (slots.py). The binary is one for the whole machine,
    so the lock of its build is one for the machine too: it lies in the directory of the slots, whatever root asks.
    Nothing is compiled on Windows."""
    from . import slots
    from .new_sources import run as bootstrap_run, settings
    from .runner import machine_lock

    root = runner.root
    config = settings(runner)
    markers = [Path(p) for p in config.get("busy_markers", [])]
    (root / BUILD_DIR).mkdir(parents=True, exist_ok=True)
    with machine_lock(slots.settings({})["directory"] / "syntax-build.lock.d", markers):
        translated = bootstrap_run(runner, "check:translate", ENTRY, Event(), "", ENTRY_NAME, None, False, None)
        if translated.get("result") != "passed":
            raise RuntimeError(f"the translation of the entry did not pass: {translated.get('result')}")
        run_dir = Path(translated["runDirectory"])
        if translated_files(run_dir) != input_paths(root):
            raise RuntimeError("the translation read other files than the bootstrap-check manifest lists: "
                               "fix the manifest, then rerun rebuild-syntax")
        return write_request(root, run_dir / "output.c", reached_files(run_dir), source_commit(root))


def finish(root: Path) -> dict:
    """Phase 3: write the pin from the WSL result, after checking that the result belongs to the request and that the sources
    and the translator are still the ones the request names."""
    directory = root / BUILD_DIR / REQUEST_DIR
    record = json.loads((directory / "request.json").read_text(encoding="utf-8"))
    result = {}
    for line in (directory / "result.txt").read_text(encoding="utf-8").splitlines():
        key, _, value = line.partition("=")
        result[key] = value
    if result.get("request_id") != record["requestId"]:
        raise RuntimeError("the WSL result belongs to another request: rerun rebuild-syntax")
    if result.get("compiler_sha256") != TCC_SHA256 or result.get("atomic_sha256") != LIBATOMIC_SHA256:
        raise RuntimeError("the WSL result names a compiler or libatomic other than the pinned ones")
    if not SHA256.match(result.get("binary_sha256", "")):
        raise RuntimeError("the WSL result has no SHA-256 of the binary")
    if translator_hash(root) != record["translator"]:
        raise RuntimeError("the bootstrap translator changed after the request: rerun rebuild-syntax")
    if input_paths(root) != sorted(record["inputs"]):
        raise RuntimeError("the input list changed after the request: rerun rebuild-syntax")
    if fingerprint(root, record["closure"], record["translator"], record["inputs"]) != record["fingerprint"]:
        raise RuntimeError("a file of the closure changed after the request: rerun rebuild-syntax")
    pin = {"format": PIN_FORMAT, "entry": ENTRY, "entryName": ENTRY_NAME, "producer": PRODUCER, "binary": BINARY,
           "binarySha256": result["binary_sha256"], "compiler": TCC, "compilerSha256": TCC_SHA256,
           "libatomic": LIBATOMIC, "libatomicSha256": LIBATOMIC_SHA256, "flags": {"cflags": CFLAGS, "ldflags": LDFLAGS},
           "sourceCommit": record["sourceCommit"], "runId": record["requestId"], "closure": record["closure"],
           "inputs": record["inputs"],
           "translator": record["translator"], "fingerprint": record["fingerprint"],
           "built": time.strftime("%Y-%m-%dT%H:%M:%S")}
    build = root / BUILD_DIR
    tmp = build / (PIN + ".tmp")
    tmp.write_text(json.dumps(pin, indent=2) + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, build / PIN)
    return {"built": True, "producer": PRODUCER, "binary": BINARY, "binarySha256": result["binary_sha256"],
            "pin": str(build / PIN), "closureFiles": len(record["closure"]), "runId": record["requestId"]}
