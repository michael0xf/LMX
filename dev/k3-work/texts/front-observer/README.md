# front-observer: the first program of the book (mac-opus / texts, 26 December; over 221, 18faae8e54, after ../view-methods and ../block-values; Opus: first of 223)

html/language.en.md, `observer:` with `@:` over `first := @remember`, `second := @accumulate`, and `notify:` that calls `first(value)`, `second(value)`: `observer\demo()` is 11, word for word, compiled and in the interpreter.

## What was missing
1. The Builder made a record of the method's address of `first :@ @remember` only; now of a line under `@:` too (`arena_structure_at_word_bare_over_slot_declared_to_int\made`, one maker for both).
2. A method of no result was told by `:=` only: `total += value` was no act, so the place kept the node. Now every assignment and `++`, `--` (`arena_level_to_int\acts`). Still not told: a method of no result whose body is nothing but a call by a bare name (`relay: accumulate(value)`); the program stops by words when it is called through a place.
3. A call by the bare name of an input of the group, or of a field of a level above, that holds a method: `state_name_cell_owner_to_ref_lmx\bare`.
4. The places of the levels around the method (`last`, `total`). The call is written
   `(first = remember ? remember(value, .., lm_last, lm_total) : lm_field_0\call(first, value, ..))`:
   where the place still holds the method of its declaration, it is the direct call, with the active owner's places (LMX_semantics 17.2); one comparison is all it costs. Another method goes the way of every field call. One that takes places of the levels around it and is reached there by its address alone stops by words (`arena\code_hidden`, kernel/native_rows.lm2 standing): no silent number.
5. A block of one line, `@: second := @accumulate`: a run of `@` ends at an assignment (seven readers).
6. The number that a pointer had in the memory of the tool was written into the C as the first value of such an input: the C changed from run to run. Now 0.
7. The interpreter: the call by a bare name, and a finished value in a block of the method's own group.

Eight rows, all right by a kernel of one step, five programs of them in the interpreter.
Left with plan item 33: ../entries/open (entry_own_through, entered_same_input, entered_helper).
Next of the family: `sumPtr(b := 3, a := 2)` through a place of the root with a signature (examples).
