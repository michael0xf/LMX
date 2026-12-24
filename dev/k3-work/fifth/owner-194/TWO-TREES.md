# Two trees: the facts, and a correction (fifth, 24 December)

**CORRECTION. The claim «in a program's build a kernel module holds fewer cells than the translator reads (L1EmitHeader 14 against 41)» is FALSE. It was my error and is
withdrawn, with everything I built on it.**

Checked now, by the names of the members of the root's modules (`*.lm2` of kernel/ at origin/main against the saved `.lmx`; a script, not a run):
- the saved graph of a program (post_interpreted, product of j194b) and the saved graph of the tool itself (/home/mtk/k3-tool/lmx.lmx) give the SAME result;
- 98 modules stand in both; `L1EmitHeader`: 24 code members (41 cells with comments) in the source, the same members in both saved graphs. The differences my script
  showed (one more member in 11 modules) are lines holding only `)`, which it took for members. No member is missing anywhere it looked.
- How I got the wrong claim: (1) a first count that mistook nesting; (2) in a run-time probe I saw a parent chain «len 14 at 10 → len 11 at 736 → root» and ASSUMED the
  node of 14 cells was the module. I did not check its name. It is not known what it was.

Your five questions:
1. 27 cells: none are missing.
2. Who leaves them out: nobody, as far as this check goes.
3. How wide: see above — no difference in members between the source and either saved graph. Positions cell by cell (with comments and fences) I have NOT compared.
4. The old read from the root (cell 704): not checked.
5. The 12 reds left (platforms_asked, post_timeout, refused_rows_a…g, sljit_int, sljit_wide, thread_names, translate_asked): I have NOT shown that they share one cause.

What stands, from runs (not from reading): with `graph_owner` counting the graph's position and kernel callees handed the root, l1_emit_*, l1_receivers, l1_unit and the two
collision cases went green (58 of 71). Why the kernel rule was needed for them is therefore UNEXPLAINED now. Next I check it by printing names at the failing read,
before any further change.
