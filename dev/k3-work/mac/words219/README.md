# The words of a refused call, the C call's shape, and a string with braces — one apply.py (mac, 25 December 2026; asked by opus)

`apply.py KERNELFOLDER` (walk, unit, layout, native_rows, interpreter), over 219. It takes the place of ../words218, ../shape219 and ../marks220 (the last two are run by it; their READMEs describe them). Tests in `kernel-3/tests`, rows in `ACCEPTANCE-ROWS.tsv`.

THE COST. words218 chose the sentence at the question, and `declared_below` walked the whole graph every time the walk asked «what TYPE has this call» and withdrew it: throws_chain did not end. Now the question keeps the name and the level only (`form_group`), and the sentence is chosen once, in `Unit … refuse`.

MEASURED (macOS, M1; 218 from the seed c668f0e548 / words218 alone / this):
- translation of the tool (lmx): 41.95 / 41.82 / 42.00 s;
- the case throws_chain, whole: 36.92 s PASS / 902.56 s, the tool wrote no C / 18.60 s PASS.

PROOF: generations equal; the C and text of main the same (one translation each, the 218 seed tool against this); 229 neighbouring cases, all pass; own_judge: own not PASS 0. Over 219 (7c4fa9e4ae) as well: apply.py applies, generations equal, 251 neighbouring cases pass, throws_chain among them; own_judge 0.
