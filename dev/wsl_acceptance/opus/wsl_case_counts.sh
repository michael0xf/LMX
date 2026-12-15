#!/bin/bash
# The number of cases and of passed cases in each named verification report.
python_bin=/opt/apps/LMX/.venv/lmx-dev/bin/python
if [ ! -x "$python_bin" ]; then
    echo "Missing service Python: $python_bin" >&2
    exit 1
fi
for d in "$@"; do
"$python_bin" - "$d" <<'PY'
import json, sys
r = json.load(open("/opt/apps/LMX/build/kernel-draft/" + sys.argv[1] + "/report.json"))
cases = r.get("cases", [])
passed = sum(1 for c in cases if c.get("result") == "passed")
print(sys.argv[1], "cases", len(cases), "passed", passed, "result", r.get("result"))
PY
done
