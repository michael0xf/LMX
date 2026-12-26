#!/bin/sh
# From the checkout root: sh lmx-dev/libraries/mcp/check-build.sh TOOL OUT
set -eu
[ "$#" = 2 ] || { echo "check-build.sh TOOL OUT" >&2; exit 2; }
sample=lmx-dev/libraries/catalogue/small
LMX_CATALOGUE_SOURCE=1 MODULES="$sample/demo.lm2 $sample/shapes.lm2" PROGRAM="$sample/program.lm2" \
    sh lmx-dev/libraries/mcp/build.sh "$1" "$2"
(cd "$2" && ./product/lmx)
python3 -I - "$2" <<'PY'
from pathlib import Path
import sqlite3
import sys

out = Path(sys.argv[1])
with sqlite3.connect((out / "build.sqlite").resolve().as_uri() + "?mode=ro", uri=True) as db:
    assert db.execute("pragma user_version").fetchone() == (7,)
    assert db.execute("pragma foreign_key_check").fetchall() == []
    callers = db.execute(
        r"""select caller.path from call
        join method caller on caller.number = call.caller
        join method callee on callee.number = call.callee
        where callee.path = ? order by caller.path""",
        (r"Shapes\flat\area",),
    ).fetchall()
    assert callers == [(r"Demo\start\total",)], callers

    sources = db.execute("""
        select m.path, f.path, s.line from method m
        left join method_source s on m.number=s.method
        left join file f on f.id=s.file order by m.path
    """).fetchall()
    assert sources == [
        (r"Demo\host\answer", "src/modules/demo.lm2", 25),
        (r"Demo\start\run", "src/modules/demo.lm2", 13),
        (r"Demo\start\total", "src/modules/demo.lm2", 9),
        (r"Demo\sums\first", "src/modules/demo.lm2", 30),
        (r"Shapes\flat\area", "src/modules/shapes.lm2", 7),
    ], sources

    files = db.execute("select id, path from file").fetchall()
    assert {"src/program.lm2", "src/modules/demo.lm2", "src/modules/shapes.lm2"} <= {
        path for _, path in files
    }
    for file_id, path in files:
        source = (out / path).read_bytes().decode("utf-8")
        lines = source.split("\n")
        expected = [(i, line.removesuffix("\r")) for i, line in enumerate(lines[:-1], 1)]
        if lines[-1]:
            expected.append((len(lines), lines[-1]))
        actual = db.execute(
            "select line, text from source_line where file = ? order by line", (file_id,)
        ).fetchall()
        assert actual == expected, path
print("mcp build check: methods, callers and source lines match")
PY
