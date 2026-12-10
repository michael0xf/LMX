#!/bin/bash
# Item V.1 of work_plan#first-item-draft-final: the draft acceptance run on WSL before any edit.
set -u
cd /opt/apps/LMX || exit 2
git pull --ff-only -q || exit 3
echo "HEAD $(git rev-parse HEAD)"
mkdir -p build2/lmx_dev
python3 -B - <<'PY'
from pathlib import Path
import json
root = Path.cwd()
base = root / "build2/lmx_dev/config.json"
config = json.loads(base.read_text(encoding="utf-8")) if base.exists() else {
    "version": 1,
    "runs": str(root / "build2/lmx_dev/runs"),
    "lock": str(root / "build2/lmx_dev/machine.lock.d"),
    "busy_markers": [],
    "memory_start_mb": 0,
    "memory_floor_mb": 0,
}
config.setdefault("bootstrapSourceChecks", {})["timeout"] = 1800
target = root / "build2/lmx_dev/acceptance-source-config.json"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("config", target)
PY
start=$(date +%s)
python3 -B lmx-dev/bootstrap/check_kernel_draft.py --config build2/lmx_dev/acceptance-source-config.json --timeout 900
rc=$?
echo "check_kernel_draft rc $rc seconds $(( $(date +%s) - start ))"
exit $rc
