# tools/lmx_dev/door.py — the door of a running LMX program, held by the lmx-dev service.
#
# `Door.send(document)` gives one document to the standard input of the program this module started, and returns the program's
# answer. The form is in dev/k3-work/texts/door/README.md («The form of an answer») and SECOND-SLICE.md («At once, outside»):
# a document is one block at the first column, its first line is `<name>:`, and it ends with the line `end: <name>` at the first
# column. The answer is a block of the same name (`<name>:` with `value` or `refused`); a text the reader refused is answered under
# `document:`. The program's own printing goes to the same output: the answer block is taken as the answer, and every other line
# comes back apart as `output`. Answers are matched by name, never by their order alone.
#
# One document may have more than one answer under its name: the first comes back now, the later ones are kept and come back on
# the next call as `held`. A document that waits is answered by the program itself when it ends (`refused`, «the program has
# ended»): the stdout is read to its end before the exit code is reported.
#
# One program at a time, started from a product folder inside the repository's build/ or dev/k3-work/<agent>/ (nothing else), with
# no shell; its arguments are passed through as they are (`door.answered()` is the launch text of a program with turns). Nothing is sent to a
# program this module did not start. A document is not sent while the answer to the previous one is still missing: it would be
# taken for the wrong document. A stop kills the child by its own pid.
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


def _block(lines: list[str], first: int, last: int, name: str) -> dict:
    answer = lines[first:last + 1]
    refused = name == REFUSED or any(line.strip().startswith("refused") for line in answer)
    return {"name": name, "lines": answer, "refused": refused}


class Door:
    """One program at a time, and the documents sent to it."""

    def __init__(self, repo: Path = REPO):
        self.repo = Path(repo).resolve()
        self._pipe: _Pipe | None = None
        self._request = threading.Lock()   # one document at a time
        self._scan = 0                     # the first line not yet classified
        self._held: list[dict] = []        # later answers, shown by the next call
        self._output: list[str] = []       # the program's own lines, shown by the next call
        self._waiting: str | None = None   # the name of the document whose answer has not come yet
        self._names_seen: set[str] = set()  # the names of the documents sent in this run
        self._reused_now = False           # whether the document of the current call has a name used before in this run
        atexit.register(self._stop_at_exit)

    def _folder(self, product_dir: str | Path) -> Path:
        folder = Path(product_dir).resolve()
        if not any(_inside(folder, self.repo / root) for root in ALLOWED_FOLDERS):
            raise DoorError("the product folder is not inside build/ or dev/k3-work/<agent>/ of the repository: %s" % folder)
        if not folder.is_dir():
            raise DoorError("no product folder: %s" % folder)
        return folder

    def start(self, product_dir: str | Path, args: tuple[str, ...] | list[str] = (),
              command: list[str] | None = None) -> dict:
        """Start the program of a product folder (its lmx, or lmx.exe on Windows) with `args` after it. `command` replaces the
        program for the tests only; the arguments still follow it."""
        with self._request:
            if self._pipe is not None and self._pipe.proc.poll() is None:
                raise DoorError("a program is already running (pid %d): stop it first" % self._pipe.proc.pid)
            if self._pipe is not None:
                _close(self._pipe)                 # the program before it has ended: its pipes are closed
                self._pipe = None
            folder = self._folder(product_dir)
            if any(not isinstance(arg, str) for arg in args):
                raise DoorError("the program's arguments are text")
            if command is None:
                exe = folder / ("lmx.exe" if sys.platform == "win32" else "lmx")
                if not exe.is_file():
                    raise DoorError("no program %s in %s" % (exe.name, folder))
                command = [str(exe)]
            argv = list(command) + list(args)
            proc = subprocess.Popen(argv, cwd=str(folder), stdin=subprocess.PIPE,
                                    stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            pipe = _Pipe(proc)
            self._pipe = pipe
            self._scan, self._held, self._output, self._waiting = 0, [], [], None
            self._names_seen = set()
            for which in ("lines", "errors"):
                thread = threading.Thread(target=_read, args=(pipe, which), daemon=True)
                pipe.threads.append(thread)
                thread.start()
            return {"status": "started", "pid": proc.pid, "folder": str(folder), "args": list(args)}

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
            shown, self._held = self._held, []
            late = None
            deadline = time.monotonic() + timeout
            if self._waiting is not None:
                kind, block = self._await(pipe, self._waiting, deadline)
                if kind == "timeout":
                    return self._report(pipe, "no_answer_yet", shown, pending=self._waiting)
                if kind == "answered":
                    late = block
                self._waiting = None
            with pipe.cond:
                ended = pipe.eof
            if ended:
                return self._report(pipe, "ended", shown, late=late)
            text = _as_document(document)
            name = _name_of(text)
            if name is not None:
                # a late answer of an earlier document of the same name would match this one by name: the answer says so
                self._reused_now = name in self._names_seen
                self._names_seen.add(name)
            try:
                pipe.proc.stdin.write(text.encode("utf-8"))
                pipe.proc.stdin.flush()
            except OSError:
                return self._report(pipe, "ended", shown, late=late)
            self._waiting = name or REFUSED
            kind, block = self._await(pipe, name, time.monotonic() + timeout)
            if kind == "answered":
                self._waiting = None
                return self._report(pipe, "answered", shown, late=late, answer=block, name=name)
            if kind == "timeout":
                return self._report(pipe, "no_answer_yet", shown, late=late, name=name)
            self._waiting = None
            return self._report(pipe, "ended", shown, late=late, name=name)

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
            self._waiting = None
            return {"status": "stopped", "pid": proc.pid, "exit_code": code}

    def _take(self, pipe: _Pipe, expected: set[str]) -> dict | None:
        """Classify the lines from the cursor on (under pipe.cond). The first complete block named in `expected` is returned, and
        the cursor stops after it; the other complete blocks are kept as later answers, the other lines are the program's output."""
        lines = pipe.lines
        k = self._scan
        while k < len(lines):
            found = BLOCK_START.match(lines[k])
            if found:
                name = found.group(1)
                end = _end_index(lines, k + 1, name)
                if end is None:
                    break                              # an unfinished block: the rest waits for its end
                block = _block(lines, k, end, name)
                k = end + 1
                if expected and name in expected:
                    self._scan = k
                    return block
                self._held.append(block)
                continue
            self._output.append(lines[k])
            k += 1
        self._scan = k
        return None

    def _await(self, pipe: _Pipe, name: str | None, deadline: float) -> tuple[str, dict | None]:
        """The first answer of `name` (or `document`, where the reader refused the text): ("answered", block), ("eof", None) when the
        program has ended without it, or ("timeout", None)."""
        expected = {name, REFUSED} if name else {REFUSED}
        with pipe.cond:
            while True:
                block = self._take(pipe, expected)
                if block is not None:
                    return "answered", block
                if pipe.eof:
                    return "eof", None
                left = deadline - time.monotonic()
                if left <= 0:
                    return "timeout", None
                pipe.cond.wait(left)

    def _report(self, pipe: _Pipe, status: str, shown: list[dict], late: dict | None = None, answer: dict | None = None,
                name: str | None = None, pending: str | None = None) -> dict:
        with pipe.cond:
            self._take(pipe, set())                    # what is complete now is kept for the next call
            output, self._output = self._output, []
        result: dict = {"status": status, "name": name, "output": output, "held": shown}
        if name is not None:
            result["name_reused"] = self._reused_now
        if answer is not None:
            result.update(answer_name=answer["name"], refused=answer["refused"], answer=answer["lines"])
        if late is not None:
            result["late"] = late
        if pending is not None:
            result["pending"] = pending
            result["note"] = "the answer to the previous document has not come yet; nothing was sent"
        with pipe.cond:
            ended = pipe.eof
        if status == "ended" or ended:
            try:
                code = pipe.proc.wait(timeout=5)      # the stdout has been read to its end: the exit code is final
            except subprocess.TimeoutExpired:
                code = None
            if code is not None:
                _close(pipe)
            result["exit_code"] = code
            if status != "ended":
                result["ended"] = True
            else:
                result["errors"] = pipe.errors[-10:]
        return result

    def _stop_at_exit(self) -> None:
        pipe = self._pipe
        if pipe is not None and pipe.proc.poll() is None:
            pipe.proc.kill()
            try:
                pipe.proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                return
            _close(pipe)
