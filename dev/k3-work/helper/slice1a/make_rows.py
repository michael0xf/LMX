#!/usr/bin/env python3
# make_rows.py (helper, 29 December 2026; coder's request, slice 1a): writes rows.tsv next to the programs folder. The target's fields are in another order
# (Model n 7, k 3; target k 4, n 9). Compiled rows (Probe\run, CoordinateProbe\run, Again\run) and root twins (-). Expectations are the page's NOW (slice 1a):
# 15 = refused by words, 11 = refused at the access by its name, abort = the exit of a refusal on the spot is not known here, a value = the read or the exit.
# Nothing is run here: the rows are for the acceptance run later.
import os

HERE = os.path.dirname(os.path.abspath(__file__))

HEADER = [
    "# slice 1a (helper, 29 December 2026; coder's request, the paragraph Rows for G of dev/k3-actors/fable/STRUCTURE-AND-MODEL-20261225.md and one row per place).",
    "# The target's fields are in another order: Model n 7, k 3; target k 4, n 9 (T01: x, y in the model; y, extra, x in the candidate).",
    "# Places: parameter, graph field, reassignment, element [2]@Model, result (read, write, reread). Coder's addendum: an element, a graph field and a result have",
    "# no candidate: they are steps by name, not refusals. The formal and the reassigned bound local read through the table of the field addresses (opus, 29 December):",
    "# their compiled rows expect the VALUE (as their twins do), not 15; 15 is kept only where the page refuses (s1a_g6_run). Compiled rows and root twins (-).",
    "# Expectations are the page's NOW (slice 1a: tier 2): 15 = refused by words, 11 = refused at the access by its name, abort = the exit of a refusal on the spot",
    "# is not known here. Predictions to be checked by the acceptance run; nothing is run here.",
    "# format: case, test file, entry, expected exit, note (tab-separated, as tools/lmx_dev/acceptance_cases.tsv)",
]

ROWS = [
    ("s1a_param_run", "param_run", "Probe\\run", "95", "formal p :@Model receives @Scrambled: the table of the field addresses gives n: reads 9, writes 5, reread 5 (the twin's value)"),
    ("s1a_param_root", "param_root", "-", "95", "root twin: p :@Model 0, p := @Scrambled; reads 9, writes 5, reread 5"),
    ("s1a_graph_run", "graph_run", "Probe\\run", "95", "graph field ref :@Model: a step by name (coder b/c): H\\ref := @Scrambled, read 9, write 5 into Scrambled"),
    ("s1a_graph_root", "graph_root", "-", "95", "root graph place ref by name"),
    ("s1a_reassign_run", "reassign_run", "Probe\\run", "95", "bound local p :@Model @Model assigned @Scrambled: the table of the field addresses gives n: 95 (the twin's value)"),
    ("s1a_reassign_root", "reassign_root", "-", "95", "root twin: the interpreter assigns by name"),
    ("s1a_elem_run", "elem_run", "Probe\\run", "95", "element [2]@Model with another order (coder b): read 9, write 5, reread 5"),
    ("s1a_elem_root", "elem_root", "-", "95", "root twin of the element"),
    ("s1a_elem_bad_run", "elem_bad_run", "Probe\\run", "11", "element (coder a): xs :[2]@Model [@Model @Bad], Bad has no n: refused at xs[1]\\n, named n"),
    ("s1a_elem_bad_root", "elem_bad_root", "-", "abort", "root twin of the refusal by name: the exit of a refusal on the spot is not known here"),
    ("s1a_elem_swap_run", "elem_swap_run", "Probe\\run", "92", "element reassigned to @Other between two reads (coder c): 9, then 2: the field is found again"),
    ("s1a_elem_swap_root", "elem_swap_root", "-", "92", "root twin of the element reassignment"),
    ("s1a_result_run", "result_run", "Probe\\run", "95", "result of Maker\\make taken by m :@Model: read 9, write 5 (a result has no candidate: a step by name)"),
    ("s1a_result_root", "result_root", "-", "95", "root twin of the result"),
    ("s1a_result_pass_run", "result_pass_run", "Probe\\run", "9", "result of a call handed on to Reader\\get (coder d): p\\n reads 9 by name"),
    ("s1a_result_pass_root", "result_pass_root", "-", "9", "root twin: Pick\\of(Reader\\get(Maker\\make()))"),
    ("s1a_g1_run", "g1_run", "CoordinateProbe\\run", "189", "Rows for G, T01 with the view handed to Consume\\touch: the table of the field addresses gives x and y: 189 (4797 mod 256); the second call is in s1a_t01_second_run"),
    ("s1a_g1_root", "g1_root", "-", "189", "root twin: 4797 mod 256"),
    ("s1a_g2_run", "g2_run", "Probe\\run", "46", "Rows for G: @Own (tier 0) and @Longer (tier 1) both handed to Consume\\touch: the table gives the fields: 12 + 34 = 46 (the twin's value)"),
    ("s1a_g2_root", "g2_root", "-", "46", "root twin: 12 + 34"),
    ("s1a_g3_run", "g3_run", "Probe\\run", "9", "Rows for G: the view handed on twice (Outer\\pass, Inner\\read): the table gives n: 9 (the twin's value)"),
    ("s1a_g3_root", "g3_root", "-", "9", "root twin"),
    ("s1a_g4_run", "g4_run", "Probe\\run", "9", "Rows for G: the handed pointer stored into the graph field kept := p, read by its name: 9 (the twin's value)"),
    ("s1a_g4_root", "g4_root", "-", "9", "root twin: the store by name, read 9"),
    ("s1a_g5_run", "g5_run", "Probe\\run", "9", "Rows for G: a result of a handed pointer (Chooser\\pick), the field read by its name: 9 (the twin's value)"),
    ("s1a_g5_root", "g5_root", "-", "9", "root twin: m := s by name"),
    ("s1a_g6_run", "g6_run", "Probe\\run", "15", "Rows for G: a candidate without y handed to Consume\\read: 15 by words"),
    ("s1a_g6_root", "g6_root", "-", "11", "root twin: view\\y at root refused by its name: 11 (the Model has y, the candidate lacks it)"),
    ("s1a_g7_run", "g7_run", "Probe\\run", "94", "Rows for G, the last row: no such admission, 9 * 10 + 4; its C must be byte-equal to the kernel's ready C (translation check, not run here)"),
    ("s1a_g7_root", "g7_root", "-", "94", "root twin"),
    ("s1a_t01_run", "t01_run", "CoordinateProbe\\run", "189", "T01 of the book (9.1.2): 4797 mod 256"),
    ("s1a_t01_root", "t01_root", "-", "189", "root twin of T01"),
    ("s1a_t01_second_run", "t01_second_run", "Again\\run", "69", "T01, the second call: 9797 mod 256"),
    ("s1a_t01_second_root", "t01_second_root", "-", "69", "root twin of the second call"),
]

out_path = os.path.join(HERE, "rows.tsv")
with open(out_path, "w", encoding="utf-8", newline="\n") as f:
    for line in HEADER:
        f.write(line + "\n")
    for case, name, entry, expected, note in ROWS:
        f.write("\t".join([case, "programs/" + name + ".lm2", entry, expected, note]) + "\n")

missing = [name for _, name, _, _, _ in ROWS if not os.path.exists(os.path.join(HERE, "programs", name + ".lm2"))]
print("rows: %d; programs missing: %s" % (len(ROWS), missing if missing else "none"))
