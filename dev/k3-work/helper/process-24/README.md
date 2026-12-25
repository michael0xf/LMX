# The 24 rows of the trial builder in the j200b process

Base: the tree f15eab394 (kernel and tests identical to Opus's j200b checkout). The only difference is the trial builder (`dev/k3-work/helper/trial/builder.lm2`, with the owed and aimed calls removed at builder.lm2:111-113). Tool: the acceptance tool of the fast check, generation 3 (`generations/b/3/lmx`, sha256 283a232d…), built from the generation-1 seed tool sha256 44ffc464… (the same as j200b's generation 1). This run did not set `LMX_CASE_WAY`, so it is the long way. The whole table will be run the short way, as j200b.

Columns of `table.tsv`. `group` is the helper's grouping:
- B: `a form is not written yet: the field is a declaration that is not one record link` (exit 15, at translation).
- C: `a path through a pointer field of the graph model` (exit 15, at translation).
- D: the writer answers 0 for a field aimed at run time (`sys.fromLmx`, sys.lm2:20 → l1_graph.lm2:113 → builder.lm2:22 → arena_root_from, owed and aimed at builder.lm2:111-113); exit 4 or 5.
- A_E: fails only with generation 2 (the seed-built product 1, which differs from product 2 by 2 lines of C); passes with generation 3.
- both_red: `pair`, red on j200b too.
- pass_both: passes on both.
