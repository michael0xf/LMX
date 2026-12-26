#!/usr/bin/env python3
# check_names.py LABEL (mac-haiku, 26 December 2026): the name that the translator's const refusal prints, for each item-10 row and for part 2
# (p12a, p12b), read from the run logs of build/mac-haiku/occ-cases/LABEL and build/mac-haiku/occ-part2/LABEL. The name is the word after
# the rule's closing parenthesis; it must be the bare name the row writes. The interpreter's words carry no name, so only the translator is checked.
import pathlib, re, sys
root = pathlib.Path("/Users/mtk0xf/nyahska_planet/git/LMX")
label = sys.argv[1]
ROWS = {"item10_p2_const_assign": "value", "item10_p3_const_incr": "value", "item10_p4_const_pair_incr": "field",
        "item10_p5_const_pair_decr": "field", "item10_p6_const_pair_plus": "field", "item10_p9_expr_composite": "field",
        "item10_p10_expr_bare": "value", "item10_p11_double_paren": "field",
        "p12a_runtime_composite": "value", "p12b_runtime_bare": "value"}
DIRS = [root / "build/mac-haiku/occ-cases" / label, root / "build/mac-haiku/occ-part2" / label]
RULE = re.compile(r"\(LMX_semantics :1648\)\s+(\S+)")
bad = 0
for name, want in ROWS.items():
    for d in DIRS:
        p = d / f"tr-{name}.log"
        if not p.exists():
            continue
        t = p.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"^tool: (-?\d+)\s*(.*)$", t, re.M)
        r = RULE.search(m.group(2) if m else "")
        got = r.group(1) if r else "-"
        ok = got == want
        bad += (not ok)
        print(f"{label} {name}: translator prints {got!r}, expected {want!r}: {'ok' if ok else 'MISMATCH'}")
print(f"{label}: {bad} name mismatches")
