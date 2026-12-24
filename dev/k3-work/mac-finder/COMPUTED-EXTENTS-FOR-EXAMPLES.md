# Computed Array extents: spec rules, kernel sites, test declarations

Asked by examples (search for `out :[n]int`, a local Array of computed extent). Working tree at main `37f42ee84`. The search is textual (grep level), not a catalogue walk. Method names come from the indentation of each kernel file, so a long group name is shown as written. The `absent_size` and `expression_size` markers also name non-Array families (absent pointer, template rank); a hit is a site to read, not a confirmed extent site.

## 1. Spec: rules of a computed extent (docs/spec/LMX_semantics.en.md)

Sections 12.1.2 and 12.1.4 do not exist in this file: section 12 is "Reliable numeric conversion" (line 627) and "Context binding" (line 2121). The rules are cited by line here.

| Lines | What it demands |
|---|---|
| 674 | Table row: `y :[2 + 2]int` has computed extent 4 and applies the ordinary Array declaration contract. |
| 2766–2773 | Each `[]` or `[extent]` pair is one Array axis; an empty pair leaves the size unspecified. A computed requirement gets a local description in the frame, not the shared TypeRef. |
| 2815–2816 | Every written extent is an ordinary expression in the source type Structure (`[][sizes[axis]]int` uses an index, `[][length(row)]int` a call). Extents are obtained once, left to right, in the current frame, before storage is materialized; each computation makes a frame-local description. |
| 2817–2818 | `[N]T` is one axis of size N; `[](N)T` is N unspecified axes; `@(N)T` is N pointer levels. Extents may be zero. Initializer rows, names, length and reserve add no type requirement. |
| 2825–2828 | `[](sizes)T` obtains a nonempty one-dimensional Array of integer extents once, outermost axis first, zeros allowed; its description is local to the frame. Cross-reference: TYPE_DECLARATION_FORMS.md#extent-vector-prefix (line 394). |
| 2877–2881 | Missing axes: one is derivable by exact division of the length by the positive product of the specified extents; several stay unknown; a zero product with length zero determines no other axis. The extent is not guessed. |
| 3013 | `[n]int` with `n = 4` has the concrete parameters `[4]int`, is not published in the shared table; each execution creates the description afresh in the frame’s local type descriptor. |
| 3024 | A pointer allocates no object chain; an Array gets its instance descriptor when its place is filled and invents no unspecified extents. |

## 2. Kernel: sites of the `expression_size` / `absent_size` family, `array_extent`, `extent_to_ref_byte`

61 hits in `lmx-dev/kernel-3/kernel/*.lm2`, comments excluded. **[extent]** marks the sites that read as Array-extent logic from the line text; method bodies were not read in full.

| file:line | method | line |
|---|---|---|
| arrays.lm2:27 | Arrays\arena_description_product_unknown\read | **[extent]** `if: actual = Types\arena_to_ref_lmx\absent_size(arena) // actual = Types\arena_to_ref_lmx\expression_size(arena)` |
| arrays.lm2:334 | Arrays\extent_to_ref_byte | **[extent]** `extent_to_ref_byte:` |
| arrays.lm2:349 | Arrays\to_ref_byte\open | **[extent]** `return: Records\arena_description\fresh(arena Types\arena_to_ref_lmx\absent_size(arena))` |
| builder.lm2:866 | Builder\arena_element_count_to_ref_lmx\array | **[extent]** `extents[i] := Records\arena_description\fresh(arena Types\arena_to_ref_lmx\absent_size(arena))` |
| builder.lm2:877 | Builder\arena_square\extent | **[extent]** `return: Records\arena_description\fresh(arena Types\arena_to_ref_lmx\absent_size(arena))` |
| graph.lm2:106 | Graph\cell_asked\kind | `if: family = Types\arena_to_ref_lmx\absent_size(arena)` |
| graph_put.lm2:144 | GraphPut\arena_held_index\type | `return: Types\arena_to_ref_lmx\absent_size(arena)` |
| graph_put.lm2:146 | GraphPut\arena_held_index\type | `return: Types\arena_to_ref_lmx\expression_size(arena)` |
| graph_put.lm2:1089 | GraphPut\arena_axes_size_t_size_t_int\axis | `cells[at] := Records\arena_description\fresh(arena Types\arena_to_ref_lmx\absent_size(arena))` |
| graph_tool.lm2:129 | GraphTool\arena_item\kind | `if: item = roots\absent_size` |
| graph_tool.lm2:131 | GraphTool\arena_item\kind | `if: item = roots\expression_size` |
| graph_tool.lm2:484 | GraphTool\arena_lmx\held | `if: of != Types\arena_to_ref_lmx\size(arena) && of != Types\arena_to_ref_lmx\absent_size(arena)` |
| graph_tool.lm2:2052 | GraphTool\state_held\held | `if: Records\value\type_of((cast: (@byte) axis)) = Types\arena_to_ref_lmx\absent_size(state\arena)` |
| interpreter.lm2:886 | Interpreter\state_type_record_value_to_int\loaded | `if: holding\family = Types\arena_to_ref_lmx\absent_size(state\arena)` |
| interpreter.lm2:2018 | Interpreter\state_slot_to_int\declared\else | `if: written_as\family = Types\arena_to_ref_lmx\absent_size(arena)` |
| interpreter.lm2:2647 | Interpreter\state_container_to_int\filled\else | `if: written_as\family != Types\arena_to_ref_lmx\absent_size(arena)` |
| interpreter.lm2:2920 | Interpreter\state_slot_same_position_from_count_to_int\filled | `if: type_fields\family = Types\arena_to_ref_lmx\absent_size(arena)` |
| interpreter.lm2:3244 | Interpreter\state_group_label_marker_to_int\is_type\else | `if: holding\family = Types\arena_to_ref_lmx\absent_size(arena)` |
| l1_emit_decl.lm2:221 | L1EmitDecl\absence\strip | `if: fields\family != Types\arena_to_ref_lmx\absent_size(arena)` |
| l1_emit_stmt.lm2:496 | L1EmitStmt\local_at\write\else | `if: fields\family != Types\arena_to_ref_lmx\absent_size(arena)` |
| l1_emit_stmt.lm2:717 | L1EmitStmt\empty_operand\test | `if: fields\family = Types\arena_to_ref_lmx\absent_size(arena) // fields\family = Types\arena_to_ref_lmx\absent_pointer(arena)` |
| layout.lm2:51 | layout\KernelRootFields | `absent_size :@KernelLmx` |
| layout.lm2:54 | layout\KernelRootFields | `expression_size :@KernelLmx` |
| printer.lm2:258 | Printer\arena_value\head | `if: fields\family = Types\arena_to_ref_lmx\absent_size(arena)` |
| printer.lm2:270 | Printer\arena_value_to_int\written | `if: fields\family = Types\arena_to_ref_lmx\absent_size(arena)` |
| records.lm2:189 | Records\cell_to_ref_lmx\declared_type | `if: fields\family = Types\arena_to_ref_lmx\absent_size(arena)` |
| types.lm2:11 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size | `arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size:` |
| types.lm2:24 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size | `absent_size` |
| types.lm2:25 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size | `expression_size` |
| types.lm2:50 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size\build | `if: item_family_bytes_alignment_target\fill(absent_size absent_size 0U 1U size) != 0` |
| types.lm2:52 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size\build | `if: item_family_bytes_alignment_target\fill(expression_size expression_size 0U 1U 0) != 0` |
| types.lm2:87 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size\build | `roots\absent_size := absent_size` |
| types.lm2:88 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size\build | `sys.changeParent(absent_size root)` |
| types.lm2:89 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size\build | `roots\expression_size := expression_size` |
| types.lm2:90 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size\build | `sys.changeParent(expression_size root)` |
| types.lm2:156 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size\build | `absent := Records\arena_description_bytes_alignment_source\write(arena absent_size 0U 1U 0)` |
| types.lm2:193 | Types\arena_to_int\arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_expression_size\build | `item := absent_size` |
| types.lm2:282 | Types\arena_to_int\start | `absent_size :@KernelLmx (cast: (@KernelLmx) Records\arena_description_bytes_alignment_source\write(arena 0 sizeof(KernelLmx) sys.alignof(KernelLmx) 0)` |
| types.lm2:283 | Types\arena_to_int\start | `if: absent_size = 0` |
| types.lm2:285 | Types\arena_to_int\start | `expression_size :@KernelLmx (cast: (@KernelLmx) Records\arena_description_bytes_alignment_source\write(arena 0 sizeof(KernelLmx) sys.alignof(KernelLmx` |
| types.lm2:286 | Types\arena_to_int\start | `if: expression_size = 0` |
| types.lm2:294 | Types\arena_to_int\start | `root :@KernelLmx arena_meta_size_pointer_structure_character_integer_unsigned_integer_long_integer_real_characters_absent_size_message_thread_type_exp` |
| types.lm2:306 | Types\arena_to_int\start | `unknown :@byte Records\arena_description\fresh(arena absent_size)` |
| types.lm2:869 | Types\arena_type_to_ref_lmx\internal_name\else | **[extent]** `if: axis_kind = Types\arena_to_ref_lmx\absent_size(canonical)` |
| types.lm2:872 | Types\arena_type_to_ref_lmx\internal_name\else | **[extent]** `while: ai + r < k && Records\value\type_of((cast: (@byte) axis_slots[ai + r])) = Types\arena_to_ref_lmx\absent_size(canonical)` |
| types.lm2:1441 | Types\arena_to_ref_lmx\absent_size | **[extent]** `absent_size:` |
| types.lm2:1443 | Types\arena_to_ref_lmx\absent_size | `return: roots\absent_size` |
| types.lm2:1444 | Types\arena_to_ref_lmx\expression_size | **[extent]** `expression_size:` |
| types.lm2:1446 | Types\arena_to_ref_lmx\expression_size | `return: roots\expression_size` |
| types.lm2:1552 | Types\arena_item\absent | **[extent]** `return: arena_family_bytes_alignment_target_shape_requirements_template_rank\intern(arena arena_to_ref_lmx\absent_size(arena) 0U 1U item 0 0 0 0)` |
| types.lm2:1773 | Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\arena_source_parent\preserve | **[extent]** `if: actual != arena_to_ref_lmx\size(local_arena) && actual != arena_to_ref_lmx\absent_size(local_arena) && actual != arena_to_ref_lmx\expression_size(` |
| types.lm2:1856 | Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\canonical\intern | **[extent]** `if: requirements != 0 && Records\value\type_of((cast: (@byte) requirements)) != arena_to_ref_lmx\expression_size(arena)` |
| types.lm2:1858 | Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\canonical\intern | **[extent]** `if: rank != 0 && (Records\value\type_of((cast: (@byte) rank)) != arena_to_ref_lmx\expression_size(arena) // family != arena_to_ref_lmx\characters(aren` |
| types.lm2:1865 | Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\canonical\intern | **[extent]** `if: literal = 0 && family != arena_to_ref_lmx\pointer(arena) && family != arena_to_ref_lmx\characters(arena) && family != arena_to_ref_lmx\absent_size` |
| types.lm2:1881 | Types\arena_family_bytes_alignment_target_shape_requirements_template_rank\canonical\intern | **[extent]** `if: family = arena_to_ref_lmx\absent_size(arena)` |
| walk.lm2:5570 | Walk\state_slot_indent_text_to_int\array_local | **[extent]** `known_call :@KernelLmx Walk\state_text_text_to_ref_lmx\library(state "Arrays" "extent_to_ref_byte")` |
| walk.lm2:5840 | Walk\state_slot_indent_text_to_int\array_local\else | **[extent]** `if: extent_kind != Types\arena_to_ref_lmx\absent_size(arena)` |
| walk.lm2:5842 | Walk\state_slot_indent_text_to_int\array_local\else | **[extent]** `return: Walk\state_form_to_int\note(state "array_extent")` |
| walk.lm2:8630 | Walk\state_slot_to_int\kept | `if: fields\family = Types\arena_to_ref_lmx\absent_size(arena)` |
| walk.lm2:17132 | Walk\state_name_cell_to_ref_lmx\primitive | `if: fields\family = Types\arena_to_ref_lmx\absent_size(arena)` |
| walk_text.lm2:36 | WalkText\arena_slot_to_lmx\recorded | `if: fields\family = Types\arena_to_ref_lmx\absent_size(arena)` |

`layout.lm2:37` is a comment that names the marker; the rank marker is documented at `types.lm2:607`.

## 3. Tests in lmx-dev/kernel-3/tests with a non-literal extent

| file:line | declaration | note |
|---|---|---|
| p0_square_terminal.lm2:19 | `v :[n + size()][m]int` (in a source string) | two computed extents: an expression with a call, and a name |
| p0_square_terminal.lm2:285 | `v :[n]int` (in a source string) | a name as extent |
| types_arenas.lm2:276 | `[n]@(m)T: w` (in a source string) | name extent `n`, pointer depth `m` |
| power_fold.lm2:8 | `row :[2 ** 3]int` | an expression of literals, computed at build |
| power_fold_constants.lm2:7 | `row :[2 ** 3]int` | the same expression, in the constants test |
| join_index.lm2:35 | `list_%d :[%d]int` in a C `snprintf` format | generated names; the extent is `i + 3` in the C call |

Not counted: `[k]field`, `[a;b]field` (p0_right_tail.lm2), `[i:j]` (parser_set.lm2:317), `[*]` (builder_pair, parser_service): Square forms or source text in parser tests, not Array extents. `[](N)` appears in types_arenas.lm2:281 as `[](2)int` (a literal count); no test declares `[](sizes)T` with a runtime array.

Limit: no executable test declaration with a method-local variable as extent was found; the source-string cases are reader tests.
