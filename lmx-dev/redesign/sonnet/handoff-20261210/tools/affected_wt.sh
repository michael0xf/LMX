#!/usr/bin/env bash
# Run explicitly selected cases on the active working tree through the common
# coordinated driver. Historical export/mutate scripts remain in lmx-dev/old.
# Usage: affected_wt.sh --case base [other check_kernel_draft.py options]
set -eu
lmx_task_root=${LMX_REPO:-$(CDPATH= cd -- "$(dirname -- "$0")/../../../../.." && pwd)}
lmx_task_python=${LMX_DEV_PYTHON:-python3}
exec "$lmx_task_python" -B "$lmx_task_root/lmx-dev/bootstrap/check_kernel_draft.py" \
    --tree-root lmx-dev/kernel-3 "$@"
