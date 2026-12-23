#!/usr/bin/env python3
"""make_chains8.py (helper, 22 December 2026): writes instrument_chains8.py, the eight-frame variant of instrument_chains.py, by
exact text substitutions (every count of the chain is 8, the dump writes eight addresses). usage: make_chains8.py (run in WSL)."""
import os

here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "instrument_chains.py"), encoding="utf-8").read()
subs = [
    ("probe_site_key[PROBE_SITES][5]", "probe_site_key[PROBE_SITES][8]"),
    ("uintptr_t ret[5];", "uintptr_t ret[8];"),
    ("for (k = 0; k < 5; k++) {\\n\"\n               \"        ret[k]", "for (k = 0; k < 8; k++) {\\n\"\n               \"        ret[k]"),
    ("for (k = 0; k < 5; k++) {\\n\"\n               \"        h = ", "for (k = 0; k < 8; k++) {\\n\"\n               \"        h = "),
    ("for (k = 0; k < 5; k++) probe_site_key[p][k] = ret[k];", "for (k = 0; k < 8; k++) probe_site_key[p][k] = ret[k];"),
    ("for (k = 0; k < 5; k++) {\\n\"\n               \"            if (probe_site_key", "for (k = 0; k < 8; k++) {\\n\"\n               \"            if (probe_site_key"),
    ("for (k = 0; k < 5; k++) {\\n\"\n               \"            if (probe_site_key", "for (k = 0; k < 8; k++) {\\n\"\n               \"            if (probe_site_key"),
    ("site %llu %llx %llx %llx %llx %llx", "site %llu %llx %llx %llx %llx %llx %llx %llx %llx"),
    ("(unsigned long long) probe_site_key[p][4]);",
     "(unsigned long long) probe_site_key[p][4], (unsigned long long) probe_site_key[p][5],\\n\"\n"
     "               \"                    (unsigned long long) probe_site_key[p][6], (unsigned long long) probe_site_key[p][7]);"),
    ("five nearest return addresses", "eight nearest return addresses"),
    ("five callers", "eight callers"),
]
out = src
for old, new in subs:
    n = out.count(old)
    if n == 0:
        print("not found (skipped):", old[:60].replace("\n", " "))
        continue
    out = out.replace(old, new)
    print("replaced %d: %s" % (n, old[:60].replace("\n", " ")))
with open(os.path.join(here, "instrument_chains8.py"), "w", encoding="utf-8", newline="\n") as f:
    f.write(out)
print("k < 5 left:", out.count("k < 5"), "k < 8:", out.count("k < 8"))
