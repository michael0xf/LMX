# root_call_write: `\sumPtr := @(SumContext\sum)`, then a call (coder, 24 December; design agreed, no code yet)

Today on join199 (tool t199): `root_call` 0; `root_call_write` 15 «the field is a declaration that is not one record sumPtr».
Each method copies the root declaration into a local C variable (`SumSignature sumPtr = &l_…sum;`): the graph's cell is not read.

## Agreed with fifth (one letter, after fable_pc COMPILED-CODE-AND-THE-GRAPH-20261224.md)
- The cell of a place whose declared TYPE is a signature of the graph (`@`, `lmx`) holds the Structure's address, by the TYPE, not by what is inside.
- The call: actuals as addresses of the values (as interpreter.lm2 about :5201), `int` result and failure,
  `Calls\row_thunks_count_actuals_result_failure_graph\call(Tables\arena_key\native_row(arena, address), c.lm_native_thunks, count, actuals, &result, &failure, graph)`.
- `graph`, the last argument, is the `parent` of the referred Structure, read at the call (share 1: a method gets its owner), not the caller's `lm0_graph`.
- The arena is the running Thread's only. No row, or the thunk answers 1 (also for takes & 6: hidden places or throws): a failure told by words with the name, never a jump.
- Write it as ONE method of the walk that takes the expression of the Structure's address; fifth calls it at the other places.

## Parts
1. The root declaration's cell as one record with the method Structure's address (builder and the graph commands).
2. The method of the call by row (walk).
3. The read in a method and the write `\sumPtr := @(…)` on that cell; a write in one method is read in another.
4. Cases: root_call and root_call_write, from programs/ and from tests/.
