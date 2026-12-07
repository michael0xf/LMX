"""Scan the author's LMX packages (tests/ and docs/spec/examples/) against the refused forms of CORE 0.7/L2_L3 0.8.

Rules scanned (line based, comments and string literals removed first):
  R1  definition heads fn: / sub:; the call word fncall; the path step data\\ ; call with three arguments
  R2  a type constructor written after its base (T@: or T[...]:)
  R3  the receiver private:
  R4  predef: heads (a hand-written header); references to .lm1 / .c / .h files in the source
  R5  whole tokens of the ban list (lmx-dev/gate/BANNED.txt)
  R6  a fixed limit: [N]T: with a non-empty extent other than 0 or 1, without a "# fixed:" comment
"""
import json
import os
import re
import sys
from collections import Counter, OrderedDict

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "CHECK-SOURCES-SCAN.json")
PROGRAM_EXT = (".lm2", ".lmx", ".lm3", ".lm1")
BANNED = [l.strip() for l in open(os.path.join(ROOT, "lmx-dev/gate/BANNED.txt"), encoding="utf-8").read().split("\n")
          if l.strip() and not l.startswith("#")]
TOKEN = re.compile(r"[A-Za-z0-9_]+")
R1_DEF = re.compile(r"^\s*(fn|sub)\s*:")
R1_FNCALL = re.compile(r"\bfncall\b")
R1_DATA = re.compile(r"\bdata\\")
R1_CALL3 = re.compile(r"\bcall\s*\([^()]*,[^()]*,")
R2_AFTER = re.compile(r"\b[A-Za-z_]\w*@:")
R2_ARR = re.compile(r"\b[A-Za-z_]\w*\[[^\]]*\]:")
R3_PRIV = re.compile(r"\bprivate\s*:")
R4_PREDEF = re.compile(r"^\s*predef\s*:")
R4_FILE = re.compile(r"[\"'][^\"']*\.(lm1|c|h)[\"']")
R6_FIXED = re.compile(r"\[\s*([^\]\s][^\]]*)\]\s*[A-Za-z_]\w*\s*:")


def strip(line):
    kept, quote, i = [], None, 0
    while i < len(line):
        ch = line[i]
        if quote:
            if ch == "\\":
                i += 2
                continue
            if ch == quote:
                quote = None
            i += 1
            continue
        if ch in "\"":
            quote = ch
            kept.append('"')
            i += 1
            continue
        if ch == "#":
            break
        kept.append(ch)
        i += 1
    return "".join(kept)


def scan_text(text):
    hits = Counter()
    examples = {}
    raw_lines = text.split("\n")
    for number, raw in enumerate(raw_lines, 1):
        line = strip(raw)
        checks = []
        if R1_DEF.search(line):
            checks.append("R1 fn/sub definition")
        if R1_FNCALL.search(line):
            checks.append("R1 fncall")
        if R1_DATA.search(line):
            checks.append("R1 data\\ step")
        if R1_CALL3.search(line):
            checks.append("R1 call with three arguments")
        if R2_AFTER.search(line) or R2_ARR.search(line):
            checks.append("R2 type after base")
        if R3_PRIV.search(line):
            checks.append("R3 private receiver")
        if R4_PREDEF.search(line):
            checks.append("R4 predef:")
        if R4_FILE.search(line):
            checks.append("R4 lm1/c/h file")
        for match in R6_FIXED.finditer(line):
            extent = match.group(1).strip()
            if extent not in ("0", "1") and "# fixed:" not in raw:
                checks.append("R6 fixed limit")
                break
        for token in TOKEN.findall(line):
            for name in BANNED:
                stem = name.rstrip("*")
                if (name.endswith("*") and token.startswith(stem)) or token == name:
                    checks.append("R5 carrier %s" % name)
        for check in checks:
            hits[check] += 1
            examples.setdefault(check, (number, raw.strip()[:120]))
    return hits, examples


def packages():
    found = OrderedDict()
    for base in ("tests", "docs/spec/examples"):
        root = os.path.join(ROOT, base)
        for dirpath, dirs, files in os.walk(root):
            progs = [f for f in files if f.endswith(PROGRAM_EXT)]
            if progs:
                rel = os.path.relpath(dirpath, ROOT).replace("\\", "/")
                found[rel] = sorted(progs)
    return found


def main():
    result = []
    for rel, progs in packages().items():
        total_hits = Counter()
        examples = {}
        refused_programs = 0
        for name in progs:
            text = open(os.path.join(ROOT, rel, name), encoding="utf-8", errors="replace").read()
            hits, ex = scan_text(text)
            total_hits.update(hits)
            if any(key.split(" ")[0] in ("R1", "R2", "R3", "R4", "R5") for key in hits):
                refused_programs += 1
            for key, value in ex.items():
                examples.setdefault(key, (name,) + value)
        result.append({"package": rel, "programs": len(progs), "refused_programs": refused_programs,
                       "hits": dict(total_hits), "examples": {k: list(v) for k, v in examples.items()}})
    with open(OUT, "w", encoding="utf-8") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=1)
    clean = [r for r in result if not r["hits"]]
    print("packages:", len(result), "| programs:", sum(r["programs"] for r in result), "| packages with no refused form:", len(clean))
    for r in result:
        summary = ", ".join("%s %d" % (k.split(" ")[0] + " " + k.split(" ", 1)[1][:18], v) for k, v in sorted(r["hits"].items())[:5])
        print("%-62s %4d  %s" % (r["package"][:62], r["programs"], summary[:120] if summary else "-"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
