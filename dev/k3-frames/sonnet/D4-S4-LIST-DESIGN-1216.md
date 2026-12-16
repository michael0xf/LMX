# D4: the S4 list, the lowerer side after the postfix `@` (design note, 16 December 2026, Sonnet; for the lead's reading before any code)

The lead's order of 16 December: «use the gap for the S4 list: references, synthetic calls, and the dense group Array that removes `kernel3_group_array_pending` (44). A design note only, ranked by census
weight.» Nothing here is coded. **The lead ruled on Q1 to Q4 on 16 December (section 8); sections 2, 3 and 6 are written as ruled.** Everything below was read in the tree of main `f295cd6fd` (the performance fix is in it) and the numbers come from the census of tree `c4d6ec088` (translation run
`20261216-070541-074c24acaf21`, native 07:15 to 07:23, **wall 454 s**, the table identical to that of `2a3ed814b`: 1283 of 1872 methods lowered, 589 refused). The «static demand» column is a textual scan of
every method of `kernel/` and `tests/` for the form (`forms_scan.py` in my scratch; approximate: it found 34 of the 40 listed `kernel3_group_array_pending` methods and 5 of 5 of the Array and release ones, its precision is not checked);
it says how many methods hold the form, whatever rule stops them first, so it shows what the upstream front (D3) will uncover.

## 1. The ranking

The lowerer side of the census is 92 methods (15.6% of the 589 refused; the other 497 are the upstream front, 469 of them the postfix `@` of D3).

| rank | item | the words that refuse it | first-refused | share of the 589 | static demand | needs |
| ---: | --- | --- | ---: | ---: | --- | --- |
| 1 | the group of two or more names, whose item address is taken | `kernel3_group_array_pending` | 44 | 7.5% | 90 methods hold an `@item` of a group (about 35 of them stand behind B1, E7 or E17 today) | a representation (section 2); no synthetic call if the group is a record |
| 2 | the address of a place of the DATA (a formal, a place of a group above, of a module) | `kernel3_place_address_pending` | 24 | 4.1% | not scanned (needs Binding) | the rule of section 3 (ruled) |
| 3 | the TYPE of a place that holds a reference (a named signature) | `target_shape_unknown:formal_head_signature` 4, `owner_shape_unknown:formal_head_signature` 3, `owner_shape_unknown:formal_head_none` 1 | 8 | 1.4% | | the TYPE fact `@KernelLmx` (section 4) |
| 4 | the synthetic call writer, and what stands on it: Array locals, the bridge and row of a reference, the release of a callback | `kernel3_synthetic_call_pending` 3, `array_element` 3, `declaration_type:array` 2, `kernel3_reference_bridge_pending` 3, `kernel3_callback_release_pending` 1 | 12 | 2.0% | 23 methods hold an Array local or literal; 2 hold the callback door | section 5 |
| 5 | a call through a reference | `kernel3_reference_call_pending` | 1 | 0.2% | `@word\word` forms: 24 (an upper bound: it holds the address of a place reached by a step too) | S4-0, then the bridge (section 5) |
| 6 | single readings | `declaration_type:path`, `statement_sign`, `statement_word` | 3 | 0.5% | | one look each, after the list |

Ranks 1 and 2 are 68 of the 92 lowerer-side methods (74%) and 11.5% of all the refused ones; neither needs the synthetic call writer if the group is a record (section 2) and the address obeys the rule of section 3.
By necessity for the self-build the order is not the one by weight: every item here is on the way (the references are on the path of the thread start and the parser service, P5-LOWERING 7.1), but the
census counts a method once, at its first refusal, and the references are 13 methods only because everything else stops before them.

## 2. Rank 1: the group of two or more names (44 first-refused, 90 by the scan)

**What S7 wrote and what it refuses.** A typed declaration group is one C local per item in written order; the address of an item of a group of two or more names is refused (`kernel3_group_array_pending`),
because the semantics gives the group one dense place (`html/LMX_semantics.en.md` section 3.5: `int: x := 10, y := 20` is a dense `[2]int`) and the address of the first item reaches the second by arithmetic.
What the kernel holds is out-parameter bundles: `size_t: kept := 17U, blamed := 0U`, then `why(job data @kept @blamed)`.

**Option A (ruled, Q1): the group is ONE C record local.** For each group of two or more names, a record of that many fields of the group's TYPE, the unit's own definition `struct: LmG_<k>` (`k` a counter of the unit; the definitions are one more section of the assembly, `LowerPlan unit_arena_to_int` writes
declarations, inits, the tree of the owners' records, references, entries and the context in that order, and the L1 header emitter orders struct definitions by readiness, `struct_ready`), a local `lm_g<k> :LmG_<k>` and a pointer `lm_gp<k> :@LmG_<k> @lm_g<k>`
(the form the call writer already uses for `lm_v<k>` and `lm_s<k>`); the items are `lm_gp<k>\item_<i>`, the address of an item is `@(lm_gp<k>\item_<i>)`. C lays out fields of one TYPE at the stride of the TYPE,
which is the dense `[n]T` of the rule: the same adjacency by construction as the `formal_<i>` fields of `S_<cname>`, which the lead accepted (D2, Q1 and Q2). Every group of two or more names takes the
record, so there is one representation, no pre-scan of the method for addresses, and the refusal disappears. A group of one name stays a plain local.
- Cost: the same as separate locals (a C struct local); no library call, no arena, no collection.
- The writer: `declaration_items` writes the two lines of the record and, per item in written order, the lines of the calls of its value and `lm_gp<k>\item_<i> := value` (a bare name writes no assignment, as it
  writes none now); the table of the items that the job keeps (`Lower job_slot_to_int kept`, `grouped`) gets the pair `(k, i)` for each slot; the operand writer, where it writes a word that Binding bound to
  such an item, writes `lm_gp<k>\item_<i>` instead of the word, and the address `@` before it as `@(...)`. The unit gets one text, `groups`, the definitions, written at the assembly.
- About 120 lines in lower.lm2 and lower_unit.lm2, one gate.

**Option B (the lead's first wording: «the dense array after S4»): the group is a graph Array made by the library call.** Not taken, for four reasons, each from the sources:
1. **Circularity.** The Array is made in the arena of the current Thread (`Lowered offset_levels_count_to_ref_lmx array`, lowered.lm2). The groups of the kernel's own low-level code (the arena, the allocator, the
   Thread start) are exactly out-parameter bundles, and that code runs before or underneath the arena. A group of that code cannot need the arena to exist.
2. **Frame, not graph.** The author's ruling of 14 December: all work is in the FRAME, a graph record is never written for a local. A CODE group is a dense place of the frame; the graph object `S\int\x` of the
   semantics is a group in the DATA of a Structure. The record is the frame's dense place; the library Array is a graph object.
3. **Cost and lifetime.** One allocation and one collection per execution of a declaration, for a pair of `size_t`.
4. **Element types.** `array` takes an offset in the table of system types and a number of pointer levels (`array_element_type` refuses the rest): a group of `@KernelLmx` or of a pointer to a Structure of the
   program (`@BindingWalk: a b`) could not be written.

The library Array stays what P5 7.2 says it is: the form of a language Array local (`[]T: x [e0 e1]`, section 5), which is a graph object by definition.

**Cases (Option A).** In `lower_run` with values: `group_item_address` (today refused, then 1), `group_first_item_address`, `group_middle_item_address` (today refused, then their values), `group_pointer_walk` (read
two items through one pointer from the first, the observation the representation must keep), `group_address_to_callee` (the address of an item passed to a function that writes it: the out-parameter pair),
`group_of_pointers` (the items are `@int`); the six value cases of S7 keep their values. The pins of the refusals change into values in the comparer, once, in the same commit.

## 3. Rank 2: the address of a place of the DATA (24)

**What the listed 24 are** (read from their sources by a textual scan of each method): **20 are the address of a formal passed as a direct actual of a call or a C door** (the other 3 were not matched by the
scan, which picks the wrong method where a group name repeats in one file; the census examples I read of them are actuals too), and **1 is `return: @x`**, the address of a place returned: `tests/places.lm2`
`ref_int get`, the test of the semantic rule of section 3 itself. The actuals are `Records\arena_description_source\write(arena type @value)` (the records writers of `runtime_records.lm2`, `physical.lm2`,
`types.lm2`, `admission.lm2` ...), `c.LMX_ATOMIC_STORE(sizeof(int) flag @value c.LMX_ATOMIC_RELAXED)` (the atomics of `memory.lm2`), and an out-parameter `read(repository file_path @count)`.
In the lowered text a place of the DATA is `lm_s\formal_<i>` (own), `lm_x<n>\formal_<i>` (a group above, a module): a field of the record of the call, or of the record of the lexical owner. Its address is `@(lm_s\formal_<i>)`
and a formal is always ready when the call has made it (the places an actual gives are assigned, the others take the active instance or the declared value before the Entry is called), so the F-cell state of a place never
matters to the address.

**The rule (ruled, Q2): the address of a place of the DATA is written in EVERY position, as the address of its field in the call record: the place writer, then `@`, `@(lm_s\formal_<i>)`.**
The record lives through the whole execution of the method, and native L2 checks nothing (the author, 14 December); the semantics «does not prolong the lifetime of arbitrary external memory», so a
callee that keeps the address after the call IS an accepted program, and using it after the record ends is the program's error, unchecked in native L2. A refusal that checks it (`_escape`) would be a check
the language does not have, and is not written. The one exception is the semantics' own: `return: @x` PROMISES a valid address after the return («After `half` returns, the address still refers to the result.
This requires neither `new` nor a graph write», LMX_semantics 1871), so its storage must be the CALLER's (for instance the result place of the call record in the caller's frame), not an arena and not the
callee's automatic record: that form is its own slice and stays refused until then, with its own word, **`kernel3_return_address_pending`** (1 of the 24: `tests/places.lm2` `ref_int get`).
The writers: the three places in lower.lm2 that refuse now (the atom branch, the square branch of `@text[i]`, the step `@Holder\place`) lose the refusal and write the place and the `@`; a returned address is
told apart by the position of the node (the operand of `return:`, the root of the list that the `return` Frame opened). About 40 lines, one gate.
**Cases** (`lower_run`, values): `address_of_formal_to_callee` (a callee that writes through the address, the caller reads 9), `address_of_formal_door` (an atomic store from `@value`), `address_of_group_place`
(a place of a group above), `address_of_indexed_place` (`@text[i]`), `address_kept_after_call` (a callee keeps the address in a place of the caller, which the caller uses while its own record lives),
and the refusal `address_of_formal_returned` (`kernel3_return_address_pending`).

## 4. Rank 3: the TYPE of a place that holds a reference (8)

The facts of a shape come from `LowerRef job_formal_node_to_int known_type`, which knows a system TYPE, a record of a layout (an owner and the levels of pointers over it) and answers 3 (unknown) for anything else:
a named signature (`@Calls\Entry: target`) is none of them. The operand writer already spells a cast to a pointer to a named signature as `@KernelLmx` (lower.lm2, before the callee check), because a reference is
the address of the stand-in record of the method (P5 7.1, decision 2), a pointer to the record `lmx`. The same fact for a place: kind signature gives the TYPE `@KernelLmx`, in `known_type` and in the TYPE text of the
fact (`LowerPlan arena_fact_text_to_int type`). The 7 methods named `formal_head_signature` (4 callees that cannot be called, 3 owners that cannot be shaped) lower after it; the one named `formal_head_none` is read
on its own (a head that classifies to nothing: `Thread\item_entry_now turn`). Whatever the callee DOES with the reference (`@M` as a value, a call through it) is rank 5; this is the type only.
**Cases:** `reference_formal_pointer` (a method with a signature-typed formal, called with 0, compared with 0: value), `reference_formal_cast` (the cast to the pointer of a signature, which exists).

## 5. Rank 4 and 5: the synthetic call writer, and what stands on it

**The stub.** `LowerSynth job_callee_data_site_indent_to_int call` always refuses `kernel3_synthetic_call_pending` (lower_synth.lm2). Everything around it is written: the callee is found by its path from the
roots of the program (`arena_roots_text_to_ref_lmx found`), `planned` makes the Binding contract of the callee's DATA once, and **the registration is the one the written call uses**
(`LowerRef job_target_data_slot_to_int owner`: «both written and synthetic calls supply the same Binding DATA facts»). What is missing is the lines.

**The lines** (the call of section 3.2 of P5, as `job_node_indent_discard_to_int begin` and `end` write it now, with the actuals given as TEXTS): the record (`LowerCall arena_owner_site_indent_text_to_int prepare`,
unchanged), per actual `lm_t<k>_<i> :<TYPE of place i> <text>` (the TYPE from the shape fact, `LowerPlan arena_fact_text_to_int type`), per place `lm_s<k>\formal_<p> := lm_t<k>_<i>`, the rule of an omitted
input for the places no text gives (the active instance of the owner through `lm_e\cells[number - 1]`, else the declared value), the call `LmEntry_<callee>\run(lm_e, lm_s<k>)`, the result
`lm_r<k> :<TYPE> lm_s<k>\result`, and the registration of the callee in the work of the unit (`LowerPlan unit_lmx_to_int target`). The stale words of the head comment («the cell given back») describe the
older frame protocol and are corrected with it.
**How, with no copy of `end`:** the omitted-input rule and the Entry call are the same for a node and for a text. `end` is cut in two feeders and one common method: the feeder of a node (the actuals as
expressions, `supplied` from the node) and the feeder of texts (`supplied` is `which < count`); the common part takes a small array of the places that were given. One writer of the lines, two callers; the
written call's text does not change, which the comparer shows (the outputs of `lower_run` must stay byte for byte). About 150 lines.

**The value check.** The library `Lowered offset_levels_count_to_ref_lmx array` takes its arena from `Thread\ref_lmx\current()`; a lowered probe has no Thread (the unit's entry makes only the context `Ctx`),
so the library returns 0. The lowering finds the library BY PATH from the roots of the program, so a case may carry its own `Lowered` with a mock (ten lines: a record of `calloc`'d storage), and the
value cases check the writer without the Thread machinery; the real library is checked in the self-build, where the Thread exists (question Q3).

**What stands on it, each its own slice after it:**
- **Array locals** (`array_element` 3, `declaration_type:array` 2, the 3 direct, 23 by the scan): `LowerSynth job_item_indent_to_int array` is written and waits for the call; its refusals `array_element` (a non-literal element,
  or an Array declared by an expression) and `declaration_type:array` stay exact, the first two of them are the real tail (the element is an expression: the call is written, then the stores).
- **References** (`kernel3_reference_bridge_pending` 3, `kernel3_reference_call_pending` 1, rank 3's callees): `LowerRef job_lmx_size_t_to_int synthesize` writes the bridge `LmBridge_<k>` and the row `LmRow_<k>` of a
  method that `@M` names, and refuses now because those two call the method with its record «like every call»: with the call writer it writes them (P5 7.1, decisions 1 to 4: the bridge reads the places from the
  record as the frame of M has them; the row puts `{record -> bridge}` into the table of the arena through `Lowered arena_to_ref_lmx record` and `arena_key_pointer_to_int row`). The call through a reference
  `ref(a b)` (decision 4: a record of the description, the bridge by the table of the arena) is one more form after the bridge.
- **The callback release** (`kernel3_callback_release_pending` 1): the door `c.lmx_callback_release` is a call of the library's release; the unit owes it once, at the end, with the references (S6 left that
  accounting in place and made the refusal its own, so nothing else carries it).

## 6. Order, files, gates

| step | slice | files | machine |
| --- | --- | --- | --- |
| 0 | D3, the postfix `@` (the lead's GO; after Haiku's f1+registry publication) | expression.lm2, binding.lm2, typing.lm2, one hunk of lower.lm2 | one gate (5 minutes of translation, 3 of natives, 8 of census), Haiku's gate on the B1 cases |
| 1 | S4-A: the group record (rank 1) | lower.lm2 (`declaration_items`, the atom branch), lower_unit.lm2 (the assembly) | one gate; the pins of three refusals become values |
| 2 | S4-B: the address of a place in every position (rank 2) | lower.lm2 (the three sites; the same ten lines as D3's hunk, so after it) | one gate |
| 3 | S4-C: the TYPE of a reference place (rank 3) | lower_ref.lm2, lower_unit.lm2 (the TYPE text) | one gate |
| 4 | S4-0: the synthetic call writer (rank 4), `end` cut in two feeders | lower_call.lm2, lower_synth.lm2 | one gate; the comparer must show the written calls unchanged |
| 5 | Array locals, references (bridge, row, call through), the callback release | lower_synth.lm2, lower_ref.lm2, lower_unit.lm2 | one gate each |

Slices 1 to 3 are independent of one another and of the call writer; slice 1 and slice 2 are the only two that move the census by more than a handful of methods. The census wall time stays in each table.
After slices 0 to 3 the lowerer side, by the table above, holds 24 first-refused methods (12 on the call writer, 1 call through a reference, 3 single readings, the rest of rank 3's neighbours), and the lowering
of the kernel is limited by the upstream front and by what the front uncovers.

## 7. (the questions of the first version, answered in section 8)

## 8. The lead's rulings of 16 December, and what they change

- **Q1 accepted: the C record local** for EVERY group of two or more names, with no pre-scan; S7's separate locals and `kernel3_group_array_pending` go away. The author's rule that all work is in the FRAME
  and a local never gets a graph record (14 December); n same-typed fields have the size n×sizeof(T) and the alignment of T on every ABI the translator targets, so the record IS the dense `[n]T` that the
  semantics gives a group (3.5, line 398). No stride assertion, as in D2.
- **Q2: one rule for the address of a place** (section 3): written in every position; `return: @x` refused pending with `kernel3_return_address_pending` until its storage is the caller's.
- **Q3: the mock `Lowered`, under two conditions**: the mock declares exactly the paths and DATA of the real entries it stands for (copied, not invented), and the comparer checks the text of the written call byte
  for byte. The real library is exercised by the WSL lowered base and the self-build; a Thread in the test entry would need the lowered library itself, which is circular until self-lowering works.
- **Q4: the order by weight**: D3, then S4-A, S4-B, S4-C, S4-0. The design of S4-0 is written during the waits: `D5-S4-0-SYNTHETIC-CALL-DESIGN-1216.md`.
