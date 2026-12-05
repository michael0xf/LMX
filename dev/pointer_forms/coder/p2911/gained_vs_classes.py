"""Check the rows that turned green in a wide-set run against the classes that were allowed to turn green.

    python -I -B gained_vs_classes.py OLD_ROWS NEW_ROWS OUT.tsv

coder, 4 December 2026. A lead's reading tool for the acceptance of migration -13 (decision K13). The expected sets are
the rows of helper's review `dev/pointer_forms/helper/p2911/MIGRATION-13-REVIEW.md`: class (1) success by the book,
class (2) refusal by the book, class (4a) print drift with an agreeing pin, the K4 table (the pin moved to the answer by
the norm), D2. Prints GAINED-NOT-EXPECTED (a finding: a row turned green that no class allows) and EXPECTED-NOT-GAINED
(a row of an allowed class that is still red: its verdict line is shown). D1 `declared_model_missing` must stay red.
Exit 1 when there is a GAINED-NOT-EXPECTED row or D1 is green.
"""
import sys
from pathlib import Path

MODES = ("interp", "native", "forced")

CLASS_1 = ["select_both_one_field", "select_opened_name_field", "select_both_one_decl", "receiving_bare_read",
           "descriptor_merge", "merge_repeat", "select_receiver_sole_ref", "select_receiver_two_ref",
           "selector_admission", "selector_collision"]
CLASS_2 = ["select_named_whole", "select_opened_value_field", "bind_place_code_autofill_repeat",
           "bind_same_level_repeat", "root_repeat_refused", "root_occurrence_index", "declare_merge",
           "declaration_site_reference"]
CLASS_4A = ["known_data_ambiguous", "merge_held", "merge_nested_part", "copy_declaration_refused", "declsel_b10",
            "selector_ambiguous", "computed_data_named", "data_declared_method"]
K4 = ["c6_call_argument", "c6_call_result_type", "c6_decl_folded", "c6_effect_after_selection",
      "c6_effect_in_expression", "c6_expr_type_selects", "c6_sub_argument", "declsel_b01", "declsel_b11",
      "declsel_b12", "declsel_g03", "declsel_t11", "declsel_t12", "select_required_hidden",
      "select_sub_two_decls", "declsel_g02", "struct_root_declares", "select_opened_one", "select_opened_two",
      "declsel_t02b", "declsel_t03", "declsel_b04", "declarg_a16_ordinary_call_stays_call", "fn_named_supply",
      "named_arguments", "nested_expressions", "node_structure_given", "own_publication", "k1_data_producer",
      "select_form_before_effect", "reference_number_refused", "declsel_g01", "declaration_site_overlap",
      "construction_shape_controls", "whole_empty"]
D2 = ["declsel_b10direct"]
STAYS_RED = ["declared_model_missing"]


def read(rows_dir):
    result = {}
    for part in (1, 2, 3, 4):
        for verdict in (rows_dir / f"graph-part{part}" / "graph-rows").glob("*.verdict"):
            parts = [p.strip() for p in verdict.read_text(encoding="utf-8", errors="replace").split("|")]
            status = parts[1].split() if len(parts) > 1 else []
            result[verdict.stem] = all(f"{mode}=PASS" in status for mode in MODES)
    return result


def main():
    rest = sys.argv[1:]
    if len(rest) < 3:
        raise SystemExit(__doc__)
    base, other, out = read(Path(rest[0])), read(Path(rest[1])), Path(rest[2])
    gained = {n for n in other if other[n] and n in base and not base[n]}
    lost = sorted(n for n in other if not other[n] and n in base and base[n])
    allowed = {}
    for group, names in (("1", CLASS_1), ("2", CLASS_2), ("4a", CLASS_4A), ("K4", K4), ("D2", D2)):
        for n in names:
            allowed.setdefault(n, []).append(group)
    finding = [False]
    lines = []
    print(f"green: old {sum(base.values())}, new {sum(other.values())}; GAINED {len(gained)}, LOST {len(lost)}")
    for n in sorted(lost):
        print(f"  LOST               {n}")
        finding[0] = True
    by_group = {}
    for n in sorted(gained):
        groups = ",".join(allowed.get(n, []))
        by_group.setdefault(groups or "-", []).append(n)
    for groups, names in sorted(by_group.items()):
        print(f"  gained from class {groups}: {len(names)}")
        for n in names:
            print(f"    {n}")
        if groups == "-":
            finding[0] = True
    for n, groups in sorted(allowed.items()):
        if n not in gained:
            text = (Path(rest[1]) / "x").is_file()
            line = "-"
            for part in (1, 2, 3, 4):
                verdict = Path(rest[1]) / f"graph-part{part}" / "graph-rows" / f"{n}.verdict"
                if verdict.is_file():
                    line = verdict.read_text(encoding="utf-8", errors="replace").strip()
            print(f"  EXPECTED-NOT-GAINED {n} (class {','.join(groups)}): {line[:210]}")
            lines.append(f"{n}\t{','.join(groups)}\t{line}")
    for n in STAYS_RED:
        if other.get(n):
            print(f"  FINDING: {n} must stay red (D-101) and is green")
            finding[0] = True
        else:
            for part in (1, 2, 3, 4):
                verdict = Path(rest[1]) / f"graph-part{part}" / "graph-rows" / f"{n}.verdict"
                if verdict.is_file():
                    print(f"  STAYS RED {n}: {verdict.read_text(encoding='utf-8', errors='replace').strip()[:210]}")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print("RESULT:", "FINDINGS" if finding[0] else "every gained row belongs to an allowed class")
    return 1 if finding[0] else 0


if __name__ == "__main__":
    raise SystemExit(main())
