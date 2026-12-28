"""context_uses.py CATALOG.tsv [CLASS ...] (haiku, 28 December 2026): for each catalogue row (by default the unclear ones), reads the
graph3p tree from git objects and prints the bound name of the call's result (`name := ...` or `name :type ...`) and each later use of
that name in the same method (up to 14 lines or the method's end), with the callee the name is passed to, if any.
Nothing is written; this only prints what the classification is decided from.
"""
import csv
import re
import subprocess
import sys
from collections import Counter

REF = "refs/opus/graph3p"
PREFIX = "lmx-dev/kernel-3/"
CALLEE = re.compile(r"([A-Za-z_][A-Za-z0-9_]*(?:\\[A-Za-z_][A-Za-z0-9_]*)+)\(")
BOUND = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*(?::=|:[^=]*?:=|:\S+\s+)")
_cache = {}


def lines_of(path):
    if path not in _cache:
        out = subprocess.run(["git", "show", f"{REF}:{PREFIX}{path}"], capture_output=True, cwd="C:/Nyasha_Planet/LMX")
        _cache[path] = out.stdout.decode("utf-8", errors="replace").split("\n")
    return _cache[path]


KEYWORDS = {"return", "if", "while", "else", "elif"}


def bound_name(text):
    name = _bound_name(text)
    return None if name in KEYWORDS else name


def _bound_name(text):
    m = re.match(r"^\s*(?:if:|return:|while:)?\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*=", text)
    if m:
        return m.group(1)
    m = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\s*[@A-Za-z_][^=]*?\bintern\(|^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:[^:=]*?Names\\arena_bytes_count\\intern", text)
    if m:
        return m.group(1) or m.group(2)
    m = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\S*\s+\S*Names\\arena_bytes_count\\intern", text)
    if m:
        return m.group(1)
    m = re.match(r"^\s*([A-Za-z_][A-Za-z0-9_]*)\s*:\S+\s*Names", text)
    return m.group(1) if m else None


def uses(path, line, span=14):
    lines = lines_of(path)
    text = lines[line - 1]
    name = bound_name(text)
    if not name:
        return None, []
    found = []
    indent = len(text) - len(text.lstrip())
    for k in range(line, min(len(lines), line + span)):
        nxt = lines[k]
        if nxt.strip() == "":
            continue
        ind = len(nxt) - len(nxt.lstrip())
        if ind < indent and nxt.strip().startswith("---"):
            break
        if re.search(r"\b" + re.escape(name) + r"\b", nxt):
            callee = None
            for m in CALLEE.finditer(nxt):
                if re.search(r"\b" + re.escape(name) + r"\b", nxt[m.end():]):
                    callee = m.group(1)
                    break
            found.append((k + 1, nxt.strip()[:150], callee))
    return name, found


def main():
    rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8", newline=""), delimiter="\t"))
    wanted = set(sys.argv[2:]) or {"unclear"}
    callees = Counter()
    for r in rows:
        if r["class"] not in wanted:
            continue
        name, found = uses(r["file"], int(r["line"]))
        print(f"== {r['file']}:{r['line']} {r['method']}  name={name}")
        if not found:
            print("   no later use found")
        for ln, text, callee in found[:6]:
            print(f"   {ln}: {text}" + (f"   [callee {callee}]" if callee else ""))
            if callee:
                callees[callee] += 1
    print("-- callees the names are passed to (count):")
    for c, n in callees.most_common(80):
        print(f"   {n:4d} {c}")


if __name__ == "__main__":
    main()
