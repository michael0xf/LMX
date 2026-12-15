#!/usr/bin/env python3
"""Task p2911 amendment (Request CODER-HELPER-CORPUS-MIGRATION-20261204-13): apply coder's K13
pin actions to dev/acceptance/a4-wide/graph-full-{1..4}.tsv. Only the pin (4th) and entry (5th)
columns change; every other byte is kept. Each edit names the expected old pin and is refused on
any mismatch. Run from the repo root: python -I dev/pointer_forms/helper/p2911/migration13/edit_full_pins.py
"""
import sys

REPO = "C:/Nyasha_Planet/LMX"
FILES = [REPO + "/dev/acceptance/a4-wide/graph-full-%d.tsv" % p for p in (1, 2, 3, 4)]

# name -> (expected old pin, new pin, new entry or None)
EDITS = {
    # class (1): success by book :1599; the pin moves to the intent 0 1 0
    "select_both_one_field": ("1 1 3", "0 1 0", None),
    "select_opened_name_field": ("1 1 3", "0 1 0", None),
    "select_both_one_decl": ("1 1 3", "0 1 0", None),
    "receiving_bare_read": ("1 1 3", "0 1 0", None),
    "declsel_g01": ("1 1 3", "0 1 0", None),
    # class (2): the observed refusal pins
    "select_named_whole": ("0 1 0", "1 1 3", None),
    "select_opened_value_field": ("0 1 0", "1 1 3", None),
    "bind_place_code_autofill_repeat": ("0 1 0", "1 1 2", None),
    "bind_same_level_repeat": ("0 1 0", "1 1 2", None),
    "root_repeat_refused": ("0 1 0", "1 1 2", None),
    "root_occurrence_index": ("0 1 0", "1 1 2", None),
    "declare_merge": ("0 1 0", "1 1 2", None),
    "declaration_site_reference": ("1 1 3", "1 1 2", None),
    # K4: выбор цели -> 1 1 3; раскрытие актуала -> 1 1 4; форма печати -> 0 1 0; the D rows
    "c6_call_argument": ("1 1 5", "1 1 3", None),
    "c6_call_result_type": ("0 1 0", "1 1 3", None),
    "c6_decl_folded": ("1 1 4", "1 1 3", None),
    "c6_effect_after_selection": ("0 1 0", "1 1 3", None),
    "c6_effect_in_expression": ("0 1 0", "1 1 3", None),
    "c6_expr_type_selects": ("0 1 0", "1 1 3", None),
    "c6_sub_argument": ("1 1 5", "1 1 3", None),
    "declsel_b01": ("0 1 0", "1 1 3", None),
    "declsel_b11": ("0 1 0", "1 1 3", None),
    "declsel_b12": ("0 1 0", "1 1 3", None),
    "declsel_g03": ("0 1 0", "1 1 3", None),
    "declsel_t11": ("0 1 0", "1 1 3", None),
    "declsel_t12": ("0 1 0", "1 1 3", None),
    "select_required_hidden": ("0 1 0", "1 1 3", None),
    "select_sub_two_decls": ("1 1 5", "1 1 3", None),
    "select_opened_one": ("0 1 0", "1 1 4", None),
    "select_opened_two": ("0 1 0", "1 1 4", None),
    "declsel_t02b": ("0 1 0", "1 1 4", None),
    "declsel_t03": ("0 1 0", "1 1 4", None),
    "whole_empty": ("0 1 0", "1 1 5", None),
    "construction_shape_controls": ("0 1 0", "1 1 4", None),
    "declaration_site_overlap": ("1 1 3", "1 1 2", None),
    "declared_model_missing": ("2 1 4", "1 1 4", "Case\\run"),
}

found = {}
for path in FILES:
    with open(path, "rb") as f:
        data = f.read()
    ending = b"\r\n" if b"\r\n" in data else b"\n"
    lines = data.split(ending)
    changed = []
    for i, line in enumerate(lines):
        cols = line.split(b"\t")
        if len(cols) < 4:
            continue
        name = cols[0].decode()
        if name not in EDITS:
            continue
        old_pin, new_pin, new_entry = EDITS[name]
        if name in found:
            print("REFUSE %s: already edited in %s" % (name, found[name][0]))
            sys.exit(1)
        if cols[3].decode() != old_pin:
            print("REFUSE %s: pin is %r, expected %r" % (name, cols[3].decode(), old_pin))
            sys.exit(1)
        before = line.decode()
        cols[3] = new_pin.encode()
        if new_entry is not None:
            cols[4] = new_entry.encode()
        after = b"\t".join(cols).decode()
        changed.append((i + 1, before, after))
        found[name] = (path, old_pin, new_pin, new_entry)
        lines[i] = b"\t".join(cols)
    if changed:
        with open(path, "wb") as f:
            f.write(ending.join(lines))
        print("== %s: %d rows changed" % (path.rsplit("/", 1)[-1], len(changed)))
        for ln, before, after in changed:
            print("  line %d" % ln)
            print("    before: %s" % before)
            print("    after:  %s" % after)

missing = sorted(set(EDITS) - set(found))
if missing:
    print("MISSING (no row matched): %s" % ", ".join(missing))
    sys.exit(1)
print("edited %d rows; all %d named rows found exactly once" % (len(found), len(EDITS)))
