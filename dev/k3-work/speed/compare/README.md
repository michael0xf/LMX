# Plan 72, step c: the comparing build (2 January; over /tmp/k3-tree-opus-hn234)

`apply.py` (not for release): every address the translator writes by the path from the root (`graph_owner`, every level) is wrapped in `Records owner_place_to_ref same`, which compares it with `arena\graph_base + offset`, the offset taken at the compilation (`Arena position`, now only INSIDE the graph's chunk); a difference names the place and stops.
First comparison: generations 2 = 3; data_rows and callback pass; **143 comparisons written** in the kernel's C; translating the kernel the tool **made 407 629 comparisons, none differed** (`count.sh`).
Found on the way: `Walk node_kernel of_the_kernel` answers no for these nodes, so the condition is the chunk alone.
Not yet: the acceptance table; the climbs written by `state_owner_text_size_to_int based` from `lm0_graph` on their own (only where graph_owner passes through it); the run of a program built over the kernel beyond data_rows.

Control (`control.sh`, every offset +8): generation 3 STOPS, exit 134, «place differs: … by offset 13479192»: the comparison catches a shifted offset. Listing of all climbs and ~60 instance rows: dev/k3-work/finder/COMPARE-72C-20270102.md (58 lines with a comparison, 105 without, approximate).

**With the lone climbs of `based` also compared** (speed-cmp4): generations equal, 175 comparisons written; of 242 path expressions of the translator on `lm0_graph` (`covered.py`) 126 are compared, **116 are not: all of one shape** — a climb of 2–3 levels read by `index_input_to_ref_read` at cells 232–347 (`tops.py`): the climb ends at the ROOT, whose record and cell list stay in the mutable chain, outside the graph's chunk (sonnet): there is no `base + offset` for it; the code can take the root's own pointer (one a process, set at start). Inference from the cell numbers, not checked in the walk.
