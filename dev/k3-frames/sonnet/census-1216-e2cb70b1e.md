# The census of lower_draft after S4-B, the address of a place of the DATA in every position (16 December 2026, 09:10 to 09:18)

The same census as [census-1216-1095a65d3.md](census-1216-1095a65d3.md), run on tree `e2cb70b1e` = main `4785bf833` plus slice S4-B (the lead's ruling D4 Q2: the address of a place of the DATA, of an
element of it, of a place reached by a step and of an element of a group item is written in EVERY position as the address of its field in the call record, `@(lm_s\formal_<i>)`; `return: @x` of a
variable place is refused pending, its storage must be the caller's). Translation run `20261216-090048-b38eb8fc3a58` (270 s, tree `73d6094c3`; the amended tree differs from it by the data of one case
and the manifests, zero `.lm2` files), native 09:10:28 to 09:18:08 (**wall 460 s = 7.7 minutes**, exit 0, peak working set 206 MiB); raw output [census-1216-e2cb70b1e.txt](census-1216-e2cb70b1e.txt).
The column «old» is the census after S4-A (1323 lowered, 446 s). **1349 methods are lowered (72.1% of 1872; S4-A: 1323, S7 and S8: 1283), 523 are refused (was 549).**

What the table says:

1. `kernel3_place_address_pending` (24) and `kernel3_group_item_marks` (4) are gone: 28 methods left them, **26 more methods lower**, and 2 stand at the one new word, `kernel3_return_address_pending`:
   `tests/places.lm2 ref_int \ get` (`return: @x` of a formal: the refusal as ruled, the one source with such a return) and **`kernel/names.lm2 arena_structure_name_index \ field`**
   (`return: @slots[i]` with `slots :@@ (cast: (@@) structure\storage)`, a pointer LOCAL). The second is a miss of the base test of the refusal: it reads the TYPE of the base from the record of its
   declaration (`Lower arena_slot_to_lmx recorded`), which a one-cell declaration (`name :T value`, no record) does not have, so a base that IS a pointer was taken for unknown and refused with the places
   of the frame, exactly (no wrong text). The base test is to read the head of the declaration row (Binding `head_levels`, `head_kind`) which every declaration row carries, a pointer being a head with
   levels over it; that is a follow-up of S4-B, one method.
2. **The upstream front is 497 of the 523 refused methods (95.0%)**: B1 206, E7 174, E17 89, S9 8, B7 8, B2 5, E12 4, B9 2, E16 1; the postfix `@` of D3 is 469 of them. The lowerer side is 26 methods:
   the shape facts of the places that hold a reference 8 (`formal_head_signature` 4+3, `formal_head_none` 1: S4-C), the call writer and what stands on it 12 (`kernel3_synthetic_call_pending` 3,
   `kernel3_reference_bridge_pending` 3, `array_element` 3, `declaration_type:array` 2, `kernel3_callback_release_pending` 1), the returned address 2, a call through a reference 1, singles 3.
3. **The wall time of the census was 460 s** (7.7 minutes), against 446 s of S4-A that lowered 26 methods fewer: noise, the address writing costs nothing measurable.
4. The value check of the 53 cases of `lower_run` on this tree: 48 lowered and right (the printed C compiled and run), 5 refused with their exact rule (the four reference cases and
   `address_of_formal_returned`), 0 wrong; the four new cases give `address_of_formal_to_callee` 20 (the address of a formal passed to a callee that writes through it), `address_of_indexed_formal` 20
   (the address of the element 1 of a pointer formal that points to the first item of the group record, which the dense record makes the second item), `address_of_indexed_group_item` 2 and
   `address_of_pointer_element_returned` 2 (a returned `@values[1]` of a pointer formal lowers: the element is beyond the frame).
   The first gate window found a fault in the SOURCE of one of my cases (its callee method was named `run`, which the harness takes for the entry); the data was repaired and only the `lower_run` native
   and the value check were run again.

methods in the census: 1872; lowered 1349; refused 523; owners 1217; frames 1082
OLD census: methods 1872; lowered 1323; refused 549; owners 1217; frames 1082

| # | rule | methods now | old | change | share of the refused | one example (module / group \ method, at the word) |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `B1` | 206 | 206 | +0 | 39.4% | tests/arrays.lm2 / ArrayCheck \ run, at `original_axis@` |
| 2 | `E7` | 174 | 174 | +0 | 33.3% | tests/builder_pair.lm2 / BuilderPairCheck \ run, at `!=` |
| 3 | `E17` | 89 | 89 | +0 | 17.0% | kernel/types.lm2 / arena_to_ref_KernelArena \ canonical, at `cast` |
| 4 | `S9` | 8 | 8 | +0 | 1.5% | tests/conversion_table.lm2 / ConversionCheck \ run, at `@` |
| 5 | `B7` | 8 | 8 | +0 | 1.5% | tests/parser_service.lm2 / ParserServiceCheck \ run, at `@` |
| 6 | `B2` | 5 | 5 | +0 | 1.0% | kernel/graph_transfer.lm2 / source_destination_graph_eternal_roots \ copy, at `pointers` |
| 7 | `E12` | 4 | 4 | +0 | 0.8% | kernel/records.lm2 / arena_description_source \ write, at `@` |
| 8 | `target_shape_unknown:formal_head_signature` | 4 | 4 | +0 | 0.8% | tests/running_loop.lm2 / RunningLoopCheck \ run, at `start` |
| 9 | `owner_shape_unknown:formal_head_signature` | 3 | 3 | +0 | 0.6% | kernel/calls.lm2 / arena_graph_body \ put, at `body` |
| 10 | `kernel3_synthetic_call_pending` | 3 | 3 | +0 | 0.6% | tests/actual_attempt.lm2 / arena_to_int \ place_refused, at `-` |
| 11 | `kernel3_reference_bridge_pending` | 3 | 3 | +0 | 0.6% | kernel/post.lm2 / arena \ create, at `-` |
| 12 | `array_element` | 3 | 3 | +0 | 0.6% | kernel/l1_text.lm2 / ctype \ of, at `p` |
| 13 | `declaration_type:array` | 2 | 2 | +0 | 0.4% | tests/physical.lm2 / order \ check, at `primary` |
| 14 | `B9` | 2 | 2 | +0 | 0.4% | kernel/reparent.lm2 / home_moved_view_proposed_external_prepare \ run, at `context` |
| 15 | `kernel3_return_address_pending` | 2 | 0 | +2 | 0.4% | kernel/names.lm2 / arena_structure_name_index \ field, at `return` |
| 16 | `kernel3_reference_call_pending` | 1 | 1 | +0 | 0.2% | tests/places.lm2 / PlacesCheck \ run, at `chosen` |
| 17 | `statement_word` | 1 | 1 | +0 | 0.2% | kernel/retention.lm2 / owner_value \ read, at `@` |
| 18 | `owner_shape_unknown:formal_head_none` | 1 | 1 | +0 | 0.2% | kernel/thread.lm2 / item_entry_now \ turn, at `entry` |
| 19 | `declaration_type:path` | 1 | 1 | +0 | 0.2% | tests/callback.lm2 / nested \ run, at `outer_target` |
| 20 | `statement_sign` | 1 | 1 | +0 | 0.2% | kernel/thread.lm2 / item_ticks_now \ step, at `Thread` |
| 21 | `E16` | 1 | 1 | +0 | 0.2% | kernel/translation_service.lm2 / arena_output_service_request \ reply, at `-` |
| 22 | `kernel3_callback_release_pending` | 1 | 1 | +0 | 0.2% | kernel/platform.lm2 / callback_release \ release, at `c.lmx_callback_release` |
| 23 | `kernel3_place_address_pending` | 0 | 24 | -24 | 0.0% | - |
| 24 | `kernel3_group_item_marks` | 0 | 4 | -4 | 0.0% | - |

sum of the rules: 523 (refused 523)
