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

## One failing read, measured (l1_emit_header, the variant WITHOUT the kernel rule)
- The abort: «no place for the input out of the method L1EmitDecl\struct_forward_text», in L1EmitHeader\parts\forwards; its lm0_graph is not a node (length garbage).
- Its caller L1EmitHeader\write hands `read(lm0_graph, 40U)`. write's own lm0_graph at run time: a node of 14 cells, cell 10 of a node of 11 cells, which is cell 736
  of the root (798 cells). Parents above that: none.
- The product's saved text: `immutable:` → `L1EmitHeader:` with 41 cells (cell 13 is `write`). So the node write is handed (14 cells) is NOT the module L1EmitHeader,
  whose cell 40 the caller then reads.
- Not yet known: which Structures the 14- and 11-cell nodes are (name lookup through the Thread's and the canonical arena answered nothing), and what the translator
  holds at [736][10]. My point 3 (positions cell by cell) is still not done.

## The 11 translator-in-program cases, measured (refused_rows_a, share over 2e15fd470)
`graph_owner` is asked for the owner of the callee `ShapeLocal\run` (a numbered call; ShapeLocal is the text the program's translator reads and translates, not the program
itself). Climbing its ancestors it meets a Structure of 4 cells whose `parent` is the root of 717 cells, and NO cell of that root (nor of a modifier's block directly
under it) holds it. The method being written and the failing Structure have the same top (the 717-cell root); state.group is 0 there.
Holders, measured (exit inside graph_owner): root 717 cells; ShapeLocal\run (2) → parent (6) → parent (4) → parent = root; neither is reached from the root by its
cells. Who set that parent: translator.lm2, `arena_structure_to_ref_lmx\selected` (sys.translate): a Structure S with no parent is given the program's graph while it
is looked at, and given back after — by design, so that its names are seen upward; it gets no cell in that graph.

## The path is counted from `code_root` (fable_pc's ruling: from the nearest common ancestor): 71 of 71
HOLE, not mended: code of S (under `sys.translate`) that calls a method of the PROGRAM which has a hidden place, whose owner stands above `code_root` by S's `parent`.
I have not found or written a case for it, and have not checked what path is written there.

## The hole, read in the l1 (owner-main/tests/owner_root.lm2, on join199)
The text is `r :int OwnerRoot\Outer\calc()` (with the module's name; `Outer\calc()` alone is refused 15 «name Outer», the same
without share 1; haiku's text declared `Probe\run` and nothing of it was lowered). sys.translate: no errors. In the l1:
- R0 takes `lm0_graph :@KernelLmx Thread\item_to_ref_lmx\graph(thread)`, the program's graph ROOT;
- the path to the hidden place is written `…(…(…(owner_above_to_ref(lm0_graph), 711U), 1U), 0U)`: one step UP first, as from S.
From the root that step gives 0. So the path and the pointer of this l1 disagree: the path is counted from S, R0 holds the root.

## fable_pc's ruling on the hole, tried (dev/k3-work/fifth/hole/, over join199; NOT to lay)
- R0 of a translated Structure takes S as an input `lm0_graph :@KernelLmx` (unit.lm2); a path above S with a LENT parent is an
  entry of `errors` by words and no l1 (walk `based`, arena\lent set by translator.lm2).
- Cases: `owner_given` (the program gives S its parent by sys.changeParent) PASS; `owner_lent` (lent) PASS by the words.
- Of the 73 named: 65. RED by the new words alone: refused_rows_a…g and translate_asked (all 8 PASS on join199 without the two mends).
  So these texts read something above S through the lent parent. Which names, kernel or program, NOT counted: only seen in passing
  «value» (refused_rows_d). Inference, not checked: a path's own writers (`Records\owner_index_to_ref`, `owner_above_to_ref`) are kernel
  methods and are handed their owner above S.

## With the kernel's base (fable_pc's rule 1), over join200: 72 of 73 named
A kernel Structure's path under sys.translate starts at `Thread\item_to_ref_lmx\graph(Thread\ref_lmx\current())` (the stand-in for
the kernel's root); «kernel» = its cell under the root is among the first `kernel_end`. refused_rows_a…g, translate_asked,
owner_lent, owner_given PASS. Red: sljit_int (TCC, «pointer from integer»; opus names it red in join200 itself; not re-run here
without my files). The paths seen under translation (a probe at every path written, not only above S): kernel holders Records,
Thread, Types, Arena, Arrays, Names, …; a PROGRAM place above S refused only in owner_lent (calc of Outer). No third kind seen.
