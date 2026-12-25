# copy (speed, 25 December): the search for a `copy` / `merge` source reads no cell of a level that writes none

Over join204 (`on-join204.patch`: walk.lm2, layout.lm2; the files here are join204's with it).

`state_copy_source_to_int gives` read every cell of every outer level, and compared every label's text with `copy` and
`merge`, for every name looked up. It now asks the level's index of names first (`absent`, as for an import) with the two
words interned once in the walk's state (copy_word, merge_word): neither there, no cell is read.

Proof, input /tmp/k3-tree-opus-in204 (generation 1: the tool of 204): calls 4513 M -> 2940 M (203: 3020 M),
value_type_of 602 M -> 326 M; lmx.lmx the same, lmx.c differs in the hash line only; generations equal; 92 cases of
copy, context, names, levels, import pass, and copy_merge_frame, interpreter_copy, context_chain,
refused_context_chain(_line), include_file (rows from opus/next's table).
