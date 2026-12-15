"""Reproduce one service run on the package's scratch tree and print its message (diagnostic helper)."""
import json
import sys
import tempfile
import time
from pathlib import Path

scratch = Path(sys.argv[1])
sys.path.insert(0, str(scratch))
from tools.lmx_dev.runner import Runner, sha, write_json  # noqa: E402

FIXTURE = scratch / "tools/lmx_dev/tests/fixture_process.py"
with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    source = root / "file.lm2"
    source.write_text("int: x 1\n", encoding="utf-8")
    config = root / "config.json"
    data = {"version": 1, "runs": str(root / "runs"), "lock": str(root / "lock"), "permit": str(root / "permit.json"),
            "busy_markers": [str(root / "busy")], "watch": [str(source)], "pins": {str(FIXTURE): sha(FIXTURE)},
            "operations": {"check:syntax": {
                "argv": [sys.executable, str(FIXTURE), "ok", "{run}/result.txt", "{source}"],
                "cwd": "{repo}", "timeout": 5, "rejected_codes": [2], "achieved_phase": "fixture"}}}
    write_json(config, data)
    write_json(root / "permit.json", {"expires": time.time() + 60, "configHash": sha(config)})
    answer = Runner(root, config).run("check:syntax", str(source))
    print({k: answer.get(k) for k in ("execution", "result", "exitCode", "message")})
