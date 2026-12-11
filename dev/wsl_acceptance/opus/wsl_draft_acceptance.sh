#!/bin/bash
# Short and full WSL acceptance share the installed TinyCC pin.
# The checker selects the pinned libatomic only for units that use it.
# Use --toolchain checked for the separate GCC ASan/UBSan control.
set -u
toolchain=tinycc
if [ "${1-}" = "--toolchain" ]; then
    if [ "$#" -lt 2 ]; then
        echo "Usage: $0 [--toolchain tinycc|checked] [checker arguments...]" >&2
        exit 2
    fi
    toolchain=$2
    shift 2
fi
case "$toolchain" in
    tinycc|checked) ;;
    *) echo "Unknown WSL acceptance toolchain: $toolchain" >&2; exit 2 ;;
esac
cd /opt/apps/LMX || exit 2
git pull --ff-only -q || exit 3
echo "HEAD $(git rev-parse HEAD)"
python_bin=/opt/apps/LMX/.venv/lmx-dev/bin/python
if [ ! -x "$python_bin" ]; then
    echo "Missing service Python: $python_bin" >&2
    exit 4
fi
mkdir -p build/lmx_dev
"$python_bin" -B - <<'PY' || exit 4
from pathlib import Path
import json
root = Path.cwd()
base = root / "build/lmx_dev/config.json"
config = json.loads(base.read_text(encoding="utf-8")) if base.exists() else {
    "version": 1,
    "runs": str(root / "build/lmx_dev/runs"),
    "lock": str(root / "build/lmx_dev/machine.lock.d"),
    "busy_markers": [],
    "memory_start_mb": 0,
    "memory_floor_mb": 0,
}
options = config.setdefault("bootstrapSourceChecks", {})
options["timeout"] = 1800
options.setdefault("keepRuns", 3)
target = root / "build/lmx_dev/acceptance-source-config.json"
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("config", target)
PY
start=$(date +%s)
"$python_bin" -B dev/wsl_acceptance/opus/wsl_acceptance.py build/lmx_dev/acceptance-source-config.json "$toolchain" "$@"
rc=$?
echo "check_kernel_draft rc $rc seconds $(( $(date +%s) - start ))"
exit $rc
