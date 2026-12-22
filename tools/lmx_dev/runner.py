"""The same serial, receipt-producing runner serves CLI and MCP."""
from __future__ import annotations

import hashlib
import json
import os
import time
import uuid
from contextlib import contextmanager
from pathlib import Path
from threading import Event

from .lock_owner import describe, holder_report, reclaim, release


def sha(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # Windows readers (including an MCP client inspecting receipts) may briefly
    # hold the destination without FILE_SHARE_DELETE. Keep the replacement atomic.
    for attempt in range(20):
        try:
            temp.replace(path)
            break
        except PermissionError:
            if os.name != "nt" or attempt == 19:
                raise
            time.sleep(.05)


def snapshot(paths: list[Path]) -> dict:
    result = {}
    for path in paths:
        if not path.exists():
            result[str(path)] = None
        elif path.is_file():
            result[str(path)] = sha(path)
        else:
            for file in sorted(path.rglob("*")):
                if file.is_file():
                    result[str(file)] = sha(file)
    return result


class Unavailable(Exception):
    pass


class NotAdmitted(Unavailable):
    """No run may start now: the slots, the memory or the admission of the machine are taken (slots.py). The message names
    the holders and the numbers; they are kept for the answer."""
    def __init__(self, busy):
        super().__init__(str(busy))
        self.holders, self.numbers = busy.holders, busy.numbers


def refusal(error) -> dict:
    """The holders and the numbers of a run that was not admitted, for its answer; nothing for another refusal."""
    return {"holders": error.holders, "numbers": error.numbers} if isinstance(error, NotAdmitted) else {}


def public_result(result: dict) -> dict:
    """Keep commands/snapshots in the receipt, rather than every model response."""
    keys = ("operation", "execution", "result", "achievedPhase", "stale", "message",
            "runId", "exitCode", "durationSeconds", "log", "receipt", "diagnostics",
            "diagnosticCount", "closure", "coverage",
            "entry", "dataModel", "targetOs", "sourceFiles", "sourceManifest", "treeRoot", "ledgerHash", "executesProgram", "serverIssue",
            "catalogue", "file", "producer", "reason", "syntax", "nativeSyntax",
            "slot", "peakRssMiB", "holders", "numbers")
    answer = {key: result[key] for key in keys if key in result}
    if result.get("artifacts"):
        answer["artifactFiles"] = list(result["artifacts"])
    return answer


@contextmanager
def machine_lock(path: Path, markers: list[Path], wait: float = 0.0):
    """The exclusive lock of one shared result, as a directory: one holder at a time.

    Application builds, the catalogue and the syntax pin hold it, each by its own directory. A holder that died is
    reclaimed (lock_owner.py). A holder that runs is waited for up to `wait` seconds, then refused. The runs
    that need no exclusive result ask slots.py for a slot instead.
    """
    if any(p.exists() for p in markers):
        raise Unavailable("The existing docs/timing pipeline marker is present.")
    path.parent.mkdir(parents=True, exist_ok=True)
    deadline = time.monotonic() + wait
    while True:
        try:
            path.mkdir()
            break
        except FileExistsError:
            report = holder_report(path)
            if report["action"] == "reclaim" and reclaim(path):
                continue
            if report["reason"] == "lock directory vanished":
                continue
            if time.monotonic() >= deadline:
                raise Unavailable(f"Pipeline busy: {path} ({describe(report)})") from None
            time.sleep(0.1)
    owner = path / "lmx-dev-owner.json"
    try:
        write_json(owner, {"pid": os.getpid(), "created": time.time()})
        if any(p.exists() for p in markers):
            raise Unavailable("Another pipeline marker appeared; no command was started.")
        yield
    finally:
        release(path)  # Never remove someone else's files or recursively delete a lock.


class Runner:
    def __init__(self, root: Path, config: Path):
        self.root, self.config = root.resolve(), config.resolve()

    def load(self) -> dict:
        """The settings file of the service. It is optional: without it the built-in defaults hold (new_sources.options)."""
        data = json.loads(self.config.read_bytes())
        if data.get("version") != 1:
            raise ValueError("Unsupported configuration version")
        return data

    def status(self) -> dict:
        from .new_sources import status as source_status
        source_checks = source_status(self)
        # The slots are one for the machine whatever root the service is started from (slots.py).
        return {"pipelineBusy": source_checks.get("pipelineBusy", False), "config": str(self.config),
                "sourceChecks": source_checks,
                "slots": source_checks.get("slots", {"unavailable": source_checks.get("reason")})}

    def run(self, operation: str, file: str | None = None, cancel: Event | None = None, closure: str = "",
            entry: str = "", keep_runs: int | None = None, held_lock: bool = False) -> dict:
        # check:syntax of any .lm2, .lm3 or .lmx source of the repository is answered by the native kernel-3 parser while
        # its pin is fresh. Otherwise the answer says that the native route is unavailable and names the state; no other
        # route answers in its place. The check takes a slot of the machine like every run (slots.py).
        from . import native_syntax
        native = native_syntax.route(self.root, operation, file)
        if native is None:
            return self._by_tool(operation, file, cancel, closure, entry, keep_runs, held_lock)
        if native["state"] != "fresh":
            return native_syntax.unavailable(file, native)
        from .new_sources import native_slot
        try:
            slot = native_slot(self.config, self.root, "check:syntax", file, held_lock)
        except Unavailable as error:
            return {"operation": "check:syntax", "file": file.replace("\\", "/"), "execution": "unavailable",
                    "result": "notRun", "syntax": None, "diagnostics": [], "exitCode": None, "executesProgram": False,
                    "message": str(error), "nativeSyntax": dict(native, producer=native_syntax.NATIVE_UNAVAILABLE),
                    **refusal(error)}
        with slot:
            return native_syntax.check(self.root, file, native)

    def _by_tool(self, operation: str, file: str | None, cancel: Event | None, closure: str, entry: str,
                 keep_runs: int | None, held_lock: bool) -> dict:
        # static and translate are answered by the kernel's own tool: of a source under src/ or lmx-dev/, or of any
        # source of the repository when the tool is named. No other producer is there.
        if keep_runs is not None and (type(keep_runs) is not int or keep_runs < 1):
            raise ValueError("keep_runs must be a positive integer, or None for unlimited")
        from . import tool_checks
        if tool_checks.selected(self.root, operation, file, closure):
            return tool_checks.run(self, operation, file or "", cancel or Event(), entry, keep_runs, held_lock)
        if closure and closure != tool_checks.NAME:
            reason = f"No producer is named {closure!r}: the one producer of static and translate is {tool_checks.NAME}"
        else:
            reason = ("No producer answers this: static and translate are the kernel's tool's, for a source under src/ "
                      f"or lmx-dev/, or with closure={tool_checks.NAME!r}")
        return {"operation": operation, "execution": "unavailable", "result": "notRun", "achievedPhase": None,
                "stale": None, "executesProgram": False, "message": reason}
