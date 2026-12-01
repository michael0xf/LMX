"""Audit scan of the batches 01, 02, 06, p3 (SONNET-HAIKU-TESTMIG-20261129-28), read-only.

Prints: fn:/sub: headers left in the batch texts; qualified calls Name\\member( with the prefix; calls whose prefix
is not declared in the same text (a declared name is a Structure or area header `NAME (`, `NAME:` block, or `@: NAME`);
qualified calls with two or more backslashes (double qualification).
Usage: python -I -B audit_scan.py
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
BATCHES = ["batches/01", "batches/02", "batches/06", "batches/p3"]

FN_SUB = re.compile(r"^\s*(fn|sub):")
DECL_PAREN = re.compile(r"^\s*@[A-Za-z_.]*:\s*([A-Za-z_]\w*)\s*\(")
DECL_COLON = re.compile(r"^\s*([A-Za-z_]\w*):\s*$")
DECL_AT = re.compile(r"^\s*@:\s*([A-Za-z_]\w*)")
CALL2 = re.compile(r"(?<![\w.])([A-Za-z_]\w*)\\([A-Za-z_]\w*)\s*\(")
CALL3 = re.compile(r"([A-Za-z_]\w*)\\([A-Za-z_]\w*)\\([A-Za-z_]\w*)")


def strip_comment(line):
    s = line.split("#", 1)[0] if not line.lstrip().startswith("#") else ""
    return s


def scan(path):
    text = path.read_text(encoding="utf-8")
    lines = text.split("\n")
    declared = set()
    for line in lines:
        s = strip_comment(line)
        for rx in (DECL_PAREN, DECL_COLON, DECL_AT):
            m = rx.match(s)
            if m:
                declared.add(m.group(1))
    issues = []
    calls = []
    for i, line in enumerate(lines, 1):
        if FN_SUB.match(line):
            issues.append((i, "fn/sub header left", line.strip()[:90]))
        s = strip_comment(line)
        for m in CALL3.finditer(s):
            issues.append((i, "double qualification", m.group(0)))
        for m in CALL2.finditer(s):
            prefix = m.group(1)
            calls.append((i, prefix, m.group(0)))
    undeclared = sorted({(p, c) for (_i, p, c) in calls if p not in declared})
    return issues, calls, undeclared, declared


def main():
    total_files = 0
    for b in BATCHES:
        for f in sorted((HERE / b).rglob("*.lm*")):
            total_files += 1
            issues, calls, undeclared, declared = scan(f)
            rel = f.relative_to(HERE).as_posix()
            if issues or undeclared:
                print(f"== {rel}")
                for i, kind, txt in issues:
                    print(f"   {i}: {kind}: {txt}")
                for p, c in undeclared:
                    print(f"   undeclared prefix {p!r} in call {c!r}")
    print("files scanned", total_files)


if __name__ == "__main__":
    main()
