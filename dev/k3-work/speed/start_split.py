#!/usr/bin/env python3
"""start_split.py (speed, 23 December 2026): the samples of the tool's start (deep.c), each sample in ONE category: the first
that matches walking its stack from the innermost function out. A measurement only.  usage: start_split.py BINARY SAMPLES..."""
import collections
import re
import sys

from report import load

CATS = [
    ("sign table of each read (Operations table and its interns)", r"^Operations_arena_(signs_count_to_int|signs_count_text_uses|to_ref_sign_table)|^Operations_arena_signs_count_to_ref_list"),
    ("names: intern a spelling", r"^Names_arena_bytes_count_(intern|find)$|^Names_name_index_text|^Names_name_index_spelling|^Names_text_count_to|^Names_arena_to_ref_name_index_spellings|^Names_arena_name_index_widen_spellings|^Names_chain_spelling"),
    ("names: bind address to name", r"^Names_arena_address_record_bind|^Names_arena_row_to_int_put|^Names_name_index_row_put|^Names_arena_name_index_widen_addresses"),
    ("names: look up by address", r"^Names_"),
    ("cells, records, arena allocation", r"^(Records_arena_description|Graph_arena_parent_count|Arena_arena_count|RuntimeRecords_|Memory_destination_value_count_fill|Records_owner|Ownership_)"),
    ("TYPE descriptions found or made", r"^Types_"),
    ("comments", r"comment"),
    ("characters and tokens", r"^(Text_|Scan_)"),
    ("levels: indentation, lists opened and closed", r"^Reader_state_(run_first_indent|level_first|limit|list_to_int|list_to_ref|kind_head|end_to_int|run_limit|at_first_indent)"),
    ("operations of the expressions (lists, signs, fold)", r"^(Operations_|Fold_)"),
    ("Builder: owed", r"^Builder_arena_structure_at_to_int_owed|^Builder_arena_place|^Builder_arena_level"),
    ("Builder: settle", r"^Builder_arena_structure(_index)?_?(settle|status)"),
    ("Builder: literals to records", r"^(Builder_arena_structure_slot|Literal_|Admission_)"),
    ("Builder: its pass over the cells", r"^Builder_"),
    ("Reader: the elements of a line (dispatch)", r"^Reader_"),
]


def main():
    binary, files = sys.argv[1], sys.argv[2:]
    rx = [(n, re.compile(p)) for n, p in CATS]
    total, cats, half = 0, collections.Counter(), collections.Counter()
    for f in files:
        for inner, outer in load(binary, f):
            chain = [x for x in inner if x]
            total += 1
            in_builder = any(x.startswith("Builder_arena_root") for x in chain + outer if x)
            got = "other (libc and the rest)"
            for name in chain:
                hit = next((n for n, r in rx if r.search(name)), None)
                if hit:
                    got = hit
                    break
            cats[got] += 1
            half["Builder" if in_builder else "Reader and the rest", got] += 1
    print("samples %d in %d runs: %.0f a run (5 ms each)" % (total, len(files), total / len(files)))
    for side in ("Reader and the rest", "Builder"):
        s = sum(v for (a, _), v in half.items() if a == side)
        print("-- %s: %.1f %%" % (side, 100.0 * s / total))
        for (a, n), v in sorted(half.items(), key=lambda kv: -kv[1]):
            if a == side and 100.0 * v / total >= 0.7:
                print("   %5.1f %s" % (100.0 * v / total, n))


if __name__ == "__main__":
    main()
