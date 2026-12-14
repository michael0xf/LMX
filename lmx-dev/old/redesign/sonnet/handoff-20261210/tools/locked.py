"""Run one command under the shared lmx-dev machine lock; exit 75 when it is held, as the service refuses.
usage: locked.py REPO_ROOT COMMAND..."""
import json
import pathlib
import subprocess
import sys

root = pathlib.Path(sys.argv[1])
sys.path.insert(0, str(root))
from tools.lmx_dev.runner import Unavailable, machine_lock  # noqa: E402

config = json.loads((root / "build2/lmx_dev/config.json").read_text(encoding="utf-8"))
try:
    with machine_lock(pathlib.Path(config["lock"]), [pathlib.Path(p) for p in config.get("busy_markers", [])]):
        code = subprocess.call(sys.argv[2:])
except Unavailable:
    code = 75
sys.exit(code)
