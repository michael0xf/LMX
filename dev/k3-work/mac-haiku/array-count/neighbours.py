#!/usr/bin/env python3
"""Run acceptance rows through one kernel tool on Mac, the way mac-sonnet's red.sh does (the short way: the tool's own interpreter).

Usage (from the repository root):
    TOOL=build/mac-haiku/array-count/gen/b/3/lmx KERNEL=build/mac-haiku/array-count/k OUT=build/mac-haiku/array-count/nb \
        python3 -B dev/k3-work/mac-haiku/array-count/neighbours.py [name ...]

Rows: the own table (ACCEPTANCE-ROWS.tsv here: its test files are beside it, or under kernel-3/tests) and the shared table
tools/lmx_dev/acceptance_cases.tsv (its test files are in KERNEL/tests). Names given take the rows; none given take the own table.
A row whose expected column starts with refused:N passes when the tool refuses with code N; any other passes when the tool
translates (exit 0) and the product's exit code is the expected number. The result is printed and written to OUT/results.tsv. A row's case folder is removed once its result is read; KEEP=1 keeps it.
"""
import os
import re
import shutil
import subprocess as sp
import sys
from pathlib import Path

ROOT = Path.cwd()
TOOL = Path(os.environ["TOOL"]).resolve()
KERNEL = Path(os.environ["KERNEL"]).resolve()
OUT = Path(os.environ["OUT"]).resolve()
OWN = ROOT / "dev/k3-work/mac-haiku/array-count"
OWN_TABLE = OWN / "ACCEPTANCE-ROWS.tsv"
SHARED_TABLE = ROOT / "tools/lmx_dev/acceptance_cases.tsv"


def rows(path):
    found = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) >= 4:
            found[parts[0]] = parts
    return found


def expected(text):
    # "refused:N" may be followed by the words the refusal must print; they are checked in the output, whitespace-normalised
    head, _, phrase = text.strip().partition(" ")
    m = re.fullmatch(r"refused:(\d+)", head)
    if m:
        return ("refused", int(m.group(1)), " ".join(phrase.split()))
    return ("exit", int(head), "")


def run_one(name, parts, check_words=False):
    file, entry, want_text = parts[1], parts[2], parts[3]
    want = expected(want_text)
    own_src = OWN / file
    if own_src.exists():
        src = own_src
    else:
        # the rows of the shared table name their files relative to tests/ (../programs/x.lm2, control/x.lm2)
        src = (KERNEL / "tests" / file).resolve()
    if not src.exists():
        return name, want_text, "no test file", "NO", ""
    if src.parent != (KERNEL / "tests").resolve():
        shutil.copy(src, KERNEL / "tests" / src.name)
    case = OUT / name
    shutil.rmtree(case, ignore_errors=True)
    (case / "o").mkdir(parents=True)
    prep = sp.run(["sh", "tools/lmx_dev/prepare_case.sh", str(KERNEL), str(case / "s"), str(KERNEL / "tests" / src.name), entry],
                  cwd=ROOT, env={**os.environ, "LMX_CASE_WAY": "short"}, stdout=sp.PIPE, stderr=sp.STDOUT, timeout=900)
    if prep.returncode:
        return name, want_text, f"not prepared ({prep.returncode})", "NO", prep.stdout.decode(errors="replace")[-120:].replace("\n", " ")
    t = sp.run([str(TOOL), "../s/recipe.lm2", "../s", "../s/program.lm2", "."], cwd=case / "o",
               stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=1200)
    words = t.stdout.decode(errors="replace").replace("\n", " ")
    if want[0] == "refused":
        got = f"refused:{t.returncode}" if t.returncode else "translated"
        said = " ".join(words.split())
        ok = t.returncode == want[1] and (not check_words or want[2] == "" or want[2] in said)
        return name, want_text, got, "ok" if ok else "RED", words[:150]
    if t.returncode:
        return name, want_text, f"refused:{t.returncode}", "RED", words[:150]
    c = sp.run(["clang", "-std=gnu99", "-O0", "-w", "-o", "lmx", "lmx.c", "-lpthread", "-lm"], cwd=case / "o",
               stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=600)
    if c.returncode:
        return name, want_text, "not built", "RED", c.stdout.decode(errors="replace")[-150:].replace("\n", " ")
    try:
        r = sp.run(["./lmx"], cwd=case / "o", stdout=sp.PIPE, stderr=sp.STDOUT, stdin=sp.DEVNULL, timeout=60)
        code = r.returncode if r.returncode >= 0 else 128 - r.returncode
    except sp.TimeoutExpired:
        code = -1
    ok = code == want[1]
    return name, want_text, f"exit {code}", "ok" if ok else "RED", ""


def main():
    # TABLE (optional) names another table of the same folder, for cases written for one check (their test files are beside it)
    own_table = Path(os.environ["TABLE"]).resolve() if os.environ.get("TABLE") else OWN_TABLE
    own = rows(own_table)
    shared = rows(SHARED_TABLE)
    names = sys.argv[1:] or list(own)
    OUT.mkdir(parents=True, exist_ok=True)
    results = []
    for name in names:
        parts = own.get(name) or shared.get(name)
        if parts is None:
            results.append((name, "?", "no such row", "NO", ""))
            print("\t".join(results[-1]), flush=True)
            continue
        if parts[4:5] and parts[4].startswith("packages:"):
            results.append((name, parts[3], "packages row: not run here", "SKIP", ""))
            print("\t".join(results[-1]), flush=True)
            continue
        # the words of a refusal are checked for the own rows only; a shared row keeps its code (its text is a description)
        result = run_one(name, parts, name in own)
        results.append(result)
        print("\t".join(result), flush=True)
        if not os.environ.get("KEEP"):
            shutil.rmtree(OUT / name, ignore_errors=True)
    (OUT / "results.tsv").write_text("".join("\t".join(r) + "\n" for r in results), encoding="utf-8")
    red = [r[0] for r in results if r[3] == "RED"]
    print(f"done: {len(results)} rows, red: {len(red)} {' '.join(red)}", flush=True)


if __name__ == "__main__":
    main()
