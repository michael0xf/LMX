"""The native syntax check of every LMX source of the repository by the kernel-3 parser.

check:syntax for any .lm2, .lm3 or .lmx file of the repository, wherever it lies, is answered by SyntaxCheck\\run
(lmx-dev/kernel-3/tests/syntax_check.lm2), a native program built on WSL by the pinned TinyCC 0.9.27 with the flags of the
kernel natives (REPORT-T-20261211, lines 64-74; AGENT_RULES, #tinycc-only). The binary sits at a fixed path of the system it
runs on: under Windows the WSL VM, else this machine (host.py says how it is started and how a path is written for it). The
launch values are the files, one or many. One start reads each with the kernel's parser alone, in an arena of its own, and answers
a line `### <number> <code>` (0 accepted, 2 refused with `line:column: message` under it, 1 cannot be checked). The LMX fences of
Markdown documents go through the same checker, a whole page of them in one start (doc_examples.py, check_many).

The JavaScript parser of lmx-dev/js-parser is the site's highlighter and answers nothing here.

The binary is made by the kernel's own tool (the seed of the checkout, seed/linux, compiled; else /home/mtk/k3-tool), not by the
Python bootstrap, and reads the text of its graph beside it (<binary>.lmx). The route is trusted only while its pin matches. The
pin (build/lmx_dev/syntax_check_kernel3.pin.json) records the SHA-256 of the binary and of its text, of the tool, of the compiler
and of libatomic, the source commit, and the fingerprint of the inputs: every file of lmx-dev/kernel-3/kernel and
tests/syntax_check.lm2, with the seed where there is one. Where the pin is missing or does not match, the service builds the
checker again itself (ensure: one build at a time, under its own lock; about ten seconds); only where that build fails does
check:syntax answer "native route unavailable" with the reason. No other route answers in its place.

`python -m tools.lmx_dev rebuild-syntax` does the same build by hand: the request, the WSL phase (syntax_build_wsl.sh: the tool
translates, the pinned TinyCC builds), the pin.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import time
import uuid
from dataclasses import dataclass
from pathlib import Path, PurePosixPath

from . import host

ENTRY = "lmx-dev/kernel-3/tests/syntax_check.lm2"
ENTRY_NAME = "SyntaxCheck\\run"
PRODUCER = "kernel-3 parser (native)"
# the first line of the native answer names the producer that decided it (kernel-3 reader)
PRODUCER_LINE = "producer: "
NATIVE_UNAVAILABLE = "native route unavailable"
BUILD_DIR = "build/lmx_dev"
REQUEST_DIR = "syntax-build"
PIN = "syntax_check_kernel3.pin.json"
PIN_FORMAT = "lmx-syntax-pin-4"
# The translation's inputs: every source of the kernel and the checker's program.
KERNEL_DIR = "lmx-dev/kernel-3/kernel"
# The tool that translates them: the checkout's seed where it is there, else the shared tool of the VM.
SEED_DIR = "seed/linux"
TOOL = host.toolchain()["tool"]
WSL_BUILD_SCRIPT = "tools/lmx_dev/syntax_build_wsl.sh"
WSL_MANY_SCRIPT = "tools/lmx_dev/syntax_many_wsl.sh"
ROUTE_SUFFIXES = (".lm2", ".lm3", ".lmx")
DIAGNOSTIC = re.compile(r"^(\d+):(\d+): (.*)$")
SHA256 = re.compile(r"^[0-9a-f]{64}$")
MANY_TIMEOUT = 600.0

# The system the checker is built and run on (host.py): the WSL VM under Windows, else this machine, with its TinyCC and the
# flags of the kernel natives (REPORT-T-20261211, lines 64-74).
WSL = host.WSL
DISTRO = host.DISTRO
_TOOLCHAIN = host.toolchain()
TCC = _TOOLCHAIN["tcc"]
TCC_SHA256 = _TOOLCHAIN["tcc_sha256"]
TCC_LIBDIR = _TOOLCHAIN["tcc_libdir"]
LIBATOMIC = _TOOLCHAIN["libatomic"]
LIBATOMIC_SHA256 = _TOOLCHAIN["libatomic_sha256"]
# The generated C takes the libatomic generic ABI; the kernel natives set both flags.
CFLAGS = "-DLMX_USE_PTHREAD_TLS=1 -DLMX_USE_LIBATOMIC=1"
LDFLAGS = "-pthread"
BINARY = _TOOLCHAIN["binary"]

# The binary's SHA-256 is read in the VM once per pin (one sha256sum through wsl.exe), then kept for the process.
_VERIFIED: dict[str, bool] = {}


@dataclass(frozen=True)
class Product:
    """A native program of the kernel's test folder that the service builds and trusts by a pin: the checker of syntax, and the
    producer of the catalogue's rows (catalogue.py). `program` is the one root line that starts it."""
    entry: str
    entry_name: str
    program: str
    producer: str
    binary: str
    pin: str
    requests: str
    lock: str


def checker() -> Product:
    """The syntax checker, by the constants of this module as they are now."""
    return Product(ENTRY, ENTRY_NAME, "", PRODUCER, BINARY, PIN, REQUEST_DIR, "syntax-build.lock.d")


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


def seed_of(root: Path) -> Path | None:
    """The checkout's seed (the C of the tool, with the text of its graph where the tool still reads one), where it is there."""
    seed = root / SEED_DIR
    return seed if (seed / "lmx.c").is_file() else None


def translator_hash(root: Path) -> str:
    """What translates the checker: the digest of the checkout's seed, or the name of the shared tool where there is none (the
    build records the shared tool's own SHA-256; a change of it alone leaves the pin fresh)."""
    seed = seed_of(root)
    if seed is None:
        return "k3-tool"
    text = seed / "lmx.lmx"
    return hashlib.sha256((_sha(seed / "lmx.c") + (_sha(text) if text.is_file() else "")).encode("ascii")).hexdigest()


def input_paths(root: Path, entry: str = ENTRY) -> list[str]:
    """The repository-relative source files of the translation: every .lm2 of the kernel's folder, its component folders with it, and
    the program (the checker's, unless another is named).
    Sorted. A missing folder or program is an error, not an empty list."""
    kernel = root / KERNEL_DIR
    if not kernel.is_dir() or not (root / entry).is_file():
        raise ValueError(f"the sources of the checker are not there: {KERNEL_DIR}, {entry}")
    return sorted([path.relative_to(root).as_posix() for path in kernel.rglob("*.lm2")] + [entry])


def fingerprint(root: Path, inputs: list[str], translator: str) -> str:
    """One digest over the inputs (repository-relative paths, raw bytes) and what translates them."""
    digest = hashlib.sha256()
    for rel in sorted(inputs):
        digest.update(rel.encode("utf-8") + b"\n")
        digest.update(bytes.fromhex(_sha(root / rel)))
    digest.update(b"translator " + translator.encode("ascii"))
    return digest.hexdigest()


wsl_path = host.wsl_path


def source_commit(root: Path) -> str:
    done = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True, check=True)
    return done.stdout.strip()


def _unavailable(state: str, reason: str) -> dict:
    return {"state": state, "producer": NATIVE_UNAVAILABLE, "reason": reason}


def _binary_matches(pin: dict, runner, binary: str | None = None) -> bool:
    binary = binary or BINARY
    expected = (binary, pin.get("binarySha256", ""), pin.get("textSha256", ""))
    if expected not in _VERIFIED:
        try:
            done = runner(host.sha256_command(binary, binary + ".lmx"), capture_output=True, text=True, timeout=60, check=False)
        except OSError:
            return False  # this machine has not what starts it: nothing is verified, and the build says why
        found = [line.split()[0] for line in _text(done.stdout).splitlines() if line.split()] if done.returncode == 0 else []
        _VERIFIED[expected] = found == list(expected[1:])
    return _VERIFIED[expected]


def status(root: Path, runner=subprocess.run, product: Product | None = None) -> dict:
    """The state of the native route: fresh, stale or missing.

    The promise of a fresh pin: no input of the translation (a file of the kernel or the checker's program: added, removed,
    renamed or changed) and no seed changed since the build, and the binary and its text in the VM are the pinned ones. The
    checker reads text exactly as the sources say.
    """
    product = product or checker()
    pin_path = root / BUILD_DIR / product.pin
    if not pin_path.is_file():
        return _unavailable("missing", "no pin: the checker has not been built")
    try:
        pin = json.loads(pin_path.read_text(encoding="utf-8"))
        if pin.get("format") != PIN_FORMAT:
            return _unavailable("stale", "the pin is of an older format")
        try:
            inputs = input_paths(root, product.entry)
        except ValueError as error:
            return _unavailable("stale", str(error))
        if inputs != sorted(pin["inputs"]):
            return _unavailable("stale", "the input list changed: a source was added, removed or renamed")
        current = fingerprint(root, inputs, translator_hash(root))
    except (OSError, KeyError, ValueError):
        return _unavailable("stale", "the pin or an input cannot be read")
    if current != pin.get("fingerprint"):
        return _unavailable("stale", "a source or the seed changed after the build")
    if not _binary_matches(pin, runner, product.binary):
        return _unavailable("stale", "the binary or its text in the VM does not have the SHA-256 of the pin")
    return {"state": "fresh", "producer": product.producer, "binary": product.binary, "binarySha256": pin["binarySha256"],
            "sourceCommit": pin.get("sourceCommit"), "builtAt": pin.get("built"), "runId": pin.get("runId")}


def ensure(root: Path, runner=subprocess.run, product: Product | None = None) -> dict:
    """The fresh state, building the checker where the pin is missing or stale. Where the build fails, the state it was in,
    with the reason."""
    state = status(root, runner, product)
    if state["state"] == "fresh":
        return state
    try:
        rebuild(root, runner, product=product)
    except Exception as error:  # a failed build is an answer, not a crash of the check
        return _unavailable(state["state"], f"{state['reason']}; the checker could not be built: {str(error)[-400:]}")
    return status(root, runner, product)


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
                   and fingerprint(root, inputs, pin.get("translator") or "") == pin.get("fingerprint"))
    except (OSError, KeyError, TypeError, ValueError):
        return {"pin": "unreadable"}
    return {"pin": "present", "filesMatch": matched, "binarySha256": pin.get("binarySha256"),
            "sourceCommit": pin.get("sourceCommit"), "built": pin.get("built")}


def route(root: Path, operation: str, file: str | None, runner=subprocess.run) -> dict | None:
    """The native state of a check:syntax request, or None where the native route does not apply."""
    if operation != "check:syntax" or not file or not applies(file):
        return None
    return ensure(root, runner)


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


MANY_HEAD = re.compile(r"^### (\d+) (-?\d+)$")
NOT_WRITTEN_CODE = 3
NOT_WRITTEN = "the kernel's Reader does not write this form yet"


def check(root: Path, file: str, state: dict, runner=subprocess.run, timeout: float = 300.0) -> dict:
    """Run the pinned checker on one file through wsl.exe --exec: the file's path in the VM is its one launch value. It answers a
    line `### 1 <code>` and what the check says: 0 accepted, 2 refused by the parser, 3 a form the Reader does not write yet, which
    is unavailable with its place and never a refusal; any other code, no such line, an exit of the program other than 0, or no
    answer in time, is unavailable. A state that is not fresh runs nothing."""
    if state.get("state") != "fresh":
        return unavailable(file, state)
    result = {"operation": "check:syntax", "file": file.replace("\\", "/"), "producer": PRODUCER,
              "execution": "completed", "syntax": None, "result": "notRun", "diagnostics": [], "exitCode": None,
              "executesProgram": False}
    source = (root / file).resolve()
    if not source.is_relative_to(root.resolve()) or not source.is_file():
        result.update(execution="unavailable", reason="the file is not a file inside the repository")
        return result
    argv = host.command(BINARY, host.path(source))
    try:
        done = runner(argv, capture_output=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        result.update(execution="unavailable", reason=f"the native check ran over {timeout:.0f} s")
        return result
    except OSError as error:
        result.update(execution="unavailable", reason=f"the native check cannot be started: {error}")
        return result
    stdout, stderr = _text(done.stdout), _text(done.stderr)
    lines = [line.rstrip("\r") for line in stdout.splitlines() if line.strip()]
    head = MANY_HEAD.match(lines[0]) if lines else None
    code = int(head.group(2)) if head is not None and done.returncode == 0 else None
    result["exitCode"] = code if code is not None else done.returncode
    if code == 0:
        result.update(syntax="accepted", result="passed")
    elif code == 2:
        result.update(syntax="rejected", result="refused")
    elif code == NOT_WRITTEN_CODE:
        result.update(execution="unavailable", reason=NOT_WRITTEN)
    else:
        result.update(execution="unavailable", reason=(stdout + stderr).strip()[-400:] or f"exit {done.returncode}")
    lines = lines[1:] if head is not None else lines
    producers = [line[len(PRODUCER_LINE):] for line in lines if line.startswith(PRODUCER_LINE)]
    if producers:
        result["producer"] = producers[0]
    result["diagnostics"] = [parse_line(line) for line in lines if not line.startswith(PRODUCER_LINE)]
    return result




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
    listing.write_text("".join(host.path(path) + "\n" for path in files), encoding="utf-8", newline="\n")
    argv = host.command("sh", host.path(root / WSL_MANY_SCRIPT), host.path(listing), state["binarySha256"])
    if not host.windows():
        argv.append(BINARY)  # in the VM the script knows it; elsewhere it is this machine's place
    try:
        done = runner(argv, capture_output=True, timeout=timeout, check=False)
    except subprocess.TimeoutExpired:
        answer["reason"] = f"the native check of {len(files)} files ran over {timeout:.0f} s"
        return answer
    except OSError as error:
        answer["reason"] = f"the native check cannot be started: {error}"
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


def write_request(root: Path, commit: str, product: Product | None = None) -> dict:
    """Phase 1 (Windows): the request for the WSL build, and the fields the pin will record."""
    product = product or checker()
    translator = translator_hash(root)
    request_id = uuid.uuid4().hex
    directory = root / BUILD_DIR / product.requests
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "result.txt").unlink(missing_ok=True)
    seed = seed_of(root)
    env = {"request_id": request_id, "source_commit": commit, "binary": product.binary,
           "sources": host.path(root / "lmx-dev/kernel-3"), "seed": host.path(seed) if seed else "", "tool": TOOL,
           "tcc": TCC, "tcc_sha256": TCC_SHA256, "tcc_libdir": TCC_LIBDIR, "libatomic": LIBATOMIC,
           "libatomic_sha256": LIBATOMIC_SHA256, "cflags": CFLAGS, "ldflags": LDFLAGS}
    if product.program:  # the checker's request stays as it was: the script knows its program
        env.update(entry_file=product.entry.rsplit("/", 1)[1], program=product.program)
    (directory / "request.env").write_text("".join(f"{key}={value}\n" for key, value in env.items()),
                                           encoding="utf-8", newline="\n")
    inputs = input_paths(root, product.entry)
    record = {"requestId": request_id, "entry": product.entry, "entryName": product.entry_name, "inputs": inputs,
              "translator": translator, "fingerprint": fingerprint(root, inputs, translator), "sourceCommit": commit,
              "created": time.strftime("%Y-%m-%dT%H:%M:%S")}
    (directory / "request.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8", newline="\n")
    return {"built": False, "phase": "request", "requestDirectory": str(directory), "requestId": request_id,
            "wslCommand": host.command("sh", host.path(root / WSL_BUILD_SCRIPT), host.path(directory))}


def rebuild(root: Path, runner=subprocess.run, markers: list[Path] | None = None, product: Product | None = None) -> dict:
    """The whole build: the request, the WSL phase, the pin. The binary is one for the whole machine, so the lock of its build
    is one for the machine too: it lies in the directory of the slots, whatever root asks. A builder that finds the pin fresh
    when it has the lock builds nothing. Nothing is compiled on Windows."""
    from . import slots
    from .runner import machine_lock

    product = product or checker()
    (root / BUILD_DIR).mkdir(parents=True, exist_ok=True)
    with machine_lock(slots.settings({})["directory"] / product.lock, markers or [], wait=600.0):
        if status(root, runner, product)["state"] == "fresh":
            return {"built": False, "phase": "fresh already"}
        request = write_request(root, source_commit(root), product)
        done = runner(request["wslCommand"], capture_output=True, timeout=900, check=False)
        if done.returncode != 0:
            raise RuntimeError((_text(done.stderr).strip() or _text(done.stdout).strip())[-600:] or f"exit {done.returncode}")
        _VERIFIED.clear()
        return finish(root, product)


def finish(root: Path, product: Product | None = None) -> dict:
    """Phase 3: write the pin from the WSL result, after checking that the result belongs to the request and that the sources
    and the translator are still the ones the request names."""
    product = product or checker()
    directory = root / BUILD_DIR / product.requests
    record = json.loads((directory / "request.json").read_text(encoding="utf-8"))
    result = {}
    for line in (directory / "result.txt").read_bytes().decode("utf-8").replace("\r\n", "\n").split("\n"):
        key, _, value = line.partition("=")
        result[key] = value
    if result.get("request_id") != record["requestId"]:
        raise RuntimeError("the WSL result belongs to another request: rerun rebuild-syntax")
    if result.get("compiler_sha256") != TCC_SHA256 or result.get("atomic_sha256") != LIBATOMIC_SHA256:
        raise RuntimeError("the WSL result names a compiler or libatomic other than the pinned ones")
    for key in ("binary_sha256", "text_sha256", "tool_sha256"):
        if not SHA256.match(result.get(key, "")):
            raise RuntimeError(f"the WSL result has no {key}")
    if translator_hash(root) != record["translator"]:
        raise RuntimeError("the seed changed after the request: rerun rebuild-syntax")
    if input_paths(root, product.entry) != sorted(record["inputs"]):
        raise RuntimeError("the input list changed after the request: rerun rebuild-syntax")
    if fingerprint(root, record["inputs"], record["translator"]) != record["fingerprint"]:
        raise RuntimeError("a source changed after the request: rerun rebuild-syntax")
    pin = {"format": PIN_FORMAT, "entry": product.entry, "entryName": product.entry_name, "producer": product.producer,
           "binary": product.binary,
           "binarySha256": result["binary_sha256"], "textSha256": result["text_sha256"], "toolSha256": result["tool_sha256"],
           "compiler": TCC, "compilerSha256": TCC_SHA256,
           "libatomic": LIBATOMIC, "libatomicSha256": LIBATOMIC_SHA256, "flags": {"cflags": CFLAGS, "ldflags": LDFLAGS},
           "sourceCommit": record["sourceCommit"], "runId": record["requestId"], "inputs": record["inputs"],
           "translator": record["translator"], "fingerprint": record["fingerprint"],
           "built": time.strftime("%Y-%m-%dT%H:%M:%S")}
    build = root / BUILD_DIR
    tmp = build / (product.pin + ".tmp")
    tmp.write_text(json.dumps(pin, indent=2) + "\n", encoding="utf-8", newline="\n")
    os.replace(tmp, build / product.pin)
    return {"built": True, "producer": product.producer, "binary": product.binary, "binarySha256": result["binary_sha256"],
            "pin": str(build / product.pin), "inputFiles": len(record["inputs"]), "runId": record["requestId"]}
