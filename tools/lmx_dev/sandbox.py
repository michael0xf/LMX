"""Application-build CLI parity with the archived LMX service."""
from __future__ import annotations

import os
from pathlib import Path
import sys
from threading import Event
import time
import uuid

from .new_sources import options
from .process import available_memory_mb, execute
from .runner import Unavailable, machine_lock, write_json

# An application build starts where this much memory is available, and is stopped where less than the floor is left;
# the settings file of the service may name its own.
START_MB, FLOOR_MB = 900, 600


def run(runner, cwd: Path, argv: list[str], cancel: Event | None = None) -> dict:
    result = {"operation": "sandbox-build", "execution": "unavailable", "result": "notRun"}
    run_dir = None
    try:
        cwd = cwd.resolve()
        if argv and argv[0] == "--":
            argv = argv[1:]
        if (not cwd.is_dir() or not argv or not Path(argv[0]).is_absolute()
                or not Path(argv[0]).is_file() or Path(argv[0]).suffix.lower() in (".bat", ".cmd")):
            raise ValueError("Use an existing working directory and an absolute executable path.")
        config = options(runner)
        lock = Path(config["lock"]).resolve().with_name("sandbox-build.lock.d")
        result.update(cwd=str(cwd), lock=str(lock))
        # This is the separate shared application slot, exactly as in LMX. The
        # checks neither grant nor block application work.
        with machine_lock(lock, []):
            available = available_memory_mb()
            if available is not None and available < (config["memory_start_mb"] or START_MB):
                raise Unavailable("Insufficient available RAM/commit for a sandbox build.")
            run_dir = Path(config["runs"]) / "sandbox-builds" / (time.strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:12])
            run_dir.mkdir(parents=True)
            log = run_dir / "output.log"
            result.update(log=str(log), receipt=str(run_dir / "receipt.json"), argv=argv, runId=run_dir.name)
            print("sandbox-build log: " + str(log), file=sys.stderr, flush=True)
            write_json(run_dir / "receipt.json", dict(result, execution="running", result="indeterminate"))
            state, code = execute(argv, cwd, os.environ.copy(), log, 86400, cancel or Event(), config["memory_floor_mb"] or FLOOR_MB)
            result.update(execution=state, exitCode=code,
                          result=("passed" if code == 0 else "failed") if state == "completed" else "indeterminate")
    except Unavailable as error:
        result["message"] = str(error)
    except KeyboardInterrupt:
        result.update(execution="cancelled", result="indeterminate", message="Interrupted; owned process tree terminated")
    except Exception as error:
        result.update(execution="protocolError", result="indeterminate", message=str(error))
    finally:
        if run_dir:
            write_json(run_dir / "receipt.json", result)
    return result
