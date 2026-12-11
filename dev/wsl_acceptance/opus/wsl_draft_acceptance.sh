#!/bin/bash
# Item V.1 of work_plan#first-item-draft-final: the draft acceptance run on WSL before any edit.
# The default checked GCC toolchain retains ASan/UBSan. For a pinned TinyCC use
# --toolchain tinycc --cc PATH --compiler-sha256 SHA [--compiler-arg=-BPATH].
# Forward --case NAME for a short run, or omit --case for the full suite.
# Explicit --cflag and --ldflag are forwarded as individual arguments.
# For marked atomic units, pass --atomic-library ABSOLUTE_PATH and
# --atomic-library-sha256 SHA. The checker selects the define per C unit.
set -u
toolchain=checked
if [ "${1-}" = "--toolchain" ]; then
    if [ "$#" -lt 2 ]; then
        echo "Usage: $0 [--toolchain checked|tinycc] [checker arguments...]" >&2
        exit 2
    fi
    toolchain=$2
    shift 2
fi
case "$toolchain" in
    checked) toolchain_args=(--profile checked --cc gcc --require-compiler-family gcc) ;;
    tinycc) toolchain_args=(--profile fast --require-compiler-family tcc) ;;
    *) echo "Unknown WSL acceptance toolchain: $toolchain" >&2; exit 2 ;;
esac
has_cc=0
has_compiler_sha=0
has_wrapper=0
has_wrapper_sha=0
for argument in "$@"; do
    case "$argument" in
        --profile|--profile=*|--no-sanitizers|--require-compiler-family|--require-compiler-family=*)
            echo "Use --toolchain to select the WSL acceptance profile and compiler family" >&2
            exit 2 ;;
        --cc|--cc=*) has_cc=1 ;;
        --compiler-sha256|--compiler-sha256=*) has_compiler_sha=1 ;;
        --compiler-wrapper|--compiler-wrapper=*) has_wrapper=1 ;;
        --wrapper-sha256|--wrapper-sha256=*) has_wrapper_sha=1 ;;
    esac
done
if [ "$toolchain" = tinycc ] && { [ "$has_cc" -ne 1 ] || [ "$has_compiler_sha" -ne 1 ] ||
        { [ "$has_wrapper" -eq 1 ] && [ "$has_wrapper_sha" -ne 1 ]; }; }; then
    echo "TinyCC requires --cc and --compiler-sha256, plus --wrapper-sha256 when a wrapper is used" >&2
    exit 2
fi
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
"$python_bin" -B lmx-dev/bootstrap/check_kernel_draft.py --config build/lmx_dev/acceptance-source-config.json "${toolchain_args[@]}" --timeout 900 "$@"
rc=$?
echo "check_kernel_draft rc $rc seconds $(( $(date +%s) - start ))"
exit $rc
