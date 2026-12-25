# The explicit store, slice 1 (fifth, 24 December; over join203 worktree e5183b3b1)
`Shared\p := v` into a POINTER declared without a value (`p :@int`), by a path: its empty record {uninit:T} becomes a record of T, then is written.
The translator hands the TYPE (number of `@`, system base or "" for a Structure) into `Records\owner_index_marks_base_to_ref`; a record that holds a
value is written where it stands. Integers without a value keep their refusal 11 (absent_store, absent_step).
Files: kernel/{walk,layout,records}.lm2; test store_empty (stores twice; it does not read back — reading such a place still refuses «no value to be
read», slice 2; copy_path_stored stays red until then). 136 of 136 named (walk_check, physical, refused_*, root_*, static_*, absent_*, interpreter*,
ownership, shared_ref*, pointer_*, holder_*, post_copy*, callback). No whole table.
Not done: a Structure pointer's record has no target (generic); compound stores (`+=`) still refused.
