# D6: the TYPE facts of the places that hold a reference, S4-C (design note, 16 December 2026, Sonnet; for the lead's reading before any code)

The lead's order (D4 section 8, Q4): D3, S4-A, S4-B, then S4-C, then S4-0. Everything here was read in the tree of main `84aa21005` plus Haiku's tree `f034cd556` (his typing and binding changes do not
touch the lines read); nothing is coded or run. The census of S4-B (`census-1216-e2cb70b1e.md`) names the methods; the numbers below are its.

## 1. The 8 methods

`target_shape_unknown:formal_head_signature` 4 (a call to a method whose DATA has a place that holds a reference): `tests/running_loop.lm2 RunningLoopCheck\run` and `tests/running_reply.lm2
RunningReplyCheck\run` (both call `start`), `tests/ownership.lm2 canonical_to_int\run_outside` (calls `put`), `kernel/deliver.lm2 arena_limit\create` (calls `put`); `owner_shape_unknown:formal_head_signature`
3 (the method's own DATA has such a place): `kernel/calls.lm2 arena_graph_body\put` and `\install` (`body :@Body`), `kernel/running_work.lm2 arena_entry\start` (`entry :@Call`);
`owner_shape_unknown:formal_head_none` 1: `kernel/thread.lm2 item_entry_now\turn` (`entry :@Calls\Host`, a TYPE written as a path whose head Binding classifies as none: Binding's, not here).
So 7 are S4-C's; the eighth waits for the binder.

## 2. What exists

- **Binding** tells a place of a named signature: head kind `signature` (`Binding\kinds`), the levels of pointers over the head, the `owner` (the template of the alias, `walk_slot_to_lmx template`) and the
  `alias` (the slot of the declaration `Body :: @(Calls\body_data)`), in `BindingFormal` (`kind owner levels alias`) and in the head record (`BindingHead`).
- **The spelling** is written: `lower_unit.lm2 arena_fact_text_to_int type` writes a fact of kind `signature` as `@KernelLmx` (a reference is a pointer to the record Lmx, `job_slot_to_int`), and
  accepts it only where exactly one of the fact's `type` and `owner` is set (the owner: `type = 0`).
- **The bridge** of the call through a reference is S4-E; the place that merely holds a reference needs none.

## 3. What is missing, in three places

1. **`LowerRef job_formal_node_to_int known_type`** returns 3 (unknown) for a head that is no system TYPE and no record of a layout: the branch `formal\kind = Binding\kinds\record && formal\owner != 0` has no sibling for
   `signature`. That is the whole of `formal_head_signature`.
2. **The fact has no alias.** `LowerShapeFact` is `type owner head kind levels cell_owner cell_index`. Two places of the signatures `Body` and `Call` have different aliases and equal templates when the descriptions
   are equal; `Typing arena_made_other_to_int known_relation` therefore answers 2 («unknown, never merge signatures by template alone») for ANY pair that has a signature, and the captures that compare facts
   (`owners_nodes_to_int same_shape`, `unit_index_nodes_to_int cell_types`, which compares each fact with ITSELF first) return 3 and refuse the whole shape. Accepting the formal without a relation would
   change nothing: the next comparison refuses it.
3. **The capture copies four fields** (`facts[at]\type owner levels kind`, `head`): the alias is not among them.

## 4. The change (about 60 lines, lower_ref.lm2 and layout.lm2; no line of Haiku's files)

- **layout.lm2**: `LowerShapeFact` gets `alias :@@` (the alias slot of a signature fact, 0 for any other). The three copies and the manifests as always.
- **`known_type`**: `formal\kind = Binding\kinds\signature && formal\owner != 0` is a fact like the record's: `node\owner := formal\owner`, `levels`, `kind`; and the capture (`job_owner_data_result_state_to_int
  capture`) copies `formal\alias` into `facts[at]\alias` for that kind.
- **One relation for the lowerer**: a function `LowerRef arena_nodes_alias_alias_to_int relation(arena first second first_alias second_alias)` that answers 1 (different, known) where exactly one of the
  two facts is a signature, answers 0 where both are and their aliases and levels are equal, 1 where both are and they differ, and calls `known_relation` for every other pair. The three comparing
  places call it with the aliases of their facts (`same_shape`, the two comparisons of `cell_types`). `Typing known_relation` is NOT changed: its comment says what it cannot know, and the lowerer
  now knows it.
- **Results**: the result fact of a signature (`data\result_kind`) has no such method in the census (`result_head_signature` 0); the same `known_type` sibling is written for `result_type` so that it is not
  the next refusal, but it has no case.

## 5. The test, and what it cannot show

The value of a reference needs the bridge (S4-E): no case of S4-C can CALL through one. What the slice makes lowerable is a method that DECLARES or PASSES ALONG a place of a signature, and that is
testable natively with no bridge:
- `reference_formal_omitted` (value): a callee `Holder` whose DATA has `chosen :@S` and returns 7, called as `Holder\keep()`: the omitted-input rule leaves the place as the record was made (zero), the
  record has the field `KernelLmx * formal_0` (the case declares `KernelLmx` as a `layout:` record of one field, as `record_formal_in_the_shape` declares `Box`), and the value is 7;
- `reference_formal_passed_along` (value): `Outer\keep(chosen)` passes its own reference place to `Holder\keep`, which returns a constant: the actual's TYPE temporary `lm_t1_0 :@KernelLmx lm_s\formal_0` compiles;
- `reference_two_signatures` (a golden text, `lower-reference.txt`-style, if the style admits it; otherwise a value): two callees with a place of `Body` and one of `Call`, each captured, to pin that different aliases
  do not merge and equal ones do (the record type is shared where the places have the same alias and the same list of TYPEs: the printed C has one `S_` record for two such methods);
- the two stale refusals of `lower_run`, `ref_default_address` and `ref_assignment_and_actual` (`target_shape_unknown:formal_head_signature`), MOVE to the next word, `kernel3_reference_call_pending` or
  `kernel3_reference_bridge_pending` (they call through the place): the pinned baseline of the strict comparer changes with them, as for S4-A, and I report it before I change it.
Census: the 7 methods leave the two words; each either lowers or stands at the next word, which the census names. The real library is exercised by the WSL base and the self-build.

## 6. Risks

- The relation is the one place where an error would be silent: a wrong merge shares a record type between two signatures that are different. The refusal side is safe (unknown stays unknown); the cases above
  pin the equal and the different alias.
- `alias` is a slot of the program, the same slot for two methods only where the place names the same declaration; a signature written inline as a path (`@Calls\Host`) is the binder's (`formal_head_none`).
- The order with S4-0: the reference places are what S4-E's bridge needs; S4-0's writer is what S4-D and S4-E need; S4-C stands alone and is the smaller.
