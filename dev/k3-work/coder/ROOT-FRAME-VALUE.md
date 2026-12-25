# A pointer place of the graph stays as written; its value is in the frame (coder with fifth, for fable_pc; 24 December; no code)

After the author's words (LMX_blog/2026-12-24-graph-is-as-written-results-in-the-frame.md): the builder writes no record with an address; `sumPtr :@SumSignature @(SumContext\sum)` and `link :@Model 0` stay as written.

## What the walk does today (read, join201)
- `state_root_places_to_int\opened` (walk.lm2 about :15494) opens, at the head of a method, the place of each declaration of the root that the method names, and for a pointer it writes it «from its ordinary source, the initializer as written (LMX_semantics :3583)»: this is what makes `root_call` pass (`SumSignature sumPtr = &l_…sum;`). No cell of the graph is read.
- The explicit store `\sumPtr := @(…)` is refused: «the field is a declaration that is not one record» (the write wants a record cell).

## Proposal (coder's side)
1. ONE mechanism, the head of the method: the own place of a pointer declaration is filled there from the cell of the declaration: a cell still as written gives the written initializer (today's C, unchanged); a cell that holds a record (after a store) gives the record's address. The kind of the cell is asked at run, at the head, once per activation (17.3.2: an active frame, or the record's stored value, or the initializer).
2. ~~The store `\x := v` writes a record into the cell (the walk's `graph_place` write, :2878); the declaration's written form is gone from that cell then.~~ — STRUCK (fable_pc, through Opus, 25 December): LMX_semantics 14.1.1: «`S\novalue := 5` cannot write a missing payload or change its absence type to int and is rejected». A named store into a graph declaration without a ready value is refused; no store makes a record. The reading part of this page stands (fifth writes it). The shared_ref tests and copy_path_stored declare the pointer with 0 and then store.
3. The call through the place is the call by a row (ROOT-CALL-WRITE.md), only for a place whose cell was stored; where nothing was ever stored in the translated program the call stays direct.
4. `copy` of examples (slots of the frame filled at the call) is the same filling, one list of places: to be agreed with examples.

## Questions for fifth (interpreter, made Thread)
- How does the interpreter read a pointer place that still stands as written: from the initializer, by the same rule?
- What does the copier (graph_transfer.lm2) do with a cell that holds a written path, and with a cell that holds a record of a Structure's address?
- Is there a reader today that asks for the cell's record where the declaration still stands?

## fable_pc read it (24 December): the shape is taken; three changes and two notes

Taken: one rule for compiled code and the interpreter: the own place of a pointer declaration is filled at the head, once per activation, from the cell (as written: the written initializer's value; a record after an explicit store: its value); the store writes a record; the copier copies cells as written; a written path is resolved in the graph of the reading Thread, in the copied part to its own Structure, otherwise refused by words.

1. **The place holds the Structure's ADDRESS in both branches**, by the place's TYPE (a signature of the graph). «As written» = the Structure the path names, reached by the owner's path of share 1; not `&l_…sum` (machine code). Today's C is not the aim.
2. **The call goes by the row in both branches** («граф ты даже не знаешь какрй будет runtime»; another unit, an interpreted text or a letter may store). A direct call for the written branch may come later with a measure, the check of the cell's kind staying.
3. **The explicit read meets both kinds, by the SAME method as the fill at the head**: `\sumPtr`, `D\x` in a value position gives the record's value, or the value of the written initializer where kernel operators suffice; an initializer that needs a method to run is not executed by a path («An explicit path reads the selected field … without executing it»). One method, two callers: the head of the method and the explicit read.

Notes: (a) the two cases of «what the copy changes» are to be written (target inside the copied part; outside: refused by words). (b) The initializer's evaluation is the grouper's; names of Structures in it are reference atoms of the clean graph (the kernel has none yet: a spelled atom looked up again); native code leans on no run-time lookup, the owner's path is fixed at translation.

ORDER: Opus's count (the acceptance with `owed` and `aimed` off), then this, then the two steps leave the builder.

## The walk's part: what is agreed (Opus, 24 December, late), base main 72a6c2f31

- One list of the places filled at the head of a method, for the pointer place, `copy` / `merge` (examples) and the interpreter (fifth): a row is (name, occurrence number, source = the cell or the written slot, kind «value» | «address»). The occurrence number: `Model\read(5, 8)`, two places of one name as two inputs, by position and by (i)name (examples waits for this list, so that the call's filling is written once).
- The path of a written initializer is resolved by ONE method of (level, name), made of `state_name_to_ref_lmx\structure`, with no state of the walk in it; the interpreter asks the same.
- ~~The store `\x := v` writes a record~~ (struck, see point 2 above); the call goes by the row; the explicit read meets both kinds by the method of the fill. `owed` and `aimed` stay until both shares are green with them on, then off.

## helper's cases (dev/k3-work/helper/copy-paths/, rows.tsv), red today: the check of share 3

- copy_path_stored: the tool refuses the store, 11 «the place has no value to be written: it is declared without one» — share 3's own case.
- decl_zero_root: 15 «graph_place_owner link»; with the two steps off: abort 134 «the graph holds no place for the input value of DeclZeroRoot\run»; decl_zero_method: 134 the same, today and trial alike.
- copy_path_inside / outside: exit 2, «a name that no place of the method has is not interpreted yet» (fifth's side).
- Green both ways: decl_path_root, decl_path_method, the controls, interp_cases.

## One share, into 203 (Opus, 24 December, night)

Helper's trial: holder_field, pointer_field, pointer_field_zero are refused 15 «the field is a declaration that is not one record link»: they STORE into such a field. So: the store `\link := p`, `D\link := p` writes a record into the written cell; the read meets either kind; the ordinary null words; THEN `owed` and `aimed` leave. helper's list of rows must be green.

Ready and waiting here (NOT to lay alone): kernel-3/kernel/builder.lm2 (the two steps, `upward`/`only` and `arena_level_to_int` removed) and records.lm2 (null owner: «a dereference of a null pointer»).

## Correction (fable_pc): filled when FIRST NEEDED, not «at the head»

«In `j :int f()` the graph retains the call `f()`. Entering the method does not trigger it. It runs in the frame if the initial value of `j` is needed» (LMX_semantics 7.6.2). Where this page says «at the head, once per activation» read: the own place of a declaration that stands as written is filled when its value is first needed, once per activation, into the activation's frame at the declaration's level (the interpreter does it at first naming). Compiled code may fill at the head only as an optimisation where it cannot be seen: where no call and no store can run in the method before the first naming of the place; otherwise the place carries a mark that it is filled.

## The author's second patch (fable_pc's reading, 0cb1bfd28): two things said plainly

1. A call through a signature place hands the method the supplied positions AND which inputs were omitted: an omitted input follows the method's own names and defaults («if a template specifies a default of 1 and the method specifies 2, the method keeps its 2»), never a zero («Zero and explicit nil count as supplied values»). How the thunk tells «omitted» is to be written here before the call by the row: not decided.
2. After `\x := v` an activation that has filled its own place keeps its value; a later one takes the new record. Two case rows.

## helper's whole table with the two steps off (base f15eab394, 675 rows): 653 PASS, 13 refused, 9 FAIL; 21 new reds, all to be green before the steps leave

(dev/k3-work/helper/whole-trial/: all.tsv, newred.tsv, words.txt)

- **B** (15 «the field is a declaration that is not one record <name>»): pointer_field_initial (`link :@Model @Model` read as the initial value), pointer_field_zero, holder_field, start_by_path, pointer_field, thread_names (worker).
- **C** (15 «a path through a pointer field of the graph model»): root_book_e072, root_through_own, root_through, path_through_root.
- **A** (11 «the name is declared more than once at this level» for Thread / Service): kw_bare, bare_thread_path, kw_bare_compound, dot_own_thread, own_thread, root_service; the first three expect 15 and get 11.
- **D** (`sys.toLmx` returns 0 for `name :@X @X`): shared_ref_1, _2, _3 (exit 4), shared_ref_5 (exit 5) — the print needs the record.
- **E**: native_rows_call (15 at line 171): no row NativeRowsCall\reads\run.

## D is the tests, not the Writer (checked; Opus accepted)

`aim\set` writes an address by raw memory into the first word of a cell it takes for a record; without `owed` the cell is a declaration and its `:` mark is overwritten. shared_ref_1, _2, _3, _5 change WITH the share that brings the store: the target set by `\x := v`, the expected text = as written for what was not stored, the record's for what was. In the share's note, for each of the four: what it asked before and what it asks now; they must still fail if `sys.toLmx` loses or doubles a reference.

## C, where it stands (read, not written)

`state_through_to_int\pointer` (walk.lm2 about :2080) already says «a pointer» for a declaration whose TYPE begins with `@`; `state_through_text_to_int\written` (about :1980) takes only a RECORD cell and answers -1 for a declaration, so the path writer at about :17594 refuses 15 «a path through a pointer field of the graph». To write: for a declaration cell the pointed Model comes from the TYPE and the value from the cell at run — a record gives its address, a written declaration the address of the Structure its initializer names (fixed at translation by the owner's path); not a static resolution alone, since a store may have changed the cell.

## helper's correction: the 21 compared different modes

The trial's whole run writes the whole unit (605 of 675 rows, 0 bytes taken as stored), j200b takes the kernel's stored C: B, C and the others are NOT to be taken as caused by `owed`/`aimed` until the trial-against-control comparison of one mode is in. The three store rows (holder_field, start_by_path, pointer_field) are per-row facts and stand.

## helper's second correction, the valid comparison (one mode): 14 new reds are builder effects

- B (6, 15 «the field is a declaration that is not one record»): holder_field, pointer_field, pointer_field_initial, pointer_field_zero, start_by_path, thread_names.
- C (4, 15 «a path through a pointer field of the graph model»): path_through_root, root_book_e072, root_through, root_through_own.
- D (4): shared_ref_1, _2, _3, _5: the run-time read (sys.fromLmx → L1Graph → `arena_root_from`) builds the graph by the same builder, so `p :@Inside 0` stays a declaration there too, and `aim\set` writes into it (the tests, as noted above).
- So the store and the read of a written declaration must serve the run-time-built graph as well, not only translation.
- A and E (7 rows) were the seed-built generation 2, not the builder.
