# SHARES-226: which shares of 226 change the same kernel methods (for opus)

Base: the frozen copy of worktrees/join225 (kernel-3/kernel), HEAD a705e6c4e, copy time 2026-12-26T23:14:15 (scratchpad snap). Each share is applied to its own fresh copy of the base; the instrumented run applies every anchor that stands and records the ones that do not. Line numbers are lines of the base files. `method` is Module\group\method by the head chain of the new (or base) text.

Not applied as kernel shares: 13-index-entry-tests changes only `tests/pointer_deref_field.lm2` (test file, not kernel).

New on main since the first list (commit messages with 226): 3ee409476 [haiku] lit226 is a kernel share (dev/k3-work/haiku/lit226/apply_literal226.py), added below as 14-literal226. Not kernel shares: d32fef40f (README only), 256fb7f6f (cast226 programs and acceptance rows, no kernel file), 85a5fdf3a (coder SESSION-STATE.md only), 6c694a37c (design text), 718c45a76 (helper's merge preparation, one patch of 5923 lines that states no common code is changed here; not analysed as a share).

## 1. Shares, one line each, then their methods

- **01-threadfree**: applies to the base; files graph_transfer.lm2, thread.lm2; 3 method(s) touched.
    - `graph_transfer.lm2` `GraphTransfer` — changed, anchor at base line 897
    - `graph_transfer.lm2` `GraphTransfer\source_destination_graph_eternal_roots\copy_free` — added, anchor at base line 963
    - `thread.lm2` `Thread\made_to_ref_lmx\of` — changed, anchor at base line 42

- **02-rootowner**: applies to the base; files layout.lm2, unit.lm2, walk.lm2; 8 method(s) touched.
    - `layout.lm2` `layout\WalkState` — changed, anchor at base line 1335
    - `unit.lm2` `Unit\state_holder_key_to_int\data` — changed, anchor at base line 2047
    - `walk.lm2` `Walk\state_group_text_to_int_arrays` — changed, anchor at base line 15504
    - `walk.lm2` `Walk\state_holder_up_text_to_int\hidden` — changed, anchor at base line 15558
    - `walk.lm2` `Walk\state_met_text_to_int\spot` — changed, anchor at base line 25378
    - `walk.lm2` `Walk\state_name_written_to_int` — added, anchor at base line 12130
    - `walk.lm2` `Walk\state_node_out_to_int\reference` — changed, anchor at base line 529
    - `walk.lm2` `Walk\state_slot_text_to_int\hidden` — changed, anchor at base line 28392

- **03-imported-signature**: applies to the base; files layout.lm2, walk.lm2; 6 method(s) touched.
    - `layout.lm2` `layout\PlaceList` — changed, anchor at base line 1152
    - `walk.lm2` `Walk\state_imports_to_ref_lmx` — added, anchor at base line 21299
    - `walk.lm2` `Walk\state_name_to_ref_lmx\aliased` — changed, anchor at base line 21685
    - `walk.lm2` `Walk\state_name_to_ref_lmx\inline` — changed, anchor at base line 21510
    - `walk.lm2` `Walk\state_places_forget` — changed, anchor at base line 8016
    - `walk.lm2` `Walk\state_places_get\get` — changed, anchor at base line 7606

- **04-sys-indexof**: applies to the base; files interpreter.lm2, records.lm2, walk.lm2; 5 method(s) touched.
    - `interpreter.lm2` `Interpreter\state_slot_to_int` — changed, anchor at base line 4476
    - `interpreter.lm2` `Interpreter\state_slot_to_int\called` — changed, anchor at base line 5395
    - `records.lm2` `Records` — changed, anchor at base line 358
    - `walk.lm2` `Walk\state_slot_out_to_int\call` — changed, anchor at base line 17113
    - `walk.lm2` `Walk\state_slot_text_to_int\plain` — changed, anchor at base line 27113

- **05-sys-descriptor**: applies to the base; files interpreter.lm2, records.lm2, walk.lm2; 4 method(s) touched.
    - `interpreter.lm2` `Interpreter\state_slot_to_int\called` — changed, anchor at base line 5395
    - `records.lm2` `Records` — changed, anchor at base line 358
    - `walk.lm2` `Walk\state_slot_out_to_int\call` — changed, anchor at base line 17113
    - `walk.lm2` `Walk\state_slot_text_to_int\plain` — changed, anchor at base line 27113

- **06-start-modes**: applies to the base; files arena.lm2, layout.lm2, recipe.lm2, tool.lm2, unit.lm2; 5 method(s) touched.
    - `arena.lm2` `Arena\chunk_size\create` — changed, anchor at base line 46
    - `layout.lm2` `layout\KernelArena` — changed, anchor at base line 393
    - `recipe.lm2` `Recipe\arena_root` — changed, anchor at base line 58
    - `tool.lm2` `Tool\arena_recipe_sources_program_product\translate` — changed, anchor at base line 1527
    - `unit.lm2` `Unit\state_asks_to_int\judged` — changed, anchor at base line 2385

- **07-groupval**: FAILS on the base (1 anchor(s) do not stand); files interpreter.lm2, walk.lm2; 7 method(s) touched.
    - `interpreter.lm2` `Interpreter\state_callee_actuals_labels_to_int\handed` — changed, anchor at base line 1193
    - `interpreter.lm2` `Interpreter\state_slot_to_int\called` — changed, anchor at base line 5439
    - `walk.lm2` `Walk\state_data_group_to_ref_lmx` — added, anchor at base line 4049
    - `walk.lm2` `Walk\state_route_into_to_int\routed_into` — changed, anchor at base line 5668
    - `walk.lm2` `Walk\state_slot_binding_text_to_int\bind_write` — changed, anchor at base line 29956
    - `walk.lm2` `Walk\state_slot_out_to_int\grouped` — changed, anchor at base line 17040
    - `walk.lm2` `Walk\state_slot_text_to_int\plain` — changed, anchor at base line 26954

- **08-arrow**: applies to the base; files interpreter.lm2, walk.lm2; 8 method(s) touched.
    - `interpreter.lm2` `Interpreter\state_holder_to_int_required\supplied` — changed, anchor at base line 8430
    - `interpreter.lm2` `Interpreter\state_slot_to_int\calling` — changed, anchor at base line 4376
    - `interpreter.lm2` `Interpreter\state_slot_to_int\computed` — changed, anchor at base line 5094
    - `walk.lm2` `Walk\size_t_to_ref_char_group\carried` — changed, anchor at base line 22215
    - `walk.lm2` `Walk\state_arrow_to_int` — added, anchor at base line 16671
    - `walk.lm2` `Walk\state_places_names_collect\collect` — changed, anchor at base line 7839
    - `walk.lm2` `Walk\state_slot_out_to_int` — changed, anchor at base line 17057
    - `walk.lm2` `Walk\state_slot_text_to_int` — changed, anchor at base line 27263

- **09-satisfies**: applies to the base; files interpreter.lm2, walk.lm2; 3 method(s) touched.
    - `interpreter.lm2` `Interpreter\state_slot_to_int\called` — changed, anchor at base line 5375
    - `walk.lm2` `Walk` — changed, anchor at base line 517
    - `walk.lm2` `Walk\state_slot_text_to_int\plain` — changed, anchor at base line 27063

- **10-cast-key**: applies to the base; files walk.lm2; 3 method(s) touched.
    - `walk.lm2` `Walk` — changed, anchor at base line 15983
    - `walk.lm2` `Walk\state_slot_char_char_to_int\c_call` — changed, anchor at base line 15913
    - `walk.lm2` `Walk\state_slot_text_to_int\plain` — changed, anchor at base line 27154

- **11-aim-callable**: applies to the base; files walk.lm2; 2 method(s) touched.
    - `walk.lm2` `Walk\state_local_to_ref_lmx\pointed` — changed, anchor at base line 31157
    - `walk.lm2` `Walk\state_model_to_ref_lmx\of_type` — changed, anchor at base line 2112

- **12-index-entry**: FAILS on the base (1 anchor(s) do not stand); files interpreter.lm2, layout.lm2, records.lm2, walk.lm2; 23 method(s) touched.
    - `interpreter.lm2` `Interpreter\state_holder_to_int\based` — changed, anchor at base line 1676
    - `interpreter.lm2` `Interpreter\state_holder_to_int\begun` — changed, anchor at base line 1652
    - `interpreter.lm2` `Interpreter\state_slot_to_int\element` — changed, anchor at base line 4785
    - `interpreter.lm2` `Interpreter\state_slot_to_int\targeted` — changed, anchor at base line 6364
    - `interpreter.lm2` `Interpreter\state_slot_to_int\typed_of` — changed, anchor at base line 5786
    - `interpreter.lm2` `Interpreter\state_slot_to_int_entry` — added, anchor at base line 3378
    - `layout.lm2` `layout\WalkState` — changed, anchor at base line 1684
    - `records.lm2` `Records` — changed, anchor at base line 272
    - `walk.lm2` `Walk` — changed, anchor at base line 12538
    - `walk.lm2` `Walk\size_t_to_ref_char_group\carried` — changed, anchor at base line 22221
    - `walk.lm2` `Walk\state_holder_left_right_to_int_beside\found` — changed, anchor at base line 26104
    - `walk.lm2` `Walk\state_holder_text_to_int_beside` — changed, anchor at base line 26169
    - `walk.lm2` `Walk\state_holder_type_text_to_int_stated` — changed, anchor at base line 26044
    - `walk.lm2` `Walk\state_holder_type_to_int_stated\taken` — changed, anchor at base line 25996
    - `walk.lm2` `Walk\state_route_into_to_int\routed_into` — changed, anchor at base line 5668
    - `walk.lm2` `Walk\state_slot_out_to_int\described` — changed, anchor at base line 17370
    - `walk.lm2` `Walk\state_slot_out_to_int\index` — changed, anchor at base line 17180
    - `walk.lm2` `Walk\state_slot_out_to_int\path` — changed, anchor at base line 17658
    - `walk.lm2` `Walk\state_slot_out_to_int\suffix` — changed, anchor at base line 17971
    - `walk.lm2` `Walk\state_slot_text_to_int\plain` — changed, anchor at base line 26928
    - `walk.lm2` `Walk\state_slot_text_to_int\square` — changed, anchor at base line 26652
    - `walk.lm2` `Walk\state_slot_text_to_int\suffix` — changed, anchor at base line 29562
    - `walk.lm2` `Walk\state_unknown_path_to_int` — changed, anchor at base line 26277

- **13-index-entry-tests**: applies to the base; files (none); 0 method(s) touched.

- **14-literal226**: applies to the base; files walk.lm2; 1 method(s) touched.
    - `walk.lm2` `Walk\state_slot_binding_text_to_int\bind_write` — changed, anchor at base line 29901

## 2. Pairs: a method changed by two or more shares

### `interpreter.lm2` `Interpreter\state_slot_to_int\called` — shares: 04-sys-indexof, 05-sys-descriptor, 07-groupval, 09-satisfies

**04-sys-indexof** (changed, base line 5395):

old:
```

```
new:
```
                if: Printer\arena_name_word\equals(arena word "sys.indexof") != 0 && (length(holder) = 2U || length(holder) = 3U)
                    return: Interpreter\state_slot_to_int\found_index(state slot)
```

**05-sys-descriptor** (changed, base line 5395):

old:
```

```
new:
```
                if: Printer\arena_name_word\equals(arena word "sys.descriptor") != 0 && length(holder) = 1U
                    described :int Interpreter\state_slot_to_int\computed(state (cast: (@@) holder\storage))
                    if: described != Interpreter\flows\next
                        return: described
                    if: state\answer\type != Interpreter\state_word_to_ref_lmx\typed(state Names\arena_bytes_count\intern(arena "lmx" 3U)) || state\answer\magnitude = 0ULL
                        return: Interpreter\state_rule_to_int\refuse(state "sys.descriptor of a value is not interpreted yet")
                    pointed_type :@byte (cast: (@byte) (cast: (uintptr_t) state\answer\magnitude))
                    if: Records\value\type_of(pointed_type) != Types\arena_to_ref_l
```

**07-groupval** (changed, base line 5439):

old:
```

                    if: (Arena\arena_address\held_value(arena whole) = 0 && Interpreter\frame_top_to_int\owned(state\frame state\own_top) = 0) || Arena\arena_address\in_array(arena whole) != 0
```
new:
```
                # `length` of a written group reads it as data: the number of its fields
                if: Printer\arena_name_word\equals(arena word "length") != 0 && length(holder) = 1U
                    counted_walking :@WalkState Interpreter\state_to_ref_WalkState\asked(state)
                    if: counted_walking != 0
                        counted_group :@KernelLmx Walk\state_data_group_to_ref_lmx\written(counted_walking (cast: (@@) holder\storage))
                        if: counted_group != 0
                            tally :@StaticValue state\answer
                            tally\state := Static\states\known
                            tally\negative := 0
                            tally\floating := 0
                            tally\exponent := 0
                   
                    # a group of literals stands as one dense record, a header with its length and no TYPE before it: a bare pointer to it is held by the arena
                    if: (Arena\arena_address\held_value(arena whole) = 0 && Interpreter\frame_top_to_int\owned(state\frame state\own_top) = 0 && (bare_held = 0 || Arena\arena_address\held_address(arena whole) = 0)) || Arena\arena_address\i
```

**09-satisfies** (changed, base line 5375):

old:
```

```
new:
```
                    checks :@KernelLmx Walk\state_holder_to_ref_lmx_checks\built(asking holder)
                    if: checks != 0
                        return: Interpreter\state_slot_to_int\computed(state (cast: (@@) checks\storage))
```

### `layout.lm2` `layout\WalkState` — shares: 02-rootowner, 12-index-entry

**02-rootowner** (changed, base line 1335):

old:
```

```
new:
```
            root_writes :@@, root_write_count :size_t, root_write_room :size_t, root_writes_built :int
            root_places :@size_t, root_place_count :size_t, root_place_room :size_t, root_places_built :int
```

**12-index-entry** (changed, base line 1684):

old:
```

```
new:
```
            # 1 while the text of `p[i]` is written as the head of a path: the Structure that the entry is
            entry_through :int
```

### `records.lm2` `Records` — shares: 04-sys-indexof, 05-sys-descriptor, 12-index-entry

**04-sys-indexof** (changed, base line 358):

old:
```

```
new:
```
        # `sys.indexof(field parent)` and `(field index parent)` of a program (the interpreter's found_index does the same): by the address of the field
        field_parent_to_size_t:
            field :@
            parent :@KernelLmx
            return: size_t
            only:
                if: parent = 0
                    c.fprintf(c.stderr "a dereference of a null pointer\n")
                    c.exit(16)
                cells :@@ (cast: (@@) parent\storage)
                counted :size_t 0U
                at :size_t 0U
                found :size_t 0U
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                while: at < length(parent)
                    same :int (cast: (int) (cells[at] = field))
                    el
```

**05-sys-descriptor** (changed, base line 358):

old:
```

```
new:
```
        # `sys.descriptor(TypeRef)` of a program: the canonical system description itself; a value of TYPE lmx that is no system TYPE stops by words
        described_to_ref_lmx:
            value :@KernelLmx
            return: @KernelLmx
            typed:
                arena :@KernelArena Thread\item_to_ref_KernelArena\arena(Thread\ref_lmx\current())
                if: value = 0 || arena = 0 || Records\value\type_of((cast: (@byte) value)) != Types\arena_to_ref_lmx\meta(arena)
                    c.fprintf(c.stderr "sys.descriptor of what is no system TYPE is not written yet\n")
                    c.exit(16)
                return: value
        ---
```

**12-index-entry** (changed, base line 272):

old:
```

```
new:
```
        # ENTRY i OF THE STRUCTURE THAT A POINTER HOLDS, `p[i]` (LMX_semantics 15.1.1: «A Structure serves as a sequence of `@` entries through ordinary length and indexing»): the slot, read from the
        # header each time, for the table of the entries moves when the Structure grows. A null pointer and an index beyond length fail here, by words
        owner_entry_to_ref_ref:
            owner :@KernelLmx
            index :longlong
            return: @@
            entry:
                if: owner = 0
                    Platform\text\abort("a dereference of a null pointer")
                if: index < 0LL || (cast: (ulonglong) index) >= (cast: (ulonglong) length(owner))
                    Platform\text\abort("an index beyond the length of the Structure that the pointer holds")
    
```

### `walk.lm2` `Walk` — shares: 09-satisfies, 10-cast-key, 12-index-entry

**09-satisfies** (changed, base line 517):

old:
```

```
new:
```
        # the expression of the checks of a `satisfies` whose Consumer holds `test:` forms, as a graph whose first cell is it; 0 where the form is no such one
        state_holder_to_ref_lmx_checks:
            state :@WalkState
            holder :@KernelLmx
            return: @KernelLmx
            built:
                arena :@KernelArena state\arena
                if: Walk\arena_list_to_size_t\operands(arena holder) != 3U
                    return: 0
                cells :@@ (cast: (@@) holder\storage)
                candidate_word :@KernelLmx Walk\state_slot_to_ref_lmx_checks\named(state cells)
                model_word :@KernelLmx Walk\state_slot_to_ref_lmx_checks\named(state cells + 1U)
                consumer_word :@KernelLmx Walk\state_slot_to_ref_lmx_checks\named(state ce
```

**10-cast-key** (changed, base line 15983):

old:
```

```
new:
```
        ---
        state_cast_c_to_int:
            state :@WalkState
            type_field :@@
            text :@LowerText
            wrapped :int
            return: int
            # THE TYPE OF A CAST TO A TYPE OF C, as the body and the key both write it (Opus, 26 Dec): `(@c.T)` in the text of a call's operand (wrapped 1),
            # `@c.T` in the key of a call of C (wrapped 0). 1 where it is written; 0 where the TYPE is not one of C (nothing is written); 2 where memory is short
            written:
                arena :@KernelArena state\arena
                door_cell :@@ type_field
                door_stars :size_t 0U
                while: Printer\arena_place\field(arena door_cell) = Printer\field\frame && length((cast: (@KernelLmx) door_cell@)) = 1U && Printer\arena_name
```

**12-index-entry** (changed, base line 12538):

old:
```

```
new:
```
        # `p[i]` where p is a pointer, bare (`:@`) or of a Model (`:@Body`), to a Structure of the graph: its entry i
        state_slot_to_int_entry:
            state :@WalkState
            slot :@@
            return: int
            # 1 where a place of this TYPE holds such a pointer
            aimed:
                type :@KernelLmx (cast: (@KernelLmx) slot@)
                if: state\flat = 0 || type = 0
                    return: 0
                if: type = Types\arena_to_ref_lmx\pointer(state\arena)
                    return: 1
                return: (cast: (int) (Walk\arena_type_to_int\pointer(state\arena type) != 0 && Walk\state_model_to_ref_lmx\of_type(state type 0) != 0))
            # 1 where the node is `p[i]` of such a p
            indexed:
                arena :@Ker
```

### `walk.lm2` `Walk\size_t_to_ref_char_group\carried` — shares: 08-arrow, 12-index-entry

**08-arrow** (changed, base line 22215):

old:
```

```
new:
```
                # the canonical name of a text, as the value of a signature written by `->` is made
                if: at = 29U
                    return: "Names\\arena_bytes_count"
```

**12-index-entry** (changed, base line 22221):

old:
```

```
new:
```
                if: at = 32U
                    return: "Records\\owner_entry_to_ref_ref"
                if: at = 33U
                    return: "Records\\owner_entry_to_ref_lmx"
```

### `walk.lm2` `Walk\state_route_into_to_int\routed_into` — shares: 07-groupval, 12-index-entry

**07-groupval** (changed, base line 5668):

old:
```

```
new:
```
                    return: 1
                # a written group into a pointer place is data: the place takes its address
                if: Walk\arena_type_to_int\pointer(arena into) != 0 && Walk\state_data_group_to_ref_lmx\written(state value) != 0
```

**12-index-entry** (changed, base line 5668):

old:
```

```
new:
```
                    return: 1
                if: Walk\state_slot_to_int_entry\value(state value) != 0 && Walk\state_holder_type_to_int_stated\taken(state (cast: (@KernelLmx) value@) into) != 0
```

### `walk.lm2` `Walk\state_slot_binding_text_to_int\bind_write` — shares: 07-groupval, 14-literal226

**07-groupval** (changed, base line 29956):

old:
```
                        closes :int Walk\state_into_value_text_to_int\opening(state formal_into (cast: (@@) values[at]) text formal_name 0)
                        named_part :int Walk\state_slot_text_to_int\node(state values[at] text)
```
new:
```
                        # a written group for a pointer input is data: the input takes the address of the written Structure, read from the graph
                        given_data :@KernelLmx 0
                        if: formal_into != 0 && Walk\arena_type_to_int\pointer(arena formal_into) != 0
                            given_data := Walk\state_data_group_to_ref_lmx\written(state (cast: (@@) values[at]))
                        closes :int 0
                        if: given_data = 0
                            closes := Walk\state_into_value_text_to_int\opening(state formal_into (cast: (@@) values[at]) text formal_name 0)
                        named_part :int 0
                        if: given_data != 0
                            named_part := Walk\state_owner_text_to_int\graph_node(state given_data text)
                        else:
                            named_part := Walk\state_slot_text_to_int\node(state values[at] text)
```

**14-literal226** (changed, base line 29901):

old:
```

```
new:
```
                        # a quoted text given at a pointer to an LMX value (the operand of sys.fromLmx and the other sys operators, LMX_semantics :3038)
                        # is an Array of char: the literal is made a local Array as a named text is (state_slot_literal_to_int). Mend of 26 December 2026 (haiku)
                        mend_slot :@@ (cast: (@@) values[at])
                        if: wanted_array != 0 && wanted_array = Types\arena_to_ref_lmx\lmx_pointer(arena) && (Printer\arena_place\field(arena mend_slot) = Printer\field\literal || Printer\arena_place\field(arena mend_slot) = Printer\field\record)
                            wanted_array := Types\arena_to_ref_lmx\characters(arena)
```

### `walk.lm2` `Walk\state_slot_out_to_int\call` — shares: 04-sys-indexof, 05-sys-descriptor

**04-sys-indexof** (changed, base line 17113):

old:
```

```
new:
```
                # `sys.indexof(field parent)`, `sys.indexof(field index parent)`: the physical index, a size_t
                if: label != 0 && Walk\lmx_text_to_int\among(label "sys.indexof") != 0
                    if: length((cast: (@KernelLmx) slot@)) != 2U && length((cast: (@KernelLmx) slot@)) != 3U
                        return: Walk\state_rule_to_int\refuse(state "sys.indexof takes the field and the parent, or the field, the occurrence and the parent")
                    placed_index :int foreign()
                    if: placed_index != 0
                        return: placed_index
                    out\type := Literal\arena_spelled\system(arena "size_t")
                    return: 0
```

**05-sys-descriptor** (changed, base line 17113):

old:
```

```
new:
```
                # `sys.descriptor(TypeRef)`: an operand of TYPE lmx that names a system TYPE; a value's header addresses are not written yet
                if: label != 0 && Walk\lmx_text_to_int\among(label "sys.descriptor") != 0
                    if: length((cast: (@KernelLmx) slot@)) != 1U
                        return: Walk\state_form_to_int\note(state "the sys operations are not written in this slice" 0)
                    given :@WalkType Walk\state_to_ref_type\cell(state)
                    if: given = 0
                        return: 1
                    shaped :int Walk\state_slot_out_to_int\type(state (cast: (@@) ((cast: (@KernelLmx) slot@))\storage) given)
                    state\top := state\top - 1U
                    if: shaped != 0
                        return: s
```

### `walk.lm2` `Walk\state_slot_text_to_int\plain` — shares: 04-sys-indexof, 05-sys-descriptor, 07-groupval, 09-satisfies, 10-cast-key, 12-index-entry

**04-sys-indexof** (changed, base line 27113):

old:
```

```
new:
```
                    # `sys.indexof(field parent)` and `(field index parent)`: the kernel's methods of Records, by their number of actuals
                    if: Walk\lmx_text_to_int\among(name "sys.indexof") != 0
                        if: length(holder) = 2U
                            change_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "field_parent_to_size_t")
                        else:
                            change_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "field_count_parent_to_size_t")
                        if: change_call = 0
                            return: Walk\state_form_to_int\note(state "sys.indexof" "A call of sys.indexof is not written yet: the Records library method is missing.")
                        kept_finder :@Ke
```

**05-sys-descriptor** (changed, base line 27113):

old:
```

```
new:
```
                    # `sys.descriptor(TypeRef)`: the kernel's method Records\described_to_ref_lmx
                    if: Walk\lmx_text_to_int\among(name "sys.descriptor") != 0
                        change_call := Walk\state_text_text_to_ref_lmx\library(state "Records" "described_to_ref_lmx")
                        if: change_call = 0
                            return: Walk\state_form_to_int\note(state "sys.descriptor" "A call of sys.descriptor is not written yet: the Records library method is missing.")
                        kept_described :@KernelLmx state\callee
                        state\callee := change_call
                        named_described :int Walk\state_slot_text_to_int\named_path(state 0 text)
                        state\callee := kept_described
                 
```

**07-groupval** (changed, base line 26954):

old:
```

```
new:
```
                    # `length` of a written group reads it as data: the number of its fields
                    if: Walk\lmx_text_to_int\among(name "length") != 0
                        counted_group :@KernelLmx Walk\state_data_group_to_ref_lmx\written(state operands)
                        if: counted_group != 0
                            if: LowerOut\text_number_to_int\write(text (cast: (size_t) Walk\state_data_group_to_int\members(state counted_group))) != 0 || LowerOut\text_char_to_int\put(text 'U') != 0
                                return: 2
                            return: 0
```

**09-satisfies** (changed, base line 27063):

old:
```

```
new:
```
                    checks :@KernelLmx Walk\state_holder_to_ref_lmx_checks\built(state holder)
                    if: checks != 0
                        return: Walk\state_slot_text_to_int\node(state (cast: (@@) checks\storage) text)
```

**10-cast-key** (changed, base line 27154):

old:
```

                            door_cell :@@ type_field
                            door_stars :size_t 0U
                            while: Printer\arena_place\field(arena door_cell) = Printer\field\frame && length((cast: (@KernelLmx) door_cell@)) = 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena door_cell) "@") != 0
                                door_cell := (cast: (@@) (cast: (@KernelLmx) door_cell@)\storage)
                                door_stars := door_stars + 1U
                            door_word :@KernelLmx Names\arena_slot\lookup(arena door_cell)
                            if: door_word != 0 && CDoor\arena_name_to_int\door(arena door_word) != 0
                                if: LowerOut\text_char_to_int\put(text '(') != 0
                         
```
new:
```
                        door_done :int 0
                            door_done := Walk\state_cast_c_to_int\written(state type_field text 1)
                            if: door_done = 2
                                return: 2
                        if: door_done = 1
                            at := at + 1U
                            emitted := emitted + 1U
                            continue
```

**12-index-entry** (changed, base line 26928):

old:
```

```
new:
```
                    # the entry is the address of the record; its `@` would be the record's value
                    if: Walk\state_slot_to_int_entry\value(state operands) != 0
                        operands := (cast: (@@) ((cast: (@KernelLmx) operands@))\storage)
```

## 3. Anchors that do not stand letter for letter in the base of 225
Two shares do not stand on the base of 225 as written. Both fail on an anchor in `interpreter.lm2`; the rest of each script's anchors stand (or follow from an earlier edit in the same script). Each share must be made again.

- **07-groupval**: the anchor `if: Interpreter\state_type_to_int\header(state counted\type) = 0 && Interpreter\state_type_to_int\...` stood once in a705e6c4e at line 5351 of `interpreter.lm2`. On join225 the same region changed at lines 5453-5459: `bare_node :int 0` and `if: counted\magnitude != 0ULL && Interpreter\state_type_to_int\pointer...` now stand there, and the anchor's `if:` line is gone. Re-make 07 against the join225 text at 5453-5459.
- **12-index-entry**: the anchor `if: whole = 0` followed by `return: Interpreter\state_rule_to_int\refuse(state "a dereference of a ...` stood once in a705e6c4e at lines 4702-4703. On join225, line 4795 replaced the `return:` line by `return: Interpreter\state_failure_to_int\raised(state "a dereference o...` (`state_rule_to_int\refuse` became `state_failure_to_int\raised`). Re-make 12 with the join225 text at line 4795.

Anchors that failed only because an earlier edit of the same script created them (chained) are not counted: they stand after that edit.

## 4. Same method added by two shares

None.

