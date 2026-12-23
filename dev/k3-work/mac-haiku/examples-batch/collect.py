#!/usr/bin/env python3
"""Collects the outcome of every program of the examples batch rerun (examples batch, 23 December 2026) into outcomes.tsv: one row
for each of the 94 programs that are not in chunk logs 1 to 4 (the 89 batched ones and the 5 of chunk 5), with the columns name,
outcome, code or exit, words, tool. Sources, in this order: a single run with gen63/2 (for a refusal with the text of the coordinator's
sys note), a single run with gen61/2 (build/examples/rerun-batch/<label>/singles.out), a batch VALUE (number 0 on the driver's line),
the chunk 5 line (single run, gen61/2). Prints the counts and what is still missing or must be run again with gen63/2.
    python3 -B dev/k3-work/mac-haiku/examples-batch/collect.py   (from the checkout root)"""
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path.cwd()
HERE = ROOT / "dev/k3-work/mac-haiku/examples-batch"
RERUN = ROOT / "build/examples/rerun-batch"
SYS = "an Array where a C function takes its elements"
LINE = re.compile(r"^(\S+) (VALUE|DIFFERS|REFUSED|TCC|ENDED|PREP)(?: (-?\d+))?(?:: ?(.*))?$")


def parse_single(line, tool):
    found = LINE.match(line.rstrip())
    if not found:
        return None
    name, kind, number, words = found.groups()
    words = " ".join((words or "").split())
    if kind == "VALUE":
        return name, ("VALUE", "0", "", tool)
    if kind == "DIFFERS":
        return name, ("DIFFERS", "1", words, tool)
    if kind == "PREP":
        return name, ("NOT-RUN", "-", "PREP: " + words, tool)
    if kind == "TCC":
        return name, ("TCC", "-", words, tool)
    return name, (kind, number, words, tool)


def singles(path, tool):
    rows = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            parsed = parse_single(line, tool)
            if parsed:
                rows[parsed[0]] = parsed[1]
    return rows


def main():
    batches = [line.split("\t") for line in (HERE / "batches.tsv").read_text(encoding="utf-8").splitlines()]
    chunk5 = {}
    for line in (ROOT / "build/examples/rerun/logs/chunk5.txt").read_text(encoding="utf-8").splitlines():
        parsed = parse_single(line, "gen61/2")
        if parsed:
            chunk5[parsed[0]] = parsed[1]
    rows, batch_value, batch_named, unattributed, attempts, translations = {}, {}, {}, {}, 0, 0
    for number, size, names in batches:
        label = number
        base = RERUN / label
        for attempt in sorted(base.glob("a*")):
            work, src = attempt / "work", attempt / "src"
            if not (work / "status").exists():
                continue
            attempts += 1
            drivers = sorted(p.stem for p in src.glob("*.lm2") if not p.name.startswith("DriverBatch"))
            result = json.loads(subprocess.run([sys.executable, "-B", str(HERE / "read_attempt.py"), str(work)] + drivers,
                                               capture_output=True, text=True, check=True).stdout)
            for name, value in result["lines"].items():
                if value == 0:
                    batch_value[name] = label
            for name, words in result["refused"].items():
                batch_named[name] = (label, words)
            if result["unattributed"]:
                unattributed[label] = result["unattributed"]
        translations += sum(1 for path in (base / "singles").glob("*/tool.out")) if (base / "singles").exists() else 0
    for label in ["Check"]:
        pass
    sing63 = singles(RERUN / "gen63" / "singles.out", "gen63/2")
    for number, size, names in batches:
        base = RERUN / number
        for name in names.split():
            if name in sing63:
                rows[name] = sing63[name]
                continue
            single = singles(base / "singles.out", "gen61/2").get(name)
            if single is not None:
                rows[name] = single
            elif name in batch_value:
                rows[name] = ("VALUE", "0", "", "gen61/2")
            if name not in rows:
                continue
    for name, value in chunk5.items():
        rows[name] = value
    expected = []
    for number, size, names in batches:
        expected += names.split()
    expected += sorted(chunk5)
    missing = [name for name in expected if name not in rows]
    rerun63 = [name for name in expected if name in rows and rows[name][3] == "gen61/2" and SYS in rows[name][2]]
    named_sys = [name for name, (label, words) in batch_named.items() if SYS in words and name not in sing63]
    out = HERE / "outcomes.tsv"
    lines = ["name\toutcome\tcode or exit\twords\ttool"]
    for name in sorted(set(expected)):
        if name in rows:
            outcome, code, words, tool = rows[name]
            lines.append(f"{name}\t{outcome}\t{code}\t{words}\t{tool}")
        else:
            lines.append(f"{name}\tNOT-RUN\t-\tno result yet\t-")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    counts = {}
    for name in expected:
        key = rows[name][0] if name in rows else "NO-RESULT"
        counts[key] = counts.get(key, 0) + 1
    print(f"rows {len(set(expected))}, programs {len(expected)}, attempts read {attempts}, unattributed by batch {sorted(unattributed)}")
    print("counts", dict(sorted(counts.items())))
    print("missing", missing)
    print("rows refused with the sys text on gen61/2 (run with gen63/2):", rerun63)
    print("batch refusals with the sys text not yet run with gen63/2:", named_sys)
    print("batch named refusals:", sorted(batch_named))


if __name__ == "__main__":
    main()
