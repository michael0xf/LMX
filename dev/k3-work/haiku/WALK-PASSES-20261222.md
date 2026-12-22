# The walk passes: the reading of fable_pc's task (haiku, 22 December 2026)

Read only. Made by `dev/k3-work/haiku/walk_passes.py` from `lmx-dev/kernel-3/kernel` at main d01827c1a (the seven files of the task). Limits: the loop classification is read from the text of each loop (its condition, the targets of `:=` in its body, the names it calls); the mark B is set when the condition or the targets name a block, body, code, data or statement; the repeats of table 4 are matched by the text of the variable in the same position of a call, not by data flow.

## Table 1: the loops (B first; 300 of 335 rows shown; 35 left out (the last ones in file order, after the B rows))

| file:line | group\method (block) | while condition | walks | gives | B | calls in the body | callers |
|---|---|---|---|---|---|---|---|
| unit.lm2:1371 | Unit\state_slot_key_to_int (declaring) | `Printer\arena_place\field(arena above) = Printer\field\frame && Names\arena_slot\lookup(arena above) = state\ops\address && length(block) = 1U` | the condition as written | levels, above, block | B | - | none in the 7 files |
| unit.lm2:1390 | Unit\state_slot_key_to_int (declared) | `Printer\arena_place\field(arena above) = Printer\field\frame && Names\arena_slot\lookup(arena above) = state\ops\address && length(block) = 1U` | the condition as written | above, block | B | - | none in the 7 files |
| unit.lm2:1395 | Unit\state_slot_key_to_int (declared) | `at < length(block)` | an index over the items up to length(block) | state\list, state\index, at | B | Printer\arena_place\field, Walk\lmx_text_to_int\among, Names\arena_slot\lookup, Unit\state_slot_key_to_int\root, Unit\state_list_key_at_to_int\cell | none in the 7 files |
| walk.lm2:45 | Walk\arena_to_ref_state (open) | `cells != 0 && block != 0 && filled < 512U` | an index over the items up to 512U | cells[filled], filled | B | - | none in the 7 files |
| walk.lm2:1332 | Walk\state_slot_kind_to_int (declaring) | `Names\arena_slot\lookup(arena above) = state\ops\address && Printer\arena_place\field(arena above) = Printer\field\frame && length(block) = 1U` | the condition as written | levels, above, block | B | - | none in the 7 files |
| walk.lm2:1433 | Walk\state_index_to_int (cell) | `top > 0U` | the condition as written | top, above, block | B | Names\arena_slot\lookup, Printer\arena_place\field, Walk\state_index_key_to_int\add, Memory\address\free, Records\value\type_of | none in the 7 files |
| walk.lm2:1446 | Walk\state_index_to_int (cell) | `kind != 0 && Names\arena_slot\lookup(arena above) = state\ops\address && Printer\arena_place\field(arena above) = Printer\field\frame && length(block) = 1U` | a chain of pointers: one step per link while the pointer is set | above, block | B | - | none in the 7 files |
| walk.lm2:1452 | Walk\state_index_to_int (cell) | `member < length(block)` | an index over the items up to length(block) | member | B | Walk\state_member_to_ref_lmx\declared, Walk\state_index_key_to_int\add, Memory\address\free | none in the 7 files |
| walk.lm2:1467 | Walk\state_index_to_int (cell) | `member < length(block)` | an index over the items up to length(block) | held[top], top, member | B | - | none in the 7 files |
| walk.lm2:1643 | Walk\state_slot_limit_to_int (headed) | `Names\arena_slot\lookup(arena above) = state\ops\address && Printer\arena_place\field(arena above) = Printer\field\frame && length(block) = 1U` | the condition as written | levels, above, block | B | - | none in the 7 files |
| walk.lm2:1668 | Walk\state_slot_limit_to_int (headed) | `at < length(block)` | an index over the items up to length(block) | state\member_cells, names, matches | B | Walk\state_member_to_ref_lmx\declared | none in the 7 files |
| walk.lm2:1697 | Walk\state_slot_limit_to_int (headed) | `matches != 0 && at < length(block) && at < limit` | an index over the items up to limit | state\found, state\block, state\scanned | B | Walk\state_member_to_ref_lmx\declared, Walk\state_known_to_int\hit | none in the 7 files |
| walk.lm2:1726 | Walk\state_container_cell_size_to_int (before) | `i < length(container)` | an index over the items up to length(container) | i, state\want_cell, state\want_holder | B | Walk\state_slot_to_int\disabled, Printer\arena_place\field, Names\arena_slot\lookup, Modifiers\arena_name_to_int\modifier, Printer\arena_name_word\equals | none in the 7 files |
| walk.lm2:1748 | Walk\state_container_cell_size_to_int (before) | `Printer\arena_place\field(arena above) = Printer\field\frame && Names\arena_slot\lookup(arena above) = state\ops\address && length(block) = 1U` | the condition as written | levels, above, block | B | - | none in the 7 files |
| walk.lm2:1782 | Walk\state_container_cell_size_to_int (before) | `at < length(block)` | an index over the items up to length(block) | state\want_cell, state\want_holder, state\want_name | B | Walk\state_member_to_ref_lmx\declared | none in the 7 files |
| walk.lm2:1845 | Walk\state_slot_indent_text_to_int (cells) | `at < length(body)` | an index over the items up to length(body) | state\list, state\index, state\ret_word | B | Printer\arena_place\field, Names\arena_slot\lookup, Walk\lmx_text_to_int\among, CDoor\arena_name_to_int\door, Printer\arena_name_word\equals | none in the 7 files |
| walk.lm2:2150 | Walk\state_slot_indent_text_to_int (array_block) | `child < length(block)` | an index over the items up to length(block) | child, state\array_kind, state\array_name | B | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Walk\state_form_to_int\note, Walk\state_slot_indent_text_to_int\array_local | none in the 7 files |
| walk.lm2:2299 | Walk\state_slot_indent_text_to_int (statement) | `at < length(body)` | an index over the items up to length(body) | state\list, state\index, at | B | Walk\state_slot_indent_text_to_int\statement | none in the 7 files |
| walk.lm2:2378 | Walk\state_slot_indent_text_to_int (block_declares) | `Printer\arena_place\field(arena above) = Printer\field\frame && Names\arena_slot\lookup(arena above) = state\ops\address && length(block) = 1U` | the condition as written | levels, before, above | B | - | none in the 7 files |
| walk.lm2:2402 | Walk\state_slot_indent_text_to_int (block_declares) | `at < length(block)` | an index over the items up to length(block) | state\index, state\wanted, stars | B | Walk\state_member_to_ref_lmx\declared, Walk\state_form_to_int\note, Walk\state_label_to_int\word, LowerOut\text_count_to_int\spaces, LowerOut\text_lmx_to_int\add | none in the 7 files |
| walk.lm2:2492 | Walk\state_slot_indent_text_to_int (declaration) | `body_at < length(body)` | an index over the items up to length(body) | body_cells, body_at | B | Printer\arena_place\field | none in the 7 files |
| walk.lm2:2851 | Walk\state_holder_text_to_int (own) | `block_at < length(holder)` | an index over the items up to length(holder) | state\wanted, atom_at, block_at | B | Names\arena_slot\lookup, Printer\arena_place\field, Printer\arena_name_word\equals, Walk\state_rule_to_int\refuse | none in the 7 files |
| walk.lm2:5509 | Walk\state_shadow_to_int (between) | `holder != 0 && holder != above` | a chain of pointers: one step per link while the pointer is set | state\wanted, state\hits, state\unknown | B | Walk\state_container_limit_to_int\scan | none in the 7 files |
| translator.lm2:192 | Translator\arena_made_errors_declarations_methods_to_ref_lmx (attempt) | `at < count` | an index over the items up to count | slots[at], at | - | - | none in the 7 files |
| unit.lm2:61 | Unit\arena_entries_declarations_methods_errors_to_int (write) | `at < length(entries) && outcome = 0` | an index over the items up to length(entries) && outcome = 0 | top, outcome, root | - | Unit\arena_refused_word_node_to_int\note, Walk\state_to_int\reached | none in the 7 files |
| unit.lm2:64 | Unit\arena_entries_declarations_methods_errors_to_int (write) | `top != 0 && top\parent != 0` | a chain of pointers: one step per link while the pointer is set | top | - | - | none in the 7 files |
| unit.lm2:116 | Unit\arena_entries_declarations_methods_errors_to_int (write) | `left < methods\used && methods\bytes[left] != '\001'` | an index over the items up to methods\used && methods\bytes[left] != '\001' | left | - | - | none in the 7 files |
| unit.lm2:161 | Unit\arena_entries_declarations_methods_errors_to_int (write) | `looked < length(root) && registry = 0` | an index over the items up to length(root) && registry = 0 | registry, looked | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup | none in the 7 files |
| unit.lm2:199 | Unit\arena_state_root_to_out (entry) | `at < length(root) && finish = 0` | an index over the items up to length(root) && finish = 0 | start, finish, inside | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Unit\arena_state_slot_to_ref_lmx\method_of | none in the 7 files |
| unit.lm2:205 | Unit\arena_state_root_to_out (entry) | `inside < length(held)` | an index over the items up to length(held) | start, finish, inside | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Unit\arena_state_slot_to_ref_lmx\method_of | none in the 7 files |
| unit.lm2:249 | Unit\arena_state_slot_to_ref_lmx (method_of) | `inside < length(held)` | an index over the items up to length(held) | inside | - | Unit\state_slot_to_int\method | none in the 7 files |
| unit.lm2:287 | Unit\arena_refused_text_node_to_int (note) | `at < length(held)` | an index over the items up to length(held) | slots[at], at | - | - | none in the 7 files |
| unit.lm2:330 | Unit\state_root_key_to_int (from) | `start != 0 && start[at] != 0` | a chain of pointers: one step per link while the pointer is set | at, found, cell | - | LowerOut\to_ref_text\new, LowerOut\text_char_to_int\put, Printer\arena_name_word\equals, Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| unit.lm2:333 | Unit\state_root_key_to_int (from) | `step < 3 && segments != 0` | an index over the items up to 3 && segments != 0 | at, found, cell | - | LowerOut\to_ref_text\new, LowerOut\text_char_to_int\put, Printer\arena_name_word\equals, Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| unit.lm2:337 | Unit\state_root_key_to_int (from) | `start[at] != 0 && start[at] != '\\' && start[at] != ';'` | a chain of pointers: one step per link while the pointer is set | at | - | LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:343 | Unit\state_root_key_to_int (from) | `cell < length(segments) && found = 0` | an index over the items up to length(segments) && found = 0 | found, cell | - | Printer\arena_name_word\equals, Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| unit.lm2:424 | Unit\state_root_key_to_int (from) | `r0at < length(r0shown) && r0at < 200U` | an index over the items up to 200U | r0at | - | LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:450 | Unit\state_root_key_to_int (from) | `done < state\reach_count \|\| entry_at < state\entry_count` | an index over the items up to state\entry_count | gnodes, gsinks, entry_kind | - | Walk\address_size_to_ref\wider, LowerOut\to_ref_text\new, Walk\state_entry_text_to_int\block, Unit\arena_refused_word_node_to_int\note, Unit\arena_lmx_to_ref_lmx\os_branch | none in the 7 files |
| unit.lm2:510 | Unit\state_root_key_to_int (from) | `g < groups && (cast: (@byte) gnodes[g]) != (cast: (@byte) group)` | an index over the items up to groups && (cast: (@byte) gnodes[g]) != (cast: (@byte) group) | g | - | - | none in the 7 files |
| unit.lm2:515 | Unit\state_root_key_to_int (from) | `top != 0 && top\parent != 0 && top\parent\parent != 0` | a chain of pointers: one step per link while the pointer is set | top | - | - | none in the 7 files |
| unit.lm2:540 | Unit\state_root_key_to_int (from) | `member < length(group) && (cast: (@byte) members[member]) != (cast: (@byte) node)` | an index over the items up to length(group) && (cast: (@byte) members[member]) != (cast: (@byte) node) | member | - | - | none in the 7 files |
| unit.lm2:564 | Unit\state_root_key_to_int (from) | `holed < groups` | an index over the items up to groups | heading, number, holding | - | Unit\state_text_head_to_int\fill | none in the 7 files |
| unit.lm2:570 | Unit\state_root_key_to_int (from) | `number < state\reads_graph_room && heading = 0` | an index over the items up to state\reads_graph_room && heading = 0 | heading, number | - | - | none in the 7 files |
| unit.lm2:589 | Unit\state_root_key_to_int (from) | `platform < 2` | an index over the items up to 2 | module, same, skip | - | Unit\arena_lmx_to_int\windows, LowerOut\to_ref_text\new, LowerOut\text_lmx_to_int\add, Names\arena_address\lookup, LowerOut\text_word_to_int\add | none in the 7 files |
| unit.lm2:591 | Unit\state_root_key_to_int (from) | `first < groups` | an index over the items up to groups | module, same, skip | - | Unit\arena_lmx_to_int\windows, LowerOut\to_ref_text\new, LowerOut\text_lmx_to_int\add, Names\arena_address\lookup, LowerOut\text_word_to_int\add | none in the 7 files |
| unit.lm2:594 | Unit\state_root_key_to_int (from) | `module != 0 && module\parent != 0 && module\parent\parent != 0` | a chain of pointers: one step per link while the pointer is set | module | - | - | none in the 7 files |
| unit.lm2:602 | Unit\state_root_key_to_int (from) | `other < groups` | an index over the items up to groups | same, skip, gsinks[other] | - | Unit\arena_lmx_to_int\windows, LowerOut\text_bytes_count_to_int\add, LowerOut\text_to_int\release | none in the 7 files |
| unit.lm2:605 | Unit\state_root_key_to_int (from) | `same != 0 && same\parent != 0 && same\parent\parent != 0` | a chain of pointers: one step per link while the pointer is set | same | - | - | none in the 7 files |
| unit.lm2:610 | Unit\state_root_key_to_int (from) | `skip < text\used && text\bytes[skip] != '\n'` | an index over the items up to text\used && text\bytes[skip] != '\n' | skip | - | - | none in the 7 files |
| unit.lm2:625 | Unit\state_root_key_to_int (from.else) | `at < part\used` | an index over the items up to part\used | at | - | LowerOut\text_word_to_int\add, LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:667 | Unit\arena_lmx_to_ref_lmx (os_branch) | `at != 0 && at\parent != 0` | a chain of pointers: one step per link while the pointer is set | at | - | Names\arena_address\lookup, Printer\arena_name_word\equals | none in the 7 files |
| unit.lm2:700 | Unit\arena_holder_name_to_ref_lmx (cell_of) | `i < length(holder)` | an index over the items up to length(holder) | i | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| unit.lm2:718 | Unit\arena_lmx_to_int (stranger) | `i < length(held)` | an index over the items up to length(held) | i | - | Printer\arena_place\field, Names\arena_slot\lookup, Printer\arena_name_word\equals | none in the 7 files |
| unit.lm2:750 | Unit\state_sinks_to_int (needs) | `n < count` | an index over the items up to count | g, group_of[n], need[g] | - | - | none in the 7 files |
| unit.lm2:753 | Unit\state_sinks_to_int (needs) | `g < groups && (entry_kind[g] != 0 \|\| (cast: (@byte) gnodes[g]) != (cast: (@byte) method\parent))` | an index over the items up to groups && (entry_kind[g] != 0 || (cast: (@byte) gnodes[g]) != (cast: (@byte) method\parent)) | g | - | - | none in the 7 files |
| unit.lm2:760 | Unit\state_sinks_to_int (needs) | `changed != 0` | a chain of pointers: one step per link while the pointer is set | changed, size_t: from, need[from] | - | - | none in the 7 files |
| unit.lm2:763 | Unit\state_sinks_to_int (needs) | `e < state\call_count` | an index over the items up to state\call_count | size_t: from, need[from], changed | - | - | none in the 7 files |
| unit.lm2:770 | Unit\state_sinks_to_int (needs) | `n < count` | an index over the items up to count | g, needy[n], n | - | - | none in the 7 files |
| unit.lm2:795 | Unit\state_text_head_to_int (fill) | `at < text\used` | an index over the items up to text\used | at, copied, number | - | LowerOut\text_bytes_count_to_int\add, LowerOut\text_word_to_int\add, Walk\state_form_to_int\note | none in the 7 files |
| unit.lm2:809 | Unit\state_text_head_to_int (fill) | `after < text\used && text\bytes[after] >= '0' && text\bytes[after] <= '9'` | an index over the items up to = '9' | number, after | - | - | none in the 7 files |
| unit.lm2:867 | Unit\state_holder_key_to_int (bench) | `op < 15U` | an index over the items up to 15U | count, round, at | - | Clock\ulong\now, Printer\arena_place\field, Names\arena_slot\lookup, Walk\state_slot_limit_to_int\headed, Records\value\type_of | none in the 7 files |
| unit.lm2:871 | Unit\state_holder_key_to_int (bench) | `round < rounds` | an index over the items up to rounds | at, sink, state\wanted | - | Printer\arena_place\field, Names\arena_slot\lookup, Walk\state_slot_limit_to_int\headed, Records\value\type_of, Modifiers\arena_name_to_int\modifier | none in the 7 files |
| unit.lm2:873 | Unit\state_holder_key_to_int (bench) | `at < length(holder)` | an index over the items up to length(holder) | sink, state\wanted, count | - | Printer\arena_place\field, Names\arena_slot\lookup, Walk\state_slot_limit_to_int\headed, Records\value\type_of, Modifiers\arena_name_to_int\modifier | none in the 7 files |
| unit.lm2:929 | Unit\state_holder_key_to_int (modules) | `at < length(holder)` | an index over the items up to length(holder) | at | - | Names\arena_slot\lookup, Printer\arena_place\field, Printer\arena_name_word\equals, LowerOut\to_ref_text\new, LowerOut\text_lmx_to_int\add | none in the 7 files |
| unit.lm2:998 | Unit\state_holder_key_to_int (groups) | `at < length(holder)` | an index over the items up to length(holder) | at | - | Names\arena_slot\lookup, Unit\state_slot_to_int\member, LowerOut\to_ref_text\new, LowerOut\text_word_to_int\add, LowerOut\text_lmx_to_int\add | none in the 7 files |
| unit.lm2:1040 | Unit\state_holder_key_to_int (data) | `up != 0 && up\parent != 0` | a chain of pointers: one step per link while the pointer is set | above, why, up | - | Walk\state_node_to_int\os_level, Unit\state_holder_to_ref_lmx\printed, Walk\state_holder_up_text_to_int\hidden, Memory\left_right_count\compare, Unit\arena_refused_word_node_to_int\note | none in the 7 files |
| unit.lm2:1062 | Unit\state_holder_key_to_int (data) | `printed != 0 && at < length(printed)` | an index over the items up to length(printed) | at | - | LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:1079 | Unit\state_holder_key_to_int (methods) | `at < length(holder)` | an index over the items up to length(holder) | k, state\method, state\group | - | Names\arena_slot\lookup, Unit\state_slot_to_int\member, Unit\state_slot_to_int\nested, LowerOut\to_ref_text\new, LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:1088 | Unit\state_holder_key_to_int (methods) | `key\bytes[k] != 0 && key\bytes[k] != '\|'` | a chain of pointers: one step per link while the pointer is set | k | - | LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:1124 | Unit\state_holder_to_int (depth) | `up != 0 && up\parent != 0 && up\parent\parent != 0` | a chain of pointers: one step per link while the pointer is set | level, up | - | - | none in the 7 files |
| unit.lm2:1134 | Unit\state_holder_to_int (has_method) | `at < length(holder)` | an index over the items up to length(holder) | at | - | Names\arena_slot\lookup, Unit\state_slot_to_int\member | none in the 7 files |
| unit.lm2:1151 | Unit\state_holder_to_ref_lmx (printed) | `at < length(holder)` | an index over the items up to length(holder) | count, at | - | Unit\state_slot_to_int\declared | none in the 7 files |
| unit.lm2:1163 | Unit\state_holder_to_ref_lmx (printed) | `at < length(holder)` | an index over the items up to length(holder) | held[count], count, at | - | Unit\state_slot_to_int\declared | none in the 7 files |
| unit.lm2:1185 | Unit\state_slot_to_int (holds_method) | `held_at < length(held)` | an index over the items up to length(held) | held_at | - | Unit\state_slot_to_int\method | none in the 7 files |
| unit.lm2:1220 | Unit\state_slot_to_int (nested) | `i < length(holder)` | an index over the items up to length(holder) | i | - | Unit\state_slot_to_int\method | none in the 7 files |
| unit.lm2:1237 | Unit\state_slot_to_int (method) | `j < length(inner)` | an index over the items up to length(inner) | j | - | Printer\arena_place\field, Walk\state_slot_to_int\spelled, Walk\lmx_text_to_int\among, Names\arena_slot\lookup | none in the 7 files |
| unit.lm2:1289 | Unit\state_list_key_to_int (visit) | `at < length(list)` | an index over the items up to length(list) | at | - | Unit\state_list_key_at_to_int\cell | none in the 7 files |
| unit.lm2:1466 | Unit\state_slot_key_to_int (root.else.else) | `shown_at < length(shown) && shown_at < 400U` | an index over the items up to 400U | shown_at | - | LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:1523 | Unit\state_slot_key_to_int (block) | `k < made\used` | an index over the items up to made\used | k | - | LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:1551 | Unit\state_slot_key_to_int (block.else) | `shown_at < length(shown) && shown_at < 300U` | an index over the items up to 300U | shown_at | - | LowerOut\text_char_to_int\put | none in the 7 files |
| unit.lm2:1590 | Unit\key_to_int (bars) | `key[at] != 0` | a chain of pointers: one step per link while the pointer is set | count, at | - | - | none in the 7 files |
| unit.lm2:1601 | Unit\key_to_int (selected) | `key[at] != 0 && key[at] != '\|'` | a chain of pointers: one step per link while the pointer is set | at | - | - | none in the 7 files |
| unit.lm2:1610 | Unit\key_to_int (selected) | `key[stop] != 0 && key[stop] != '\|'` | a chain of pointers: one step per link while the pointer is set | stop | - | - | none in the 7 files |
| unit.lm2:1625 | Unit\key_to_int (selected) | `groups[first] != 0` | a chain of pointers: one step per link while the pointer is set | last, first | - | Memory\left_right_count\compare | none in the 7 files |
| unit.lm2:1627 | Unit\key_to_int (selected) | `groups[last] != 0 && groups[last] != ' ' && groups[last] != ';'` | a chain of pointers: one step per link while the pointer is set | last | - | - | none in the 7 files |
| unit.lm2:1632 | Unit\key_to_int (selected) | `groups[first] = ' ' \|\| groups[first] = ';'` | the condition as written | first | - | - | none in the 7 files |
| unit.lm2:1648 | Unit\unit_key_to_int (header) | `key[at] != 0` | a chain of pointers: one step per link while the pointer is set | bars, first, previous | - | - | none in the 7 files |
| unit.lm2:1659 | Unit\unit_key_to_int (header) | `seen < unit\used` | an index over the items up to unit\used | lastline, seen | - | - | none in the 7 files |
| unit_check.lm2:29 | UnitCheck\text_count_first_width_to_int (find) | `at < count` | an index over the items up to count | at, stop, marks | - | UnitCheck\letter_to_int\word, UnitCheck\text_from_to_to_int\named | none in the 7 files |
| unit_check.lm2:34 | UnitCheck\text_count_first_width_to_int (find) | `at < count && text[at] != quote` | an index over the items up to count && text[at] != quote | at | - | - | none in the 7 files |
| unit_check.lm2:42 | UnitCheck\text_count_first_width_to_int (find) | `stop < count && UnitCheck\letter_to_int\word(text[stop]) != 0` | an index over the items up to count && UnitCheck\letter_to_int\word(text[stop]) != 0 | stop | - | - | none in the 7 files |
| unit_check.lm2:52 | UnitCheck\text_count_first_width_to_int (find) | `room < marks * 4U` | an index over the items up to marks * 4U | room | - | - | none in the 7 files |
| unit_check.lm2:58 | UnitCheck\text_count_first_width_to_int (find) | `slot < room` | an index over the items up to room | table[slot], slot | - | - | none in the 7 files |
| unit_check.lm2:63 | UnitCheck\text_count_first_width_to_int (find) | `pass < 2` | an index over the items up to 2 | at, line_start, stop | - | UnitCheck\letter_to_int\word, UnitCheck\text_from_to_to_int\named, L1CName\fnv\hash | none in the 7 files |
| unit_check.lm2:68 | UnitCheck\text_count_first_width_to_int (find) | `at < count` | an index over the items up to count | line_start, at, stop | - | UnitCheck\letter_to_int\word, UnitCheck\text_from_to_to_int\named, L1CName\fnv\hash | none in the 7 files |
| unit_check.lm2:80 | UnitCheck\text_count_first_width_to_int (find) | `at < count && text[at] != quote` | an index over the items up to count && text[at] != quote | at | - | - | none in the 7 files |
| unit_check.lm2:88 | UnitCheck\text_count_first_width_to_int (find) | `stop < count && UnitCheck\letter_to_int\word(text[stop]) != 0` | an index over the items up to count && UnitCheck\letter_to_int\word(text[stop]) != 0 | stop | - | - | none in the 7 files |
| unit_check.lm2:98 | UnitCheck\text_count_first_width_to_int (find) | `table[index] != 0 && found = 0` | a chain of pointers: one step per link while the pointer is set | found, index | - | - | none in the 7 files |
| unit_check.lm2:140 | UnitCheck\text_from_to_to_int (named) | `digit < to` | an index over the items up to to | digit | - | - | none in the 7 files |
| unit_declarations.lm2:17 | UnitDeclarations\arena_holder_out_to_int (records) | `item < length(holder)` | an index over the items up to length(holder) | item, foreign, field | - | Records\value\type_of, Types\arena_to_ref_lmx\structure, Printer\arena_name_word\equals, Names\arena_slot\lookup, WalkText\arena_structure_to_lmx\named | none in the 7 files |
| unit_declarations.lm2:26 | UnitDeclarations\arena_holder_out_to_int (records) | `field < length(record)` | an index over the items up to length(record) | foreign, field | - | Printer\arena_name_word\equals, Names\arena_slot\lookup | none in the 7 files |
| unit_declarations.lm2:38 | UnitDeclarations\arena_holder_out_to_int (records) | `field < length(record)` | an index over the items up to length(record) | field, written, stop | - | Printer\arena_place\field, WalkText\arena_structure_slot_to_lmx\member, LowerOut\text_word_to_int\add, LowerOut\text_lmx_to_int\add, Builder\arena_slot_to_ref_lmx\marked | none in the 7 files |
| unit_declarations.lm2:60 | UnitDeclarations\arena_holder_out_to_int (records) | `stop > 0U && (bytes[stop - 1U] = '\n' \|\| bytes[stop - 1U] = ' ')` | the condition as written | stop | - | - | none in the 7 files |
| unit_declarations.lm2:78 | UnitDeclarations\arena_holder_out_to_int (lines) | `item < length(holder)` | an index over the items up to length(holder) | item, stop | - | Records\value\type_of, Types\arena_to_ref_lmx\structure, Printer\arena_name_word\equals, Names\arena_slot\lookup, WalkText\arena_slot_to_lmx\item | none in the 7 files |
| unit_declarations.lm2:93 | UnitDeclarations\arena_holder_out_to_int (lines) | `stop > 0U && (bytes[stop - 1U] = '\n' \|\| bytes[stop - 1U] = ' ')` | the condition as written | stop | - | - | none in the 7 files |
| unit_declarations.lm2:107 | UnitDeclarations\text_above_out_to_int (indented) | `at < from\used` | an index over the items up to from\used | at | - | LowerOut\text_word_to_int\add, LowerOut\text_char_to_int\put | none in the 7 files |
| unit_declarations.lm2:136 | UnitDeclarations\arena_module_target_out_to_int (includes) | `item < length(top)` | an index over the items up to length(top) | item, into, branch | - | Records\value\type_of, Types\arena_to_ref_lmx\structure, Printer\arena_name_word\equals, Names\arena_slot\lookup, UnitDeclarations\arena_holder_out_to_int\lines | none in the 7 files |
| unit_declarations.lm2:146 | UnitDeclarations\arena_module_target_out_to_int (includes) | `branch < length(branches)` | an index over the items up to length(branches) | into, branch | - | Records\value\type_of, Types\arena_to_ref_lmx\structure, Names\arena_slot\lookup, Printer\arena_name_word\equals, UnitDeclarations\arena_holder_out_to_int\lines | none in the 7 files |
| unit_declarations.lm2:173 | UnitDeclarations\arena_module_target_out_to_int (registries) | `item < length(top)` | an index over the items up to length(top) | item | - | Records\value\type_of, Types\arena_to_ref_lmx\structure, Names\arena_slot\lookup, Printer\arena_name_word\equals, UnitDeclarations\arena_holder_to_int\holds_methods | none in the 7 files |
| unit_declarations.lm2:201 | UnitDeclarations\arena_holder_to_int (holds_methods) | `at < length(holder)` | an index over the items up to length(holder) | at | - | UnitDeclarations\arena_slot_to_int\is_method | none in the 7 files |
| unit_declarations.lm2:223 | UnitDeclarations\arena_slot_to_int (is_method) | `at < length(held)` | an index over the items up to length(held) | i, at | - | Names\arena_slot\lookup, Walk\lmx_text_to_int\among | none in the 7 files |
| unit_declarations.lm2:231 | UnitDeclarations\arena_slot_to_int (is_method) | `i < length(name)` | an index over the items up to length(name) | i | - | - | none in the 7 files |
| unit_text.lm2:20 | UnitText\unit_start_to_int (formals) | `at < unit\used` | an index over the items up to unit\used | stop, word, found | - | Memory\left_right_count\compare | none in the 7 files |
| unit_text.lm2:22 | UnitText\unit_start_to_int (formals) | `stop < unit\used && bytes[stop] != '\n'` | an index over the items up to unit\used && bytes[stop] != '\n' | stop | - | - | none in the 7 files |
| unit_text.lm2:26 | UnitText\unit_start_to_int (formals) | `word < stop && bytes[word] != ' '` | an index over the items up to stop && bytes[word] != ' ' | word | - | - | none in the 7 files |
| unit_text.lm2:43 | UnitText\unit_text_to_int (lines) | `at < count` | an index over the items up to count | stop, at | - | LowerOut\text_count_to_int\spaces, LowerOut\text_bytes_count_to_int\add, LowerOut\text_char_to_int\put | none in the 7 files |
| unit_text.lm2:45 | UnitText\unit_text_to_int (lines) | `stop < count && chars[stop] != '\n'` | an index over the items up to count && chars[stop] != '\n' | stop | - | - | none in the 7 files |
| walk.lm2:34 | Walk\arena_to_ref_state (open) | `row < count` | an index over the items up to count | entry\kind, row | - | Walk\lmx_to_int\kind | none in the 7 files |
| walk.lm2:73 | Walk\state_to_int (release) | `first_of < state\room` | an index over the items up to state\room | first_of | - | Memory\address\free | none in the 7 files |
| walk.lm2:84 | Walk\state_to_int (forget_scopes) | `at < 64U` | an index over the items up to 64U | at | - | Memory\address\free | none in the 7 files |
| walk.lm2:101 | Walk\state_to_int (forget_needs) | `at < state\need_count` | an index over the items up to state\need_count | at | - | Memory\address\free | none in the 7 files |
| walk.lm2:150 | Walk\state_to_int (reached) | `number < state\reach_count` | an index over the items up to state\reach_count | place, table[place], number | - | - | none in the 7 files |
| walk.lm2:152 | Walk\state_to_int (reached) | `table[place] != 0U` | a chain of pointers: one step per link while the pointer is set | place | - | - | none in the 7 files |
| walk.lm2:160 | Walk\state_to_int (reached) | `state\reach_table[at] != 0U` | a chain of pointers: one step per link while the pointer is set | state\reached_number, at | - | - | none in the 7 files |
| walk.lm2:196 | Walk\state_to_int (find) | `cur != 0` | a chain of pointers: one step per link while the pointer is set | state\hits, state\unknown, state\level | - | Records\arena_list_child_to_size_t\position, Names\arena_slot\lookup, Walk\state_slot_limit_to_int\headed, Walk\state_container_limit_to_int\scan | none in the 7 files |
| walk.lm2:210 | Walk\state_to_int (find) | `holder != 0 && holder != state\method && holder\parent != 0 && length(holder) = 1U` | a chain of pointers: one step per link while the pointer is set | top, holder | - | Records\arena_list_child_to_size_t\position, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:242 | Walk\state_to_int (find) | `state\hits = 0 && outer != 0 && outer\parent != 0` | a chain of pointers: one step per link while the pointer is set | before, state\cells_module, ended | - | Walk\state_container_limit_to_int\scan | none in the 7 files |
| walk.lm2:296 | Walk\state_size_to_int (grown) | `state\top + wanted > state\room` | the condition as written | state\cells, state\cells[at], at | - | Walk\address_size_to_ref\wider, Memory\count_size\allocate | none in the 7 files |
| walk.lm2:306 | Walk\state_size_to_int (grown) | `at < wider` | an index over the items up to wider | state\cells[at], at | - | - | none in the 7 files |
| walk.lm2:334 | Walk\state_cell_check_to_int (form) | `at < length(frame_value)` | an index over the items up to length(frame_value) | worded, at | - | Walk\state_cell_check_to_int\reference, Printer\arena_place\field, Walk\state_slot_to_int\spelled, Walk\lmx_text_to_int\among, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:380 | Walk\state_type_to_int (bare) | `current != 0 && Walk\arena_type_to_int\pointer(arena current) != 0` | a chain of pointers: one step per link while the pointer is set | current, depth | - | Walk\arena_type_to_ref_lmx\target | none in the 7 files |
| walk.lm2:610 | Walk\state_pointed_to_int (pointed) | `top != 0 && top\parent != 0` | a chain of pointers: one step per link while the pointer is set | top | - | - | none in the 7 files |
| walk.lm2:620 | Walk\state_pointed_to_int (pointed) | `failed = 0 && step != GraphWalk\step\over && step != GraphWalk\step\short` | the condition as written | failed, member, word | - | Printer\arena_place\field, Walk\state_model_to_ref_lmx\of_cell, Names\arena_address\lookup, Walk\state_names_to_int\pointed_add, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:624 | Walk\state_pointed_to_int (pointed) | `member < length(place)` | an index over the items up to length(place) | failed, member | - | Printer\arena_place\field, Walk\state_model_to_ref_lmx\of_cell, Names\arena_address\lookup, Walk\state_names_to_int\pointed_add | none in the 7 files |
| walk.lm2:670 | Walk\state_pointed_to_int (pointed) | `found_at < state\pointed_count` | an index over the items up to state\pointed_count | found_at | - | Builder\word\ats, Memory\left_right_count\compare | none in the 7 files |
| walk.lm2:739 | Walk\state_word_to_int (undeclared) | `at < length(word)` | an index over the items up to length(word) | at | - | - | none in the 7 files |
| walk.lm2:765 | Walk\state_word_to_int (declared_anywhere) | `top != 0 && top\parent != 0` | a chain of pointers: one step per link while the pointer is set | top | - | - | none in the 7 files |
| walk.lm2:776 | Walk\state_word_to_int (declared_anywhere) | `found = 0 && step != GraphWalk\step\over && step != GraphWalk\step\short` | the condition as written | typed, found, at | - | Walk\state_view_to_ref_lmx\classify, Walk\state_head_to_ref_lmx\base, Names\arena_slot\lookup, Printer\arena_place\field, GraphWalk\walk_to_int\step | none in the 7 files |
| walk.lm2:784 | Walk\state_word_to_int (declared_anywhere) | `found = 0 && at < length(node)` | an index over the items up to length(node) | found, at | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| walk.lm2:814 | Walk\lmx_text_to_int (among) | `text[at] != 0` | a chain of pointers: one step per link while the pointer is set | stop, at | - | Memory\left_right_count\compare | none in the 7 files |
| walk.lm2:816 | Walk\lmx_text_to_int (among) | `text[stop] != 0 && text[stop] != ' '` | a chain of pointers: one step per link while the pointer is set | stop | - | - | none in the 7 files |
| walk.lm2:863 | Walk\state_holder_name_to_size_t (occurrence) | `at < length(holder)` | an index over the items up to length(holder) | at, owner, modifier | - | Walk\state_slot_to_int\disabled, Names\arena_slot\lookup, Printer\arena_place\field, Modifiers\arena_name_to_int\modifier, Walk\state_frame_to_int\declaring | none in the 7 files |
| walk.lm2:878 | Walk\state_holder_name_to_size_t (occurrence) | `inner_at < inner_length` | an index over the items up to inner_length | cell, owner_at, counted | - | Names\arena_slot\lookup, Printer\arena_place\field, Walk\state_frame_to_int\declaring | none in the 7 files |
| walk.lm2:918 | Walk\state_node_text_to_int (written) | `owner != 0 && owner\parent != 0 && Modifiers\arena_name_to_int\modifier(arena Names\arena_address\lookup(arena (cast: (@) owner))) != 0` | a chain of pointers: one step per link while the pointer is set | owner | - | - | none in the 7 files |
| walk.lm2:961 | Walk\state_group_text_to_int (chain) | `up != 0 && up\parent != 0 && up\parent\parent != 0` | a chain of pointers: one step per link while the pointer is set | levels, up | - | Walk\state_node_to_int\os_level | none in the 7 files |
| walk.lm2:971 | Walk\state_group_text_to_int (chain) | `filled < levels` | an index over the items up to levels | chained[filled], filled, up | - | Walk\state_node_to_int\os_level | none in the 7 files |
| walk.lm2:976 | Walk\state_group_text_to_int (chain) | `levels != 0U` | a chain of pointers: one step per link while the pointer is set | levels | - | Walk\state_node_text_to_int\written, Memory\address\free, LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:1495 | Walk\state_index_to_int (fill) | `buckets < count * 2U + 16U` | an index over the items up to count * 2U + 16U | buckets | - | - | none in the 7 files |
| walk.lm2:1512 | Walk\state_index_to_int (fill) | `number > 0U` | the condition as written | number | - | Walk\state_index_to_int\frame_cell, Walk\state_index_to_int\cell | none in the 7 files |
| walk.lm2:1540 | Walk\state_container_to_ref_index (get) | `at < 64U` | an index over the items up to 64U | entry\age, victim, oldest | - | - | none in the 7 files |
| walk.lm2:1600 | Walk\state_container_limit_to_int (scan) | `entry != 0U && state\hits < hits_before + 2` | an index over the items up to hits_before + 2 | entry | - | Walk\state_container_cell_to_int\visit | none in the 7 files |
| walk.lm2:1889 | Walk\state_slot_indent_text_to_int (array_local) | `declared_at < length(declared_holder)` | an index over the items up to length(declared_holder) | square, declared_at | - | Printer\arena_place\field | none in the 7 files |
| walk.lm2:1914 | Walk\state_slot_indent_text_to_int (array_local) | `base != roots\pointer` | the condition as written | base | - | - | none in the 7 files |
| walk.lm2:1920 | Walk\state_slot_indent_text_to_int (array_local) | `offset < length(roots\types) && Types\system_types_offset\description(roots\types offset) != base` | an index over the items up to length(roots\types) && Types\system_types_offset\description(roots\types offset) != base | no assignment in the loop | - | - | none in the 7 files |
| walk.lm2:1974 | Walk\state_slot_indent_text_to_int (array_local) | `square_at < length(square_holder)` | an index over the items up to length(square_holder) | element_cells[elements], elements, square_at | - | Printer\arena_place\field | none in the 7 files |
| walk.lm2:1985 | Walk\state_slot_indent_text_to_int (array_local) | `scan < size` | an index over the items up to size | scan, elements | - | LowerOut\text_to_int\release, Walk\state_form_to_int\note | none in the 7 files |
| walk.lm2:1986 | Walk\state_slot_indent_text_to_int (array_local) | `scan < size && written[scan] = ' '` | an index over the items up to size && written[scan] = ' ' | scan | - | - | none in the 7 files |
| walk.lm2:1993 | Walk\state_slot_indent_text_to_int (array_local) | `scan < size && written[scan] != quote` | an index over the items up to size && written[scan] != quote | scan | - | - | none in the 7 files |
| walk.lm2:2002 | Walk\state_slot_indent_text_to_int (array_local.else) | `scan < size && written[scan] != ' ' && written[scan] != ']'` | an index over the items up to size && written[scan] != ' ' && written[scan] != ']' | scan | - | - | none in the 7 files |
| walk.lm2:2034 | Walk\state_slot_indent_text_to_int (array_local) | `axis < length(shape)` | an index over the items up to length(shape) | if: LowerOut\text_count_to_int\spaces(text indent) != 0 \|\| LowerOut\text_word_to_int\add(text "lm_x") != 0 \|\| LowerOut\text_number_to_int\write(text serial) != 0 \|\| LowerOut\text_char_to_int\put(text '[') != 0 \|\| LowerOut\text_number_to_int\write(text axis) != 0 \|\| LowerOut\text_word_to_int\add(text "], state\callee, axis | - | Records\owner_index_to_ref\read, Records\value\type_of, LowerOut\text_count_to_int\spaces, LowerOut\text_word_to_int\add, LowerOut\text_number_to_int\write | none in the 7 files |
| walk.lm2:2099 | Walk\state_slot_indent_text_to_int (array_local) | `stored < elements` | an index over the items up to elements | if: LowerOut\text_count_to_int\spaces(text indent) != 0 \|\| LowerOut\text_word_to_int\add(text "lm_e") != 0 \|\| LowerOut\text_number_to_int\write(text serial) != 0 \|\| LowerOut\text_char_to_int\put(text '[') != 0 \|\| LowerOut\text_number_to_int\write(text stored) != 0 \|\| LowerOut\text_word_to_int\add(text "], stored, scan | - | LowerOut\text_count_to_int\spaces, LowerOut\text_word_to_int\add, LowerOut\text_number_to_int\write, LowerOut\text_char_to_int\put, LowerOut\text_to_int\release | none in the 7 files |
| walk.lm2:2116 | Walk\state_slot_indent_text_to_int (array_local) | `scan < size && written[scan] = ' '` | an index over the items up to size && written[scan] = ' ' | scan | - | - | none in the 7 files |
| walk.lm2:2122 | Walk\state_slot_indent_text_to_int (array_local) | `scan < size && written[scan] != closing` | an index over the items up to size && written[scan] != closing | scan | - | - | none in the 7 files |
| walk.lm2:2128 | Walk\state_slot_indent_text_to_int (array_local.else) | `scan < size && written[scan] != ' ' && written[scan] != ']'` | an index over the items up to size && written[scan] != ' ' && written[scan] != ']' | scan | - | - | none in the 7 files |
| walk.lm2:2415 | Walk\state_slot_indent_text_to_int (block_declares) | `stars < levels` | an index over the items up to levels | stars | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:2591 | Walk\state_slot_indent_text_to_int (declaration) | `word_ats > 0U` | the condition as written | word_ats | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:2618 | Walk\state_head_text_to_int (shown) | `Printer\arena_place\field(arena cursor) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena cursor) "@") != 0 && length((cast: (@KernelLmx) cursor@)) = 1U` | a chain of pointers: one step per link while the pointer is set | stars, cursor | - | - | none in the 7 files |
| walk.lm2:2630 | Walk\state_head_text_to_int (shown) | `Printer\arena_place\field(arena first_cell) = Printer\field\frame && length((cast: (@KernelLmx) first_cell@)) = 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena first_cell) "@") != 0` | a chain of pointers: one step per link while the pointer is set | first_cell, stars | - | - | none in the 7 files |
| walk.lm2:2647 | Walk\state_head_text_to_int (shown) | `stars > 0 && shown_type = 0` | the condition as written | shown_type, stars | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:2695 | Walk\state_text_to_int (aliased_tail) | `at < text\used && bytes[at] = '@'` | an index over the items up to text\used && bytes[at] = '@' | ats, at | - | - | none in the 7 files |
| walk.lm2:2707 | Walk\state_text_to_int (aliased_tail) | `bar > 0U && ((cast: (@char) word\storage))[bar - 1U] != '\\'` | the condition as written | bar | - | - | none in the 7 files |
| walk.lm2:2724 | Walk\state_text_to_int (aliased_tail) | `ats > 0U` | the condition as written | ats | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:2755 | Walk\state_text_to_int (written_type) | `head_at < length(state\want_head)` | an index over the items up to length(state\want_head) | head_at | - | - | none in the 7 files |
| walk.lm2:2763 | Walk\state_text_to_int (written_type) | `pointer_at < state\want_levels` | an index over the items up to state\want_levels | pointer_at | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:2775 | Walk\state_text_to_int (written_type) | `held_type != 0 && Walk\arena_type_to_int\pointer(arena held_type) != 0` | a chain of pointers: one step per link while the pointer is set | held_type, depth | - | Walk\arena_type_to_ref_lmx\target | none in the 7 files |
| walk.lm2:2782 | Walk\state_text_to_int (written_type) | `level < depth` | an index over the items up to depth | level | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:2797 | Walk\state_text_to_int (written_type) | `held_to > held_from && held_chars[held_to - 1U] = ' '` | the condition as written | held_to | - | - | none in the 7 files |
| walk.lm2:2825 | Walk\state_holder_text_to_int (signature) | `answer = 0 && at < made\used` | an index over the items up to made\used | stop, from, answer | - | Memory\left_right_count\compare, LowerOut\text_bytes_count_to_int\add, LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:2827 | Walk\state_holder_text_to_int (signature) | `stop < made\used && made\bytes[stop] != '\n'` | an index over the items up to made\used && made\bytes[stop] != '\n' | stop | - | - | none in the 7 files |
| walk.lm2:2831 | Walk\state_holder_text_to_int (signature) | `from < stop && made\bytes[from] != ':'` | an index over the items up to stop && made\bytes[from] != ':' | from | - | - | none in the 7 files |
| walk.lm2:2842 | Walk\state_holder_text_to_int (own) | `check_at < length(holder)` | an index over the items up to length(holder) | state\wanted, check_at | - | Walk\state_cell_check_to_int\form, Walk\state_form_to_int\note | none in the 7 files |
| walk.lm2:2857 | Walk\state_holder_text_to_int (own) | `atom_at < length(named)` | an index over the items up to length(named) | state\wanted, atom_at | - | Printer\arena_place\field, Names\arena_slot\lookup, Walk\state_rule_to_int\refuse | none in the 7 files |
| walk.lm2:2865 | Walk\state_holder_text_to_int (own) | `index < (cast: (size_t) -1)` | an index over the items up to (cast: (size_t) -1) | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before, Walk\state_label_to_int\word, Walk\state_form_to_int\note, Walk\state_holder_name_to_size_t\occurrence, Walk\state_model_to_ref_lmx\of_cell | none in the 7 files |
| walk.lm2:2904 | Walk\state_holder_text_to_int (own) | `line_end > 0U && line_chars[line_end - 1U] = ' '` | the condition as written | line_end | - | - | none in the 7 files |
| walk.lm2:2911 | Walk\state_holder_text_to_int (own) | `type_to > type_from && line_chars[type_to - 1U] = ' '` | the condition as written | type_to | - | - | none in the 7 files |
| walk.lm2:2952 | Walk\state_holder_text_to_int (own) | `at < length(holder)` | an index over the items up to length(holder) | pointers, result_cell, state\wanted | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Walk\state_form_to_int\note, Walk\state_group_to_ref_lmx\result | none in the 7 files |
| walk.lm2:2958 | Walk\state_holder_text_to_int (own) | `Printer\arena_place\field(arena result_cell) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena result_cell) "@") != 0` | a chain of pointers: one step per link while the pointer is set | pointers, result_cell | - | - | none in the 7 files |
| walk.lm2:2980 | Walk\state_holder_text_to_int (own) | `pointers > 0U` | the condition as written | pointers | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:2997 | Walk\state_holder_text_to_int (aliases) | `module_at < length(holder)` | an index over the items up to length(holder) | given, shape, look | - | Printer\arena_place\field, Names\arena_slot\lookup, Walk\state_holder_name_to_ref_lmx\level, Walk\state_group_to_int\declares_result, Names\arena_address\lookup | none in the 7 files |
| walk.lm2:3002 | Walk\state_holder_text_to_int (aliases) | `at < length(module)` | an index over the items up to length(module) | given, shape, look | - | Printer\arena_place\field, Names\arena_slot\lookup, Walk\state_holder_name_to_ref_lmx\level, Walk\state_group_to_int\declares_result, Names\arena_address\lookup | none in the 7 files |
| walk.lm2:3008 | Walk\state_holder_text_to_int (aliases) | `Printer\arena_place\field(arena given) = Printer\field\frame && Names\arena_slot\lookup(arena given) = stars` | the condition as written | given | - | - | none in the 7 files |
| walk.lm2:3016 | Walk\state_holder_text_to_int (aliases) | `shape_name != 0 && look < length(module) && shape = 0` | an index over the items up to length(module) && shape = 0 | shape, look | - | Printer\arena_place\field, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:3026 | Walk\state_holder_text_to_int (aliases) | `shape != 0 && step_at < length(path_holder)` | an index over the items up to length(path_holder) | shape, step_at | - | Walk\state_holder_name_to_ref_lmx\level, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:3038 | Walk\state_holder_text_to_int (aliases) | `index < (cast: (size_t) -1)` | an index over the items up to (cast: (size_t) -1) | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before, LowerOut\text_word_to_int\add, LowerOut\text_lmx_to_int\add, Walk\state_text_to_int\wanted_type, Walk\state_form_to_int\note | none in the 7 files |
| walk.lm2:3083 | Walk\state_holder_text_to_int (result_type) | `at < length(holder)` | an index over the items up to length(holder) | pointers, result_cell, at | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, LowerOut\text_char_to_int\put, LowerOut\text_lmx_to_int\add | none in the 7 files |
| walk.lm2:3089 | Walk\state_holder_text_to_int (result_type) | `Printer\arena_place\field(arena result_cell) = Printer\field\frame && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena result_cell) "@") != 0` | a chain of pointers: one step per link while the pointer is set | pointers, result_cell | - | - | none in the 7 files |
| walk.lm2:3097 | Walk\state_holder_text_to_int (result_type) | `pointers > 0U` | the condition as written | pointers | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:3224 | Walk\state_cell_size_name_to_int (context_source) | `typed = 0 && required_depth < required_text\used && required_text\bytes[required_depth] = '@'` | an index over the items up to required_text\used && required_text\bytes[required_depth] = '@' | required_depth | - | - | none in the 7 files |
| walk.lm2:3246 | Walk\state_owner_to_int (needed) | `at < state\need_count && table = 0` | an index over the items up to state\need_count && table = 0 | table, at | - | - | none in the 7 files |
| walk.lm2:3289 | Walk\state_owner_to_int (needed) | `place_at < table\place_count && (cast: (@byte) table\places[place_at]) != (cast: (@byte) place)` | an index over the items up to table\place_count && (cast: (@byte) table\places[place_at]) != (cast: (@byte) place) | place_at | - | - | none in the 7 files |
| walk.lm2:3294 | Walk\state_owner_to_int (needed) | `node_at < table\node_count && (cast: (@byte) table\nodes[node_at]) != (cast: (@byte) group)` | an index over the items up to table\node_count && (cast: (@byte) table\nodes[node_at]) != (cast: (@byte) group) | node_at | - | - | none in the 7 files |
| walk.lm2:3318 | Walk\state_table_size_to_int (edge) | `e != 0U` | a chain of pointers: one step per link while the pointer is set | e | - | - | none in the 7 files |
| walk.lm2:3349 | Walk\state_table_to_int (open) | `count < (cast: (size_t) -1)` | an index over the items up to (cast: (size_t) -1) | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before | none in the 7 files |
| walk.lm2:3363 | Walk\state_table_to_int (open) | `index < count` | an index over the items up to count | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before | none in the 7 files |
| walk.lm2:3433 | Walk\state_table_to_int (scan) | `failed = 0 && depth > 0U` | the condition as written | depth, positions[depth - 1U], start | - | Names\arena_slot\lookup, Names\arena_bytes_count\intern, Walk\state_holder_name_to_ref_lmx\level, Unit\state_slot_to_int\method, Walk\state_table_to_int\more | none in the 7 files |
| walk.lm2:3447 | Walk\state_table_to_int (scan) | `failed = 0 && start < size` | an index over the items up to size | start, stop, table\masks[node_at * table\words + place_at / 64U] | - | Names\arena_bytes_count\intern, Walk\state_holder_name_to_ref_lmx\level, Unit\state_slot_to_int\method, Walk\state_table_to_int\more, Walk\state_table_size_to_int\edge | none in the 7 files |
| walk.lm2:3453 | Walk\state_table_to_int (scan) | `stop < size && ((chars[stop] >= 'a' && chars[stop] <= 'z') \|\| (chars[stop] >= 'A' && chars[stop] <= 'Z') \|\| (chars[stop] >= '0' && chars[stop] <= '9') \|\| chars[stop] = '_')` | an index over the items up to = '9') || chars[stop] = '_') | stop | - | - | none in the 7 files |
| walk.lm2:3458 | Walk\state_table_to_int (scan) | `place_at < table\place_count` | an index over the items up to table\place_count | table\masks[node_at * table\words + place_at / 64U], place_at | - | - | none in the 7 files |
| walk.lm2:3468 | Walk\state_table_to_int (scan.else) | `found = 0 && level_node != 0` | a chain of pointers: one step per link while the pointer is set | found, level_node | - | Walk\state_holder_name_to_ref_lmx\level | none in the 7 files |
| walk.lm2:3474 | Walk\state_table_to_int (scan) | `found != 0 && step < 2` | an index over the items up to 2 | inside, above, below | - | Unit\state_slot_to_int\method, Walk\state_table_to_int\more, Walk\state_table_size_to_int\edge | none in the 7 files |
| walk.lm2:3478 | Walk\state_table_to_int (scan) | `above != 0 && above != owner` | a chain of pointers: one step per link while the pointer is set | inside, above | - | - | none in the 7 files |
| walk.lm2:3489 | Walk\state_table_to_int (scan) | `found_at < length(found) && is_group = 0` | an index over the items up to length(found) && is_group = 0 | is_group, found_at | - | Unit\state_slot_to_int\method | none in the 7 files |
| walk.lm2:3495 | Walk\state_table_to_int (scan) | `every < table\place_count` | an index over the items up to table\place_count | table\masks[node_at * table\words + every / 64U], every | - | - | none in the 7 files |
| walk.lm2:3500 | Walk\state_table_to_int (scan) | `target < table\node_count && (cast: (@byte) table\nodes[target]) != (cast: (@byte) found)` | an index over the items up to table\node_count && (cast: (@byte) table\nodes[target]) != (cast: (@byte) found) | target | - | - | none in the 7 files |
| walk.lm2:3542 | Walk\state_table_to_int (close) | `clear < table\node_count` | an index over the items up to table\node_count | table\seen[clear], clear | - | - | none in the 7 files |
| walk.lm2:3550 | Walk\state_table_to_int (close) | `failed = 0 && head < tail` | an index over the items up to tail | head, failed, gathered[word] | - | Walk\state_table_to_int\scan | none in the 7 files |
| walk.lm2:3558 | Walk\state_table_to_int (close) | `word < words` | an index over the items up to words | gathered[word], word | - | - | none in the 7 files |
| walk.lm2:3562 | Walk\state_table_to_int (close) | `at_edge != 0U` | a chain of pointers: one step per link while the pointer is set | table\seen[target], table\queue[tail], tail | - | - | none in the 7 files |
| walk.lm2:3571 | Walk\state_table_to_int (close) | `out < words` | an index over the items up to words | table\closure[node_at * words + out], out | - | - | none in the 7 files |
| walk.lm2:3588 | Walk\state_entry_to_int (kept) | `at < state\entry_count` | an index over the items up to state\entry_count | at | - | - | none in the 7 files |
| walk.lm2:3604 | Walk\state_entry_to_int (shaped) | `which < 2 && found = 0` | an index over the items up to 2 && found = 0 | path, theirs\used, found | - | Walk\state_name_to_ref_lmx\path, Names\arena_bytes_count\intern, Memory\text\measure, Walk\state_holder_text_to_int\signature, Memory\left_right_count\compare | none in the 7 files |
| walk.lm2:3643 | Walk\state_entry_text_to_int (name) | `module != 0 && module\parent != 0 && module\parent\parent != 0` | a chain of pointers: one step per link while the pointer is set | module | - | - | none in the 7 files |
| walk.lm2:3667 | Walk\state_entry_text_to_int (block) | `module != 0 && module\parent != 0 && module\parent\parent != 0` | a chain of pointers: one step per link while the pointer is set | module | - | - | none in the 7 files |
| walk.lm2:3690 | Walk\state_entry_text_to_int (block) | `count < (cast: (size_t) -1)` | an index over the items up to (cast: (size_t) -1) | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before, LowerOut\text_word_to_int\add, LowerOut\text_lmx_to_int\add | none in the 7 files |
| walk.lm2:3723 | Walk\state_entry_text_to_int (block) | `line_at < signature_text\used` | an index over the items up to signature_text\used | stop, lexical_line, line | - | Memory\left_right_count\compare | none in the 7 files |
| walk.lm2:3725 | Walk\state_entry_text_to_int (block) | `stop < signature_text\used && signature_text\bytes[stop] != '\n'` | an index over the items up to signature_text\used && signature_text\bytes[stop] != '\n' | stop | - | - | none in the 7 files |
| walk.lm2:3769 | Walk\state_holder_up_text_to_int (hidden) | `index < (cast: (size_t) -1)` | an index over the items up to (cast: (size_t) -1) | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before, Walk\state_shadow_to_int\between, Walk\state_owner_to_int\needed, Walk\state_form_to_int\note, LowerOut\text_count_to_int\spaces | none in the 7 files |
| walk.lm2:3877 | Walk\state_slot_to_int (frame_address) | `owner != 0` | a chain of pointers: one step per link while the pointer is set | owner | - | - | none in the 7 files |
| walk.lm2:3907 | Walk\state_slot_to_int (source_names) | `top > 0U && answer = 0` | the condition as written | top, state\wanted, state\found | - | Printer\arena_place\field, Names\arena_slot\lookup, Walk\state_to_int\find, Memory\count_size\allocate, Memory\destination_source_count\copy | none in the 7 files |
| walk.lm2:3933 | Walk\state_slot_to_int (source_names) | `item_at < length(item_holder)` | an index over the items up to length(item_holder) | stack[top], top, item_at | - | - | none in the 7 files |
| walk.lm2:4000 | Walk\state_slot_to_int (untyped) | `at < length(holder)` | an index over the items up to length(holder) | at | - | Walk\state_slot_to_int\untyped | none in the 7 files |
| walk.lm2:4022 | Walk\state_slot_to_int (lacking) | `operand_at < length(holder)` | an index over the items up to length(holder) | state\wanted, operand_at | - | Printer\arena_place\field, Walk\state_rule_to_int\refuse | none in the 7 files |
| walk.lm2:4038 | Walk\state_slot_to_int (disabled) | `name != 0 && Printer\arena_name\composite(arena name) != 0` | a chain of pointers: one step per link while the pointer is set | name | - | Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:4403 | Walk\state_slot_out_to_int (word) | `owner != 0 && owner != state\group && owner\parent != 0 && Modifiers\arena_name_to_int\modifier(arena Names\arena_address\lookup(arena (cast: (@) owner))) != 0` | a chain of pointers: one step per link while the pointer is set | owner | - | - | none in the 7 files |
| walk.lm2:4605 | Walk\state_slot_out_to_int (foreign) | `outcome = 0 && i < length(holder)` | an index over the items up to length(holder) | i, outcome, walked | - | Printer\arena_place\field, Walk\state_slot_to_int\disabled, Walk\state_to_ref_type\cell, Walk\state_slot_out_to_int\type | none in the 7 files |
| walk.lm2:4643 | Walk\state_slot_out_to_int (converted) | `Printer\arena_place\field(arena head_cell) = Printer\field\frame && length((cast: (@KernelLmx) head_cell@)) = 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena head_cell) "@") != 0` | a chain of pointers: one step per link while the pointer is set | head_cell | - | - | none in the 7 files |
| walk.lm2:4705 | Walk\state_slot_out_to_int (path) | `outcome = 0 && at < length(holder)` | an index over the items up to length(holder) | outcome, kept_callee, at | - | Walk\state_step_to_int\advance | none in the 7 files |
| walk.lm2:4721 | Walk\state_slot_out_to_int (path) | `owner_above != 0 && owner_above\parent != 0 && hidden_places = 0` | a chain of pointers: one step per link while the pointer is set | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before, Walk\state_shadow_to_int\between, Walk\state_owner_to_int\needed | none in the 7 files |
| walk.lm2:4724 | Walk\state_slot_out_to_int (path) | `hidden_places = 0` | the condition as written | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before, Walk\state_shadow_to_int\between, Walk\state_owner_to_int\needed | none in the 7 files |
| walk.lm2:4742 | Walk\state_slot_out_to_int (path) | `contextual = 0 && taken < (cast: (size_t) -1)` | an index over the items up to (cast: (size_t) -1) | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before | none in the 7 files |
| walk.lm2:4956 | Walk\state_type_name_to_ref_lmx (member) | `container != 0 && Walk\arena_type_to_int\pointer(arena container) != 0` | a chain of pointers: one step per link while the pointer is set | container | - | - | none in the 7 files |
| walk.lm2:5009 | Walk\state_slot_name_to_ref_lmx (exposed.else) | `top != 0 && top\parent != 0` | a chain of pointers: one step per link while the pointer is set | top | - | - | none in the 7 files |
| walk.lm2:5015 | Walk\state_slot_name_to_ref_lmx (exposed.else) | `at < length(top) && owner = 0` | an index over the items up to length(top) && owner = 0 | owner, at | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| walk.lm2:5027 | Walk\state_slot_name_to_ref_lmx (exposed) | `count < length(owner)` | an index over the items up to length(owner) | state\named, first, count | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| walk.lm2:5051 | Walk\state_frame_to_int (declaring) | `at < length(frame)` | an index over the items up to length(frame) | at | - | Names\arena_slot\lookup, Printer\arena_place\field, Printer\arena_name_word\equals | none in the 7 files |
| walk.lm2:5080 | Walk\state_holder_name_to_ref_lmx (level) | `first = 0` | the condition as written | entry, from_name, from_os | - | Walk\state_holder_at_to_int\cell, Walk\state_holder_import_to_int\import_here | none in the 7 files |
| walk.lm2:5081 | Walk\state_holder_name_to_ref_lmx (level) | `entry != 0U && index\keys[entry - 1U] != (cast: (@) name)` | a chain of pointers: one step per link while the pointer is set | entry | - | - | none in the 7 files |
| walk.lm2:5111 | Walk\state_holder_name_to_ref_lmx (level) | `import_left != 0U` | a chain of pointers: one step per link while the pointer is set | import_left, first, state\named | - | Walk\state_holder_at_to_int\import_cell | none in the 7 files |
| walk.lm2:5147 | Walk\state_holder_at_to_int (cell) | `branch < length(os_cell)` | an index over the items up to length(os_cell) | os_picked, os_other, branch | - | Names\arena_slot\lookup, Printer\arena_place\field, Printer\arena_name_word\equals | none in the 7 files |
| walk.lm2:5161 | Walk\state_holder_at_to_int (cell) | `chosen_at < length(chosen_cell)` | an index over the items up to length(chosen_cell) | state\named, found, chosen_at | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| walk.lm2:5185 | Walk\state_holder_at_to_int (import_cell) | `k < length(imported)` | an index over the items up to length(imported) | k, found, state\named | - | Walk\state_slot_name_to_ref_lmx\exposed | none in the 7 files |
| walk.lm2:5225 | Walk\state_name_to_ref_lmx (structure) | `path_at < length(name)` | an index over the items up to length(name) | path_at | - | Walk\state_name_to_ref_lmx\path | none in the 7 files |
| walk.lm2:5232 | Walk\state_name_to_ref_lmx (structure) | `holder != 0` | a chain of pointers: one step per link while the pointer is set | state\rule, holder | - | Walk\state_holder_name_to_ref_lmx\level | none in the 7 files |
| walk.lm2:5283 | Walk\state_name_to_ref_lmx (path) | `at <= length(name)` | an index over the items up to = length(name) | current, start, at | - | Names\arena_bytes_count\intern, Walk\state_name_to_ref_lmx\structure, Walk\state_holder_name_to_ref_lmx\level | none in the 7 files |
| walk.lm2:5308 | Walk\state_name_to_ref_lmx (aliased) | `holder != 0` | a chain of pointers: one step per link while the pointer is set | pointers, given, step_at | - | Printer\arena_place\field, Names\arena_slot\lookup, LowerOut\to_ref_text\new, LowerOut\text_to_int\release, LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:5311 | Walk\state_name_to_ref_lmx (aliased) | `at < length(holder)` | an index over the items up to length(holder) | pointers, given, step_at | - | Printer\arena_place\field, Names\arena_slot\lookup, LowerOut\to_ref_text\new, LowerOut\text_to_int\release, LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:5318 | Walk\state_name_to_ref_lmx (aliased) | `Printer\arena_place\field(arena given) = Printer\field\frame && Names\arena_slot\lookup(arena given) = stars` | the condition as written | pointers, given | - | - | none in the 7 files |
| walk.lm2:5333 | Walk\state_name_to_ref_lmx (aliased) | `step_at < length(path_holder)` | an index over the items up to length(path_holder) | step_at | - | Names\arena_slot\lookup, Printer\arena_place\field, LowerOut\text_to_int\release, LowerOut\text_char_to_int\put, LowerOut\text_lmx_to_int\add | none in the 7 files |
| walk.lm2:5349 | Walk\state_name_to_ref_lmx (aliased) | `pointers > 0U` | the condition as written | pointers | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:5377 | Walk\state_value_to_int (aggregate) | `at < length(owner) && head = 0` | an index over the items up to length(owner) && head = 0 | head, at | - | Records\value\type_of, Types\arena_to_ref_lmx\structure, Printer\arena_place\field, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:5403 | Walk\state_sys_to_ref_lmx (method) | `top\parent != 0` | a chain of pointers: one step per link while the pointer is set | top | - | - | none in the 7 files |
| walk.lm2:5407 | Walk\state_sys_to_ref_lmx (method) | `at < length(top)` | an index over the items up to length(top) | state\sys_name, member, at | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| walk.lm2:5412 | Walk\state_sys_to_ref_lmx (method) | `member < length(module)` | an index over the items up to length(module) | state\sys_name, member | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| walk.lm2:5447 | Walk\state_text_text_to_ref_lmx (library) | `top\parent != 0` | a chain of pointers: one step per link while the pointer is set | top | - | - | none in the 7 files |
| walk.lm2:5451 | Walk\state_text_text_to_ref_lmx (library) | `at < length(top)` | an index over the items up to length(top) | member, at | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Unit\arena_state_slot_to_ref_lmx\method_of | none in the 7 files |
| walk.lm2:5456 | Walk\state_text_text_to_ref_lmx (library) | `member < length(module)` | an index over the items up to length(module) | member | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Unit\arena_state_slot_to_ref_lmx\method_of | none in the 7 files |
| walk.lm2:5476 | Walk\state_text_text_text_to_ref_lmx (library) | `top\parent != 0` | a chain of pointers: one step per link while the pointer is set | top | - | - | none in the 7 files |
| walk.lm2:5480 | Walk\state_text_text_text_to_ref_lmx (library) | `at < length(top)` | an index over the items up to length(top) | inside, member, at | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Unit\state_slot_to_int\method | none in the 7 files |
| walk.lm2:5485 | Walk\state_text_text_text_to_ref_lmx (library) | `member < length(module)` | an index over the items up to length(module) | inside, member | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Unit\state_slot_to_int\method | none in the 7 files |
| walk.lm2:5490 | Walk\state_text_text_text_to_ref_lmx (library) | `inside < length(held)` | an index over the items up to length(held) | inside | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup, Unit\state_slot_to_int\method | none in the 7 files |
| walk.lm2:5542 | Walk\state_door_to_ref_lmx (layout) | `root\parent != 0` | a chain of pointers: one step per link while the pointer is set | root | - | - | none in the 7 files |
| walk.lm2:5546 | Walk\state_door_to_ref_lmx (layout) | `at < length(root)` | an index over the items up to length(root) | member, at | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| walk.lm2:5551 | Walk\state_door_to_ref_lmx (layout) | `member < length(holder)` | an index over the items up to length(holder) | member | - | Names\arena_slot\lookup, Printer\arena_place\field | none in the 7 files |
| walk.lm2:5585 | Walk\state_head_to_ref_lmx (structure) | `found = 0 && state\named = 0` | the condition as written | tail, state\wanted, steps | - | Walk\state_name_to_ref_lmx\aliased, Builder\word\ats, Names\arena_bytes_count\intern, Walk\state_form_to_int\note, Walk\state_name_to_ref_lmx\structure | none in the 7 files |
| walk.lm2:5621 | Walk\state_head_to_ref_lmx (base) | `part_at + 1U < length(head)` | an index over the items up to length(head) | squares, part_at | - | Builder\arena_slot_to_size_t\type_square | none in the 7 files |
| walk.lm2:5665 | Walk\state_group_to_int (declares_result) | `at < length(group)` | an index over the items up to length(group) | at | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:5684 | Walk\state_group_to_ref_lmx (result) | `at < length(group)` | an index over the items up to length(group) | state\stepped, at | - | Printer\arena_place\field, Names\arena_slot\lookup, Printer\arena_name_word\equals, Walk\state_slot_origin_to_ref_lmx\head | none in the 7 files |
| walk.lm2:5735 | Walk\state_step_to_int (counted_number) | `at < length(digits)` | an index over the items up to length(digits) | number, at | - | - | none in the 7 files |
| walk.lm2:5888 | Walk\state_step_to_int (advance) | `state\named = 0 && above_level != 0 && above_level\parent != 0` | a chain of pointers: one step per link while the pointer is set | callee, group, above_level | - | Walk\state_holder_name_to_ref_lmx\level | none in the 7 files |
| walk.lm2:5931 | Walk\state_step_to_int (advance) | `shape_type != 0 && Walk\arena_type_to_int\pointer(arena shape_type) != 0` | a chain of pointers: one step per link while the pointer is set | shape_type | - | Walk\arena_type_to_ref_lmx\target | none in the 7 files |
| walk.lm2:5948 | Walk\state_step_to_int (advance) | `outcome = 0 && i < length(invoked)` | an index over the items up to length(invoked) | marks, i, target | - | Printer\arena_place\field, Walk\state_slot_to_int\disabled, Walk\state_to_ref_type\cell, Walk\state_slot_group_to_int\labelled, Walk\state_slot_out_to_int\type | none in the 7 files |
| walk.lm2:6060 | Walk\state_slot_origin_to_ref_lmx (head) | `Printer\arena_place\field(arena described) = Printer\field\frame && length((cast: (@KernelLmx) described@)) = 1U && Names\arena_slot\lookup(arena described) != 0 && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena described) "@") != 0` | a chain of pointers: one step per link while the pointer is set | described, runs | - | - | none in the 7 files |
| walk.lm2:6074 | Walk\state_slot_origin_to_ref_lmx (head) | `Printer\arena_place\field(arena first_cell) = Printer\field\frame && length((cast: (@KernelLmx) first_cell@)) = 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena first_cell) "@") != 0` | a chain of pointers: one step per link while the pointer is set | first_cell, runs | - | - | none in the 7 files |
| walk.lm2:6283 | Walk\state_slot_text_to_int (spot) | `owner != 0 && owner != state\group && owner\parent != 0 && Modifiers\arena_name_to_int\modifier(arena Names\arena_address\lookup(arena (cast: (@) owner))) != 0` | a chain of pointers: one step per link while the pointer is set | owner | - | - | none in the 7 files |
| walk.lm2:6287 | Walk\state_slot_text_to_int (spot) | `holder != 0 && holder != owner` | a chain of pointers: one step per link while the pointer is set | holder, steps | - | - | none in the 7 files |
| walk.lm2:6440 | Walk\state_slot_text_to_int (plain) | `at < length(holder)` | an index over the items up to length(holder) | at, made, door_cell | - | Printer\arena_place\field, Walk\state_slot_to_int\disabled, Walk\lmx_text_to_int\among, LowerOut\text_char_to_int\put, LowerOut\text_word_to_int\add | none in the 7 files |
| walk.lm2:6462 | Walk\state_slot_text_to_int (plain) | `Printer\arena_place\field(arena door_cell) = Printer\field\frame && length((cast: (@KernelLmx) door_cell@)) = 1U && Printer\arena_name_word\equals(arena Names\arena_slot\lookup(arena door_cell) "@") != 0` | a chain of pointers: one step per link while the pointer is set | door_cell, door_stars | - | - | none in the 7 files |
| walk.lm2:6469 | Walk\state_slot_text_to_int (plain) | `door_stars > 0U` | the condition as written | door_stars | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:6524 | Walk\state_slot_text_to_int (chosen) | `at < 3U` | an index over the items up to 3U | at | - | LowerOut\text_word_to_int\add, LowerOut\text_char_to_int\put, Walk\state_slot_text_to_int\node | none in the 7 files |
| walk.lm2:6561 | Walk\state_slot_text_to_int (framed) | `probe_at < length(holder)` | an index over the items up to length(holder) | probe_at | - | Printer\arena_place\field, Walk\lmx_text_to_int\among, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:6606 | Walk\state_slot_text_to_int (through_call) | `shape != 0 && Walk\arena_type_to_int\pointer(arena shape) != 0` | a chain of pointers: one step per link while the pointer is set | shape | - | Walk\arena_type_to_ref_lmx\target | none in the 7 files |
| walk.lm2:6622 | Walk\state_slot_text_to_int (through_call) | `outcome = 0 && index < counted` | an index over the items up to counted | state\want_name, state\want_on, state\want_at | - | Walk\state_container_cell_size_to_int\before | none in the 7 files |
| walk.lm2:6635 | Walk\state_slot_text_to_int (through_call) | `outcome = 0 && k < length(holder)` | an index over the items up to length(holder) | k, named_actual, value_cell | - | Printer\arena_place\field, Walk\state_slot_to_int\disabled, Walk\lmx_text_to_int\among, Names\arena_slot\lookup, Walk\state_rule_to_int\refuse | none in the 7 files |
| walk.lm2:6650 | Walk\state_slot_text_to_int (through_call) | `probe < counted` | an index over the items up to counted | target, probe | - | - | none in the 7 files |
| walk.lm2:6675 | Walk\state_slot_text_to_int (through_call) | `outcome = 0 && at < counted` | an index over the items up to counted | state\wanted, outcome, at | - | Walk\state_form_to_int\note, LowerOut\text_word_to_int\add, Walk\state_slot_text_to_int\node | none in the 7 files |
| walk.lm2:6787 | Walk\state_slot_text_to_int (called) | `result_group != 0 && result_find < length(result_group) && result_head = 0` | an index over the items up to length(result_group) && result_head = 0 | result_more, result_stars, result_slot | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:6795 | Walk\state_slot_text_to_int (called) | `result_more != 0` | a chain of pointers: one step per link while the pointer is set | result_more, result_stars, result_slot | - | Printer\arena_place\field, Printer\arena_name_word\equals, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:6821 | Walk\state_slot_text_to_int (called) | `result_head != 0 && result_star < result_count` | an index over the items up to result_count | result_star | - | LowerOut\text_char_to_int\put | none in the 7 files |
| walk.lm2:6844 | Walk\state_slot_text_to_int (called) | `result_at < length(holder)` | an index over the items up to length(holder) | result_at | - | LowerOut\text_char_to_int\put, LowerOut\text_lmx_to_int\add, Names\arena_slot\lookup | none in the 7 files |
| walk.lm2:6858 | Walk\state_slot_text_to_int (named_path) | `module != 0 && module\parent != 0 && module\parent\parent != 0` | a chain of pointers: one step per link while the pointer is set | module | - | - | none in the 7 files |

## Table 2: the passes of the entries of the walk (one row per call of the entry body, in order; the loops of the callee, B where its condition names a body)

| entry | pass | where | call | loops of the callee (file:line, B) |
|---|---|---|---|---|
| state_entry_text_to_int | 1 | walk.lm2:3648 | Walk\state_group_text_to_int\chain | walk.lm2:961 -, walk.lm2:971 -, walk.lm2:976 - |
| state_entry_text_to_int | 2 | walk.lm2:3648 | Walk\state_node_text_to_int\written | walk.lm2:918 - |
| state_entry_text_to_int | 3 | walk.lm2:3672 | Walk\state_group_text_to_int\chain | walk.lm2:961 -, walk.lm2:971 -, walk.lm2:976 - |
| state_entry_text_to_int | 4 | walk.lm2:3674 | Walk\state_holder_text_to_int\own | walk.lm2:2825 -, walk.lm2:2827 -, walk.lm2:2831 -, walk.lm2:2842 -, walk.lm2:2851 B, walk.lm2:2857 -, walk.lm2:2865 -, walk.lm2:2904 - |
| state_entry_text_to_int | 5 | walk.lm2:3681 | Walk\state_group_to_int\declares_result | walk.lm2:5665 - |
| state_entry_text_to_int | 6 | walk.lm2:3686 | Walk\state_slot_text_to_int\named_path | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_entry_text_to_int | 7 | walk.lm2:3695 | Walk\state_container_cell_size_to_int\before | walk.lm2:1726 -, walk.lm2:1748 B, walk.lm2:1782 B |
| state_entry_text_to_int | 8 | walk.lm2:3711 | Walk\state_slot_text_to_int\hidden | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_entry_text_to_int | 9 | walk.lm2:3716 | Walk\state_node_text_to_int\written | walk.lm2:918 - |
| state_entry_text_to_int | 10 | walk.lm2:3720 | Walk\state_holder_text_to_int\signature | walk.lm2:2825 -, walk.lm2:2827 -, walk.lm2:2831 -, walk.lm2:2842 -, walk.lm2:2851 B, walk.lm2:2857 -, walk.lm2:2865 -, walk.lm2:2904 - |
| state_entry_text_to_int | 11 | walk.lm2:3737 | Walk\state_container_cell_size_to_int\before | walk.lm2:1726 -, walk.lm2:1748 B, walk.lm2:1782 B |
| state_entry_text_to_int | 12 | walk.lm2:3740 | Walk\state_text_text_text_to_ref_lmx\library | walk.lm2:5476 -, walk.lm2:5480 -, walk.lm2:5485 -, walk.lm2:5490 - |
| state_entry_text_to_int | 13 | walk.lm2:3742 | Walk\state_form_to_int\note | - |
| state_entry_text_to_int | 14 | walk.lm2:3743 | Walk\state_slot_text_to_int\named_path | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 1 | walk.lm2:1820 | Walk\state_to_ref_type\cell | - |
| state_slot_indent_text_to_int | 2 | walk.lm2:1822 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 3 | walk.lm2:1823 | Walk\state_slot_out_to_int\type | walk.lm2:4403 -, walk.lm2:4605 -, walk.lm2:4643 -, walk.lm2:4705 -, walk.lm2:4721 -, walk.lm2:4724 -, walk.lm2:4742 - |
| state_slot_indent_text_to_int | 4 | walk.lm2:1826 | Walk\state_group_to_int\declares_result | walk.lm2:5665 - |
| state_slot_indent_text_to_int | 5 | walk.lm2:1833 | Walk\state_slot_text_to_int\written | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 6 | walk.lm2:1850 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 7 | walk.lm2:1855 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 8 | walk.lm2:1856 | Walk\state_cell_check_to_int\form | walk.lm2:334 - |
| state_slot_indent_text_to_int | 9 | walk.lm2:1858 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 10 | walk.lm2:1859 | Walk\state_slot_indent_text_to_int\statement | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 11 | walk.lm2:1902 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 12 | walk.lm2:1907 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 13 | walk.lm2:1910 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 14 | walk.lm2:1927 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 15 | walk.lm2:1932 | Walk\state_model_text_to_int\spelled | - |
| state_slot_indent_text_to_int | 16 | walk.lm2:1937 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 17 | walk.lm2:1938 | Walk\state_text_text_to_ref_lmx\library | walk.lm2:5447 -, walk.lm2:5451 -, walk.lm2:5456 - |
| state_slot_indent_text_to_int | 18 | walk.lm2:1939 | Walk\state_text_text_to_ref_lmx\library | walk.lm2:5447 -, walk.lm2:5451 -, walk.lm2:5456 - |
| state_slot_indent_text_to_int | 19 | walk.lm2:1940 | Walk\state_text_text_to_ref_lmx\library | walk.lm2:5447 -, walk.lm2:5451 -, walk.lm2:5456 - |
| state_slot_indent_text_to_int | 20 | walk.lm2:1941 | Walk\state_text_text_to_ref_lmx\library | walk.lm2:5447 -, walk.lm2:5451 -, walk.lm2:5456 - |
| state_slot_indent_text_to_int | 21 | walk.lm2:1943 | Walk\state_text_text_to_ref_lmx\library | walk.lm2:5447 -, walk.lm2:5451 -, walk.lm2:5456 - |
| state_slot_indent_text_to_int | 22 | walk.lm2:1947 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 23 | walk.lm2:1949 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 24 | walk.lm2:1951 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 25 | walk.lm2:1952 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 26 | walk.lm2:2001 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 27 | walk.lm2:2007 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 28 | walk.lm2:2013 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 29 | walk.lm2:2027 | Walk\state_slot_text_to_int\named_path | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 30 | walk.lm2:2042 | Walk\state_slot_text_to_int\named_path | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 31 | walk.lm2:2048 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 32 | walk.lm2:2050 | Walk\state_slot_text_to_int\named_path | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 33 | walk.lm2:2061 | Walk\state_slot_text_to_int\named_path | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 34 | walk.lm2:2066 | Walk\state_slot_text_to_int\graph_node | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 35 | walk.lm2:2074 | Walk\state_slot_text_to_int\named_path | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 36 | walk.lm2:2080 | Walk\state_text_text_to_ref_lmx\library | walk.lm2:5447 -, walk.lm2:5451 -, walk.lm2:5456 - |
| state_slot_indent_text_to_int | 37 | walk.lm2:2083 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 38 | walk.lm2:2088 | Walk\state_slot_text_to_int\named_path | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 39 | walk.lm2:2105 | Walk\state_slot_text_to_int\node | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 40 | walk.lm2:2143 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 41 | walk.lm2:2145 | Walk\state_view_to_ref_lmx\classify | - |
| state_slot_indent_text_to_int | 42 | walk.lm2:2147 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 43 | walk.lm2:2157 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 44 | walk.lm2:2160 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 45 | walk.lm2:2163 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 46 | walk.lm2:2167 | Walk\state_slot_indent_text_to_int\array_local | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 47 | walk.lm2:2176 | Walk\state_slot_to_int\disabled | walk.lm2:3877 -, walk.lm2:3907 -, walk.lm2:3933 -, walk.lm2:4000 -, walk.lm2:4022 -, walk.lm2:4038 - |
| state_slot_indent_text_to_int | 48 | walk.lm2:2181 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 49 | walk.lm2:2188 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 50 | walk.lm2:2194 | Walk\state_slot_indent_text_to_int\array_local | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 51 | walk.lm2:2196 | Walk\state_model_to_ref_lmx\of_cell | - |
| state_slot_indent_text_to_int | 52 | walk.lm2:2204 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 53 | walk.lm2:2211 | Walk\state_slot_indent_text_to_int\cells | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 54 | walk.lm2:2213 | Walk\state_slot_indent_text_to_int\declaration | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 55 | walk.lm2:2223 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 56 | walk.lm2:2225 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 57 | walk.lm2:2227 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 58 | walk.lm2:2229 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 59 | walk.lm2:2230 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 60 | walk.lm2:2234 | Walk\state_slot_indent_text_to_int\array_block | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 61 | walk.lm2:2237 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 62 | walk.lm2:2238 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 63 | walk.lm2:2241 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 64 | walk.lm2:2243 | Walk\state_holder_name_to_ref_lmx\level | walk.lm2:5080 -, walk.lm2:5081 -, walk.lm2:5111 - |
| state_slot_indent_text_to_int | 65 | walk.lm2:2246 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 66 | walk.lm2:2248 | Walk\state_rule_to_int\refuse | - |
| state_slot_indent_text_to_int | 67 | walk.lm2:2252 | Walk\state_group_to_int\declares_result | walk.lm2:5665 - |
| state_slot_indent_text_to_int | 68 | walk.lm2:2254 | Walk\state_rule_to_int\refuse | - |
| state_slot_indent_text_to_int | 69 | walk.lm2:2258 | Walk\state_slot_to_int\frame_address | walk.lm2:3877 -, walk.lm2:3907 -, walk.lm2:3933 -, walk.lm2:4000 -, walk.lm2:4022 -, walk.lm2:4038 - |
| state_slot_indent_text_to_int | 70 | walk.lm2:2260 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 71 | walk.lm2:2264 | Walk\state_group_to_ref_lmx\result | walk.lm2:5684 - |
| state_slot_indent_text_to_int | 72 | walk.lm2:2266 | Walk\state_model_to_ref_lmx\of_type | - |
| state_slot_indent_text_to_int | 73 | walk.lm2:2267 | Walk\state_admission_to_int\admits | - |
| state_slot_indent_text_to_int | 74 | walk.lm2:2268 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 75 | walk.lm2:2274 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 76 | walk.lm2:2280 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 77 | walk.lm2:2284 | Walk\state_slot_indent_text_to_int\cells | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 78 | walk.lm2:2285 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 79 | walk.lm2:2287 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 80 | walk.lm2:2293 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 81 | walk.lm2:2302 | Walk\state_slot_indent_text_to_int\statement | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 82 | walk.lm2:2307 | Walk\state_slot_to_int\lacking | walk.lm2:3877 -, walk.lm2:3907 -, walk.lm2:3933 -, walk.lm2:4000 -, walk.lm2:4022 -, walk.lm2:4038 - |
| state_slot_indent_text_to_int | 83 | walk.lm2:2310 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 84 | walk.lm2:2311 | Walk\state_to_ref_type\cell | - |
| state_slot_indent_text_to_int | 85 | walk.lm2:2315 | Walk\state_slot_out_to_int\type | walk.lm2:4403 -, walk.lm2:4605 -, walk.lm2:4643 -, walk.lm2:4705 -, walk.lm2:4721 -, walk.lm2:4724 -, walk.lm2:4742 - |
| state_slot_indent_text_to_int | 86 | walk.lm2:2320 | Walk\state_model_to_ref_lmx\of_type | - |
| state_slot_indent_text_to_int | 87 | walk.lm2:2321 | Walk\state_admission_to_int\admits | - |
| state_slot_indent_text_to_int | 88 | walk.lm2:2322 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 89 | walk.lm2:2323 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 90 | walk.lm2:2327 | Walk\state_to_int\find | walk.lm2:73 -, walk.lm2:84 -, walk.lm2:101 -, walk.lm2:150 -, walk.lm2:152 -, walk.lm2:160 -, walk.lm2:196 -, walk.lm2:210 - |
| state_slot_indent_text_to_int | 91 | walk.lm2:2328 | Walk\state_model_to_ref_lmx\of_type | - |
| state_slot_indent_text_to_int | 92 | walk.lm2:2329 | Walk\state_admission_to_int\admits | - |
| state_slot_indent_text_to_int | 93 | walk.lm2:2331 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 94 | walk.lm2:2332 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 95 | walk.lm2:2333 | Walk\state_slot_text_to_int\empty_target | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 96 | walk.lm2:2336 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 97 | walk.lm2:2340 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 98 | walk.lm2:2346 | Walk\state_door_to_ref_lmx\layout | walk.lm2:5542 -, walk.lm2:5546 -, walk.lm2:5551 - |
| state_slot_indent_text_to_int | 99 | walk.lm2:2348 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 100 | walk.lm2:2355 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 101 | walk.lm2:2356 | Walk\state_slot_indent_text_to_int\cells | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 102 | walk.lm2:2363 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 103 | walk.lm2:2369 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 104 | walk.lm2:2389 | Walk\lmx_text_to_int\among | walk.lm2:814 -, walk.lm2:816 - |
| state_slot_indent_text_to_int | 105 | walk.lm2:2395 | Walk\state_view_to_ref_lmx\classify | - |
| state_slot_indent_text_to_int | 106 | walk.lm2:2395 | Walk\state_head_to_ref_lmx\base | walk.lm2:5585 -, walk.lm2:5621 - |
| state_slot_indent_text_to_int | 107 | walk.lm2:2396 | Walk\state_door_to_ref_lmx\layout | walk.lm2:5542 -, walk.lm2:5546 -, walk.lm2:5551 - |
| state_slot_indent_text_to_int | 108 | walk.lm2:2403 | Walk\state_member_to_ref_lmx\declared | - |
| state_slot_indent_text_to_int | 109 | walk.lm2:2406 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 110 | walk.lm2:2407 | Walk\state_label_to_int\word | - |
| state_slot_indent_text_to_int | 111 | walk.lm2:2410 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 112 | walk.lm2:2422 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 113 | walk.lm2:2439 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 114 | walk.lm2:2443 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 115 | walk.lm2:2446 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 116 | walk.lm2:2454 | Walk\state_to_int\find | walk.lm2:73 -, walk.lm2:84 -, walk.lm2:101 -, walk.lm2:150 -, walk.lm2:152 -, walk.lm2:160 -, walk.lm2:196 -, walk.lm2:210 - |
| state_slot_indent_text_to_int | 117 | walk.lm2:2458 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 118 | walk.lm2:2461 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 119 | walk.lm2:2466 | Walk\state_name_to_ref_lmx\structure | walk.lm2:5225 -, walk.lm2:5232 -, walk.lm2:5283 -, walk.lm2:5308 -, walk.lm2:5311 -, walk.lm2:5318 -, walk.lm2:5333 -, walk.lm2:5349 - |
| state_slot_indent_text_to_int | 120 | walk.lm2:2468 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 121 | walk.lm2:2474 | Walk\state_slot_text_to_int\graph_node | walk.lm2:6283 -, walk.lm2:6287 -, walk.lm2:6440 -, walk.lm2:6462 -, walk.lm2:6469 -, walk.lm2:6524 -, walk.lm2:6561 -, walk.lm2:6606 - |
| state_slot_indent_text_to_int | 122 | walk.lm2:2497 | Walk\state_rule_to_int\refuse | - |
| state_slot_indent_text_to_int | 123 | walk.lm2:2499 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 124 | walk.lm2:2503 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 125 | walk.lm2:2504 | Walk\state_label_to_int\word | - |
| state_slot_indent_text_to_int | 126 | walk.lm2:2506 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 127 | walk.lm2:2509 | Walk\state_model_to_ref_lmx\of_cell | - |
| state_slot_indent_text_to_int | 128 | walk.lm2:2510 | Walk\state_head_type_to_int\head | - |
| state_slot_indent_text_to_int | 129 | walk.lm2:2512 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 130 | walk.lm2:2513 | Walk\state_admission_to_int\admits | - |
| state_slot_indent_text_to_int | 131 | walk.lm2:2515 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 132 | walk.lm2:2516 | Walk\state_head_to_ref_lmx\base | walk.lm2:5585 -, walk.lm2:5621 - |
| state_slot_indent_text_to_int | 133 | walk.lm2:2523 | Walk\state_slot_indent_text_to_int\array_local | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 134 | walk.lm2:2544 | Walk\state_rule_to_int\refuse | - |
| state_slot_indent_text_to_int | 135 | walk.lm2:2547 | Walk\state_view_to_ref_lmx\classify | - |
| state_slot_indent_text_to_int | 136 | walk.lm2:2549 | Walk\state_slot_indent_text_to_int\view | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 137 | walk.lm2:2559 | Walk\state_head_text_to_int\shown | walk.lm2:2618 -, walk.lm2:2630 -, walk.lm2:2647 - |
| state_slot_indent_text_to_int | 138 | walk.lm2:2565 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_slot_indent_text_to_int | 139 | walk.lm2:2573 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 140 | walk.lm2:2574 | Walk\state_form_to_int\note | - |
| state_slot_indent_text_to_int | 141 | walk.lm2:2587 | Walk\state_name_to_ref_lmx\typedef | walk.lm2:5225 -, walk.lm2:5232 -, walk.lm2:5283 -, walk.lm2:5308 -, walk.lm2:5311 -, walk.lm2:5318 -, walk.lm2:5333 -, walk.lm2:5349 - |
| state_slot_indent_text_to_int | 142 | walk.lm2:2597 | Walk\state_slot_indent_text_to_int\expression | walk.lm2:1845 B, walk.lm2:1889 -, walk.lm2:1914 -, walk.lm2:1920 -, walk.lm2:1974 -, walk.lm2:1985 -, walk.lm2:1986 -, walk.lm2:1993 - |
| state_holder_text_to_int | 1 | walk.lm2:2821 | Walk\state_holder_text_to_int\own | walk.lm2:2825 -, walk.lm2:2827 -, walk.lm2:2831 -, walk.lm2:2842 -, walk.lm2:2851 B, walk.lm2:2857 -, walk.lm2:2865 -, walk.lm2:2904 - |
| state_holder_text_to_int | 2 | walk.lm2:2843 | Walk\state_cell_check_to_int\form | walk.lm2:334 - |
| state_holder_text_to_int | 3 | walk.lm2:2845 | Walk\state_form_to_int\note | - |
| state_holder_text_to_int | 4 | walk.lm2:2860 | Walk\state_rule_to_int\refuse | - |
| state_holder_text_to_int | 5 | walk.lm2:2870 | Walk\state_container_cell_size_to_int\before | walk.lm2:1726 -, walk.lm2:1748 B, walk.lm2:1782 B |
| state_holder_text_to_int | 6 | walk.lm2:2875 | Walk\state_label_to_int\word | - |
| state_holder_text_to_int | 7 | walk.lm2:2877 | Walk\state_form_to_int\note | - |
| state_holder_text_to_int | 8 | walk.lm2:2880 | Walk\state_holder_name_to_size_t\occurrence | walk.lm2:863 -, walk.lm2:878 - |
| state_holder_text_to_int | 9 | walk.lm2:2882 | Walk\state_form_to_int\note | - |
| state_holder_text_to_int | 10 | walk.lm2:2888 | Walk\state_model_to_ref_lmx\of_cell | - |
| state_holder_text_to_int | 11 | walk.lm2:2889 | Walk\state_record_to_int\undeclared_pointer | - |
| state_holder_text_to_int | 12 | walk.lm2:2893 | Walk\state_form_to_int\note | - |
| state_holder_text_to_int | 13 | walk.lm2:2900 | Walk\state_form_to_int\note | - |
| state_holder_text_to_int | 14 | walk.lm2:2928 | Walk\state_text_to_int\aliased_tail | walk.lm2:2695 -, walk.lm2:2707 -, walk.lm2:2724 -, walk.lm2:2755 -, walk.lm2:2763 -, walk.lm2:2775 -, walk.lm2:2782 -, walk.lm2:2797 - |
| state_holder_text_to_int | 15 | walk.lm2:2938 | Walk\state_text_to_int\wanted_type | walk.lm2:2695 -, walk.lm2:2707 -, walk.lm2:2724 -, walk.lm2:2755 -, walk.lm2:2763 -, walk.lm2:2775 -, walk.lm2:2782 -, walk.lm2:2797 - |
| state_holder_text_to_int | 16 | walk.lm2:2944 | Walk\state_form_to_int\note | - |
| state_holder_text_to_int | 17 | walk.lm2:2967 | Walk\state_form_to_int\note | - |
| state_holder_text_to_int | 18 | walk.lm2:2970 | Walk\state_group_to_ref_lmx\result | walk.lm2:5684 - |
| state_holder_text_to_int | 19 | walk.lm2:2972 | Walk\state_model_to_ref_lmx\of_type | - |
| state_holder_text_to_int | 20 | walk.lm2:3027 | Walk\state_holder_name_to_ref_lmx\level | walk.lm2:5080 -, walk.lm2:5081 -, walk.lm2:5111 - |
| state_holder_text_to_int | 21 | walk.lm2:3031 | Walk\state_group_to_int\declares_result | walk.lm2:5665 - |
| state_holder_text_to_int | 22 | walk.lm2:3043 | Walk\state_container_cell_size_to_int\before | walk.lm2:1726 -, walk.lm2:1748 B, walk.lm2:1782 B |
| state_holder_text_to_int | 23 | walk.lm2:3051 | Walk\state_text_to_int\wanted_type | walk.lm2:2695 -, walk.lm2:2707 -, walk.lm2:2724 -, walk.lm2:2755 -, walk.lm2:2763 -, walk.lm2:2775 -, walk.lm2:2782 -, walk.lm2:2797 - |
| state_holder_text_to_int | 24 | walk.lm2:3056 | Walk\state_form_to_int\note | - |
| state_holder_text_to_int | 25 | walk.lm2:3061 | Walk\state_holder_text_to_int\result_type | walk.lm2:2825 -, walk.lm2:2827 -, walk.lm2:2831 -, walk.lm2:2842 -, walk.lm2:2851 B, walk.lm2:2857 -, walk.lm2:2865 -, walk.lm2:2904 - |
| state_holder_text_to_int | 26 | walk.lm2:3074 | Walk\state_group_to_ref_lmx\result | walk.lm2:5684 - |
| state_holder_text_to_int | 27 | walk.lm2:3076 | Walk\state_model_to_ref_lmx\of_type | - |
| state_holder_up_text_to_int | 1 | walk.lm2:3774 | Walk\state_container_cell_size_to_int\before | walk.lm2:1726 -, walk.lm2:1748 B, walk.lm2:1782 B |
| state_holder_up_text_to_int | 2 | walk.lm2:3778 | Walk\state_shadow_to_int\between | walk.lm2:5509 - |
| state_holder_up_text_to_int | 3 | walk.lm2:3778 | Walk\state_owner_to_int\needed | walk.lm2:3246 -, walk.lm2:3289 -, walk.lm2:3294 - |
| state_holder_up_text_to_int | 4 | walk.lm2:3781 | Walk\state_form_to_int\note | - |
| state_holder_up_text_to_int | 5 | walk.lm2:3786 | Walk\state_text_to_int\wanted_type | walk.lm2:2695 -, walk.lm2:2707 -, walk.lm2:2724 -, walk.lm2:2755 -, walk.lm2:2763 -, walk.lm2:2775 -, walk.lm2:2782 -, walk.lm2:2797 - |
| state_holder_up_text_to_int | 6 | walk.lm2:3791 | Walk\state_form_to_int\note | - |
| state_to_int | 1 | walk.lm2:58 | Walk\state_to_int\forget_scopes | walk.lm2:73 -, walk.lm2:84 -, walk.lm2:101 -, walk.lm2:150 -, walk.lm2:152 -, walk.lm2:160 -, walk.lm2:196 -, walk.lm2:210 - |
| state_to_int | 2 | walk.lm2:59 | Walk\state_to_int\forget_needs | walk.lm2:73 -, walk.lm2:84 -, walk.lm2:101 -, walk.lm2:150 -, walk.lm2:152 -, walk.lm2:160 -, walk.lm2:196 -, walk.lm2:210 - |
| state_to_int | 3 | walk.lm2:123 | Walk\address_size_to_ref\wider | - |
| state_to_int | 4 | walk.lm2:127 | Walk\address_size_to_ref\wider | - |
| state_to_int | 5 | walk.lm2:219 | Walk\state_slot_limit_to_int\headed | walk.lm2:1643 B, walk.lm2:1668 B, walk.lm2:1697 B |
| state_to_int | 6 | walk.lm2:221 | Walk\state_container_limit_to_int\scan | walk.lm2:1600 - |
| state_to_int | 7 | walk.lm2:229 | Walk\state_container_limit_to_int\scan | walk.lm2:1600 - |
| state_to_int | 8 | walk.lm2:244 | Walk\state_container_limit_to_int\scan | walk.lm2:1600 - |

## Table 3: the five calls, per method of walk.lm2 (only the methods with a count above zero, by the sum)

| method | line | Printer\arena_place\field | Names\arena_slot\lookup | Builder\...\head | Records\value\type_of | Types\...\family | sum |
|---|---|---|---|---|---|---|---|
| Walk\state_slot_text_to_int | 6135 | 47 | 47 | 1 | 1 | 0 | 96 |
| Walk\state_slot_to_int | 3831 | 19 | 17 | 1 | 4 | 1 | 42 |
| Walk\state_slot_indent_text_to_int | 1800 | 18 | 16 | 3 | 3 | 0 | 40 |
| Walk\state_holder_text_to_int | 2805 | 11 | 15 | 0 | 0 | 0 | 26 |
| Walk\state_slot_out_to_int | 4204 | 10 | 14 | 0 | 2 | 0 | 26 |
| Walk\state_step_to_int | 5716 | 10 | 7 | 0 | 1 | 0 | 18 |
| Walk\state_slot_origin_to_ref_lmx | 6048 | 6 | 6 | 0 | 0 | 0 | 12 |
| Walk\state_head_text_to_int | 2604 | 6 | 5 | 0 | 0 | 0 | 11 |
| Walk\state_cell_check_to_int | 316 | 5 | 4 | 0 | 0 | 0 | 9 |
| Walk\state_holder_at_to_int | 5124 | 5 | 4 | 0 | 0 | 0 | 9 |
| Walk\state_name_to_ref_lmx | 5214 | 4 | 5 | 0 | 0 | 0 | 9 |
| Walk\state_slot_name_to_ref_lmx | 4977 | 4 | 4 | 0 | 0 | 0 | 8 |
| Walk\state_pointed_to_int | 598 | 2 | 4 | 0 | 1 | 0 | 7 |
| Walk\state_index_to_int | 1417 | 3 | 3 | 0 | 1 | 0 | 7 |
| Walk\state_container_cell_size_to_int | 1710 | 3 | 3 | 0 | 0 | 0 | 6 |
| Walk\state_member_to_ref_lmx | 2658 | 3 | 3 | 0 | 0 | 0 | 6 |
| Walk\state_text_text_text_to_ref_lmx | 5463 | 3 | 3 | 0 | 0 | 0 | 6 |
| Walk\state_holder_name_to_size_t | 843 | 3 | 2 | 0 | 0 | 0 | 5 |
| Walk\state_head_to_ref_lmx | 5558 | 0 | 1 | 0 | 4 | 0 | 5 |
| Walk\state_slot_kind_to_int | 1320 | 2 | 2 | 0 | 0 | 0 | 4 |
| Walk\state_slot_limit_to_int | 1627 | 2 | 2 | 0 | 0 | 0 | 4 |
| Walk\state_value_to_int | 5361 | 1 | 1 | 1 | 1 | 0 | 4 |
| Walk\state_sys_to_ref_lmx | 5388 | 2 | 2 | 0 | 0 | 0 | 4 |
| Walk\state_text_text_to_ref_lmx | 5436 | 2 | 2 | 0 | 0 | 0 | 4 |
| Walk\state_door_to_ref_lmx | 5526 | 2 | 2 | 0 | 0 | 0 | 4 |
| Walk\state_slot_group_to_int | 6022 | 2 | 2 | 0 | 0 | 0 | 4 |
| Walk\state_slot_part_to_ref_ref | 928 | 2 | 1 | 0 | 0 | 0 | 3 |
| Walk\state_container_cell_to_int | 1347 | 1 | 1 | 0 | 1 | 0 | 3 |
| Walk\arena_place_to_int | 3798 | 0 | 0 | 1 | 2 | 0 | 3 |
| Walk\state_model_to_ref_lmx | 420 | 1 | 0 | 1 | 0 | 0 | 2 |
| Walk\state_data_to_ref_lmx | 454 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\state_route_to_int | 501 | 1 | 0 | 1 | 0 | 0 | 2 |
| Walk\state_admission_to_int | 557 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\state_record_to_int | 678 | 1 | 0 | 1 | 0 | 0 | 2 |
| Walk\state_word_to_int | 729 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\state_table_to_int | 3339 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\arena_slot_to_int | 3814 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\state_frame_to_int | 5035 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\state_holder_import_to_int | 5199 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\state_group_to_int | 5654 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\state_group_to_ref_lmx | 5671 | 1 | 1 | 0 | 0 | 0 | 2 |
| Walk\state_to_int | 52 | 0 | 1 | 0 | 0 | 0 | 1 |
| Walk\state_head_type_to_int | 393 | 0 | 0 | 0 | 1 | 0 | 1 |
| Walk\state_unknown_to_int | 718 | 0 | 0 | 0 | 1 | 0 | 1 |
| Walk\state_text_to_int | 2673 | 1 | 0 | 0 | 0 | 0 | 1 |
| Walk\state_cell_to_int | 3169 | 1 | 0 | 0 | 0 | 0 | 1 |
| Walk\state_type_slot_to_ref_lmx | 4936 | 0 | 1 | 0 | 0 | 0 | 1 |

### The seven named methods: their group, line and the first twelve lines as written

**disabled** (Walk\state_slot_to_int (walk.lm2), line 4032)

```
        disabled:
            arena :@KernelArena state\arena
            field :int Printer\arena_place\field(arena slot)
            if: field = Printer\field\disabled_group || field = Printer\field\disabled_square || field = Printer\field\disabled_mark
                return: 1
            name :@KernelLmx Names\arena_slot\lookup(arena slot)
            while: name != 0 && Printer\arena_name\composite(arena name) != 0
                name := Names\arena_slot\lookup(arena (cast: (@@) name\storage))
            if: name = 0 || length(name) = 0U
                return: 0
            return: (cast: (int) (((cast: (@char) name\storage))@ = '#'))
        # whether the cell at slot is callable: a Frame that is no sign, no door, no word of a statement and no block that declares (a head that is a TYPE of the system)
```

**callable** (Walk\state_slot_to_int (walk.lm2), line 4044)

```
        callable:
            arena :@KernelArena state\arena
            if: Printer\arena_place\field(arena slot) != Printer\field\frame
                return: 0
            name :@KernelLmx Names\arena_slot\lookup(arena slot)
            if: name = 0 || Operations\list_name_to_ref_sign\row(state\ops name) != 0
                return: 0
            if: Walk\lmx_text_to_int\among(name "return const required dynamic immutable independent uninit import") != 0 || Walk\lmx_text_to_int\among(name "if else while until break continue os default") != 0
                return: 0
            status :int 0
            if: Walk\state_view_to_ref_lmx\classify(state name @status 0 0 0) != 0 || CDoor\arena_name_to_int\door(arena name) != 0
                return: 0
```

**headed** (Walk\state_slot_limit_to_int (walk.lm2), line 1637)

```
        headed:
            arena :@KernelArena state\arena
            owner :@KernelLmx state\scanned
            above :@@ slot
            levels :size_t 0U
            block :@KernelLmx (cast: (@KernelLmx) above@)
            while: Names\arena_slot\lookup(arena above) = state\ops\address && Printer\arena_place\field(arena above) = Printer\field\frame && length(block) = 1U
                levels := levels + 1U
                above := (cast: (@@) block\storage)
                block := (cast: (@KernelLmx) above@)
            head :@KernelLmx Names\arena_slot\lookup(arena above)
            if: head = 0
```

**occurrence** (Walk\state_holder_name_to_size_t (walk.lm2), line 856)

```
        occurrence:
            arena :@KernelArena state\arena
            count :size_t 0U
            if: holder = 0
                return: 0U
            cells :@@ (cast: (@@) holder\storage)
            at :size_t 0U
            while: at < length(holder)
                here :@@ cells + at
                if: Walk\state_slot_to_int\disabled(state here) != 0
                    at := at + 1U
                    continue
```

**be** (not defined as a named line, line 0)

```
```

**exposed** (Walk\state_slot_name_to_ref_lmx (walk.lm2), line 4986)

```
        exposed:
            arena :@KernelArena state\arena
            source :@KernelLmx Names\arena_slot\lookup(arena slot)
            if: Printer\arena_place\field(arena slot) = Printer\field\frame && source != 0 && Printer\arena_name_word\equals(arena source "@") != 0
                prefixed :@KernelLmx (cast: (@KernelLmx) slot@)
                if: length(prefixed) != 1U
                    return: 0
                source := Names\arena_slot\lookup(arena (cast: (@@) prefixed\storage))
            else:
                if: Printer\arena_place\field(arena slot) != Printer\field\atom || source = 0
                    return: 0
                ats :size_t Builder\word\ats(source)
```

**aliased** (Walk\state_name_to_ref_lmx (walk.lm2), line 5301)

```
        aliased:
            arena :@KernelArena state\arena
            holder :@KernelLmx state\method
            if: state\origin != 0
                holder := state\origin
            colons :@KernelLmx Names\arena_bytes_count\intern(arena "::" 2U)
            stars :@KernelLmx Names\arena_bytes_count\intern(arena "@" 1U)
            while: holder != 0
                cells :@@ (cast: (@@) holder\storage)
                at :size_t 0U
                while: at < length(holder)
                    if: Printer\arena_place\field(arena cells + at) = Printer\field\frame && Names\arena_slot\lookup(arena cells + at) = colons
```

## Table 4: the repeats (a method asks a cell, then passes the same variable to a callee of the walk that asks its formal in the same position again)

| caller (its question) | call that passes the variable | callee (its question) | variable | position |
|---|---|---|---|---|

