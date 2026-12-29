# The part of the copier (graph_transfer.lm2), for Astra (mac-opus, 29 December 2026; judged by fable_pc)

1. **An empty word beside a Structure says nothing of it** (LMX_semantics 9.3.4: a modifier receives a value or a declaration). Take the reading of the
   neighbours out of `arena_node_to_int_retained\rootless` and `\qualified`: only a Structure ABOVE counts. A branch under both words is written
   `independent:` → `immutable:` → `Branch:`. Rows: ACCEPTANCE-ROWS-beside.tsv; the programs are beside this page.
2. **The marks of the copy are set by the copier**, by the written form in the copy, into the sets of the DESTINATION arena. One call for each copied
   Structure when its cells and their names are all in place: `ModifierMarks\arena_block_to_int\laid(destination node)`. It returns 0 at once where the name of
   the node is no word of a modifier, and 1 where memory is short. Marks are never carried from the source, and a shallow `copy` sets none.
   The module is `kernel/modifier_marks.lm2` (step 1, apply.py; not built yet: wait for the word that it is proved).
3. The judge: for every address of a merge, of a made Thread and of a letter the sets answer as the climb by `parent` does (mac-haiku's program).
