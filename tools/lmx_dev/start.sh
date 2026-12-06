#!/usr/bin/env sh
set -eu
lmx_dev_root=$(CDPATH= cd -- "$(dirname -- "$0")/../.." && pwd)
if [ -z "${LMX_DEV_PYTHON:-}" ]; then
    if [ -x "$lmx_dev_root/build2/lmx_dev/venv/bin/python" ]; then
        LMX_DEV_PYTHON="$lmx_dev_root/build2/lmx_dev/venv/bin/python"
    else
        LMX_DEV_PYTHON=python3
    fi
fi
exec "$LMX_DEV_PYTHON" -B "$lmx_dev_root/tools/lmx_dev/entry.py" --root "$lmx_dev_root" serve
