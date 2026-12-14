# Companion to GRAPH.md: the former builder map, entries and semantics (H23, part A)

Scope: `selfbuild/src/l2src/l2_graph_build.lm2` (1671 lines, 58 `fn:`), `selfbuild/src/l2src/l2_frontend_graph.lm2` (1507 lines, 39 `fn:` and 4 `sub:`), `selfbuild/src/l2src/convert.lm2` (126 lines: a `table:` of 120 rows, no `fn:` or `sub:`). Read at HEAD 96925e937; the three files are unchanged since 28ce8a3f8, the HEAD of the first read (`git diff` empty). Line numbers are working-tree lines. Each `fn:`/`sub:` opener is paired with its `end: NAME` line by script; a unit without an end line shows `no end:` and the last line of its body. Nothing in the repository was edited.

MCP check (step 0): `lmx-dev` `service_status` reachable. stale false; compilerWindow closed (the lead must grant a permit); pipelineBusy false.

Answer. The former code is `lm_graph_build_root` (`l2_graph_build.lm2:1594`). It turns the P0 document's tree into the clean graph through the node dispatcher `lm_graph_build_node` (`:1286`) and its helpers. `lm_graph_build_file` (`:1646`) is the file entry: it parses with `lm_p0_parse_file` (`:1658`, defined in `selfbuild/src/l2src/p0_parser.lm2:7707`) and then calls `lm_graph_build_root` (`:1668`). Callers: `l2_frontend_graph.lm2:1423`, `l2_graph_tool.lm2:2757`, `:2841`, `:4535`.

## (1) MODULE MAP

Units: 101 (97 `fn:`, 4 `sub:`). `l2_graph_build.lm2`: 58 `fn:`, no `sub:`. `l2_frontend_graph.lm2`: 39 `fn:`, 4 `sub:`. `convert.lm2`: none.

| file | name | start | end | purpose |
|---|---|---|---|---|
| l2_graph_build.lm2 | fn lm_graph_p0_value | 39 | 41 | reads field value as LmP0Node@ (cast) |
| l2_graph_build.lm2 | fn lm_graph_p0_next | 43 | 45 | reads field next as LmP0Field@ |
| l2_graph_build.lm2 | fn lm_graph_p0_first | 47 | 49 | reads Structure first_field as LmP0Field@ |
| l2_graph_build.lm2 | fn lm_graph_p0_atom | 51 | 53 | reads node as-atom as LmP0Text@ |
| l2_graph_build.lm2 | fn lm_graph_p0_frame | 55 | 57 | reads node as-frame as LmP0Frame@ |
| l2_graph_build.lm2 | fn lm_graph_p0_structure | 59 | 61 | reads node as-structure as LmP0Structure@ |
| l2_graph_build.lm2 | fn lm_graph_p0_head | 63 | 65 | reads Frame head as LmP0Text@ |
| l2_graph_build.lm2 | fn lm_graph_p0_body | 67 | 69 | reads Frame body as LmP0Structure@ |
| l2_graph_build.lm2 | fn lm_graph_p0_data | 71 | 73 | reads text data as const char@ |
| l2_graph_build.lm2 | fn lm_graph_p0_length | 75 | 77 | reads text length as size_t |
| l2_graph_build.lm2 | fn lm_graph_active | 80 | 88 | 1 unless node is DISABLED or has INACTIVE/MIX flags |
| l2_graph_build.lm2 | fn lm_graph_next_active | 90 | 95 | advances a field cursor past inactive fields |
| l2_graph_build.lm2 | fn lm_graph_count_active | 97 | 108 | counts active fields of a Structure |
| l2_graph_build.lm2 | fn lm_graph_int_literal | 111 | 136 | decimal int literal test; value must fit INT_MAX (G2.1) |
| l2_graph_build.lm2 | fn lm_graph_build_put | 144 | 152 | puts child at index; sets child parent unless it is a type reference |
| l2_graph_build.lm2 | fn lm_graph_build_detach | 161 | 197 | independent: unparents written children that are not declared places |
| l2_graph_build.lm2 | fn lm_graph_build_power | 200 | 217 | binary operator precedence by reserved-word identity |
| l2_graph_build.lm2 | fn lm_graph_build_atom_bytes | 220 | 233 | atom is one given byte, or all decimal digits |
| l2_graph_build.lm2 | fn lm_graph_build_atom_is | 236 | 246 | field is an atom spelled as atom_bytes says |
| l2_graph_build.lm2 | fn lm_graph_build_occurrence | 253 | 309 | parses `\[N]name` occurrence into Lmx [ordinal, field] |
| l2_graph_build.lm2 | fn lm_graph_build_expression | 311 | 419 | operator-precedence expression builder (prefix, index, occurrence, binary) |
| l2_graph_build.lm2 | fn lm_graph_until_tail | 423 | 428 | 1 when trailer spelling is until |
| l2_graph_build.lm2 | fn lm_graph_build_post | 430 | 444 | wraps condition and body into an until Lmx |
| l2_graph_build.lm2 | fn lm_graph_return_tail | 449 | no end: 453 | 1 when trailer spelling is return |
| l2_graph_build.lm2 | fn lm_graph_build_return | 457 | no end: 467 | builds the terminal return statement (bare word or fields) |
| l2_graph_build.lm2 | fn lm_graph_put_return | 470 | no end: 478 | puts the terminal return into its result slot |
| l2_graph_build.lm2 | fn lm_graph_last_structure | 481 | no end: 486 | 1 when the last active field is a Structure |
| l2_graph_build.lm2 | fn lm_graph_build_return_body | 489 | no end: 494 | body of a callable that has only a terminal return |
| l2_graph_build.lm2 | fn lm_graph_build_sequence | 502 | 579 | builds Lmx from a Structure's fields (callable, declaration, cast, independent, until rules) |
| l2_graph_build.lm2 | fn lm_graph_build_application | 584 | 599 | application Lmx [head, "()", actuals], then until wrapping |
| l2_graph_build.lm2 | fn lm_graph_index_text | 604 | 620 | 1 when selector text has an attached `[` index |
| l2_graph_build.lm2 | fn lm_graph_build_indexed | 627 | 649 | parses selector text with P0 and builds its expression |
| l2_graph_build.lm2 | fn lm_graph_build_selector | 654 | 666 | selector text to word, indexed expression, or path |
| l2_graph_build.lm2 | fn lm_graph_path_text | 670 | 684 | 1 when text has a single backslash path separator |
| l2_graph_build.lm2 | fn lm_graph_build_assignment | 695 | 729 | builds [":=", left, operand] for an assignment Frame |
| l2_graph_build.lm2 | fn lm_graph_build_place | 735 | 796 | named int or reference place (reference cell, int cell, or literal cell) |
| l2_graph_build.lm2 | fn lm_graph_name_bytes | 802 | 833 | decodes a quoted name (doubled backquotes) and interns it |
| l2_graph_build.lm2 | fn lm_graph_p0_name_word | 836 | 840 | canonical word of a P0 text |
| l2_graph_build.lm2 | fn lm_graph_first_atom | 843 | 851 | first written atom of a Frame body (declaration name position) |
| l2_graph_build.lm2 | fn lm_graph_frame_admitted | 867 | 909 | admission of a written Frame (reserved words, end/until, end target) |
| l2_graph_build.lm2 | fn lm_graph_return_reference | 916 | 930 | 1 for the exact `return: @` form |
| l2_graph_build.lm2 | fn lm_graph_build_typed_place | 938 | 971 | row-typed primitive declaration with a literal (lmx_graph_number_in) |
| l2_graph_build.lm2 | fn lm_graph_type_adjacent | 973 | 975 | 1 when right span starts where left span ends |
| l2_graph_build.lm2 | fn lm_graph_type_entry | 978 | 991 | builds the operand of a type operation, then the operation |
| l2_graph_build.lm2 | fn lm_graph_type_operation | 993 | 1000 | Lmx [mode, operand] for a type operation |
| l2_graph_build.lm2 | fn lm_graph_build_type_reference | 1003 | 1132 | builds an array or pointer type reference (dimensions, depth, int or char base) |
| l2_graph_build.lm2 | fn lm_graph_make_type | 1134 | 1155 | composes the `$type` recipe and normalizes it |
| l2_graph_build.lm2 | fn lm_graph_char_literals | 1162 | 1189 | char row admission of each literal element (diagnostic on range) |
| l2_graph_build.lm2 | fn lm_graph_build_typed_composition | 1191 | 1284 | [type] name [init] declarations: parses type text, array place or array literal |
| l2_graph_build.lm2 | fn lm_graph_build_node | 1286 | 1434 | dispatcher: P0 node to Lmx or cell (atom, Frame, Structure) |
| l2_graph_build.lm2 | fn lm_graph_block_item | 1438 | 1455 | 1 when a Frame is a named block (end or until trailer, data head) |
| l2_graph_build.lm2 | fn lm_graph_receiving_block | 1459 | 1482 | 1 when a declaration chain ends in a named block |
| l2_graph_build.lm2 | fn lm_graph_own_field | 1485 | 1501 | 1 when a built field of an until receiver is an own field |
| l2_graph_build.lm2 | fn lm_graph_build_fields | 1504 | 1564 | builds a Structure's fields (declarations or statements), until lowering |
| l2_graph_build.lm2 | fn lm_graph_data_head | 1569 | 1571 | 1 when head is not a language receiver |
| l2_graph_build.lm2 | fn lm_graph_build_field | 1576 | 1586 | builds one root field and stores it at its slot |
| l2_graph_build.lm2 | fn lm_graph_build_root | 1594 | 1641 | builds the root Lmx (L2 record wrap), then lmx_graph_construct and preflight |
| l2_graph_build.lm2 | fn lm_graph_build_file | 1646 | 1671 | entry: P0 parse of a file, diagnostics, root build, document destroyed |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_refuse | 51 | 54 | prints `l2trans error: SRC: WHY`, returns 1 |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_refuse_root | 57 | 60 | refusal at a root field (counted from 1) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_refuse_at | 63 | 66 | refusal at a statement of a machine function |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_refuse_word | 69 | 72 | refusal naming a word at a statement |
| l2_frontend_graph.lm2 | sub lm_compiler_graph_type | 77 | 84 | writes a type word without the `c.` door prefix |
| l2_frontend_graph.lm2 | sub lm_compiler_graph_formal_cname | 87 | 90 | writes C name l2_p<mi>_<j>_<name> |
| l2_frontend_graph.lm2 | sub lm_compiler_graph_place_cname | 93 | 96 | writes C name l2_q<k>_<name> |
| l2_frontend_graph.lm2 | sub lm_compiler_graph_indent | 99 | 106 | writes four spaces per level |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_scalar | 110 | 118 | 1 for int, char, size_t, unsigned, ulong (interned words) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_door_word | 121 | 127 | 1 for a `c.X` door word |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_identifier | 131 | 137 | 1 for a name starting with a letter or underscore, not a door |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_number | 141 | 145 | 1 for a scalar or door type word (name says number; it tests types) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_operator | 149 | 160 | 1 for comparison, arithmetic, or logical operator words |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_formal_type | 167 | 195 | C type prefix of formal j (`int:`, `@: int`, `@: T`, `T:`) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_formal | 199 | 207 | writes formal j: type prefix and C name |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_sig | 211 | 230 | writes `fn: name (formals) T`; result must be scalar or door type |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_place_at | 235 | 243 | index of a name in names[0..n) by address, or n |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_typed_word | 248 | 259 | type word of a typed ready cell (lmx_graph_scalar_typed_text) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_declaration | 268 | 325 | classifies a block field as declaration form 0 to 6 |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_count_tree | 328 | 347 | counts statements of a block and its if/else bodies |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_collect | 352 | 393 | collects own places; refuses door-typed places and duplicate names |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_door_collect | 410 | 430 | collects door-name heads in a value (c.sizeof excluded) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_door_role | 434 | 439 | role of a door head: 1 struct, 2 fnptr, 3 function, 0 none |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_import | 443 | 528 | fills door roles from the predef closure, then releases it |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_calls | 547 | 570 | 1 when an expression runs a call |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_reads | 574 | 597 | 1 when an expression reads a field through a path |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_before | 601 | 609 | 1 when value a must be kept before b |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_count_nodes | 612 | 622 | counts Lmx nodes of a value (room for kept values) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_own_type | 628 | 699 | C type of a kept value (formal, place, cast, callee, operator) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_hold | 705 | 723 | writes a kept value as local `T: l2_t<k> (value)`; refused in a logical right operand |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_keep | 729 | 794 | walks an expression, keeping values read before a later call |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_name | 799 | 809 | writes the C name of a formal or own place |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_reference | 812 | 827 | 1 when a word is a reference (formal `@`, or place with pointer flag) |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_callee | 832 | 845 | 1 door function, 2 module function with matching actuals, 3 arity mismatch, 0 none |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_number_out | 849 | no end: 857 | writes a typed number as its C99 spelling |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_typed_out | 862 | 874 | writes a typed ready cell as `name: literal` |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_expr | 883 | 1005 | writes an expression: names, numbers, casts, calls, operators, paths |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_block | 1010 | 1174 | writes a function body: declarations, return, if/else, `:=`, calls |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_door | 1180 | 1209 | writes the predef: and include: lines of the root |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_function | 1213 | 1267 | writes one machine function: signature, own places, body, end |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_module | 1273 | 1401 | checks root functions and exports; writes the module |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_translate | 1407 | 1456 | calls lm_graph_build_file (1423); writes module to out.tmp, then renames |
| l2_frontend_graph.lm2 | fn lm_compiler_graph_main | 1462 | 1507 | argument check for --graph (machine names, l2_ prefix, duplicates) |

Accessors `lm_graph_p0_*` (lines 39-77, all in `l2_graph_build.lm2`): no caller in `selfbuild/src` outside that file (grep for the ten names and for `lm_graph_active`, `lm_graph_next_active`, `lm_graph_count_active`, `lm_graph_int_literal`, `lm_graph_first_atom`: only the file's own lines and comments). The `lm_graph_p0_*` names in `l2_graph_tool.lm2` are other functions of that tool.

## (2) ENTRY

Entry functions (take the P0 tree, produce graph records):

| entry | file:line | takes | produces | P0 call inside |
|---|---|---|---|---|
| lm_graph_build_file | l2_graph_build.lm2:1646 | path | root Lmx in out | `c.lm_p0_parse_file` at 1658 (p0_parser.lm2:7707); calls lm_graph_build_root at 1668 |
| lm_graph_build_root | l2_graph_build.lm2:1594 | LmP0Document doc | root Lmx in out | `c.lm_p0_document_root(doc)` at 1597 (p0_parser.lm2:7797) |
| lm_graph_build_node | l2_graph_build.lm2:1286 | LmP0Node nd | one Lmx or cell in out | none (dispatch on nd kind at 1304, 1336, 1430) |
| lm_graph_build_indexed | l2_graph_build.lm2:627 | selector text | expression in out | `c.lm_p0_parse_bytes` at 634 (p0_parser.lm2:7532) |
| lm_graph_build_typed_composition | l2_graph_build.lm2:1191 | Frame head text `[...]` or `@...` | type reference, then array place | `c.lm_p0_parse_bytes` at 1199 |

Read of each LmP0 record kind by the builder (`l2_graph_build.lm2`). Declarations: `l1src/p0.h.lm1` (the record structs are not under `selfbuild/src`; predef at `l2_graph_build.lm2:19`).

| LmP0 kind | declared in p0.h.lm1 | read by function | read at (line) |
|---|---|---|---|
| Document | 147-158 | lm_graph_build_file; lm_graph_build_root; lm_graph_build_indexed; lm_graph_build_typed_composition | 1658 (parse out), 1660 (diagnostic), 1663 and 1669 (destroy); 1597 (root); 628, 634, 635, 645; 1198, 1199, 1202, 1205 |
| Node | 124-129 | lm_graph_p0_value; lm_graph_active; lm_graph_build_atom_is; lm_graph_build_occurrence; lm_graph_build_expression; lm_graph_build_typed_composition; lm_graph_build_node; lm_graph_build_root; lm_graph_type_adjacent | field value 40; kind 83, 242, 294, 355, 375, 1060, 1171, 1214, 1304, 1336, 1430, 1443, 1604; flags 85, 269, 275, 281, 288, 306, 329, 365, 380, 405, 1024, 1033, 1091, 1231, 1246, 1301; span 974 |
| NodeAs | 118-122 | lm_graph_p0_atom; lm_graph_p0_frame; lm_graph_p0_structure (no other read) | 52 (as-atom), 56 (as-frame), 60 (as-structure) |
| Structure | 98-103 | lm_graph_p0_first; lm_graph_p0_structure; lm_graph_build_post; lm_graph_build_return; lm_graph_frame_admitted; lm_graph_build_node | first_field 48; 431 (trailer body); 459 (trailer body); 898 and 900 (trailer body); 1432 (source trailer) |
| Field | 131-134 | lm_graph_p0_value (value 40); lm_graph_p0_next (next 44); lm_graph_p0_first (48); cursors in lm_graph_next_active 90-95 and lm_graph_count_active 97-108 | 40, 44, 48 |
| Frame | 111-116 | lm_graph_p0_frame; lm_graph_p0_head; lm_graph_p0_body; lm_graph_build_node; lm_graph_build_place; lm_graph_frame_admitted; lm_graph_block_item; lm_graph_build_typed_composition | as-frame 56; head 64; body 68; flags 758, 765, 884, 890, 921, 1195, 1338, 1343, 1424, 1446; trailer 895, 923, 1195, 1365, 1373, 1390, 1428, 1429 |
| Trailer | 105-109 | lm_graph_until_tail; lm_graph_return_tail; lm_graph_build_return; lm_graph_build_post; lm_graph_frame_admitted; lm_graph_return_reference; lm_graph_block_item | spelling 425, 451, 896, 924, 1454; body 431, 459, 898, 900; flags: not read |
| Text | 79-82 | lm_graph_p0_data (data 72); lm_graph_p0_length (length 76); lm_graph_p0_atom and lm_graph_p0_head return it; trailer spelling data/length | 72, 76; spelling 427, 453, 896, 924, 1454 |
| Span | 84-89 | lm_graph_type_adjacent (offset, length); diagnostic lines in lm_graph_build_node | 974 (offset, length); 1175, 1302, 1307, 1316, 1339 (line, column) |
| Diagnostic | 91-96 | lm_graph_build_file | 1648 (declared), 1660 (read via lm_p0_document_diagnostic), 1661 (test), 1662 (line, column, message); code: not read |

The frontend (`l2_frontend_graph.lm2`) reads no LmP0 node or field: its header says "No P0 tree is read after the construction" (lines 7-8). It creates LmP0Text values for the predef import at 476 and 496 (writes, not reads).

Callers of the entry points (in `selfbuild/src`):

| caller | file:line | call |
|---|---|---|
| lm_compiler_graph_translate | l2_frontend_graph.lm2:1423 | `c.lm_graph_build_file(g, src, @ root)` (C door; predef `l2_graph_build.h.lm1` at line 39) |
| lm_graph_build_sources | l2_graph_tool.lm2:2757 | `lm_graph_build_file(g, paths, out)` when no `;` in paths (sub-function starts 2735) |
| lm_graph_build_sources | l2_graph_tool.lm2:2841 | `lm_graph_build_root(g, doc, level2, out)` after `lm_p0_parse_bytes` (2827) |
| lm_graph_check_parts_build | l2_graph_tool.lm2:4535 | `lm_graph_build_root(g, doc, level2, @ root)` (sub starts 4516) |

Comment-only mentions (not calls): l2_graph_tool.lm2:4437, 4439, 4512; lmx_graph.lm2:1538; lmx_graph_run.lm2:11537; p0_parser.lm2:8330.

## (3) NAME RESOLUTION AND SEMANTICS

One row per site or contiguous check. Helper definitions outside scope are cited in the notes at the end.

| file:line | what it does |
|---|---|
| l2_graph_build.lm2:80-88 | field admission: DISABLED kind or INACTIVE/MIX flag means not a field |
| l2_graph_build.lm2:90-108 | cursor and count over active fields only |
| l2_graph_build.lm2:126-127 | int literal type rule: value must fit INT_MAX, else not an int literal |
| l2_graph_build.lm2:148 | Lmx child is parented unless lmx_types_reference_parts says it is a type reference |
| l2_graph_build.lm2:176-177 | unnamed single-field group unwrapped before the independent test |
| l2_graph_build.lm2:181-182 | declaration receiver 3 (lmx_graph_declaration_receiver) recurses into detach |
| l2_graph_build.lm2:184 | head not return, not copy, not a language receiver (lmx_graph_language_receiver) |
| l2_graph_build.lm2:187 | lmx_graph_declaration_parts decides whether the child is a declared place |
| l2_graph_build.lm2:189-190 | child that is not a declared place gets parent 0 |
| l2_graph_build.lm2:200-216 | operator precedence by reserved-word identity (state\w_deref 8 down to state\w_or 1) |
| l2_graph_build.lm2:272-296 | occurrence shape: atoms `[`, digits, `]`, name, no separator between |
| l2_graph_build.lm2:297-304 | occurrence label, ordinal and field as canonical words (lmx_graph_word, lmx_graph_word_of) |
| l2_graph_build.lm2:322-323 | interns the index brackets `[` and `]` |
| l2_graph_build.lm2:333, 358 | atom spelling interned to compare with operator words |
| l2_graph_build.lm2:335-337 | prefix operators plus, minus, deref, at, not by word identity; boundary before them is 2 |
| l2_graph_build.lm2:362-367 | attached index `[`: stops when precedence 8 is below least; separator after it is 2 |
| l2_graph_build.lm2:378-380 | index close must intern to `]`, else 2 |
| l2_graph_build.lm2:383 | index node operator word `[]` |
| l2_graph_build.lm2:389-400 | `\` (state\w_deref) at precedence 8 or above starts an occurrence |
| l2_graph_build.lm2:402-406 | binary operator precedence by word; power below least ends the operand; separator after operator is 2 |
| l2_graph_build.lm2:412-415 | binary operator Lmx [left, operator word, right] |
| l2_graph_build.lm2:427 | until: trailer spelling interned equals state\w_until |
| l2_graph_build.lm2:440 | until loop Lmx named `until` (lmx_graph_name) |
| l2_graph_build.lm2:453 | return: trailer spelling interned equals state\w_return |
| l2_graph_build.lm2:462-467 | bare return word state\w_return when body has no active field; else sequence with that head |
| l2_graph_build.lm2:473 | terminal return is placed only when the trailer is return |
| l2_graph_build.lm2:483-486 | callable body: last active field is a STRUCTURE |
| l2_graph_build.lm2:490-494 | callable with only a terminal return gets an anonymous Structure holding it |
| l2_graph_build.lm2:519-520 | callable: head state\w_fn or state\w_sub; body part needs 4 active fields (fn) or 3 (sub) |
| l2_graph_build.lm2:533-537 | declaration head int or at: first argument is the declared name |
| l2_graph_build.lm2:544-545 | head `cast`: first operand is a type description (here := 1) |
| l2_graph_build.lm2:546-549 | callable body absorbs the terminal return when the last field is a Structure |
| l2_graph_build.lm2:556-558 | callable with terminal return and no absorbed body gets a return body |
| l2_graph_build.lm2:563-564 | result named by head (lmx_graph_name_address); nonzero answer is status 1 |
| l2_graph_build.lm2:571-572 | head `independent` runs lm_graph_build_detach on the result |
| l2_graph_build.lm2:576-577 | until trailer: lm_graph_build_post wraps the result |
| l2_graph_build.lm2:591-594 | application Lmx [head, `()`, actuals] |
| l2_graph_build.lm2:596-597 | until trailer wraps the application |
| l2_graph_build.lm2:609 | selector beginning with a backquote or `[` has no attached index base |
| l2_graph_build.lm2:612-615 | `[` not preceded by a backslash makes a selector indexed |
| l2_graph_build.lm2:634-641 | index selector text parsed by P0 (634); must be one STRUCTURE (636) |
| l2_graph_build.lm2:639-640 | leftover fields after the index expression: status 2 |
| l2_graph_build.lm2:657-658 | selector with path, index or backquote goes to lm_graph_build_indexed |
| l2_graph_build.lm2:659-660 | empty selector: status 2 |
| l2_graph_build.lm2:661-663 | name word by canonical address (lm_graph_name_bytes); null is status 1 |
| l2_graph_build.lm2:673-674 | path text needs at least 3 bytes, no leading backquote or backslash, no trailing backslash |
| l2_graph_build.lm2:676-679 | a backslash marks a path |
| l2_graph_build.lm2:677-678 | doubled backslash: not a path |
| l2_graph_build.lm2:707-708 | assignment left side: lm_graph_build_selector |
| l2_graph_build.lm2:710-712 | assignment right side: lm_graph_build_sequence of the body |
| l2_graph_build.lm2:714-718 | operand collapse: single field of kind 2, 4, 5 or 6, or unnamed kind 1, becomes the operand |
| l2_graph_build.lm2:720-721 | unnamed kind 4 group whose first word is state\w_assign keeps the right side as operand |
| l2_graph_build.lm2:725 | assignment Lmx [`:=`, left, operand] |
| l2_graph_build.lm2:748 | place head must be state\w_int or state\w_at |
| l2_graph_build.lm2:752 | place: one or two active fields, first is an atom |
| l2_graph_build.lm2:755-756 | place name that is an int literal is not a place (0) |
| l2_graph_build.lm2:757-764 | `@:` with colon and one field: reference cell (kind 6) named at its cell |
| l2_graph_build.lm2:765-766 | `@` without colon, or with other than two fields, is not a place |
| l2_graph_build.lm2:768-773 | `@: name 0`: null candidate reference cell, named |
| l2_graph_build.lm2:774-779 | `@: name int`: second atom must be state\w_int; required int reference (kind 5), named |
| l2_graph_build.lm2:781-788 | `int: name`: uninitialized int cell, named (786) |
| l2_graph_build.lm2:790-795 | `int: name literal`: int cell holding the literal, named (793) |
| l2_graph_build.lm2:808-832 | name decoding: quoted exact name interned as is or with doubled backquotes decoded; unquoted interned as written |
| l2_graph_build.lm2:839 | canonical word of a P0 text (name bytes) |
| l2_graph_build.lm2:845-850 | first active field of a Frame body must be an atom: the name position |
| l2_graph_build.lm2:876-877 | interns `end` and `()` for the admission rules |
| l2_graph_build.lm2:882-883 | Frame headed by `node` (reserved word) is refused |
| l2_graph_build.lm2:884-885 | Frame with ASSIGN flag is admitted |
| l2_graph_build.lm2:886-888 | Frame whose head spells `end` or `until` is refused (not attached to a Frame) |
| l2_graph_build.lm2:890-893 | colon Frame whose first atom is `node`: refused when head is int, at, fn, sub, fm or `()` |
| l2_graph_build.lm2:895-899 | end trailer: body holds exactly one active field (898) |
| l2_graph_build.lm2:900-902 | end target must be an atom (901) |
| l2_graph_build.lm2:903-905 | fn, sub or fm: end target equals head or the first name |
| l2_graph_build.lm2:906-907 | `()` launch Frame: end target equals the first name |
| l2_graph_build.lm2:908 | other heads: end target equals head |
| l2_graph_build.lm2:921 | return reference: head return, colon flag, body present |
| l2_graph_build.lm2:923-925 | return reference: trailer must be end (924) |
| l2_graph_build.lm2:926-929 | return reference: one active field that is the atom `@` (lm_graph_build_atom_is 64) |
| l2_graph_build.lm2:949 | typed place: head not int or at and lmx_graph_primitive_receiver(head) is not 0 |
| l2_graph_build.lm2:951-956 | typed place: exactly two fields, both atoms |
| l2_graph_build.lm2:958-959 | typed place: name must not be an int literal |
| l2_graph_build.lm2:961-967 | lmx_graph_number_in: status 1 refused (2); status 2 not a declaration (0) |
| l2_graph_build.lm2:968-970 | typed place named at its cell (lmx_graph_name_address) |
| l2_graph_build.lm2:973-975 | type adjacency: right span offset equals left offset plus left length |
| l2_graph_build.lm2:978-990 | type entry: operand built with least 1, then type operation |
| l2_graph_build.lm2:995 | type operation Lmx [mode int, operand] |
| l2_graph_build.lm2:1009-1011 | type reference: no fields gives 0 |
| l2_graph_build.lm2:1021 | base starts as LMX_TYPE_NONE |
| l2_graph_build.lm2:1024-1033 | square dimension: SQUARE flag and adjacency of the operand |
| l2_graph_build.lm2:1045-1046 | non-adjacent node ends the dimension loop |
| l2_graph_build.lm2:1048-1049 | empty dimension is int -1 (unsized) |
| l2_graph_build.lm2:1054 | dimension operand: lm_graph_type_entry |
| l2_graph_build.lm2:1069-1072 | base word `int` (no field after it) gives LMX_TYPE_INT |
| l2_graph_build.lm2:1076-1079 | base word `char` (no field after it) gives LMX_TYPE_CHAR |
| l2_graph_build.lm2:1065-1066 | count of `@` bytes is the pointer depth |
| l2_graph_build.lm2:1081-1082 | depth must equal the word width, else the loop ends |
| l2_graph_build.lm2:1091-1111 | nested composite operand (SQUARE clear); depth operation for depth above 1 |
| l2_graph_build.lm2:1119-1121 | no dimensions and base INT: lmx_types_reference(base) |
| l2_graph_build.lm2:1124-1125 | other composed types go to lm_graph_make_type |
| l2_graph_build.lm2:1130 | rejected = status of the operand construction |
| l2_graph_build.lm2:1137-1138 | recipe named `$type` (name address) |
| l2_graph_build.lm2:1146-1152 | lmx_graph_normalize_array_type: status 5 keeps the recipe; status 4 is 2 |
| l2_graph_build.lm2:1166 | char row name interned |
| l2_graph_build.lm2:1173-1178 | char literal element admitted by lmx_graph_number_in with `char`; status 1 is a range refusal |
| l2_graph_build.lm2:1182-1183 | nested literal group checked recursively |
| l2_graph_build.lm2:1195-1197 | typed composition admitted only for head beginning `[` or `@`, with colon flag, no trailer |
| l2_graph_build.lm2:1199-1201 | type head text parsed by P0; failure is 2 |
| l2_graph_build.lm2:1204 | type reference built from the parsed root |
| l2_graph_build.lm2:1209-1221 | name atom, then one initializer group |
| l2_graph_build.lm2:1230-1232 | char base (lmx_types_reference_details): item must be a square group |
| l2_graph_build.lm2:1234-1235 | char literals checked; refusal is 2 |
| l2_graph_build.lm2:1238-1239 | `@` head with an initializer: 0 |
| l2_graph_build.lm2:1241-1242 | more than one trailing field: 2 |
| l2_graph_build.lm2:1246-1247 | initializer must be a square group, else 2 |
| l2_graph_build.lm2:1249-1251 | initializer built by lm_graph_build_node |
| l2_graph_build.lm2:1254-1256 | array type form 2 (lmx_graph_type_form) needs a name, else 2 |
| l2_graph_build.lm2:1260 | array place Lmx named `$array-place` |
| l2_graph_build.lm2:1270 | no initializer: lmx_types_uninit_composed |
| l2_graph_build.lm2:1272-1277 | initializer: lmx_graph_array_literal (negative gives 0, positive is a refusal) |
| l2_graph_build.lm2:1280-1281 | result named by the declared name |
| l2_graph_build.lm2:1301-1303 | slice separator: diagnostic and 2 |
| l2_graph_build.lm2:1306-1308 | `?` atom: diagnostic and 2 |
| l2_graph_build.lm2:1315-1317 | bare `:=` atom: diagnostic and 2 |
| l2_graph_build.lm2:1318-1319 | decimal int literal: lmx_graph_int |
| l2_graph_build.lm2:1324-1331 | other number: lmx_graph_number (status 1 int; 3 refused as 2; 0 word of the name) |
| l2_graph_build.lm2:1338-1340 | operand-depth flag: diagnostic and 2 |
| l2_graph_build.lm2:1341-1342 | Frame refused by lm_graph_frame_admitted gives 2 |
| l2_graph_build.lm2:1343-1344 | ASSIGN flag: lm_graph_build_assignment |
| l2_graph_build.lm2:1346-1350 | not described: typed composition tried first |
| l2_graph_build.lm2:1352-1356 | head text `sys\descriptor` (14 bytes): type reference from the body |
| l2_graph_build.lm2:1360-1366 | path, index or backquote head: selector; non-word result becomes an application |
| l2_graph_build.lm2:1367-1369 | head name word 0: status 1 |
| l2_graph_build.lm2:1373-1385 | not described and no until: typed place (1374), then lm_graph_build_place (1381) |
| l2_graph_build.lm2:1389-1398 | named block: fields, name by head (1393), independent detach (1395) |
| l2_graph_build.lm2:1400-1405 | head int with one literal field: lmx_graph_int |
| l2_graph_build.lm2:1412-1420 | `return: @` (lm_graph_return_reference): marker Lmx named by head |
| l2_graph_build.lm2:1424-1428 | prefix operator heads without colon: operator Lmx via lm_graph_build_sequence with lead word |
| l2_graph_build.lm2:1429 | other Frame heads: lm_graph_build_sequence with head |
| l2_graph_build.lm2:1430-1432 | STRUCTURE node: sequence with its trailer |
| l2_graph_build.lm2:1433 | other node kinds: 2 |
| l2_graph_build.lm2:1443-1454 | block item: FRAME kind, not ASSIGN, has a trailer (1446); head data or not a language receiver (1448-1449); until (1452) or end (1454) trailer |
| l2_graph_build.lm2:1466-1467 | receiving block: nested declaration receiver equals 3 |
| l2_graph_build.lm2:1469-1470 | receiving block: body holds one active field |
| l2_graph_build.lm2:1489-1490 | own field: lmx_graph_receiving_view on the built field |
| l2_graph_build.lm2:1492-1497 | own field kinds: 3 own; 1, 5, 6, 8, 9 own when slot named; 0 own when leaf named |
| l2_graph_build.lm2:1498-1499 | own field kind 4: receiving block test |
| l2_graph_build.lm2:1521-1526 | declarations: lm_graph_build_field; statements: lm_graph_build_node then put_in |
| l2_graph_build.lm2:1532-1559 | until trailer: own fields counted (1538-1542), outer Lmx (1544), loop put (1557-1559) |
| l2_graph_build.lm2:1570 | data head: lmx_graph_language_receiver(head) equals 0 |
| l2_graph_build.lm2:1581-1585 | root field built by lm_graph_build_node and put at its slot |
| l2_graph_build.lm2:1604-1605 | root node must be a STRUCTURE, else 2 |
| l2_graph_build.lm2:1609-1616 | plain file: root with active field count; level2: root with one field (1614) |
| l2_graph_build.lm2:1617-1621 | level2 record built by lm_graph_build_fields, named state\w_l2 (1620), put in slot 0 |
| l2_graph_build.lm2:1634-1638 | lmx_graph_construct (1634); when it returns 0, lmx_graph_preflight (1636) |
| l2_graph_build.lm2:1655-1656 | path ending `.lm2` sets level2 (wrap in the L2 record) |
| l2_graph_build.lm2:1658-1667 | parse failure: diagnostic printed (1660-1662) or cannot-read message (1665); result 2 |
| l2_frontend_graph.lm2:77-84 | sub type: writes a type word, dropping the `c.` prefix (78-79) |
| l2_frontend_graph.lm2:110-118 | scalar test by interned words int, char, size_t (113), unsigned, ulong (115) |
| l2_frontend_graph.lm2:121-127 | door word test: `c.` then a non-empty name (124) |
| l2_frontend_graph.lm2:131-137 | identifier test: door word excluded (132); first byte letter or underscore (134) |
| l2_frontend_graph.lm2:141-145 | type word test: scalar or door word (142) |
| l2_frontend_graph.lm2:149-160 | operator test: comparisons (153), arithmetic (155), and or (157) |
| l2_frontend_graph.lm2:167-195 | formal C type: kind 3 `int:` (175-177); kind 8 `@: int` (178-180); kind 4 `@` with word type (185-189); scalar or door head with one field `T:` (190-193) |
| l2_frontend_graph.lm2:199-207 | formal: lmx_graph_formal_name (200), its type (203), C name (205) |
| l2_frontend_graph.lm2:211-230 | signature: result word must be scalar or door type (217-218, else 2) |
| l2_frontend_graph.lm2:235-243 | place index by address (238-239), else n |
| l2_frontend_graph.lm2:248-259 | typed word: lmx_graph_scalar_typed_text (253); scalar test (255) |
| l2_frontend_graph.lm2:280-283 | declaration: kind 8 with slot name gives form 4, type int |
| l2_frontend_graph.lm2:284-289 | declaration: kind 3 gives form 1; kind 1 with slot name gives form 2 |
| l2_frontend_graph.lm2:292-294 | declaration: typed ready cell with slot name gives form 2 (typed word) |
| l2_frontend_graph.lm2:295-296 | declaration: other kinds except Frame give 0 |
| l2_frontend_graph.lm2:300-301 | declaration: head 0 gives 0 |
| l2_frontend_graph.lm2:303-306 | door head: role must be 1 (struct) or 2 (fnptr) (305) |
| l2_frontend_graph.lm2:308-313 | door head with 1 or 2 actuals and identifier first actual: form 5; else form 6 |
| l2_frontend_graph.lm2:314-315 | declaration: no actuals, or first actual not a word: 0 |
| l2_frontend_graph.lm2:316-319 | declaration: `@` head with 2 or 3 actuals and word type: form 4 |
| l2_frontend_graph.lm2:320-323 | declaration: scalar head with at most 2 actuals: form 3 |
| l2_frontend_graph.lm2:338-342 | count_tree: if and else bodies counted (room for own places) |
| l2_frontend_graph.lm2:365-368 | collect: form 5 refused (place of a C door type) |
| l2_frontend_graph.lm2:369-372 | collect: form 6 refused (door type at a statement head) |
| l2_frontend_graph.lm2:374-377 | collect: name already a formal or a place: refused as declared twice |
| l2_frontend_graph.lm2:378-381 | collect: name, type and pointer flag stored in the place tables |
| l2_frontend_graph.lm2:384-388 | collect: recursion into if and else bodies |
| l2_frontend_graph.lm2:417-422 | door_collect: door head except c.sizeof (417); each spelling once (418); room (419-420) |
| l2_frontend_graph.lm2:435-438 | door_role: index of head among heads gives its role |
| l2_frontend_graph.lm2:455-456 | import: missing state gives 1 |
| l2_frontend_graph.lm2:460-461 | import: predef words of the root counted for room |
| l2_frontend_graph.lm2:476-478 | import: predef word to LmP0Text (476); non-word refused (478) |
| l2_frontend_graph.lm2:484-486 | import: lm_compiler_pd_push of each predef text |
| l2_frontend_graph.lm2:494-504 | import: door head without `c.` (502-503) gets role 0 (504) |
| l2_frontend_graph.lm2:505-513 | import: role 3 from lm_compiler_predef_has_function; 1 from has_type; 2 from has_fnptr |
| l2_frontend_graph.lm2:519-520 | import: lm_compiler_pd_free and lm_compiler_snap_free (released after the import) |
| l2_frontend_graph.lm2:555-558 | calls: cast operand decides |
| l2_frontend_graph.lm2:560-561 | calls: c.sizeof is the C operator, not a call |
| l2_frontend_graph.lm2:562-563 | calls: head or application parts give a call |
| l2_frontend_graph.lm2:583-586 | reads: cast operand |
| l2_frontend_graph.lm2:587-590 | reads: path [owner, \, field] with state\w_deref (588) |
| l2_frontend_graph.lm2:602-608 | before: both values stable gives 0; a call in either gives 1 (606-607) |
| l2_frontend_graph.lm2:643-645 | own_type: formal of the function gives its formal type |
| l2_frontend_graph.lm2:646-656 | own_type: place by place_at (646); pointer flag gives `@: T`, else `T:` |
| l2_frontend_graph.lm2:662-680 | own_type: cast with one type word (669-672) or `@` reference type (673-680) |
| l2_frontend_graph.lm2:681-687 | own_type: callee 2 (682) and the module function's return word (684-685) |
| l2_frontend_graph.lm2:688-691 | own_type: one-field value gives its field's type; operation needs arity 3 (690) |
| l2_frontend_graph.lm2:693-697 | own_type: comparison or logical gives int; arithmetic gives the left operand's type |
| l2_frontend_graph.lm2:707-708 | hold: value in the right operand of && or refused |
| l2_frontend_graph.lm2:709-716 | hold: C type from formal_type or own_type; no type refused (716) |
| l2_frontend_graph.lm2:717-720 | hold: writes `T: l2_t<k> (value)` and records kept[k] |
| l2_frontend_graph.lm2:741-744 | keep: no state gives 1; non-Frame gives 0 |
| l2_frontend_graph.lm2:747-748 | keep: expression-head application refused |
| l2_frontend_graph.lm2:750-753 | keep: cast keeps its operand |
| l2_frontend_graph.lm2:755-757 | keep: callee must be 1 or 2 |
| l2_frontend_graph.lm2:758-759 | keep: module callee's formal types from method data |
| l2_frontend_graph.lm2:766-771 | keep: actual i held when a later actual j must go first (lm_graph_before) |
| l2_frontend_graph.lm2:778-781 | keep: unary keeps its field; operation needs arity 3 with word operator |
| l2_frontend_graph.lm2:784-785 | keep: deref (path) does not hold its left operand |
| l2_frontend_graph.lm2:786-787 | keep: right operand of and or or read with cond 1 |
| l2_frontend_graph.lm2:788-792 | keep: left operand held when before the right operand |
| l2_frontend_graph.lm2:800-807 | name: formal (800-802) or own place (804-806) gives its C name; else 0 |
| l2_frontend_graph.lm2:817-822 | reference: formal of kind 8 (818-819) or kind 4 with `@` (820-821) |
| l2_frontend_graph.lm2:823-825 | reference: own place with pointer flag |
| l2_frontend_graph.lm2:832-838 | callee: door head gives 1 (837-838) |
| l2_frontend_graph.lm2:839-841 | callee: module function by lmx_graph_space_find (839); method test (840) |
| l2_frontend_graph.lm2:842-844 | callee: actual count differs from formal count gives 3; else 2 |
| l2_frontend_graph.lm2:853-855 | number_out: typed number as lmx_graph_scalar_text (853) |
| l2_frontend_graph.lm2:867-871 | typed_out: lmx_graph_scalar_typed_text (867); literal written (871) |
| l2_frontend_graph.lm2:899-904 | expr: value already kept is read from its local l2_t<k> |
| l2_frontend_graph.lm2:906-910 | expr: int kind via lmx_graph_value_int (907-908) |
| l2_frontend_graph.lm2:912-921 | expr: word needs spelling (913-914); formal or place by name (915); door, number or string as written (918-920); else refused (921) |
| l2_frontend_graph.lm2:923-924 | expr: typed number as scalar text (923) |
| l2_frontend_graph.lm2:928-930 | expr: expression-head application refused |
| l2_frontend_graph.lm2:933-951 | expr: cast form: one type (935-936); scalar or door type word (939-941); `@` reference type (942-946); other refused (943) |
| l2_frontend_graph.lm2:952-956 | expr: callee 3 refused as arity (953-954); callee 0 refused as no module or door function (955-956) |
| l2_frontend_graph.lm2:957-967 | expr: call written as name and actuals |
| l2_frontend_graph.lm2:974-975 | expr: binary operation needs arity 3 and a word operator |
| l2_frontend_graph.lm2:977-990 | expr: path: field must be a word (979-980); owner must be a reference (981-983); written as owner, backslash, field (988-989) |
| l2_frontend_graph.lm2:991-992 | expr: operator must be in the list |
| l2_frontend_graph.lm2:1029-1035 | block: declaration forms 1 and 4 with kind 8 are skipped |
| l2_frontend_graph.lm2:1036-1051 | block: form 2 typed cell (1038-1042); int place with value (1044-1045) |
| l2_frontend_graph.lm2:1052-1066 | block: forms 3 and 4 with value (1055): keep, then expression (1062) |
| l2_frontend_graph.lm2:1067-1068 | block: non-Frame statement refused |
| l2_frontend_graph.lm2:1071-1072 | block: expression-head application refused |
| l2_frontend_graph.lm2:1073-1082 | block: return with one field (1073) |
| l2_frontend_graph.lm2:1083-1097 | block: if with two fields and a Frame second field (1083) |
| l2_frontend_graph.lm2:1098-1107 | block: else directly after if (1098) |
| l2_frontend_graph.lm2:1114-1133 | block: `:=` to a formal or place (1120-1122) |
| l2_frontend_graph.lm2:1134-1153 | block: `:=` to a path (1134-1137) |
| l2_frontend_graph.lm2:1155 | block: `:=` whose left side is not formal, place or path: refused |
| l2_frontend_graph.lm2:1160-1161 | block: colon form naming a formal or place: refused |
| l2_frontend_graph.lm2:1162-1170 | block: call statement when callee is not 0 |
| l2_frontend_graph.lm2:1171 | block: any other statement refused |
| l2_frontend_graph.lm2:1187-1197 | door: root statements with head predef or include; non-word refused (1192-1193) |
| l2_frontend_graph.lm2:1226-1231 | function: own place count, argument and body presence (1228) |
| l2_frontend_graph.lm2:1237-1241 | function: collect (1237); signature (1240) |
| l2_frontend_graph.lm2:1245-1254 | function: own place declared with its type and C name |
| l2_frontend_graph.lm2:1304-1305 | module: root field that is not a Frame refused |
| l2_frontend_graph.lm2:1306-1313 | module: fn head: declared name (1308), space_find (1311), written, method, parent and result checks (1312-1313) |
| l2_frontend_graph.lm2:1314-1315 | module: fn C name must not begin l2_ |
| l2_frontend_graph.lm2:1320-1321 | module: root head other than predef or include refused (sub included) |
| l2_frontend_graph.lm2:1327-1340 | module: each --machine export must name a function with a body |
| l2_frontend_graph.lm2:1343-1347 | module: room of door names from function code (1345) |
| l2_frontend_graph.lm2:1352-1358 | module: door names collected (1354) |
| l2_frontend_graph.lm2:1359-1360 | module: C door import (lm_compiler_graph_import) |
| l2_frontend_graph.lm2:1362-1368 | module: base name of src after the last slash or backslash |
| l2_frontend_graph.lm2:1371-1372 | module: predef and include words written |
| l2_frontend_graph.lm2:1377-1383 | module: signature refusals (1379, 1382) |
| l2_frontend_graph.lm2:1390-1394 | module: each function written with its places numbered from k0 |
| l2_frontend_graph.lm2:1418-1422 | translate: arena and graph open |
| l2_frontend_graph.lm2:1423-1426 | translate: builder call (1423); builder failure refused (1424-1426) |
| l2_frontend_graph.lm2:1428 | translate: root replaced by its file code (lmx_graph_file_code) |
| l2_frontend_graph.lm2:1429-1432 | translate: traversal namespace opened (1429); failure refused (1431) |
| l2_frontend_graph.lm2:1449-1453 | translate: old out removed (1449); module published by rename (1450) |
| l2_frontend_graph.lm2:1468-1473 | main: first word --graph (1468); second word --library (1471) |
| l2_frontend_graph.lm2:1479-1486 | main: --machine names collected (1479-1483); at least one required (1484) |
| l2_frontend_graph.lm2:1490-1492 | main: source beginning with -- refused |
| l2_frontend_graph.lm2:1494-1496 | main: machine name beginning l2_ refused |
| l2_frontend_graph.lm2:1499-1501 | main: duplicate --machine name refused |
| convert.lm2:1-126 | `table:` primitive.convert: 120 rows (from, to, forbidden flag, kind, receiver, impl). Not read by either builder file (no `convert` token in l2_graph_build.lm2; l2_frontend_graph.lm2:539 is English text). Consumers outside scope: see note 3 |

## (4) SPANS AND DIAGNOSTICS

| field | builder read (l2_graph_build.lm2) | builder write | frontend (l2_frontend_graph.lm2) |
|---|---|---|---|
| span.line | 1175, 1302, 1307, 1316, 1339 (`nd\span\line`, fprintf arguments) | not found | not found (no span token in the file) |
| span.column | 1175, 1302, 1307, 1316, 1339 (`nd\span\column`) | not found | not found |
| span.offset | 974 (`right\span\offset`, `left\span\offset`) | not found | not found |
| span.length | 974 (`left\span\length`) | not found | not found |
| diag.code | not found | not found | not found |
| diag.line | 1662 (`diag\line`, fprintf argument) | not found | not found |
| diag.column | 1662 (`diag\column`) | not found | not found |
| diag.message | 1662 (`(char@) (diag\message)`) | not found | not found |

Messages the builder prints: 1175 `graph: LINE:COL: the literal is out of the range of the char row`; 1302 `slice requires its expression projection`; 1307 `conditional expression requires its Expression projection`; 1316 `bare := requires its Expression projection`; 1339 `operand depth requires its expression projection` (all `graph: LINE:COL: ...`); 1662 `graph: PATH:LINE:COL: MESSAGE` (from the LmP0Diagnostic); 1665 `graph: PATH: cannot read or parse`. Its only other refusals are answers (return 0, 1 or 2), without text.

Frontend messages: 57 lines call `lm_compiler_graph_refuse*` or `c.fprintf(c.stderr`. Their text carries the source name, function name and statement counter (`at`), and CLI/module text; none carries a span or an LmP0Diagnostic field. Printer functions: 52, 58, 64, 70. Other message sites include 366, 370, 375, 1337, 1379, 1382, 1425, 1431, 1469-1500.

Outside scope, for reference: `l2_graph_tool.lm2:2833-2836` reads diag line, column and message in `lm_graph_build_sources`; `l2_graph_tool.lm2:2991, 3233, 4059, 4158, 4167` read `diag\code`.

## Notes

1. Stage-2 wording. `work_plan.md:481` says the builder "checks only grammar and resolves no names"; `l2_graph_build.lm2:8-9` says "the builder resolves no names". Facts in the file: no call named resolve or lookup (grep: only the header comment at line 9). The builder does more than grammar: frame admission (lm_graph_frame_admitted, 867-909, refusals at 882-908); reserved-word and receiver queries (state\w_* compares; lmx_graph_declaration_receiver at 181 and 1466; lmx_graph_language_receiver at 184 and 1570; lmx_graph_primitive_receiver at 949); type computation (1119-1125, 1137-1152); range refusals (961-967, 1173-1178, 1324-1328); name binding to cells (lmx_graph_name_address at 563, 762-793, 1280, 1393, 1417, 1620). It ends by calling lmx_graph_construct (1634) and lmx_graph_preflight (1636).
2. `marks`. `lmx-dev/redesign/haiku/parser-port/INVENTORY.md:56` lists `LmP0Node (kind, flags, span, as, marks)`. `l1src/p0.h.lm1:124-129` declares LmP0Node with kind, flags, span and as only (grep: no `marks` in that file). `l2_graph_tool.lm2` reads `item\marks` at 3195, 3462, 3515, 4027 and 4142 (outside scope). The builder never reads `marks` (grep).
3. convert.lm2. The two builder files do not read it. Other selfbuild files do: `l2_frontend_core.lm2:3536, 3579` and `l2_frontend_emit.lm2:5780, 19440` (error text naming `primitive.convert`); `primitive.lm2:11` (comment, "convert.lm2 is"). `l1src/README.md:56-57` names the file. A second copy exists at `l2src/convert.lm2` (136 lines, outside scope).
4. Helper definitions (outside scope, for the lead): lmx_graph_intern `lmx_graph.lm2:313`; lmx_graph_name_address `:819`; lmx_graph_number `:1399`; lmx_graph_number_in `:1411`; lmx_graph_scalar_typed_text `:1504`; lmx_graph_declaration_receiver `:1905`; lmx_graph_receiving_view `:1927`; lmx_graph_declaration_parts `:2011`; lmx_graph_formal `:2167`; lmx_graph_space_find `:2677`; lmx_graph_word_of `:3619`; lmx_graph_language_receiver `:3671`; lmx_graph_primitive_receiver `:968`; reserved words `state\w_*` set at `lmx_graph.lm2:227-303`; lmx_graph_construct `lmx_graph_run.lm2:4525`; lmx_graph_preflight `:4718`; lmx_graph_normalize_array_type `:6361`; lmx_graph_array_literal `:6519`; lmx_types_reference `lmx_types.lm2:560`; lmx_types_reference_details `:751`; lmx_types_uninit_composed `:816`.
5. P0 parser entries called by the builder: lm_p0_parse_file `p0_parser.lm2:7707`; lm_p0_parse_bytes `:7532`; lm_p0_document_root `:7797`; lm_p0_document_diagnostic `:8374`; lm_p0_document_destroy `:7782`.
