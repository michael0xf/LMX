#!/usr/bin/env python3
"""One single-file package per file of docs/spec/patterns/LMX_Fn_Receivers/src, and one small probe program per package.

Each package is a copy of the library's file, unchanged in its text: the package is named after the file (the kernel reads a
single-file package as a Structure named by it, as parts.lm2 is). The probe program calls the first method of the first group
of the file. Files of src/regex/ get the prefix regex_ so that their names are unique.

Usage (from the repository root): python3 -B dev/k3-work/mac-haiku/library-count/make_packages.py
Writes build/mac-haiku/library-count/pkgs/<pkg>/<pkg>.lm2, build/mac-haiku/library-count/probes/<pkg>.lm2 and probes.tsv.
"""
import re
import shutil
from pathlib import Path

ROOT = Path.cwd()
SRC = ROOT / "docs/spec/patterns/LMX_Fn_Receivers/src"
OUT = ROOT / "build/mac-haiku/library-count"
GROUP = re.compile(r"^([A-Za-z_]\w*):\s*(#.*)?$")
METHOD = re.compile(r"^    ([A-Za-z_]\w*):\s*(#.*)?$")
INPUTS = re.compile(r"^    (@|int|double|char|long|size_t|lmx|bool|float):\s+(\S.*)$")
RESERVED = {"return", "throws", "import", "include", "context", "run", "sys"}


def sources():
    for path in sorted(SRC.glob("*.lmx")):
        yield path.stem, path
    for path in sorted((SRC / "regex").glob("*.lmx")):
        yield "regex_" + path.stem, path


def first_call(text):
    """The first group with a method: (group, method, number of inputs of the group's first input line, kind)."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        g = GROUP.match(line)
        if not g or g.group(1) in RESERVED:
            continue
        group = g.group(1)
        method = None
        inputs = 0
        for j in range(i + 1, min(i + 200, len(lines))):
            if GROUP.match(lines[j]) and not lines[j].startswith(" "):
                break
            m = METHOD.match(lines[j])
            if m and m.group(1) not in RESERVED and method is None:
                method = m.group(1)
                break
            ip = INPUTS.match(lines[j])
            if ip and inputs == 0 and method is None:
                inputs = len(ip.group(2).split())
        if method:
            return group, method, inputs
    return None


def main():
    pkgs = OUT / "pkgs"
    probes = OUT / "probes"
    pkgs.mkdir(parents=True, exist_ok=True)
    probes.mkdir(parents=True, exist_ok=True)
    rows = ["# package\tgroup\tmethod\tinputs\tprobe"]
    for pkg, path in sources():
        text = path.read_text(encoding="utf-8")
        (pkgs / pkg).mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, pkgs / pkg / (pkg + ".lm2"))
        found = first_call(text)
        if found is None:
            body = "        return: 0\n"
            rows.append(f"{pkg}\t-\t-\t0\tno group with a method: probe returns 0")
        else:
            group, method, n = found
            args = ", ".join(["values"] * n) if n else ""
            call = f"{pkg}.{group}\\{method}({args})" if n else f"{pkg}.{group}\\{method}()"
            body = f"        values :[]int [1 2 3]\n        {call}\n        return: 0\n"
            rows.append(f"{pkg}\t{group}\t{method}\t{n}\t{call}")
        probe = f"Probe:\n    return: int\n    run:\n{body}"
        (probes / (pkg + ".lm2")).write_text(probe, encoding="utf-8")
    (OUT / "probes.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    print(f"{len(rows) - 1} packages and probes written under {OUT}")


if __name__ == "__main__":
    main()
