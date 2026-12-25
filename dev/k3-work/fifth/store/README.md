# The explicit store, slice 1 (fifth, 24 December; over join203 worktree e5183b3b1)
`Shared\p := v` into a POINTER declared without a value (`p :@int`), by a path: its empty record {uninit:T} becomes a record of T, then is written.
The translator hands the TYPE (number of `@`, system base or "" for a Structure) into `Records\owner_index_marks_base_to_ref`; a record that holds a
value is written where it stands. Integers without a value keep their refusal 11 (absent_store, absent_step).
Files: kernel/{walk,layout,records}.lm2; test store_empty (stores twice; it does not read back — reading such a place still refuses «no value to be
read», slice 2; copy_path_stored stays red until then). 136 of 136 named (walk_check, physical, refused_*, root_*, static_*, absent_*, interpreter*,
ownership, shared_ref*, pointer_*, holder_*, post_copy*, callback). No whole table.
Not done: a Structure pointer's record has no target (generic); compound stores (`+=`) still refused.

## Slice 2: the read by a path
A path read of a pointer declared without a value is no longer refused at translation: at run `Records\owner_index_method_filled_to_ref` gives the record a
store made, or stops the program by words (:3522). Cases: store_read (two stores, read back, through a changed cell), store_unread (abort with the words;
the input and method names are empty for a path read), copy_path_stored PASS (the made Thread's copy aims at its own cell). 138 of 138 named, plus
store_unread. NOT yet: a method that names such a place bare (the head places); a path THROUGH a written pointer field (slice 3); `owed`/`aimed` out (4).

## Next, found and NOT mended (25 December, over join205; cases store_bare, store_through are red, not to lay)
- **store_bare** (run stores `Shared\p`, then calls a method that names `p` bare): exit 139. The CALLER reads the hidden input at its head
  (`lm_h1 = …place_declared_to_ref_chosen(…p…)`), before the store in its own body, and passes it on; the empty record read so is garbage. fable_pc's rule
  («filled when first needed; at the head only where no call and no store can run before») is not what the compiled hidden input does. It wants the
  input filled at first need (or a mark that it is filled) wherever a store can precede — the walk's input heads, not the store.
- **store_through** (`link :@Model`, `Shared\link := @Model`): still 11 «no value to be written»: my test of «an empty record that is a pointer's» does not
  take a Structure pointer; not looked into.
- Calls not counted (speed's calls.sh) for slices 1 and 2: they were shared before opus asked.

## WITHDRAWN (25 December): slices 1 and 2 are not to be laid
fable_pc: the book refuses a named store into a place declared without a value, for every TYPE (LMX_semantics 14.1.1, :3361). kernel/ and tests/ above
stay as a record only. declared/: two cases with a declared 0, both red on the base (204): the caller copies a pointer's VALUE at its head (store_bare
139); `Shared\link\v` in kernel code does not compile (store_through).
