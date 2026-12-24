# tools/lmx_dev/door.py — the door of a running LMX program, held by the lmx-dev service.
#
# `Door.send(document)` gives one document to the standard input of the program this module started, and returns the program's
# answer. The form is in dev/k3-work/texts/door/README.md («The form of an answer») and SECOND-SLICE.md («At once, outside»):
# a document is one block at the first column, its first line is `<name>:`, and it ends with the line `end: <name>` at the first
# column. The answer is a block of the same name (`<name>:` with `value` or `refused`); a text the reader refused is answered under
# `document:`. The program's own printing goes to the same output: only the answer block is the answer, and every other line comes
# back apart as `output`. Answers are matched by name, never by their order alone.
#
# One program at a time, started from a product folder inside the repository's build/ or dev/k3-work/<agent>/ (nothing else), with
# no shell. Nothing is sent to a program this module did not start. A document is not sent while the answer to the previous one is
# still missing: it would be taken for the wrong document. A stop kills the child by its own pid.
from __future__ import annotations

import atexit
import re
import subprocess
import sys
import threading
import time
from pathlib import Path

BLOCK_START = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):[ \t]*$")
BLOCK_END = re.compile(r"^end: ([A-Za-z_][A-Za-z0-9_]*)[ \t]*$")
REFUSED = "document"
ALLOWED_FOLDERS = ("build", "dev/k3-work")
REPO = Path(__file__).resolve().parents[2]


class DoorError(Exception):
    """A request the door does not carry out; the message says why."""


class _Pipe:
    """The program this module started, and what its output has given so far."""

    def __init__(self, proc: subprocess.Popen):
        self.proc = proc
        self.lines: list[str] = []
        self.errors: list[str] = []
        self.eof = False
        self.cond = threading.Condition()
        self.threads: list[threading.Thread] = []


def _close(pipe: _Pipe) -> None:
    """After the program has ended: its readers finish at the end of its output, then its pipes are closed."""
    for thread in pipe.threads:
        thread.join(timeout=2)
    for stream in (pipe.proc.stdin, pipe.proc.stdout, pipe.proc.stderr):
        try:
            if stream is not None:
                stream.close()
        except OSError:
            pass


def _read(pipe: _Pipe, which: str) -> None:
    stream = pipe.proc.stdout if which == "lines" else pipe.proc.stderr
    for raw in iter(stream.readline, b""):
        text = raw.decode("utf-8", "replace").rstrip("\r\n")
        with pipe.cond:
            if which == "lines":
                pipe.lines.append(text)
            else:
                pipe.errors.append(text)
                del pipe.errors[:-200]
            pipe.cond.notify_all()
    with pipe.cond:
        if which == "lines":
            pipe.eof = True
        pipe.cond.notify_all()


def _inside(path: Path, root: Path) -> bool:
    try:
        path.relative_to(root)
        return True
    except ValueError:
        return False


def _as_document(document: str) -> str:
    if not isinstance(document, str) or not document.strip():
        raise DoorError("the document is empty")
    text = document.replace("\r\n", "\n")
    return text if text.endswith("\n") else text + "\n"


def _name_of(text: str) -> str | None:
    """The name of the document's block, or None where its first line begins no block (the reader refuses that text)."""
    for line in text.split("\n"):
        if line.strip() and not line.startswith("#"):
            found = BLOCK_START.match(line)
            return found.group(1) if found else None
    return None


def _end_index(lines: list[str], start: int, name: str) -> int | None:
    for k in range(start, len(lines)):
        found = BLOCK_END.match(lines[k])
        if found and found.group(1) == name:
            return k
    return None


def _split(lines: list[str], start: int, expected: set[str]) -> tuple[list[tuple[int, int, str]], list[str]]:
    """The complete blocks from `start`, and the other lines (the program's own printing). An unfinished expected block is
    neither: it is still being written, and the caller waits for it."""
    blocks: list[tuple[int, int, str]] = []
    output: list[str] = []
    k = start
    while k < len(lines):
        found = BLOCK_START.match(lines[k])
        if found:
            end = _end_index(lines, k + 1, found.group(1))
            if end is not None:
                blocks.append((k, end, found.group(1)))
                k = end + 1
                continue
            if found.group(1) in expected:
                break
        output.append(lines[k])
        k += 1
    return blocks, output


class Door:
    """One program at a time, and the documents sent to it."""

    def __init__(self, repo: Path = REPO):
        self.repo = Path(repo).resolve()
        self._pipe: _Pipe | None = None
        self._pending: tuple[str | None, int] | None = None   # the name of an unanswered document, and where its answer starts
        self._request = threading.Lock()                      # one document at a time
        atexit.register(self._stop_at_exit)

    def _folder(self, product_dir: str | Path) -> Path:
        folder = Path(product_dir).resolve()
        if not any(_inside(folder, self.repo / root) for root in ALLOWED_FOLDERS):
            raise DoorError("the product folder is not inside build/ or dev/k3-work/<agent>/ of the repository: %s" % folder)
        if not folder.is_dir():
            raise DoorError("no product folder: %s" % folder)
        return folder

    def start(self, product_dir: str | Path, command: list[str] | None = None) -> dict:
        """Start the program of a product folder: its lmx (lmx.exe on Windows). `command` replaces it for the tests only."""
        with self._request:
            if self._pipe is not None and self._pipe.proc.poll() is None:
                raise DoorError("a program is already running (pid %d): stop it first" % self._pipe.proc.pid)
            if self._pipe is not None:
                _close(self._pipe)                 # the program before it has ended: its pipes are closed
                self._pipe = None
            folder = self._folder(product_dir)
            if command is None:
                exe = folder / ("lmx.exe" if sys.platform == "win32" else "lmx")
                if not exe.is_file():
                    raise DoorError("no program %s in %s" % (exe.name, folder))
                command = [str(exe)]
            proc = subprocess.Popen(list(command), cwd=str(folder), stdin=subprocess.PIPE,
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            pipe = _Pipe(proc)
            self._pipe = pipe
            self._pending = None
            for which in ("lines", "errors"):
                thread = threading.Thread(target=_read, args=(pipe, which), daemon=True)
                pipe.threads.append(thread)
                thread.start()
            return {"status": "started", "pid": proc.pid, "folder": str(folder)}

    def status(self) -> dict:
        pipe = self._pipe
        if pipe is None:
            return {"status": "not_running"}
        code = pipe.proc.poll()
        return {"status": "running" if code is None else "ended", "pid": pipe.proc.pid, "exit_code": code}

    def send(self, document: str, timeout: float = 10.0) -> dict:
        """Give one document to the program and wait `timeout` seconds for its answer, matched by the document's name."""
        with self._request:
            pipe = self._pipe
            if pipe is None:
                raise DoorError("no program is running: start one first")
            late = None
            if self._pending is not None:
                pending_name, pending_start = self._pending
                late = self._wait(pipe, pending_start, pending_name, time.monotonic() + timeout)
                if late["status"] == "no_answer_yet":
                    late["pending"] = pending_name
                    late["note"] = "the answer to the previous document has not come yet; nothing was sent"
                    return late
                self._pending = None
                late.pop("status")
            text = _as_document(document)
            name = _name_of(text)
            with pipe.cond:
                start = len(pipe.lines)
                eof = pipe.eof
            if eof:
                return self._ended(pipe)
            try:
                pipe.proc.stdin.write(text.encode("utf-8"))
                pipe.proc.stdin.flush()
            except OSError:
                return self._ended(pipe)
            result = self._wait(pipe, start, name, time.monotonic() + timeout)
            if result["status"] == "no_answer_yet":
                self._pending = (name, start)
            if late is not None:
                result["late"] = late
            return result

    def stop(self, timeout: float = 5.0) -> dict:
        """Kill the program this module started, by its own pid, and report its exit."""
        with self._request:
            pipe = self._pipe
            if pipe is None:
                return {"status": "not_running"}
            proc = pipe.proc
            if proc.poll() is None:
                proc.kill()
            try:
                code = proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                return {"status": "still_running", "pid": proc.pid}
            _close(pipe)
            self._pipe = None
            self._pending = None
            return {"status": "stopped", "pid": proc.pid, "exit_code": code}

    def _wait(self, pipe: _Pipe, start: int, name: str | None, deadline: float) -> dict:
        expected = {name, REFUSED} if name else {REFUSED}
        with pipe.cond:
            while True:
                lines = list(pipe.lines)
                blocks, output = _split(lines, start, expected)
                mine = [b for b in blocks if b[2] in expected]
                if mine or pipe.eof:
                    break
                left = deadline - time.monotonic()
                if left <= 0:
                    break
                pipe.cond.wait(left)
        if mine:
            first, last, answer_name = mine[0]
            others = [{"name": b[2], "lines": lines[b[0]:b[1] + 1]} for b in blocks if b is not mine[0]]
            answer = lines[first:last + 1]
            refused = answer_name == REFUSED or any(line.strip().startswith("refused") for line in answer)
            return {"status": "answered", "name": name, "answer_name": answer_name, "refused": refused,
                    "answer": answer, "output": output, "other_answers": others}
        if pipe.eof:
            return self._ended(pipe, output)
        return {"status": "no_answer_yet", "name": name, "output": output}

    def _ended(self, pipe: _Pipe, output: list[str] | None = None) -> dict:
        try:
            code = pipe.proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            code = None
        if code is not None:
            _close(pipe)
        return {"status": "ended", "exit_code": code, "output": output or [], "errors": pipe.errors[-10:]}

    def _stop_at_exit(self) -> None:
        pipe = self._pipe
        if pipe is not None and pipe.proc.poll() is None:
            pipe.proc.kill()
            try:
                pipe.proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                return
            _close(pipe)
