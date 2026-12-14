#!/usr/bin/env sh
set -eu
lmx_dev_root=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
if [ -z "${LMX_DEV_PYTHON:-}" ]; then
    case "$(uname -s)" in
        MINGW*|MSYS*)
            venv_python="$lmx_dev_root/.venv/lmx-dev/Scripts/python.exe"
            LMX_DEV_PYTHON=python
            ;;
        *)
            venv_python="$lmx_dev_root/.venv/lmx-dev/bin/python"
            LMX_DEV_PYTHON=python3
            ;;
    esac
    if [ -x "$venv_python" ]; then
        LMX_DEV_PYTHON="$venv_python"
    fi
fi
exec "$LMX_DEV_PYTHON" -B "$lmx_dev_root/tools/lmx_dev/entry.py" --root "$lmx_dev_root" serve
