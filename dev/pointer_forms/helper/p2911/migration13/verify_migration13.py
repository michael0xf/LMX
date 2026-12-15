#!/usr/bin/env python3
"""Final independent verification of task -13 deliveries."""
import re

STAGE = "/opt/apps/LMX/build2/opus-lw/stage-linux-s5-09/tests/graph"
OUT = "/mnt/c/Nyasha_Planet/LMX/dev/pointer_forms/sonnet/s5/tests/graph"
K37 = set("c6_call_argument c6_call_result_type c6_decl_folded c6_effect_after_selection "
          "c6_effect_in_expression c6_expr_type_selects c6_sub_argument declsel_b01 declsel_b11 "
          "declsel_b12 declsel_g02 declsel_g03 declsel_t11 declsel_t12 select_required_hidden "
          "select_sub_two_decls struct_root_declares select_opened_one select_opened_two "
          "declsel_t02b declsel_t03 declsel_b04 declarg_a16_ordinary_call_stays_call fn_named_supply "
          "named_arguments nested_expressions node_structure_given own_publication k1_data_producer "
          "select_form_before_effect reference_number_refused declsel_g01 whole_empty "
          "declared_model_missing construction_shape_controls declsel_b10direct "
          "declaration_site_overlap".split())
ANCHOR = "# Migration (K4, coder 4 Dec 2026): "

names = []
for line in open("/tmp/mig13-summary.tsv", encoding="utf-8").read().splitlines()[1:]:
    f = line.split("\t")
    names.append((f[0], f[2]))

bad = 0
for name, ext in names:
    stage = open("%s/%s.%s" % (STAGE, name, ext), "rb").read()
    mine = open("%s/%s.%s" % (OUT, name, ext), "rb").read()
    if name not in K37:
        if mine != stage:
            print("TEXT DRIFT (must be byte-exact):", name)
            bad += 1
        continue
    # the anchor block is removable: stripping the contiguous Migration block restores the stage text
    lines = mine.split(b"\n")
    out = []
    skipping = False
    for l in lines:
        if l.startswith(ANCHOR.encode("utf-8")):
            skipping = True
            continue
        if skipping:
            if l.startswith(b"# "):
                continue
            skipping = False
        out.append(l)
    reduced = b"\n".join(out)
    if name == "declared_model_missing":
        reduced = reduced.replace(b"@FactModel: held @FactValue", b"@: held FactModel FactValue")
    if name == "declsel_b10direct":
        reduced = reduced.replace(b"    shared\\Observed\\seen := call(@(Self\\code))",
                                  b"    shared\\Observed\\seen := fncall(Self\\return; Self\\code)")
        # the patch removed the three fncall description lines; put them back for the comparison
        quotes_end = 2
        removed = [
            "# Проверяет b10direct: функция вызывается своими частями, fncall(Self\\return; Self\\code) -- 7.",
            "# Witness: fncall(Self\\return; Self\\code) calls the function Self through its own parts, its return and its code: the value is 7.",
            "# Norm: the book #call-receivers, #declaration-selection (its table), #admission; the plan #two-kinds-of-receivers-plan item 1; R65-R68, R71, R76; fable R101.",
        ]
        lines2 = reduced.split(b"\n")
        lines2[quotes_end:quotes_end] = [l.encode("utf-8") for l in removed]
        reduced = b"\n".join(lines2)
    if reduced != stage:
        print("ANCHOR-REDUCTION MISMATCH:", name)
        bad += 1

print("checked %d rows; problems: %d" % (len(names), bad))
