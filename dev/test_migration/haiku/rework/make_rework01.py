"""Rework 01 (rules 9, 33, 34 of 509351e06): drafts of three texts in the new R0 form, by the sample
selfbuild/tests/graph/computed_body_ordinary.lm3 (`@: D (...)` with child bodies) and call_producer_once.lm3 (`D\\C`).

The syntax is NOT verified (no run); the drafts wait for Sonnet's check. They are written to batches/r1/ and no card
class is changed by this script.
  batches/r1/tests/l2/suite/entry_large.lm2
  batches/r1/tests/l2/suite/entry_negative.lm2
  batches/r1/tests/l2/cdoor/define_struct_tm.lm2
Reads the base commit 2b3f59f0a with `git show` only.
Usage: python -I -B make_rework01.py
"""
import subprocess
from pathlib import Path

REPO = Path("C:/Nyasha_Planet/LMX")
BASE = "2b3f59f0a"
OUT = REPO / "dev/test_migration/haiku/batches/r1/tests/l2"


def base_lines(path):
    data = subprocess.run(["git", "-C", str(REPO), "show", f"{BASE}:tests/l2/{path}"],
                          capture_output=True, check=True).stdout.decode("utf-8")
    return data.split("\n")


def write(path, lines):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))


def entry(path, a_expr, b_expr, expected_name):
    head = base_lines(path)[:2]
    body = [
        "@: run_case (",
        "    return: int",
        "    run(",
        f"        int: a {a_expr}",
        f"        int: b {b_expr}",
        "        return: a + b" if a_expr == "1000" else "        return: a - b",
        "    )",
        ")",
        'send: exit(exit_code: run_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write(path, head + body)


def define_struct_tm():
    head = base_lines("cdoor/define_struct_tm.lm2")[:4]
    body = [
        "include: \"<stdlib.h>\"",
        "include: \"<time.h>\"",
        "define: L2Tm struct tm",
        "@: run_case (",
        "    return: int",
        "    run(",
        "        @c.L2Tm: t c.calloc(1U, c.sizeof(c.L2Tm))",
        "        if: t = 0",
        "            return: 80",
        "        t\\tm_year := 123",
        "        t\\tm_mon := 9",
        "        if: t\\tm_year + t\\tm_mon != 132",
        "            return: 81",
        "        size_t: n c.sizeof(c.L2Tm)",
        "        if: n < 36U",
        "            return: 82",
        "        c.free(t)",
        "        return: 7",
        "    )",
        ")",
        'send: exit(exit_code: run_case\\run(); stdout: ""; stderr: "")',
        "return",
    ]
    write("cdoor/define_struct_tm.lm2", head + body)


if __name__ == "__main__":
    entry("suite/entry_large.lm2", "1000", "11", "run_case")
    entry("suite/entry_negative.lm2", "3", "15", "run_case")
    define_struct_tm()
    print("rework 01 drafts written")
