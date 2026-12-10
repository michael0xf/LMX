#!/bin/bash
# The number of cases and of passed cases in each named verification report.
for d in "$@"; do
python3 - "$d" <<'PY'
import json, sys
r = json.load(open("/opt/apps/LMX/build2/kernel-draft/" + sys.argv[1] + "/report.json"))
cases = r.get("cases", [])
passed = sum(1 for c in cases if c.get("result") == "passed")
print(sys.argv[1], "cases", len(cases), "passed", passed, "result", r.get("result"))
PY
done
