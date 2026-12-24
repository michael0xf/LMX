# Dense blocks and the walk’s name collection (main a821b9762)

Search only, kernel and tests unchanged. Asked by mac: (1) DATA blocks `T: a := n, b := n` in `lmx-dev/kernel-3/kernel` and `tests`; (2) the places in `walk.lm2` that find declared names from the cells of a holder under a TYPE word.

## 1. DATA blocks of the form `T: a := <number>, b := <number>`

**Rule used (mine, to be checked):** a block is DATA when it is a direct child of a method header and comes before any code statement at its level (`if:`, `while:`, `name := …`, calls) and before the method’s `return:`/`run:`. Such a block declares the formal inputs with their defaults (see `tests/block_defaults.lm2:5`, `F:` with `int: a := 1, b := 2`). Blocks under a `run:`/`ensure:`/`if:`/`else:` body are code, not DATA. The other dense lines inside method bodies (e.g. `size_t: x := 0U, …` after code) are not listed.

Result: **76 DATA blocks** (kernel 37, tests 39). Strings inside test sources were not scanned for this form.

“Bare” means the name appears in the owning method body without a `\` or `.` before it and without `:` after it, i.e. read or written as a plain name. Counts are over the whole body after the block; the first use is shown.

| file:line | block | path | bare uses in body (name:count) | first bare use |
|---|---|---|---|---|
| kernel/admission.lm2:410 | `size_t: count=0U; i=0U` | `immutable\Admission\arena_square\sizes\rows` | count:2; i:3 | count@413: count := count + 1U; i@411: while: i < length(square) |
| kernel/admission.lm2:448 | `size_t: product=0U; unknown=0U` | `immutable\Admission\arena_type_out_count\extent` | product:3; unknown:2 | product@449: if: Arrays\arena_description_product_unknown\read(arena type @product @unknown) ; unknown@449: if: Arrays\a |
| kernel/arrays.lm2:62 | `size_t: product=0U; unknown=0U` | `immutable\Arrays\arena_description_count\admits` | product:4; unknown:2 | product@63: if: arena_description_product_unknown\read(arena description @product @unknown) ; unknown@63: if: arena_desc |
| kernel/arrays.lm2:482 | `size_t: written=0U; product=1U` | `immutable\Arrays\array_shape_count_to_int\takes` | written:3; product:3 | written@487: written := written + 1U; product@488: product := product * (cast: (@size_t) extent)@ |
| kernel/conversion_index.lm2:64 | `size_t: found=2166136261U; i=0U` | `immutable\ConversionIndex\text_count\hash` | found:2; i:3 | found@66: found := (found ^ (cast: (size_t) (cast: (uchar) bytes[i]))) * 16777619U; i@65: while: i < count |
| kernel/l1_cname.lm2:8 | `size_t: used=0U; room=0U` | `immutable\L1CName` | used:7; room:4 | used@17: used := 0U; room@18: room := 256U |
| kernel/l1_emit_decl.lm2:26 | `size_t: used=0U; room=0U` | `immutable\L1EmitDecl` | used:7; room:4 | used@101: used := 0U; room@102: room := 256U |
| kernel/l1_emit_decl.lm2:254 | `int: fixed=0; protected_target=0` | `immutable\L1EmitDecl\declaration\write` | fixed:3; protected_target:2 | fixed@259: fixed := 1; protected_target@261: protected_target := 1 |
| kernel/l1_emit_decl.lm2:384 | `size_t: total=0U; i=0U` | `immutable\L1EmitDecl\params\write` | total:2; i:4 | total@387: total := L1Graph\slots\count(structure); i@388: i := L1Graph\first_active\index(arena structure 0U) |
| kernel/l1_emit_decl.lm2:406 | `size_t: total=0U; i=0U` | `immutable\L1EmitDecl\fields\write` | total:2; i:4 | total@408: total := L1Graph\slots\count(structure); i@409: i := L1Graph\first_active\index(arena structure 0U) |
| kernel/l1_emit_decl.lm2:802 | `size_t: total=0U; i=0U` | `immutable\L1EmitDecl\prototypes\write` | total:2; i:4 | total@804: total := L1Graph\slots\count(elements); i@805: i := L1Graph\first_active\index(arena elements 0U) |
| kernel/l1_emit_expr.lm2:25 | `size_t: used=0U; room=0U` | `immutable\L1EmitExpr` | used:16; room:4 | used@124: used := 0U; room@125: room := 256U |
| kernel/l1_emit_expr.lm2:28 | `size_t: count=0U; capacity=0U` | `immutable\L1EmitExpr` | count:54; capacity:7 | count@191: if: count = capacity; capacity@191: if: count = capacity |
| kernel/l1_emit_expr.lm2:34 | `int: sys_name=0; failed=0` | `immutable\L1EmitExpr` | sys_name:5; failed:9 | sys_name@410: sys_name := 1; failed@117: failed := 1 |
| kernel/l1_emit_expr.lm2:43 | `@KernelLmx: unit_declarations=0; tls_registry=0` | `immutable\L1EmitExpr` | unit_declarations:3; tls_registry:2 | unit_declarations@438: if: type_name = 0 // L1Headers\declared\named(arena unit_declarations (cast: (@c; tls_registry@37 |
| kernel/l1_emit_fn.lm2:13 | `size_t: used=0U; room=0U` | `immutable\L1EmitFn` | used:17; room:14 | used@117: used := 0U; room@118: room := 256U |
| kernel/l1_emit_fn.lm2:29 | `@KernelLmx: unit_declarations=0; tls_registry=0` | `immutable\L1EmitFn` | unit_declarations:1; tls_registry:1 | unit_declarations@207: body := L1EmitStmt\block_text(arena := arena, operations := operations, list := ; tls_registry@20 |
| kernel/l1_emit_header.lm2:22 | `size_t: used=0U; room=0U` | `immutable\L1EmitHeader` | used:10; room:4 | used@40: used := 0U; room@41: room := 256U |
| kernel/l1_emit_header.lm2:348 | `int: progress=1; remaining=0` | `immutable\L1EmitHeader\parts\definitions` | progress:4; remaining:3 | progress@349: while: progress != 0; remaining@351: remaining := 0 |
| kernel/l1_emit_stmt.lm2:21 | `size_t: used=0U; room=0U` | `immutable\L1EmitStmt` | used:7; room:4 | used@105: used := 0U; room@106: room := 256U |
| kernel/l1_emit_stmt.lm2:27 | `size_t: depth=0U; capacity=0U` | `immutable\L1EmitStmt` | depth:10; capacity:4 | depth@837: if: depth = capacity; capacity@837: if: depth = capacity |
| kernel/l1_emit_stmt.lm2:30 | `@KernelLmx: unit_declarations=0; tls_registry=0` | `immutable\L1EmitStmt` | unit_declarations:11; tls_registry:10 | unit_declarations@310: index_text :@char L1EmitExpr\expr_text(arena := arena, operations := operations,; tls_registry@31 |
| kernel/l1_emit_stmt.lm2:39 | `size_t: control_count=0U; control_room=0U` | `immutable\L1EmitStmt` | control_count:12; control_room:6 | control_count@650: while: i < control_count; control_room@654: if: control_count = control_room |
| kernel/l1_emit_stmt.lm2:452 | `int: typed=0; has_value=0` | `immutable\L1EmitStmt\local_at\write` | typed:2; has_value:4 | typed@493: typed := 1; has_value@464: has_value := 1 |
| kernel/l1_graph.lm2:412 | `size_t: depth=0U` | `immutable\L1Graph\written_type\read` | depth:7 | depth@418: steps@ := depth |
| kernel/l1_path.lm2:45 | `size_t: total=0U; names=0U` | `immutable\L1Path\of` | total:6; names:4 | total@51: total := length(leaf); names@52: names := 1U |
| kernel/l1_receivers.lm2:17 | `size_t: used=0U; room=0U` | `immutable\L1Receivers` | used:7; room:4 | used@55: used := 0U; room@56: room := 256U |
| kernel/l1_text.lm2:294 | `size_t: used=0U; room=0U` | `immutable\L1Text\sink` | used:10; room:4 | used@299: used := 0U; room@300: room := 256U |
| kernel/literal.lm2:198 | `size_t: made=0U; i=2U` | `immutable\Literal\text_count_units\wide` | made:6; i:5 | made@220: units[made] := (cast: (wchar_t) (55296 + (code - 65536) / 1024)); i@200: while: i < count - 1U |
| kernel/names.lm2:391 | `size_t: found=2166136261U; i=0U` | `immutable\Names\text_count_to_size_t\hash` | found:2; i:3 | found@393: found := (found ^ (cast: (size_t) (cast: (uchar) bytes[i]))) * 16777619U; i@392: while: i < count |
| kernel/reader.lm2:1038 | `size_t: n=0U` | `immutable\Reader\state_level_dots_to_size_t\dots_count` | n:2 | n@1040: n := n + 1U |
| kernel/reader.lm2:2419 | `size_t: n=0U` | `immutable\Reader\state_at_stop_to_int\address` | n:4 | n@2420: while: at + n < stop && text[at + n] = '@' |
| kernel/reader.lm2:3064 | `size_t: k=0U; passed=0U` | `immutable\Reader\state_value_size_mask_to_int\marks` | k:12; passed:2 | k@3065: while: k < size; passed@3066: if: passed != 0U |
| kernel/reader.lm2:3595 | `size_t: signs_count=0U` | `immutable\Reader\state_value_to_int\sound` | signs_count:2 | signs_count@3596: signs :@ExpressionSign Operations\arena_to_ref_sign\table(state\arena @signs_cou |
| kernel/reader.lm2:3617 | `size_t: chars=0U; k=0U` | `immutable\Reader\state_at_open_closed_to_int\attach` | chars:3; k:3 | chars@3620: chars := chars + 1U; k@3618: while: k < open |
| kernel/splice.lm2:286 | `size_t: a=0U; b=0U` | `immutable\Splice\left_count_right_count_items_to_int\same` | a:4; b:4 | a@288: if: a >= left_count // b >= right_count; b@288: if: a >= left_count // b >= right_count |
| kernel/translator.lm2:153 | `@KernelLmx: declaration_graph=0; method_graph=0` | `immutable\Translator\arena_made_declarations_methods_to_ref_lmx\compiled` | declaration_graph:3; method_graph:3 | declaration_graph@155: status :int Translator\arena_bytes_count_name_out_out_to_int\read(arena declarat; method_graph@15 |
| tests/block_defaults.lm2:5 | `int: a=1; b=2` | `BlockDefaults\F` | a:1; b:1 | a@8: return: a + b; b@8: return: a + b |
| tests/graph_dump.lm2:196 | `size_t: total=0U; i=0U` | `GraphDump\arena_structure\counted\fields` | total:3; i:4 | total@207: total := total + 1U; i@197: while: i < length(counted) |
| tests/kernel_lines_check.lm2:333 | `size_t: k=0U; i=0U` | `KernelLinesCheck\arena_value_signs_stats_to_int\check` | k:4; i:3 | k@334: while: name != 0 && k < stats[3]; i@364: while: i < count |
| tests/losses.lm2:7 | `size_t: used=0U; room=0U` | `Losses` | used:2; room:1 | used@12: return: from * 100U + take * 10U + room + used; room@12: return: from * 100U + take * 10U + room + used |
| tests/mail.lm2:227 | `@KernelArena: first_arena=0; second_arena=0` | `MailCheck\canonical_arena_thread_box\selection` | first_arena:2; second_arena:2 | first_arena@229: first := canonical_marker_result_arena\create(canonical 31 @first_arena); second_arena@230: second := c |
| tests/parser_random.lm2:3246 | `size_t: code=0U; tries=0U` | `ParserRandomCheck\sequence\codepoint\draw` | code:8; tries:2 | code@3251: code := 1U + pick\value(127U); tries@3247: while: tries < 256U |
| tests/parser_stream.lm2:32 | `size_t: at=0U; found=0U; unwritten=0U` | `ParserStreamCheck\arena_reference_count\cases` | at:4; found:3; unwritten:2 | at@33: while: at < count; found@57: found := found + 1U; unwritten@49: unwritten := unwritten + 1U |
| tests/parser_stream.lm2:82 | `size_t: made=0U; i=0U` | `ParserStreamCheck\arena_reference_count\from_bytes_to\unescaped` | made:3; i:5 | made@97: to[made] := here; i@83: while: i < bytes |
| tests/parser_stream.lm2:202 | `size_t: fence_size=0U` | `ParserStreamCheck\arena_root_to_int\files` | fence_size:2 | fence_size@203: fence_text :@char TestFile\root_path_out_count\read(root "tests/parser/current/s |
| tests/reader_check.lm2:276 | `size_t: made=0U; i=0U` | `ReaderCheck\arena_reference_count_least_title\from_bytes_to\unescaped` | made:3; i:5 | made@291: to[made] := here; i@277: while: i < bytes |
| tests/root_int_block.lm2:5 | `int: a=4; b=6` | `RootIntBlock\S` | a:1; b:1 | a@8: return: a + b; b@8: return: a + b |
| tests/root_int_write.lm2:5 | `int: a=4; b=6` | `RootIntWrite\S` | a:1; b:1 | a@8: return: a + b; b@8: return: a + b |
| tests/running.lm2:380 | `size_t: chunks=0U` | `RunningCheck\arena_state_chain\write` | chunks:5 | chunks@387: chunks := chunks + 1U |
| tests/running.lm2:381 | `size_t: capacity=0U` | `RunningCheck\arena_state_chain\write` | capacity:5 | capacity@388: capacity := capacity + chunk\capacity |
| tests/running.lm2:382 | `size_t: used=0U` | `RunningCheck\arena_state_chain\write` | used:5 | used@389: used := used + chunk\used |
| tests/running.lm2:383 | `size_t: owned=0U` | `RunningCheck\arena_state_chain\write` | owned:5 | owned@390: owned := owned + chunk\owned |
| tests/thread.lm2:133 | `@KernelArena: parent_arena=0; child_arena=0` | `immutable\ThreadCheck\canonical\timing` | parent_arena:3; child_arena:2 | parent_arena@135: parent := canonical_limit_output\create(canonical 20U @parent_arena); child_arena@136: child := canoni |
| tests/thread.lm2:169 | `@KernelArena: parent_arena=0; child_arena=0` | `immutable\ThreadCheck\canonical\zero_time` | parent_arena:3; child_arena:2 | parent_arena@171: parent := canonical_limit_output\create(canonical 20U @parent_arena); child_arena@172: child := canoni |
| tests/thread.lm2:279 | `@KernelArena: parent_arena=0; child_arena=0` | `immutable\ThreadCheck\canonical\settle_mail` | parent_arena:4; child_arena:2 | parent_arena@281: parent := canonical_limit_output\create(canonical 20U @parent_arena); child_arena@282: child := canoni |
| tests/thread.lm2:357 | `@KernelArena: parent_arena=0; child_arena=0` | `immutable\ThreadCheck\canonical\settle_refused` | parent_arena:7; child_arena:5 | parent_arena@359: parent := canonical_limit_output\create(canonical 20U @parent_arena); child_arena@360: child := canoni |
| tests/thread_methods.lm2:42 | `@KernelArena: parent_arena=0; child_arena=0` | `ThreadMethodsCheck\canonical\all` | parent_arena:5; child_arena:1 | parent_arena@44: parent := ThreadMethodsCheck\canonical_limit_output\thread(canonical 20U @parent; child_arena@45: child |
| tests/walk_random_gen.lm2:152 | `size_t: at=0U` | `WalkRandomGen\gen\put\add` | at:9 | at@154: while: at < count |
| tests/walk_random_gen.lm2:180 | `ulonglong: mag=0ULL` | `WalkRandomGen\gen\num\write` | mag:5 | mag@182: mag := (cast: (ulonglong) (0LL - value)) |
| tests/walk_random_gen.lm2:458 | `longlong: v=0LL` | `WalkRandomGen\gen\lit\make` | v:4 | v@460: v := draw\range(0LL, 999LL) |
| tests/walk_random_gen.lm2:603 | `size_t: mixedcond=0U` | `WalkRandomGen\gen\branch\build` | mixedcond:3 | mixedcond@605: mixedcond := 1U |
| tests/walk_random_gen.lm2:811 | `size_t: ip=3U` | `WalkRandomGen\gen\cell\build` | ip:6 | ip@816: if: ip = 3U && lv[cand] >= 0LL |
| tests/walk_random_gen.lm2:812 | `size_t: iq=3U` | `WalkRandomGen\gen\cell\build` | iq:6 | iq@823: if: iq = 3U && lv[cand2] >= 0LL |
| tests/walk_random_gen.lm2:813 | `size_t: k=0U` | `WalkRandomGen\gen\cell\build` | k:7 | k@814: while: k < 3U |
| tests/walk_random_gen.lm2:1199 | `size_t: i=0U` | `WalkRandomGen\gen\body\write` | i:4 | i@1200: while: i < 3U |
| tests/walk_random_gen3.lm2:167 | `size_t: at=0U` | `WalkV3Gen\gen\put\add` | at:3 | at@168: while: at < count |
| tests/walk_random_gen3.lm2:180 | `ulonglong: mag=0ULL` | `WalkV3Gen\gen\num\write` | mag:5 | mag@182: mag := (cast: (ulonglong) (0LL - value)) |
| tests/walk_random_gen3.lm2:215 | `size_t: at=0U` | `WalkV3Gen\gen\say\open` | at:2 | at@216: while: at < depth |
| tests/walk_random_gen3.lm2:222 | `size_t: at=0U` | `WalkV3Gen\gen\say\line` | at:2 | at@223: while: at < depth |
| tests/walk_random_gen3.lm2:243 | `longlong: ctl=0LL` | `WalkV3Gen\gen\f_pair\write` | ctl:2 | ctl@246: ctl := 1LL |
| tests/walk_random_gen3.lm2:244 | `longlong: nw=0LL` | `WalkV3Gen\gen\f_pair\write` | nw:3 | nw@247: nw := draw\range(1LL, 300LL) |
| tests/walk_random_gen3.lm2:272 | `longlong: ny=0LL` | `WalkV3Gen\gen\f_field\write` | ny:3 | ny@273: ny := draw\range(1LL, 300LL) |
| tests/walk_random_gen3.lm2:297 | `longlong: ny=0LL` | `WalkV3Gen\gen\f_callee\write` | ny:3 | ny@298: ny := draw\range(1LL, 300LL) |
| tests/walk_random_gen3.lm2:322 | `longlong: nx=0LL` | `WalkV3Gen\gen\f_graph\write` | nx:3 | nx@323: nx := draw\range(1LL, 300LL) |
| tests/walk_random_gen3.lm2:364 | `longlong: nx=0LL` | `WalkV3Gen\gen\f_alias\write` | nx:4 | nx@365: nx := draw\range(1LL, 300LL) |

## 2. walk.lm2: finding declared names from holder cells

Method names come from the indentation of `walk.lm2`. “Takes” is read from the line itself.

### 2a. The names list (`state_places_names_ensure`) and its readers

| line | method | takes (name / cell / head) | role |
|---|---|---|---|
| 4910 | `Walk\state_places_names_ensure\ensure` | the list of `holder` from `state_places_get\get`; calls collect, then scan if collect gives 0; sets `names_built` | builds the list |
| 4924 | `Walk\state_places_names_ensure\ensure` | calls `state_places_names_collect\collect(state holder row 0 0 0)` | collects declared cells |
| 4926 | `Walk\state_places_names_ensure\ensure` | calls `state_places_names_scan\scan(state holder row)` | scans the other cells |
| 4932–4959 | `Walk\state_places_names_collect\collect` | for each cell of `container`: `asked\name`, `here` (cell), `i`, `field`; a record or declaration adds role 2 | reads cells by `Graph\cell_asked\fill` (4953) |
| 4971 | `Walk\state_places_names_collect\collect` | cell of the Frame above (`above@`): `asked\name` | reads the Frame that heads a place |
| 4985 | `Walk\state_places_names_collect\collect` | recursion on the block of a modifier: `block`, `list` | modifiers read in place |
| 4989 | `Walk\state_places_names_collect\collect` | the Frame head (`head`), its cell (`here`), `levels`; adds role 2 with gate 1 | the gate of a Frame that heads a place |
| 4996–4998 | `Walk\state_places_names_collect\collect` | member `named` from `Walk\state_member_to_ref_lmx\declared(state block at)`, cell `cell_at`; adds role 3 | members of a Frame under its name |
| 5004–5035 | `Walk\state_places_names_scan\scan` | every non-disabled cell of `holder`: `here_asked\name` (named) and `here`; a modifier Frame is read inside (`inner_asked\name`, `inner`, `owner`); adds role 1 | the names that occurrence counts |
| 5040–5095 | `Walk\state_places_names_add\add` | stores name, cell, owner, head, levels into the list (`list\names`) | the writer of the list |
| 4128–4143 | `Walk\state_holder_name_to_size_t\occurrence` | reads `place_names\names` by index; takes `entry\name` (`called`), `entry\cell`, `entry\role = 1`, `entry\kind` | the only reader of role 1 for counting |
| 4841–4847 | `Walk\state_places_ensure\ensure` | takes `names` (list of `container`), then `state_places_view_build\build(state list names)` | the view of the places from the names |
| 5125–5126 | `Walk\state_places_view_build\build` | reads each entry: role 2 (`owner`, `head`, `levels`, `gate`), role 3 (`name`, `cell`, `owner`, `head`) | builds the places |

### 2b. Other walks of holder cells under a TYPE (cells read by `Graph\cell_asked\fill` or `member_to_ref_lmx\declared`)

These find a declaration by its cell. Not all of them read the names list; the list is named in 2a.

| line | method | takes |
|---|---|---|
| 867 | `Walk\state_modified_to_ref_lmx\under` | `label = name`, the cell `cells + at`; asks whether that cell is a Frame with `state_frame_to_int\declaring` |
| 1075 | `Walk\arena_named_to_ref_ref\found` | cell `slot` filled with `asked` |
| 1999 | `Walk\state_through_to_int\pointer` | cell `cells + k` |
| 2367–2370 | `Walk\state_many_slot_to_int\unfolded` | `label` from `state_member_to_ref_lmx\declared(state structure k - 1U)`; member cell `member` |
| 4647 | `Walk\state_index_to_int\cell` | `label` from `state_member_to_ref_lmx\declared(state block member)` |
| 5314–5319 | `Walk\state_slot_limit_into_to_int\headed` | cell `above` filled with `asked` |
| 5343, 5371 | `Walk\state_slot_limit_into_to_int\headed` (and `\else`) | `named` from `state_member_to_ref_lmx\declared(state block at)` |
| 6759 | `Walk\state_slot_indent_text_to_int\block_declares` | `label` from `state_member_to_ref_lmx\declared(state block at)` |
| 7204 | `Walk\state_text_to_int\written_type` | cell `state\want_cell` filled with `asked` |
| 8724 | `Walk\state_slot_to_int\disabled` | cell `slot` filled with `asked` |
| 10826 / 10856 | `Walk\state_holder_at_to_int\cell` (and `\else`) | cell `branch_cell`; `state_frame_to_int\declaring(slots + at)` |
| 11555–11579 | `Walk\state_name_to_ref_lmx\aliased` | cells `here` and `given` filled with `asked` |
| 12567 | `Walk\state_step_out_to_int\advance` | cell `step` filled with `asked` |

Not verified: whether every walker in 2b is reachable from the list path; the grep is textual. The list readers in 2a are complete for `state_places_names_*` and `state_places_ensure`.
