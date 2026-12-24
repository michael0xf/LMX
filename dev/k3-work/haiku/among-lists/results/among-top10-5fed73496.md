# The most asked word lists of `lmx_text_to_int\among` in one translation of the kernel 5fed73496

Calls in the translation: 14009292; yes answers: 3125422; distinct lists: 61.
The counts are of the counting build (among_counts.py); its output is the same as the shared translator's (diff -r: identical).

## 1. not in MAP.tsv: 3368632 calls, 775940 yes (23.03 %)

List: `if else while for each until return break continue throw catch := cast sizeof`

Call sites in the kernel sources: 1
- `walk.lm2:10770` in `Walk\state_node_slot_size_to_int_piece\supplied`

## 2. words_035: 2045097 calls, 56899 yes (2.78 %)

List: `const context required immutable independent uninit`

Call sites in the kernel sources: 2
- `walk.lm2:4845` in `Walk\state_slot_kind_to_int\declaring`
- `walk.lm2:5648` in `Walk\state_slot_limit_into_to_int\headed`

## 3. words_034: 1988198 calls, 48085 yes (2.42 %)

List: `void bool char schar uchar short ushort int uint long ulong longlong ulonglong float double ldouble size_t ptrdiff_t intptr_t uintptr_t wchar_t int8_t uint8_t int16_t uint16_t int32_t uint32_t int64_t uint64_t byte sbyte ssize_t lmx`

Call sites in the kernel sources: 1
- `walk.lm2:4387` in `Walk\lmx_word_to_int\type_word`

## 4. words_069: 1939728 calls, 1666699 yes (85.92 %)

List: `if else while return break continue until include end throw catch`

Call sites in the kernel sources: 1
- `walk.lm2:12610` in `Walk\state_auto_holder_to_int\opens`

## 5. words_002: 1050078 calls, 330594 yes (31.48 %)

List: `:=`

Call sites in the kernel sources: 44
- `builder.lm2:1208` in `Builder\arena_member_to_ref_ref\value`
- `interpreter.lm2:2627` in `Interpreter\state_slot_to_int\called\else`
- `interpreter.lm2:3360` in `Interpreter\state_slot_to_int\assigned`
- `interpreter.lm2:3365` in `Interpreter\state_slot_to_int\assigned`
- `interpreter.lm2:3394` in `Interpreter\state_slot_to_int\assigned`
- `interpreter.lm2:3402` in `Interpreter\state_slot_to_int\assigned`
- `interpreter.lm2:3829` in `Interpreter\state_block_to_ref_lmx\untyped`
- `interpreter.lm2:3868` in `Interpreter\state_block_to_ref_lmx\named`
- `interpreter.lm2:4243` in `Interpreter\state_slot_name_seen_to_int\overwrites`
- `interpreter.lm2:4285` in `Interpreter\state_slot_name_seen_to_int\reads`
- `interpreter_post.lm2:407` in `InterpreterPost\state_ask_to_int\filled`
- `l1_emit_stmt.lm2:244` in `L1EmitStmt\assign_at\find`
- `l1_emit_stmt.lm2:729` in `L1EmitStmt\statement_at\run`
- `l1_emit_stmt.lm2:744` in `L1EmitStmt\statement_at\run`
- `l1_graph.lm2:328` in `L1Graph\assign_sign\is`
- `operations.lm2:226` in `Operations\arena_name_kind_use_left_right_answer_to_int\infix`
- `reader.lm2:633` in `Reader\state_square_to_int\close`
- `unit.lm2:1725` in `Unit\state_list_key_at_to_int\cell`
- `walk.lm2:2913` in `Walk\state_reads_to_int\cell`
- `walk.lm2:2985` in `Walk\state_method_reads_to_int\method`
- `walk.lm2:3319` in `Walk\state_unset_to_int\cell`
- `walk.lm2:3321` in `Walk\state_unset_to_int\cell`
- `walk.lm2:6402` in `Walk\state_slot_indent_text_to_int\array_block`
- `walk.lm2:7015` in `Walk\state_slot_indent_text_to_int\statement_once`
- `walk.lm2:7021` in `Walk\state_slot_indent_text_to_int\statement_once`
- `walk.lm2:7031` in `Walk\state_slot_indent_text_to_int\statement_once`
- `walk.lm2:7054` in `Walk\state_slot_indent_text_to_int\statement_once`
- `walk.lm2:7067` in `Walk\state_slot_indent_text_to_int\statement_once`
- `walk.lm2:7076` in `Walk\state_slot_indent_text_to_int\statement_once`
- `walk.lm2:7154` in `Walk\state_slot_indent_text_to_int\block_declares`
- `walk.lm2:10293` in `Walk\state_slot_out_to_int\infix`
- `walk.lm2:10322` in `Walk\state_slot_out_to_int\infix`
- `walk.lm2:10598` in `Walk\state_frame_to_int\declaring`
- `walk.lm2:13627` in `Walk\state_block_to_int\assigned`
- `walk.lm2:14446` in `Walk\state_slot_group_to_int\labelled`
- `walk.lm2:15530` in `Walk\state_slot_text_to_int\framed`
- `walk.lm2:15653` in `Walk\state_slot_text_to_int\through_call`
- `walk.lm2:16974` in `Walk\state_slot_text_to_int\infix`
- `walk.lm2:17175` in `Walk\state_slot_binding_text_to_int\bind_write`
- `walk.lm2:17694` in `Walk\state_owner_leaf_text_to_int\graph_place`
- `walk.lm2:18593` in `Walk\state_name_given_indent_text_to_int\stored`
- `walk.lm2:18743` in `Walk\state_root_slot_unsure_indent_text_to_int\statement_calls`
- `walk.lm2:19545` in `Walk\state_slot_serial_answer_indent_text_to_int\row`
- `writer.lm2:1189` in `Writer\arena_node_name_to_int\argued`

## 6. words_012: 436772 calls, 11311 yes (2.59 %)

List: `return const required dynamic immutable independent uninit import`

Call sites in the kernel sources: 2
- `unit.lm2:1288` in `Unit\state_name_to_int\declares`
- `walk.lm2:9200` in `Walk\state_slot_to_int\callable`

## 7. words_053: 332697 calls, 0 yes (0.00 %)

List: `return break continue`

Call sites in the kernel sources: 1
- `walk.lm2:9479` in `Walk\state_slot_out_to_int\type`

## 8. words_052: 230256 calls, 697 yes (0.30 %)

List: `var[]`

Call sites in the kernel sources: 11
- `interpreter.lm2:1970` in `Interpreter\state_slot_to_int\subscript`
- `interpreter.lm2:1989` in `Interpreter\state_slot_to_int\behind_group`
- `interpreter.lm2:2110` in `Interpreter\state_slot_to_int\element`
- `l1_emit_expr.lm2:312` in `L1EmitExpr\place_sign\is`
- `l1_emit_expr.lm2:1106` in `L1EmitExpr\one\step`
- `reader.lm2:336` in `Reader\state_list_index_to_int\reopen`
- `reader.lm2:3845` in `Reader\state_at_past_to_int\dereferenced`
- `walk.lm2:9415` in `Walk\state_slot_to_int\place`
- `walk.lm2:9778` in `Walk\state_slot_out_to_int\call`
- `walk.lm2:15512` in `Walk\state_slot_text_to_int\framed`
- `writer.lm2:1510` in `Writer\arena_name_to_int\index`

## 9. words_054: 193057 calls, 0 yes (0.00 %)

List: `return if while throw`

Call sites in the kernel sources: 1
- `walk.lm2:9481` in `Walk\state_slot_out_to_int\type`

## 10. words_048: 182806 calls, 578 yes (0.32 %)

List: `sys.c`

Call sites in the kernel sources: 7
- `interpreter.lm2:2951` in `Interpreter\state_slot_to_int\zeroed`
- `l1_emit_expr.lm2:1110` in `L1EmitExpr\one\step`
- `l1_emit_expr.lm2:1433` in `L1EmitExpr\sys_form\of`
- `unit.lm2:2060` in `Unit\key_to_int\selected`
- `walk.lm2:6741` in `Walk\state_slot_indent_text_to_int\statement_once`
- `walk.lm2:10126` in `Walk\state_slot_out_to_int\path`
- `walk.lm2:16474` in `Walk\state_slot_text_to_int\path`

