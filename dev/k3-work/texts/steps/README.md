# Steps over records of C, in the interpreter (24 December 2026)

Over ../own: `apply.py KERNELFOLDER`, interpreter.lm2. Records of `layout:` only.

- `p + n`, `p - n`, `q - p`, `p[i]` and `p[i]\field`, where p points to a record: the step is the size of the record by its declaration (../sizes).
- An index inside of a path, `unit\stack[i]`, `u\names[i]\path_size`: the field is a pointer, to pointers or to records.
- A path that begins at a cast, `(cast: (@T) x)\field`. Another expression in front of a path is left as it was.

The address rule is the one of before: what the arena does not hold is followed by the program's own text only. `state_holder_to_int recorded` finds how a path begins, `state_holder_place_type_itself_to_int walked` goes its steps.

**Not done**: two indexes in one step, `a\rows[i][j]`; a cast to a Structure of the source in front of a path.

Found by a print over the count: l1_unit, l1_two_routes, definition_collision_check, collision_assertions, join_index, catalogue_text (an index in a path), l1_emit_expr and l1_emit_stmt (a step over records), l1_receivers and numbers_pairs (a path from a cast).
