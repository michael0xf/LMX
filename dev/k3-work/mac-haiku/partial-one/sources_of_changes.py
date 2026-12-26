#!/usr/bin/env python3
"""sources_of_changes.py: for each changed place (changes.tsv), the other tracked files that hold the same line of text (HEAD).
A file whose line also stands in a source (a template, a JSON of listings, a source book) is generated from it or copied from it.
Writes sources.tsv: file, line, the other files with the same text (up to five), their count. Reads only, from HEAD."""
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = [r.split("\t") for r in (HERE / "changes.tsv").read_text(encoding="utf-8").splitlines()[1:]]
cache = {}
out = ["file\tline\tcount\tother_files"]
for f, line, before, after in rows:
    key = (f, int(line))
    if key not in cache:
        text = subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
        cache[f] = text
    text = cache[f][int(line) - 1].strip()
    if len(text) < 12:
        out.append(f"{f}\t{line}\tshort\t")
        continue
    hits = subprocess.run(["git", "grep", "-l", "-F", "-I", "--", text], capture_output=True, text=True, encoding="utf-8").stdout.split("\n")
    others = [h for h in hits if h and h != f]
    out.append(f"{f}\t{line}\t{len(others)}\t{' | '.join(others[:5])}")
(HERE / "sources.tsv").write_text("\n".join(out) + "\n", encoding="utf-8")
print(f"rows: {len(rows)}")
