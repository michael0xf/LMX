#!/bin/sh
# From the checkout root: sh lmx-dev/libraries/mcp/agent/check.sh TOOL OUT
set -eu
[ "$#" = 2 ] && [ ! -e "$2" ] || { echo "agent/check.sh TOOL OUT" >&2; exit 2; }
agent=lmx-dev/libraries/mcp/agent
mkdir "$2"
out=$(cd "$2" && pwd)
sh lmx-dev/libraries/mcp/check-build.sh "$1" "$out/sample"
APP_PACKAGE=docs/runtime_server/native MODULES="$agent/agent_catalogue.lm2 $agent/check/probe.lm2" \
    PROGRAM="$agent/check/program.lm2" sh lmx-dev/libraries/mcp/build.sh "$1" "$out/probe"
mkdir "$out/fixture"
cp "$out/sample/build.sqlite" "$out/fixture/"
python3 -I - "$out" <<'PY'
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

out = Path(sys.argv[1])
fixture = out / "fixture"
db_path = fixture / "build.sqlite"
with sqlite3.connect(db_path) as db:
    db.executemany(
        "insert into method values(?,?)",
        [(1000 + i, f"Page\\probe\\p{i:02d}") for i in range(65)],
    )
before = db_path.read_bytes()
result = subprocess.check_output([out / "probe/product/lmx"], cwd=fixture, text=True)
found, callers, entries, absent, first, second = map(json.loads, result.splitlines())
assert [row["path"] for row in found["rows"]] == [
    r"Demo\host\answer", r"Demo\start\run", r"Demo\start\total", r"Demo\sums\first"
]
assert callers == {"rows": [{"path": r"Demo\start\total", "origin": "method"}]}
assert entries == {"rows": [{"path": "", "origin": "entry"}]}
assert absent == {"rows": []}
assert first == {
    "rows": [{"path": f"Page\\probe\\p{i:02d}"} for i in range(64)], "nextOffset": 64
}
assert second == {"rows": [{"path": r"Page\probe\p64"}]}
assert not (fixture / "absent.sqlite").exists()
assert db_path.read_bytes() == before
print("agent catalogue check: search, callers, paging and read-only access match")
PY
