# D5: the synthetic call writer, S4-0 (design note, 16 December 2026, Sonnet; for the lead's reading before any code)

The lead's order of 16 December: write the S4-0 design during the waits (D4, section 8, Q4: the order is D3, S4-A, S4-B, S4-C, then S4-0). Everything here was read in the tree of main `f295cd6fd`; nothing is
coded or run. The lead's conditions for the test are in section 6 (Q3): a mock `Lowered` that copies the real paths and DATA, and the written call text checked byte for byte.

## 1. What exists and what does not

**The stub.** `LowerSynth job_callee_data_site_indent_to_int call` (lower_synth.lm2) always refuses `kernel3_synthetic_call_pending`. Around it, written and working:
- `arena_roots_text_to_ref_lmx found(arena roots path)`: the callee by its path from the roots of the program (`Lowered\offset_levels_count_to_ref_lmx\array`), 0 where there is none.
- `job_callee_site_indent_to_int planned(job callee site indent actuals count)`: makes the Binding contract (`BindingData`) of the callee's DATA once for this site, refuses with
  `synthetic_target_shape_unknown` where it is not known, calls `call`, frees the contract on every path.
- `LowerRef job_target_data_slot_to_int owner(job target data slot)`: **the registration of the owner, shared with the written call** («both written and synthetic calls supply the same Binding DATA facts»):
  it validates the complete shape before it registers anything, finds or adds the owner of the group `target` in the unit (`unit\owners`, which may be REALLOCATED by the addition), captures its shape,
  and returns the owner's index, or -1 (memory) or -2 (a refusal, already made).
- The users: `LowerSynth job_item_indent_to_int array` (a local Array with its elements, writes everything but the call), `LowerRef job_lmx_size_t_to_int synthesize` (the bridge and the row of a
  reference: it calls `planned` for `Lowered\arena_key_pointer_to_int\row` with `site 2`, in a cloned job of its own), and `LowerRef job_call_owner_site_indent_discard_to_int reference_call`
  (the call through a reference: **no caller, dead code of the old frame protocol** with `Frame_<n>` records and `e\cells`; it is rewritten in S4-E, not here).

**What is missing** is the lines of the call. The written call (`LowerCall job_node_indent_discard_to_int begin` and `end`) writes them for a node whose actuals are expressions. The stale text of
`lower-reference.txt` (`array_local`, `array_numbers`, the `ref_*` cases) is in the OLD protocol (`Frame_1`, `lm_f1 e\cells[0]`, a library `text_count_to_ref_lmx` with an `element` and a `count`): those cases
are among the stale `lower` failures that the lead keeps out of the slices, and S4-0 rewrites the three Array ones (section 6).

## 2. The lines to write

For a call of `callee` (its group's owner at index `at`) with `count` texts for the first `count` places, in the order of their declaration, from the call number `site` (the caller gives it, as `begin`
takes `job\call_count + 1`), at `indent`:

1. the record: **`LowerCall arena_owner_site_indent_text_to_int prepare(arena shape_owner site indent out)`, unchanged**: `lm_v<site> :S_<cname>`, `lm_s<site> :@S_<cname> @lm_v<site>`, `lm_v<site> := sys\c\zero(c.S_<cname>)`;
2. per text `i < count`: `lm_t<site>_<i> :<TYPE of place i> <text i>`, the TYPE spelled from the shape fact of the place (`LowerPlan arena_fact_text_to_int type(arena shape_facts + i out)`, the same
   writer `end` uses), refusing with `place_type` where it cannot be spelled; a text that is a string literal is cast by its CALLER (`cast: (T) "..."`, as `end` casts a literal actual), because a typed local keeps
   no length of it, and the writer writes the text as it is given;
3. per place `p` in the order of the declaration, for the text that fills it: `lm_s<site>\formal_<p> := lm_t<site>_<i>,`;
4. **the omitted places** (`p >= count`): the rule that `end` writes, unchanged (the active instance of the owner, `lm_a<site> :@S_<cname> lm_e\cells[number - 1]`, `if: lm_a<site> != 0`, the places
   copied from it; `else:` the declared value of each omitted place, `kernel3_default_reference_pending` where that value is a reference);
5. the call `LmEntry_<callee>\run(lm_e, lm_s<site>)`, and where the callee gives a result, `lm_r<site> :<TYPE of the result> lm_s<site>\result` (the TYPE from the fact after the places,
   `shape_facts + count_of_places`, refusing with `result_type`), which the caller reads by that name (`LowerCall lm_name_text_to_int write(out 'r' site 0U 0)`, as `array` already does);
6. the registration of the target in the work of the unit, `LowerPlan unit_lmx_to_int target(unit callee)`, so that its Entry is written at the end of the unit.

Refusals: more texts than places `actual_place`; a callee that no owner of the unit shapes `target_shape_unknown`; every word of `end` for the same causes, with the same names, so one writer's refusals
are the other's. `kernel3_synthetic_call_pending` disappears from the kernel.

## 3. One writer, two feeders (no copy of `end`)

`end` is four steps: (A) the actuals into variables, from NODES; (B) the places take their values; (C) the omitted-input rule; (D) the call and the result. B, C and D do not depend on where the
actuals came from; A does. The cut:

- **`LowerCall job_..._to_int tail(job at site indent callee data places count discard)`**: steps B, C, D. `places` is an array of `count` numbers, `places[w]` the place that the actual `w` fills, and
  the places that no `w` names are the omitted ones (the array `supplied` of `end` is derived from it). `data` and `callee` are the contract and the method of the call.
- **the node feeder** is `end` as it stands: it keeps step A (the loop over the actuals of the node, `admit`, the cast of a text literal, `Lower job_node_to_int expression`), builds `places` from
  `LowerCall job_node_which_to_int place(job at held which)`, takes `data` from `Binding walk_result_to_ref_data target(binding result)`, and calls the tail;
- **the text feeder** is `call` of the synthetic writer: owner by `LowerRef job_target_data_slot_to_int owner`, the record by `prepare`, step A from the texts, `places[w] = w`, then the tail.

Why a cut and not a copy: the omitted-input rule is 40 lines (the cell of the active instance, the declared values, the reference refusal) that two copies would let drift, and it is the part of
the written call that the gates of S2 and S3 had to repair. The cut changes no text of a written call, and the gate shows it: the printed C of every `lower_run` case must stay byte for byte (the same
comparison as the performance fix: `cmp` of the outputs against the run of the published main).
About 150 lines: the tail moves, the text feeder is 60.

## 4. Hazards I read in the code

- **`unit\owners` is reallocated** by `job_target_data_slot_to_int owner` (`Memory\address\free(unit\owners)` after the copy). Nothing may hold a `@LowerOwner` across it: the writer takes `shape_owner`
  (`LowerPlan unit_index_to_ref_owner representative`, «a transient pointer») AFTER the registration, and `at` is an index.
- **Numbering.** `site` belongs to the caller: `array` takes `job\call_count + 1` like a node call; `synthesize` works in a CLONED job with its own count (sites 1 and 2 of two small functions).
  The writer never increments `call_count` itself, so that the caller can write `lm_t`, `lm_r` and its own lines with one number.
- **The group of the callee is registered on use**, so a program that never writes a synthetic call carries no `Lowered` code (the header comment of lowered.lm2 says so); `found` returns 0 for a
  program with no `Lowered`, and the caller's refusal (`array_library`, `reference_library`) stays.
- **The context.** Every function written by the lowerer declares `lm_e :@Ctx` first (lower.lm2, the head of the body), so the synthetic lines may use `lm_e`; `synthesize`'s bridge and row functions declare
  their own (`LmRow_<k>` writes `lm_e :@Ctx` itself).

## 5. What stands on it, in this order, one gate each

1. **S4-D, Array locals**: `job_item_indent_to_int array` is written; with the call it works. Its own refusals stay exact: a non-literal element (`array_element`: the call is written, then each element stored by
   its expression, which is the real tail), an Array declared by an expression, an element TYPE a head cannot spell. Census: `array_element` 3, `declaration_type:array` 2, the 3 `kernel3_synthetic_call_pending`.
2. **S4-E, references**: `synthesize` writes `LmBridge_<k>` and `LmRow_<k>`, with `planned` for `Lowered\arena_to_ref_lmx\record` and `arena_key_pointer_to_int\row`; the call through a reference
   (`chosen(a b)`, `ref(a b)`) is `reference_call` REWRITTEN in the new protocol on the same tail: the record of the description (`S_<Shape>`), the actuals into it, the bridge looked up by
   `Lowered\reference_to_ref\bridge` as a synthetic call whose one text is the variable that holds the reference (`LowerRef job_slot_result_to_int head`), then the call
   `lm_c<k>(lm_e, lm_s<k>)` of the bridge as a function of the TYPE `Bridge_<n>`; `begin` stops refusing `kernel3_reference_call_pending` and hands such a call to it.
3. **S4-F, the callback release**: the door `c.lmx_callback_release` becomes a synthetic call of the library's release, owed once at the end of the unit with the references.

## 6. The test, under the lead's two conditions (Q3)

- **A mock `Lowered` that copies the real entries.** A case that needs the library carries a module `Lowered` whose paths and DATA are the REAL ones, copied from `kernel/lowered.lm2` (the DATA lines,
  `size_t: offset levels count` and `return: @KernelLmx` for `offset_levels_count_to_ref_lmx\array`; `arena`, `key`, `pointer`, `return: int` for `arena_key_pointer_to_int\row`; and so on), and only the BODY of
  each method is the mock's (`c.calloc` for the storage of an Array record; a table of two cells for a row). Types the real DATA names and the probe does not hold (`KernelLmx`, `KernelArena`) are
  declared in the case as a `layout:` record of the one field the mock touches; only the spelling of the types is observable in the call text, not the size. **The existing mocks of the `ref_*` cases (`@: arena`,
  `return: @`) are not copies and are corrected with S4-E.**
- **The mock is kept honest by a static check**: a script (`lmx-dev/redesign/sonnet/lowered_mock_check.py`, run in the gate and quoted in its report) reads every case that defines `Lowered`, and compares
  the path and the DATA lines of each of its methods with the real module, printing a difference as a failure. A change of a real entry then fails the gate until the mock is changed too.
- **The text of the written call, byte for byte** (`lower-reference.txt`): `array_local`, `array_numbers` and `refuse_array_library` are rewritten with the expected text of the new protocol, which
  I read line by line against section 2 before it enters the file (the expected texts of the stale cases are the old protocol's and cannot be used); a new case `synthetic_call_text` writes the call of
  one real entry with three texts and one omitted place, so the omitted-input rule of the text feeder is in a golden text; the printed C of all the written-call cases must not change (section 3).
- **Values** (`lower-run-reference.txt`, natively): `array_local_elements` (the mock makes a record with storage for the count it is given; the case stores and reads back two elements and returns a
  sum), `array_numbers_sum`, `array_pointer_index`, and, after S4-E, the bridge and the call through a reference with a mock row table (`c.lm_stub_put`/`c.lm_stub_get` as the existing cases have it).
- The real library is exercised by the WSL lowered base and the self-build (the lead's wording); a Thread in the test entry would need the lowered library itself, which is circular until self-lowering
  works.

## 7. Size and order

S4-0 is one gate (translation about 5 minutes, natives 3, census 8); its value is the 3 first-refused methods and, above all, the cases that stand on it (section 5): S4-D 5 more, S4-E 4 more, S4-F 1; the
23 methods that hold an Array local or literal and the references of the thread start follow in the census as the upstream front opens. The files: lower_call.lm2 (the cut), lower_synth.lm2 (the text feeder),
the three copies of each and the two manifests, the three reference files.
