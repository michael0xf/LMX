# D2: typed declaration groups in the lowerer (design note, 16 December 2026, Sonnet; for the lead's reading before any code)

The lead's ruling of 16 December: a typed declaration group is ONE place, a dense `[n]T` array (html/LMX_semantics.en.md, section 3.5 and line 398: «The group `S: int: x := 10, y := 20` remains a named
`int` field containing a dense `[2]int`. Its values are contiguous, and element names come from the same common table. The paths are `S\int\x` and `S\int\y`. Repeated type groups use ordinary
occurrence selection, for example `S\(1)int\x`»); lower it as one array local `lm_g<k> :[n]T`, reads and writes of `failures` as `lm_g<k>[0]`, values evaluated in written order; settle (a) how S1 lays out a
DATA group of several names in the shape, and (b) the occurrence paths `S\(1)int\x`. This note records what the sources say the lowered text can express TODAY, which changes the order of the work, and proposes
a way that keeps the contiguity rule without waiting for the library calls. Nothing is coded.

## 1. What the sources say (every statement was read in the tree of main `50544d015`, none was run)

1. **A language Array in L1 is a graph object, not a C array.** L1_spec section 20: `[]:` in L1 is a language Array, a Structure on the shared `Lmx` base; only the explicit `c.array:` door selects a raw
   contiguous C array; «the former lowering of bare L1 `[]:` directly to a C array is an implementation state to remove».
2. **No `c.array:` form exists.** `tests/l1_emit_header.lm2`, its header comment (the lead's approval): «a language Array in a record is refused by L1_spec 20, and no c.array: form exists». So neither a
   record field nor a local can be written as a raw `T name[n]` by the L1 chain today.
3. **A local language Array is made by a library call, and that call is not written.** `LowerSynth job_item_indent_to_int array` (lower_synth.lm2) writes `names := ["a" "bb"]` as a call of
   `Lowered offset_levels_count_to_ref_lmx array` in the arena of the Thread, then stores each element through the dense `storage` pointer; the call writer `LowerSynth job_callee_data_site_indent_to_int call`
   refuses with `kernel3_synthetic_call_pending` (S1 made it a refusal until it is written; it is also the cascade source that S6 removed for the callback door). So no Array local, group or not, can be
   lowered before the synthetic call writer exists (the S4 work), and every use costs an arena allocation at each call of the method.
4. **The places of a DATA are separate fields of the signature record.** `LowerOwner places` lists the slots of the DATA in order; the record `S_<cname>` has `formal_<i>`, then `fcell_<i>`, for each place
   (i = position among the places of the owner); a place is written `lm_s\formal_<i>` (own) or `lm_x<N>\formal_<i>` (a group above). The group is invisible in that record: Binding gives it only as
   `result\container` of a place declared in a group (S2).
5. **A CODE local is a C local with its own word.** `Binding walk_slot_level found`: a place found at a CODE level stands `local`, found in the DATA of the method `input`, above it `group`, at the root of a
   module `module`; a CODE group's NAMEs are places of that kind (`declares` 1). The operand writer writes a local as its spelled word, so a reference to `failures` is `failures` already.
6. **The census after S5** (1872 methods): `declaration_form` 226 methods (14.6% of the refused). All 40 listed examples are typed CODE groups: `size_t: failures := 0U, seed_index := 0U`,
   `@KernelLmx: group := Probe(arena document\root), code := 0`, `@KernelChunk: chunk sealed`, and the multi-line form (`size_t:` with one item per line). `declaration` writes only `T: name` today
   (one bare name) and refuses a group of several names or one with a value (the comment in `declaration`: «written when the lowerer reads declarations from the graph (D2)»).

## 2. What follows

The rule (one dense place) cannot be written as an array in the lowered text now: points 1 to 3 make `lm_g<k> :[n]T` a graph Array built by a library call that does not exist, per call, in the arena. Waiting
for it would block 226 methods (and everything they hide) behind the largest remaining slice. The rule is about MEMORY: that the elements are contiguous and in written order, and that the names denote them.
Where nothing uses the group as an array, a C struct whose elements of one TYPE stand adjacent, or C locals of one TYPE declared one after another, satisfy it in every ABI the translator targets, with a
name per element and no rewriting of any reference. What the rule adds beyond that (the group as a whole value: `Owner\int` as an Array, `length` of it, an index over the group name, the address of its first
element) is exactly what needs the Array machinery.

## 3. Proposal (Option B): contiguous by layout, the whole-group forms refused until arrays exist

**CODE groups (the 226).** One line per item of the group, in written order, each item its own C local of the group's TYPE, so that nothing else of the method changes: a bare name `name :T`; a name with a
value (`name := value`, in the graph a typed record when the value is a literal, an infix `:=` otherwise) the prelude of the calls of its value root, then `name :T value`, by the same writer as S1c
`valued`, so the order of evaluation is the written order and a later item may use an earlier one. The head is written as the group writes it (the word of the Frame, or `@KernelLmx` for a descriptor
variable, as `declaration` does). Anything else in the list is refused with its own word (`declaration_form:<what>`: `item_form` for an item that is neither a name nor `name := value`, `item_name` for a
left side that is no atom). The writer is ONE method over the roots of the list (about 50 lines in lower.lm2), called from `declaration` where `row class = grouped`.
**Refused, with `kernel3_group_array_pending`**: a use of the group as a whole (the TYPE word as a step `x\int`, `length` or an index over the group, an address of an element once the places of an address are
written). These are not in the 226 first lines the census shows; the census after D2 will count them.

**DATA groups, question (a).** Keep one `formal_<i>` field per place (every place access, call writer, shape and fcell mapping stays as it is), but change the ORDER of the fields in `S_<cname>` so that the
places of a group of two or more names, which are consecutive in DATA order, stand adjacent: all `formal_<i>` first, in DATA order, then the `fcell_<i>` fields, then `result` (today they alternate
`formal_0; fcell_0; formal_1; fcell_1`, which separates the elements of a group). C then lays out the elements of one TYPE at the stride of the TYPE, which is the dense `[n]T` of the rule, and the unit
states it where it matters: a C99 compile-time assertion per group of the stride of its first two elements (the form the receiver already prints for a foreign scalar, L1_spec 21), if the L1 chain
lets the shape writer emit one; where it does not, the order rule is documented in the record writer and tested by a native case that reads two elements through one pointer (when the address of a
place is written; until then not testable and not claimed). This is a layout change of one writer (`LowerUnit arena_owner_text_to_int`) and does not change a single access text.

**The occurrence paths, question (b).** `S\(1)int\x` selects among same-named places by occurrence; in the lowered text no path to a group is written (a place is `lm_s\formal_<i>`, a local its word), so
the selector does not reach the writers, and D2 changes nothing in how a path is lowered. The one place where occurrences meet D2 is a WORD declared twice at one level (by one group or by two groups of one
TYPE): the semantics keeps both as separate places and requires `(i)name` to select, and the lowered C needs two distinct names, for which the lowerer has no suffix rule for locals today. D2 does not invent
one: the item writer checks the word against the words already declared in the method and refuses the second with `declaration_name:occurrence`; the rule that names the second place is a separate decision.

## 4. Tests (lower_run cases, all with values; the same three copies of the reference)

1. `group_two_names_with_values`: `int: one := 1, two := 2` then `return: one + two * 10` (21).
2. `group_names_then_assigned`: `size_t: a b`, `a := 4`, `b := 5`, `return: a * b` (20).
3. `group_item_uses_the_earlier_one`: `int: base := 3, twice := base + base` (6).
4. `group_with_a_call_value`: `int: first := Holder\make(), second := 2` with `make` returning 5 (the prelude of a call inside a group, 7).
5. `group_multiline`: the form with one item per line (the shape of the `size_t:` blocks in the census).
6. `group_pointer_head`: `@Box: left right` (pointer-record group, only the declaration lines; 5 after a test of both against 0).
Then the census after D2 for the count of `declaration_form` (expected near 0) and the next rules it uncovers.

## 5. Questions for the lead

- **Q1.** Option B now (separate C places, adjacent by layout, whole-group forms refused with their own word), the Array form when the synthetic call writer exists (S4); or hold D2 for S4? My recommendation is B:
  it is 1 writer and 1 layout order, and it unblocks the largest lowerer bucket; the Array form later replaces only the declaration line and the whole-group uses, not the names.
- **Q2.** The assertion for DATA contiguity: if the L1 chain cannot emit a compile-time stride assertion for a record, accept the layout order rule and its documentation, with the native test deferred until the
  address of a place is lowered?
- **Q3.** `declaration_name:occurrence` for a second declaration of one word at one level (the semantics keeps both places, `(i)name` selects, and the lowered C has no name for the second): accepted as the
  refusal until a suffix rule for local places is decided, or is there a rule for it already that I have not found?

## 6. The lead's decisions of 16 December and what the code (slice S7) does

**The principle (the lead):** the representation may differ from the dense `[n]T` of the semantics only where no accepted program can observe the difference. Separate locals in written order are invisible
as long as every form that observes the layout is refused exactly. **This is a temporary representation with exact refusals; the semantics' dense group remains the target**, and the Array form, written
after the synthetic call writer (S4), is its own slice that removes the refusal.

- **Q1: Option B now**, the dense array after S4.
- **Q2: no assertion.** The layout is unobservable while the observing forms refuse, and an L1 static-assert form would be new machinery. The DATA adjacency is by construction: `LowerUnit arena_owner_text_to_int shape_raw`
  writes all the `formal_<i>` fields in the order of the DATA first and the `fcell_<i>` fields after them, and says so in its comment.
- **Q3: yes**, `declaration_name:occurrence` until a suffix rule is decided. The code checks the NAMEs of ONE group against each other (the case a group writes by itself); a word repeated across two declarations
  of one level is not checked by the group writer, and stays the ambiguous-name refusal of Binding when the word is used.

**The refusals (exact set, `kernel3_group_array_pending` and its neighbours):**

| form that observes the layout | where it is refused |
| --- | --- |
| the address of an item of a CODE group of two or more names, `@first` or `@second` (the first item, which a comma ended, included) | the operand writer: `kernel3_group_array_pending`, by the slots of the items that the group writer keeps in a table of the job (`Lower job_slot_to_int kept` and `grouped`); a group of one name keeps no slot and its address is written (a single name has no neighbor to observe) |
| the address of a place of a DATA group | already `kernel3_place_address_pending` (a place of the DATA, a group above, a module) |
| pointer arithmetic from one element to another | needs an address: refused with the address |
| the group as an Array value, `length` or an index over it | a group has no name of its own in CODE (the TYPE word is the only one), so there is no spelling of it; a path through the group word of a DATA is as it was |

A group head that is no word (`declaration_form:head`), an item that is neither a NAME nor `name := value` (`declaration_form:item_form`, `:item_name`) and a word twice in one group
(`declaration_name:occurrence`) are refused with their own words. The writer is `Lower job_root_indent_to_int declaration_items`; `declaration` hands every list of the class `grouped` to it.

**The cases** (`tests/lower-run-reference.txt`, all with values except the one that must stay refused): `group_two_names_with_values` 21, `group_names_then_assigned` 20, `group_item_uses_the_earlier_one` 6,
`group_with_a_call_value` 7, `group_multiline` 6, `group_of_record_pointers` 5, and `group_item_address` (1 if it were lowered; refused `kernel3_group_array_pending`, which the comparer pins).

**A defect found by the gate of S7 and its repair (16 December, 06:19).** The first version counted the names of the group through Binding (`group_frame` and `declares`); that count does not see the items that a
comma ended (the expression a comma ends is wrapped in a group of its own, and its NAME is not a cell of the Frame), so a group of two names counted one, and `group_item_address`, the case that must stay refused,
was lowered (`void * step = &second;`). It was the case written for exactly this check, and the gate caught it. The repair keeps the slot of every item of a group of two or more names at the moment the group is
written, and the operand writer asks that table, which is exact for every item and independent of the state of the walk. Cases added: `group_first_item_address` (refused) and `group_single_item_address` (4).
