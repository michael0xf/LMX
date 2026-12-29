#!/usr/bin/env python3
"""verify_book.py RESULT.json... (haiku, 28 December 2026): checks the eight result files of the book reading: every sample once, the
expectation values, and that each quoted sentence is found verbatim in the books (html/LMX_grammar.en.md, html/LMX_semantics.en.md,
docs/DECISIONS.md). Prints the counts; quotes that are not found are listed."""
import io, json, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
BOOKS = [os.path.join(ROOT, p) for p in ("html/LMX_grammar.en.md", "html/LMX_semantics.en.md", "docs/DECISIONS.md")]
TEXT = {p: io.open(p, encoding="utf-8").read() for p in BOOKS if os.path.exists(p)}
INVENTORY = os.path.join(ROOT, "dev/k3-work/finder/PARSER-SAMPLES-INVENTORY-20261228.tsv")
names_inv = [l.split("\t")[0] for l in io.open(INVENTORY, encoding="utf-8").read().splitlines()[1:] if l]
items = []
for path in sys.argv[1:]:
    items += json.load(io.open(path, encoding="utf-8"))
names = [x["name"] for x in items]
print("items", len(items), "unique", len(set(names)), "inventory", len(names_inv), "missing", sorted(set(names_inv) - set(names)), "extra", sorted(set(names) - set(names_inv)))
expect = {}
for x in items:
    expect[x["expect"]] = expect.get(x["expect"], 0) + 1
print("expect:", expect)
print("place_governs:", {v: sum(1 for x in items if x["place_governs"] == v) for v in ("yes", "no")})
norm = lambda s: re.sub(r"\s+", " ", s).strip()
not_found, found = [], 0
for x in items:
    s = norm(x.get("sentence", ""))
    if not s:
        continue
    if any(norm(t).find(s) >= 0 for t in TEXT.values()):
        found += 1
    else:
        not_found.append((x["name"], s[:110]))
print("quotes verbatim in the books:", found, "not found:", len(not_found))
for n, s in not_found[:30]:
    print("  NOT FOUND", n, "|", s)
