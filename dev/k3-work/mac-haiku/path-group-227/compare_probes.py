#!/usr/bin/env python3
# compare_probes.py (mac-haiku, 27 December 2026): the translator's answers of the catalogue on 225, before (the base snapshot) and after (the
# snapshot with the three places changed), compared name by name. The methods that translate today are those with status 0 and translation C
# on the base. Prints the counts and every name whose answer differs. Rows come from probe_translate.py (build/mac-haiku/pg-*/rows.tsv).
#   python3 -B compare_probes.py BASE_ROWS.tsv AFTER_ROWS.tsv
import sys


def load(path):
    rows = {}
    with open(path, encoding="utf-8") as handle:
        next(handle)
        for line in handle:
            index, name, family, api, status, translation = line.rstrip("\n").split("\t", 5)
            rows[(name, api)] = (status, translation, family)
    return rows


base, after = load(sys.argv[1]), load(sys.argv[2])
same_keys = sorted(set(base) & set(after))
only = sorted(set(base) ^ set(after))
translates = [key for key in same_keys if base[key][0] == "0" and base[key][1] == "C"]
differ = [key for key in same_keys if base[key][:2] != after[key][:2]]
print(f"variants: base {len(base)}, after {len(after)}; in both {len(same_keys)}; only one side {len(only)}")
print(f"translate today on 225 (status 0 and C on the base): {len(translates)}")
print(f"translation answers equal before and after, all variants: {len(same_keys) - len(differ)} of {len(same_keys)}")
print(f"translate today and still translate after: {sum(1 for key in translates if after[key][:2] == ('0', 'C'))} of {len(translates)}")
for key in differ:
    print(f"DIFFERENT {key[0]} {key[1]}: base {base[key][0]} {base[key][1][:110]} | after {after[key][0]} {after[key][1][:110]}")
for key in only:
    print(f"ONLY ONE SIDE {key[0]} {key[1]}")
for key in translates:
    print(f"TRANSLATES {key[0]} {key[1]}")
