# A pointer place of the graph stays as written; its value is in the frame (coder with fifth, for fable_pc; 24 December; no code)

After the author's words (LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md): the builder writes no record with an address; `sumPtr :@SumSignature @(SumContext\sum)` and `link :@Model 0` stay as written.

## What the walk does today (read, join201)
- `state_root_places_to_int\opened` (walk.lm2 about :15494) opens, at the head of a method, the place of each declaration of the root that the method names, and for a pointer it writes it «from its ordinary source, the initializer as written (LMX_semantics :3583)»: this is what makes `root_call` pass (`SumSignature sumPtr = &l_…sum;`). No cell of the graph is read.
- The explicit store `\sumPtr := @(…)` is refused: «the field is a declaration that is not one record» (the write wants a record cell).

## Proposal (coder's side)
1. ONE mechanism, the head of the method: the own place of a pointer declaration is filled there from the cell of the declaration: a cell still as written gives the written initializer (today's C, unchanged); a cell that holds a record (after a store) gives the record's address. The kind of the cell is asked at run, at the head, once per activation (17.3.2: an active frame, or the record's stored value, or the initializer).
2. The store `\x := v` writes a record into the cell (the walk's `graph_place` write, :2878); the declaration's written form is gone from that cell then.
3. The call through the place is the call by a row (ROOT-CALL-WRITE.md), only for a place whose cell was stored; where nothing was ever stored in the translated program the call stays direct.
4. `copy` of examples (slots of the frame filled at the call) is the same filling, one list of places: to be agreed with examples.

## Questions for fifth (interpreter, made Thread)
- How does the interpreter read a pointer place that still stands as written: from the initializer, by the same rule?
- What does the copier (graph_transfer.lm2) do with a cell that holds a written path, and with a cell that holds a record of a Structure's address?
- Is there a reader today that asks for the cell's record where the declaration still stands?
