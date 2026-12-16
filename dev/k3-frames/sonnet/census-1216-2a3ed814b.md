# The census of lower_draft after S7 and S8, the declaration groups and the indexed places of the DATA (16 December 2026, 06:38 to 07:00)

The same census as [census-1216-36194735b.md](census-1216-36194735b.md), run on tree `2a3ed814b` = main `b570d0bb3` plus S7, S8 and the repair of the address refusal (published as main `4c5b3a0e0`; the sources are
byte for byte those of the tree): a typed declaration group is written as one local for each item (`declaration_items`), with the address of an item of a group of two or more names refused
(`kernel3_group_array_pending`), and an index over a place of the DATA writes the place, then the square. Translation run `20261216-062542-c78944af90a7` (263 s), native 06:38:24 to 07:00:06
(**wall 1302 s = 21.7 minutes**, exit 0, peak working set 205 MiB); raw output [census-1216-2a3ed814b.txt](census-1216-2a3ed814b.txt). The column «old» is the census after S6 (995 lowered).
**1283 methods are lowered (68.5% of 1872; S6: 995, S5: 321), 589 are refused (was 877).**

What the table says:

1. `declaration_form` (243) and `kernel3_place_array_pending` (99) are gone, and no new lowerer rule took their place: 288 more methods lower, the rest of the 342 that they hid moved to rules that existed.
2. The one new lowerer-side rule is `kernel3_group_array_pending` (44 methods, 7.5%): the address of an item of a group of two or more names (`@next`, `@first`), the exact refusal of the temporary
   representation of a group; the dense Array after the synthetic call writer removes it. With `kernel3_place_address_pending` (24) these are the addresses of places.
3. **The upstream front is 497 of the 589 refused methods (84.4%)**: B1 206, E7 174, E17 89, S9 8, B7 8, B2 5, E12 4, B9 2, E16 1. The lowerer-side rest is 92 methods (15.6%).
4. **The wall time of this census was 1302 s, 2.5 times the 524 s of the one before it.** The cause, found by backtraces of the running native (gdb, 06:49:20, 06:56:22, 06:56:35, all in the same chain): the
   writer of the access to a place of a group above the method asks Binding for the contract of the whole DATA of that group at every place a method names. Fixed by the next slice (S9, a performance
   change that writes no different text); its census gives the time again.

methods in the census: 1872; lowered 1283; refused 589; owners 1207; frames 1072
OLD census: methods 1872; lowered 995; refused 877; owners 1156; frames 1021

| # | rule | methods now | old | change | share of the refused | one example (module / group \ method, at the word) |
| ---: | --- | ---: | ---: | ---: | ---: | --- |
| 1 | `B1` | 206 | 206 | +0 | 35.0% | tests/arrays.lm2 / ArrayCheck \ run, at `original_axis@` |
| 2 | `E7` | 174 | 174 | +0 | 29.5% | tests/builder_pair.lm2 / BuilderPairCheck \ run, at `!=` |
| 3 | `E17` | 89 | 89 | +0 | 15.1% | kernel/types.lm2 / arena_to_ref_KernelArena \ canonical, at `cast` |
| 4 | `kernel3_group_array_pending` | 44 | 0 | +44 | 7.5% | tests/binding.lm2 / BindingCheck \ run, at `@next` |
| 5 | `kernel3_place_address_pending` | 24 | 20 | +4 | 4.1% | tests/arrays.lm2 / arena_first_known_first_second_known_second \ pair, at `@first` |
| 6 | `S9` | 8 | 8 | +0 | 1.4% | tests/conversion_table.lm2 / ConversionCheck \ run, at `@` |
| 7 | `B7` | 8 | 8 | +0 | 1.4% | tests/parser_service.lm2 / ParserServiceCheck \ run, at `@` |
| 8 | `B2` | 5 | 5 | +0 | 0.8% | kernel/graph_transfer.lm2 / source_destination_graph_eternal_roots \ copy, at `pointers` |
| 9 | `target_shape_unknown:formal_head_signature` | 4 | 1 | +3 | 0.7% | tests/running_loop.lm2 / RunningLoopCheck \ run, at `start` |
| 10 | `E12` | 4 | 4 | +0 | 0.7% | kernel/records.lm2 / arena_description_source \ write, at `@` |
| 11 | `kernel3_reference_bridge_pending` | 3 | 3 | +0 | 0.5% | kernel/post.lm2 / arena \ create, at `-` |
| 12 | `kernel3_synthetic_call_pending` | 3 | 3 | +0 | 0.5% | tests/actual_attempt.lm2 / arena_to_int \ place_refused, at `-` |
| 13 | `array_element` | 3 | 1 | +2 | 0.5% | kernel/l1_text.lm2 / ctype \ of, at `�` |
| 14 | `owner_shape_unknown:formal_head_signature` | 3 | 3 | +0 | 0.5% | kernel/calls.lm2 / arena_graph_body \ put, at `body` |
| 15 | `declaration_type:array` | 2 | 1 | +1 | 0.3% | tests/physical.lm2 / order \ check, at `primary` |
| 16 | `B9` | 2 | 2 | +0 | 0.3% | kernel/reparent.lm2 / home_moved_view_proposed_external_prepare \ run, at `context` |
| 17 | `declaration_type:path` | 1 | 1 | +0 | 0.2% | tests/callback.lm2 / nested \ run, at `outer_target` |
| 18 | `statement_sign` | 1 | 1 | +0 | 0.2% | kernel/thread.lm2 / item_ticks_now \ step, at `Thread` |
| 19 | `owner_shape_unknown:formal_head_none` | 1 | 1 | +0 | 0.2% | kernel/thread.lm2 / item_entry_now \ turn, at `entry` |
| 20 | `kernel3_reference_call_pending` | 1 | 1 | +0 | 0.2% | tests/places.lm2 / PlacesCheck \ run, at `chosen` |
| 21 | `kernel3_callback_release_pending` | 1 | 1 | +0 | 0.2% | kernel/platform.lm2 / callback_release \ release, at `c.lmx_callback_release` |
| 22 | `E16` | 1 | 1 | +0 | 0.2% | kernel/translation_service.lm2 / arena_output_service_request \ reply, at `-` |
| 23 | `statement_word` | 1 | 1 | +0 | 0.2% | kernel/retention.lm2 / owner_value \ read, at `@` |
| 24 | `declaration_form` | 0 | 243 | -243 | 0.0% | - |
| 25 | `kernel3_place_array_pending` | 0 | 99 | -99 | 0.0% | - |

sum of the rules: 589 (refused 589)
