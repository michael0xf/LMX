#!/usr/bin/env python3
"""phrases.py: the phrases next to a changed partial example that speak of the old round brackets.

Reads changes.tsv (file, line, before, after) and looks at the changed line, three lines around it and the paragraph that holds it (a
paragraph ends at a blank line). A phrase is: Russian «в скобках», «скобки», «группа из одного», «круглая группа»; English «in parentheses»,
«parenthes…», «a group», «group of one», «round brackets». For each match it writes a row with the proposal the author decides on:
«в квадратных скобках» or «список из одного» (Russian), «in square brackets» or «a list of one» (English). Nothing is changed by this
script; the rows go to phrases.tsv beside it. Run from the root of the checkout, after partial_one.py --write.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RU = re.compile(r"в (?:круглых )?скобк\w*|скобк\w*|групп\w* из одного|круглая групп\w*|одноэлементн\w*", re.I)
EN = re.compile(r"in (?:round )?parenthes[ie]s|parenthes\w*|a group\b|group of one|round brackets?", re.I)


def proposal(word):
    low = word.lower()
    if low.startswith("in ") or "parenthes" in low or "group" in low or "round" in low:
        if "group" in low:
            return "a list of one"
        return "in square brackets"
    if "групп" in low:
        return "список из одного"
    return "в квадратных скобках"


def main():
    rows = []
    with open(HERE / "changes.tsv", encoding="utf-8") as h:
        next(h)
        places = sorted({(f, int(line)) for f, line, *_ in (r.split("\t") for r in h if r.strip())})
    cache = {}
    for f, line in places:
        if f not in cache:
            with open(Path(f), encoding="utf-8", newline="") as h:
                cache[f] = h.read().split("\n")
        lines = cache[f]
        i = line - 1
        start = i
        while start > 0 and lines[start - 1].strip():
            start -= 1
        end = i
        while end + 1 < len(lines) and lines[end + 1].strip():
            end += 1
        window = range(max(0, i - 3), min(len(lines), i + 4))
        seen = set()
        for k in sorted(set(window) | set(range(start, end + 1))):
            text = lines[k]
            for pattern in (RU, EN):
                for m in pattern.finditer(text):
                    key = (k, m.group(0).lower())
                    if key in seen:
                        continue
                    seen.add(key)
                    rows.append((f, k + 1, m.group(0), proposal(m.group(0)), " ".join(text.split())[:240],
                                 "changed line" if k == i else ("same paragraph" if start <= k <= end else "3 lines")))
    with open(HERE / "phrases.tsv", "w", encoding="utf-8") as out:
        out.write("file\tline\tphrase\tproposal\tline text\tnear\n")
        for row in rows:
            out.write("\t".join(str(c) for c in row) + "\n")
    print(f"changed places with a phrase near them: {len({(r[0], r[1]) for r in rows})}; rows: {len(rows)}")


if __name__ == "__main__":
    main()
