"""Shell side of the per-call worker (H10): start one worker process for a call, and stop it on cancellation.

Cancellation first writes a stop file: the worker turns it into the runner's cancel event, so the call writes its
own receipt and stops its children, as before H10. Only when the worker does not exit within STOP_GRACE_SECONDS
is its whole process tree killed.
"""
from __future__ import annotations

import asyncio
import json
import os
import signal
import subprocess
import sys
import uuid
from pathlib import Path

import anyio

_WINDOWS = os.name == "nt"
CREATE_NO_WINDOW = 0x08000000
STOP_GRACE_SECONDS = 30.0


class WorkerError(Exception):
    """A tool body failed in the worker. `kind` is the Python exception name reported by the worker."""

    def __init__(self, kind: str, message: str):
        super().__init__(message)
        self.kind = kind


def code_root(root: Path) -> Path:
    """The tree whose worker code runs: the served tree when it has the package, else this checkout (fixtures)."""
    if (root / "tools/lmx_dev/worker.py").is_file():
        return root
    return Path(__file__).resolve().parents[2]


async def _kill_tree(process: asyncio.subprocess.Process) -> None:
    """Kill the worker and its children. Never os.kill on Windows: taskkill /T /F ends our own child tree."""
    if process.returncode is not None:
        return
    if _WINDOWS:
        await asyncio.to_thread(subprocess.run, ["taskkill", "/PID", str(process.pid), "/T", "/F"],
                                capture_output=True)
    else:
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
    await process.wait()


async def _stop(process: asyncio.subprocess.Process, stop_file: Path) -> None:
    stop_file.write_text("stop\n", encoding="utf-8")
    try:
        await asyncio.wait_for(process.wait(), timeout=STOP_GRACE_SECONDS)
    except asyncio.TimeoutError:
        await _kill_tree(process)


async def call_worker(root: Path, config: Path, tool: str, args: dict) -> dict:
    """Run one tool body in a fresh worker process on the current checkout and return its payload.

    Cancelling the awaiting task asks the worker to stop (its receipt and child cleanup run) and waits for it.
    """
    stop_dir = root / "build2/lmx_dev/worker-stop"
    stop_dir.mkdir(parents=True, exist_ok=True)
    stop_file = stop_dir / f"{uuid.uuid4().hex}.stop"
    request = json.dumps({"tool": tool, "args": args, "root": str(root), "config": str(config),
                          "stopFile": str(stop_file)}, ensure_ascii=False).encode("utf-8")
    options = {"creationflags": CREATE_NO_WINDOW} if _WINDOWS else {"start_new_session": True}
    process = await asyncio.create_subprocess_exec(
        sys.executable, "-E", "-s", "-B", "-m", "tools.lmx_dev.worker",
        cwd=str(code_root(root)), stdin=asyncio.subprocess.PIPE, stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE, **options)
    try:
        try:
            out, err = await process.communicate(request)
        except asyncio.CancelledError:
            # anyio re-delivers cancellation at every await inside a cancelled scope: shield the stop wait.
            with anyio.CancelScope(shield=True):
                await _stop(process, stop_file)
            raise
    finally:
        stop_file.unlink(missing_ok=True)
    lines = [line for line in out.decode("utf-8", "replace").splitlines() if line.strip()]
    if process.returncode != 0 or not lines:
        detail = err.decode("utf-8", "replace").strip()[-2000:]
        raise WorkerError("ServerError", f"worker for {tool} ended with code {process.returncode}: {detail}")
    reply = json.loads(lines[-1])
    if not reply.get("ok"):
        raise WorkerError(reply.get("error", "Exception"), reply.get("message", ""))
    return reply["payload"]
