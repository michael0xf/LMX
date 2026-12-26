# bare-step: the bare-`@` decision and the field route of an index (haiku, for coder's 223)

BASE: 18faae8e54dfa9a8453a6938821538c5016fb27b (main, kernel 221). Apply with `python apply.py <kernel folder>`; each of the seven blocks must occur once in `kernel/walk.lm2`; a second run changes nothing (checked on a copy of main's walk: equal to the generated walk).

## What the blocks do
- 1-2 (join): a step through a bare `@` with no written value of a known model, and a sys operation under a node, are decided before the steps in `path:`: note 15 (K1, K2), as the join decided.
- 3 (one counter): the literal serial takes `state\array_serial`, not `state\held_serial`, so the two serials do not collide.
- 4 (gate): the held route of an index on a field reached through a pointer asks the Model (`state_type_to_int\bare`: a Structure of the source that no layout declares), not the method. A test-package method (a system method) takes it like a user program.
- 5-7 (dereference): `state_array_cell_to_int\kind` gives the field's kind; for a pointer to an Array (kind 2) the READ is cast through `(cast: (@@) ...)` and dereferenced once before the Array's Structure, and the text closes with `))@)))`. Kind 1 is unchanged.

## Result (tree of main + these blocks)
- Generations EQUAL; kernel C hash 365e6275b6aed8c2.
- Acceptance: 30 of 33 PASS (results.txt).
- Green: bare_* (7 rows), member_bare, member_bare_typed, kw_bare_compound, post_bare_number, repeated_* (4), f04_k1_s1406_01a, f04_k2_s2113_04a, f04_k2_s2207_01a and f04_k2_s2113_02a (15), f04_k3_g0834_02b (11), bug1_exact (0), bug1_exact_size (0), bug1_local_pointer (255), va_y1 (0), va_y2 (0), va_w1 (0: the write `bytes\units[0] := @m`, read back through `bytes`), and main's field_unwritten, _beside, _reaches, _address.
- Red, three:
  1. field_unwritten_called: exit 15; main's row expects `refused:11` (fifth's words for a step through a bare `@` input). With the join it is a field read through a bare pointer whose Structure is not named at the place: 15. This changes main's expectation; I did not change main's table. Opus decides the row.
  2. va_y3 (`length(bytes\units@)`): TCC `'units' undeclared`: the length writer does not take the field's base yet.
  3. va_y4 (`u :@[]@int bytes\units`): refused 15: the view writer does not take a value that is a kind-2 field (it should be a pointer store).

## Not done
- length (va_y3) and view (va_y4).
- The other two copies of the base text, which have no dereference yet: the assignment writer `state_held_field_copy_to_int\assigned` (`h\f := x` for a whole Array field) and the owner text `state_slot_owner_text_to_int` (`pointed_field`).
- The two-axis row `p\units[0][1]`.
- Program route: the translation is right (`program: examples`, `Probe\run()`, exit 0; the output folder must exist). TinyCC needs the runtime's atomic symbols, which the acceptance's flags supply; not compiled here.

## Correction to my earlier reports
I reported that removing the system gate turned the three F04 rows from 15 into 11, and I tried to fix it by declining a bare head, by a Model gate, and by saving the lookup's fields and thirteen counters. None of that helped, because every one of those trees was built on the walk WITHOUT the join (blocks 1-2). With the join in place the gate needs no bare-`@` decline, no Model gate, and no state saving. The 11 was the join's absence.

## Emitter
`apply_222.py` on main (aabbe7ecb3) also has an emitter block (`nested := 0` for a step's second operand). It is not needed: the three bug 1 rows pass without it, and it is not in `apply.py`. Take it out of `apply_222.py` when Opus decides.

## Files
- `apply.py`: the seven blocks.
- `rows.tsv`: the 29 rows as run (28 cases and field_unwritten_called), with their file columns.
- `tests/`, `programs/`: the programs the rows name (`../programs/` is a sibling folder of `tests/`).
- `results.txt`: the run's lines.
