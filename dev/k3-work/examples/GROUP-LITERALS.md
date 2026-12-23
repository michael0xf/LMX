# Групповые описания с литеральными значениями в `kernel-3/`

Список сделан скриптом `dev/k3-work/mac-haiku/group_literals.py` (23 декабря 2026, для examples). Охвачены `lmx-dev/kernel-3/kernel/` и `lmx-dev/kernel-3/tests/`: 490 файлов.

Тип-группа — строка `ТИП: имя := значение, имя := значение`, у каждого члена есть литеральное значение (целое с суффиксом U или L, число с точкой, символ в апострофах, строка в кавычках). Групповые строки, где есть член без значения или нелитеральное значение, в список не входят; таких строк 429.

Всего: 276 строк (120 в `kernel/`, 156 в `tests/`); в DATA единиц — 15; в телах методов — 261.

| файл:строка | где | строка |
|---|---|---|
| `lmx-dev/kernel-3/kernel/admission.lm2:226` | method body: Admission\elements | `size_t: depth := 1U, placed := 0U` |
| `lmx-dev/kernel-3/kernel/admission.lm2:396` | method body: Admission\rows | `size_t: count := 0U, i := 0U` |
| `lmx-dev/kernel-3/kernel/admission.lm2:434` | method body: Admission\extent | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/kernel/array_commit.lm2:23` | method body: ArrayCommit\valid | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/kernel/arrays.lm2:20` | method body: Arrays\read | `size_t: factor := 1U, missing := 0U` |
| `lmx-dev/kernel-3/kernel/arrays.lm2:61` | method body: Arrays\admits | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/kernel/arrays.lm2:154` | method body: Arrays\read | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/kernel/arrays.lm2:174` | method body: Arrays\read | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/kernel/arrays.lm2:202` | method body: Arrays\reserve | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/kernel/arrays.lm2:237` | method body: Arrays\resize | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/kernel/conversion_index.lm2:64` | method body: ConversionIndex\hash | `size_t: found := 2166136261U, i := 0U` |
| `lmx-dev/kernel-3/kernel/frame_types.lm2:23` | method body: FrameTypes\create | `size_t: count := 1U, i := 0U` |
| `lmx-dev/kernel-3/kernel/l1_cname.lm2:8` | DATA of L1CName | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:23` | DATA of L1EmitDecl | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:226` | method body: L1EmitDecl\write | `int: fixed := 0, protected_target := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:247` | method body: L1EmitDecl\write | `size_t: base_size := 0U, steps := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:339` | method body: L1EmitDecl\write | `size_t: total := 0U, i := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:361` | method body: L1EmitDecl\write | `size_t: total := 0U, i := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:747` | method body: L1EmitDecl\write | `size_t: total := 0U, i := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:25` | DATA of L1EmitExpr | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:28` | DATA of L1EmitExpr | `size_t: count := 0U, capacity := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:34` | DATA of L1EmitExpr | `int: sys_name := 0, failed := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:43` | DATA of L1EmitExpr | `@KernelLmx: unit_declarations := 0, tls_registry := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:273` | method body: L1EmitExpr\write | `int: nested := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:562` | method body: L1EmitExpr\is | `int: marked := 0, digits_only := 1` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:563` | method body: L1EmitExpr\is | `size_t: i := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:792` | method body: L1EmitExpr\write | `ulonglong: number := 0ULL, place := 1ULL` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:944` | method body: L1EmitExpr\classify | `size_t: lead := 0U, trail := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:1400` | method body: L1EmitExpr\of | `size_t: fourth := 0U, fifth := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:1528` | method body: L1EmitExpr\unwrap | `int: going := 1` |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2:13` | DATA of L1EmitFn | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2:29` | DATA of L1EmitFn | `@KernelLmx: unit_declarations := 0, tls_registry := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2:89` | method body: L1EmitFn\report | `@char: lead := "duplicate C name '", middle := "' for paths '", between := "' and '", tail := "' (P2-C-BODIES section 7n)"` |
| `lmx-dev/kernel-3/kernel/l1_emit_header.lm2:22` | DATA of L1EmitHeader | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_header.lm2:348` | method body: L1EmitHeader\definitions | `int: progress := 1, remaining := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_header.lm2:356` | method body: L1EmitHeader\definitions | `int: is_struct := 0, is_fnptr := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2:21` | DATA of L1EmitStmt | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2:27` | DATA of L1EmitStmt | `size_t: depth := 0U, capacity := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2:30` | DATA of L1EmitStmt | `@KernelLmx: unit_declarations := 0, tls_registry := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2:39` | DATA of L1EmitStmt | `size_t: control_count := 0U, control_room := 0U` |
| `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2:443` | method body: L1EmitStmt\write | `int: typed := 0, has_value := 0` |
| `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2:722` | method body: L1EmitStmt\run | `size_t: sign_count := 0U` |
| `lmx-dev/kernel-3/kernel/l1_graph.lm2:269` | method body: L1Graph\of | `size_t: at := 0U, levels := 0U` |
| `lmx-dev/kernel-3/kernel/l1_graph.lm2:270` | method body: L1Graph\of | `int: ended := 0` |
| `lmx-dev/kernel-3/kernel/l1_graph.lm2:412` | method body: L1Graph\read | `size_t: depth := 0U` |
| `lmx-dev/kernel-3/kernel/l1_graph.lm2:452` | method body: L1Graph\of | `size_t: depth := 0U` |
| `lmx-dev/kernel-3/kernel/l1_graph.lm2:516` | method body: L1Graph\visible | `size_t: hops := 0U` |
| `lmx-dev/kernel-3/kernel/l1_headers.lm2:679` | method body: L1Headers\of | `size_t: marks := 0U` |
| `lmx-dev/kernel-3/kernel/l1_path.lm2:45` | method body: L1Path\of | `size_t: total := 0U, names := 0U` |
| `lmx-dev/kernel-3/kernel/l1_receivers.lm2:17` | DATA of L1Receivers | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/kernel/l1_receivers.lm2:234` | method body: L1Receivers\tls_unit_text | `@char: block_path := "Platform\\tls_block\\current"` |
| `lmx-dev/kernel-3/kernel/l1_state.lm2:199` | method body: L1State\bare | `size_t: slash := 0U, at := 0U` |
| `lmx-dev/kernel-3/kernel/l1_text.lm2:252` | method body: L1Text\sink | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/kernel/literal.lm2:198` | method body: Literal\wide | `size_t: made := 0U, i := 2U` |
| `lmx-dev/kernel-3/kernel/literal.lm2:511` | method body: Literal\ordinary | `size_t: made := 0U, i := 1U` |
| `lmx-dev/kernel-3/kernel/names.lm2:210` | method body: Names\field | `size_t: passed := 0U, i := 0U` |
| `lmx-dev/kernel-3/kernel/names.lm2:238` | method body: Names\address | `size_t: seen := 0U, i := 0U` |
| `lmx-dev/kernel-3/kernel/names.lm2:326` | method body: Names\hash | `size_t: found := 2166136261U, i := 0U` |
| `lmx-dev/kernel-3/kernel/numbers.lm2:891` | method body: Numbers\shortest | `ulonglong: factor := 536870912ULL, one := 2ULL` |
| `lmx-dev/kernel-3/kernel/numbers.lm2:1061` | method body: Numbers\hexadecimal | `@char: hex := "0123456789abcdef"` |
| `lmx-dev/kernel-3/kernel/orphan.lm2:43` | method body: Orphan\count | `size_t: index := 0U, total := 0U` |
| `lmx-dev/kernel-3/kernel/parser_service.lm2:128` | method body: ParserService\else | `size_t: line := 0U, column := 0U` |
| `lmx-dev/kernel-3/kernel/platform.lm2:109` | method body: Platform\read | `size_t: capacity := 4096U, bytes := 0U` |
| `lmx-dev/kernel-3/kernel/printer.lm2:179` | method body: Printer\else | `size_t: from := 0U, k := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:40` | method body: Reader\read | `size_t: crs := 0U, at := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:46` | method body: Reader\read | `size_t: kept := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:74` | method body: Reader\read | `size_t: signs_count := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:96` | method body: Reader\read | `size_t: line := 0U, column := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:102` | method body: Reader\read | `size_t: opened_line := 0U, opened_column := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:123` | method body: Reader\walk | `size_t: k := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:131` | method body: Reader\walk | `size_t: i := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:495` | method body: Reader\block_value | `size_t: k := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:676` | method body: Reader\part | `size_t: e := 0U, i := 0U, placed := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:697` | method body: Reader\part | `size_t: begin := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:738` | method body: Reader\part | `size_t: k := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:922` | method body: Reader\marks_block | `size_t: nfirst := 0U, nindent := 0U, nstop := 0U, nend := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:1017` | method body: Reader\dots_count | `size_t: n := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:1047` | method body: Reader\line | `size_t: nfirst := 0U, nindent := 0U, nstop := 0U, nend := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:1094` | method body: Reader\line | `size_t: nfirst := 0U, nindent := 0U, nstop := 0U, nend := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:1126` | method body: Reader\above | `size_t: pf := 0U, pi := 0U, ps := 0U, pe := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:1416` | method body: Reader\item | `size_t: dotted := 0U, dot_from := 0U, dot_to := 0U, queued := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:1769` | method body: Reader\element | `size_t: squares := 0U, marks := 0U, groups := 0U, base := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:1836` | method body: Reader\disabled | `size_t: squares := 0U, marks := 0U, groups := 0U, base := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:1923` | method body: Reader\open | `size_t: k := 1U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:2316` | method body: Reader\declaration | `size_t: squares := 0U, marks := 0U, groups := 0U, base := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:2398` | method body: Reader\address | `size_t: n := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:2557` | method body: Reader\quoted | `size_t: after := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:2970` | method body: Reader\triple | `size_t: r := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:2976` | method body: Reader\triple | `size_t: k := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:3003` | method body: Reader\written | `size_t: out := 0U, i := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:3023` | method body: Reader\else | `size_t: zero := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:3043` | method body: Reader\marks | `size_t: k := 0U, passed := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:3139` | method body: Reader\quoted_end | `size_t: after := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:3574` | method body: Reader\sound | `size_t: signs_count := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:3596` | method body: Reader\attach | `size_t: chars := 0U, k := 0U` |
| `lmx-dev/kernel-3/kernel/reader.lm2:3784` | method body: Reader\marks | `size_t: clear := 0U` |
| `lmx-dev/kernel-3/kernel/reparent.lm2:414` | method body: Reparent\subjects | `size_t: position := 0U, count := 0U` |
| `lmx-dev/kernel-3/kernel/splice.lm2:235` | method body: Splice\same | `size_t: a := 0U, b := 0U` |
| `lmx-dev/kernel-3/kernel/splice.lm2:293` | method body: Splice\held | `size_t: c_size := 0U, stored_size := 0U` |
| `lmx-dev/kernel-3/kernel/splice.lm2:539` | method body: Splice\join | `size_t: lefts := 0U, rights := 0U` |
| `lmx-dev/kernel-3/kernel/tool.lm2:167` | method body: Tool\sources | `size_t: room := 16U, count := 0U` |
| `lmx-dev/kernel-3/kernel/tool.lm2:561` | method body: Tool\translate | `@KernelLmx: components := 0, product := 0, targets := 0, folders := 0` |
| `lmx-dev/kernel-3/kernel/tool.lm2:597` | method body: Tool\translate | `size_t: items := 0U, settled := 0U, unchanged := 0U` |
| `lmx-dev/kernel-3/kernel/translator.lm2:133` | method body: Translator\compiled | `@KernelLmx: declaration_graph := 0, method_graph := 0` |
| `lmx-dev/kernel-3/kernel/translator.lm2:221` | method body: Translator\attempt | `@KernelLmx: declaration_graph := 0, method_graph := 0` |
| `lmx-dev/kernel-3/kernel/types.lm2:942` | method body: Types\internal_name | `size_t: total := 0U, i := 0U` |
| `lmx-dev/kernel-3/kernel/unit.lm2:897` | method body: Unit\needs | `size_t: n := 1U, g := 0U` |
| `lmx-dev/kernel-3/kernel/unit.lm2:942` | method body: Unit\fill | `size_t: at := 0U, copied := 0U` |
| `lmx-dev/kernel-3/kernel/unit.lm2:1033` | method body: Unit\bench | `size_t: op := 0U, round := 0U, at := 0U, count := 0U, sink := 0U` |
| `lmx-dev/kernel-3/kernel/unit_declarations.lm2:388` | method body: UnitDeclarations\mixed | `int: lines := 0, methods := 0` |
| `lmx-dev/kernel-3/kernel/walk.lm2:1182` | method body: Walk\assigned | `size_t: places := 0U, values := 0U` |
| `lmx-dev/kernel-3/kernel/walk.lm2:1200` | method body: Walk\assigned | `size_t: at := 0U, to := 0U` |
| `lmx-dev/kernel-3/kernel/walk.lm2:2159` | method body: Walk\lacks | `size_t: room := 0U, room_open := 0U, taken := 0U, taken_open := 0U` |
| `lmx-dev/kernel-3/kernel/walk.lm2:4245` | method body: Walk\array_local | `size_t: levels := 0U, offset := 0U` |
| `lmx-dev/kernel-3/kernel/walk.lm2:4286` | method body: Walk\array_local | `size_t: elements := 0U` |
| `lmx-dev/kernel-3/kernel/walk.lm2:4465` | method body: Walk\array_local | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/kernel/walk.lm2:6559` | method body: Walk\block | `size_t: line := 0U, line_at := 0U, lexical_line := 1000U` |
| `lmx-dev/kernel-3/kernel/walk.lm2:11701` | method body: Walk\else | `size_t: want_product := 0U, want_unknown := 0U, have_product := 0U, have_unknown := 0U` |
| `lmx-dev/kernel-3/kernel/writer.lm2:888` | method body: Writer\braced | `size_t: at := 0U, chars := 0U` |
| `lmx-dev/kernel-3/kernel/writer.lm2:1307` | method body: Writer\plain | `size_t: after := 0U` |
| `lmx-dev/kernel-3/tests/array_commit.lm2:35` | method body: ArrayCommitCheck\check | `@KernelLmx: snapshot := 0, token := 0` |
| `lmx-dev/kernel-3/tests/array_snapshot.lm2:38` | method body: ArraySnapshotCheck\allocation | `@KernelLmx: baseline_snapshot := 0, baseline_token := 0` |
| `lmx-dev/kernel-3/tests/array_snapshot.lm2:164` | method body: ArraySnapshotCheck\check | `@KernelLmx: fixed_snapshot := 0, fixed_token := 0` |
| `lmx-dev/kernel-3/tests/array_snapshot.lm2:191` | method body: ArraySnapshotCheck\check | `@KernelLmx: empty_snapshot := 0, empty_token := 0` |
| `lmx-dev/kernel-3/tests/arrays.lm2:152` | method body: ArrayCheck\run | `size_t: product := 0U, unknown := 0U` |
| `lmx-dev/kernel-3/tests/arrays.lm2:170` | method body: ArrayCheck\unspecified | `size_t: none := 0U, i := 0U` |
| `lmx-dev/kernel-3/tests/catalogue_rows.lm2:85` | method body: CatalogueRows\read | `size_t: capacity := 4096U, bytes := 0U` |
| `lmx-dev/kernel-3/tests/catch_after_call.lm2:15` | method body: CatchAfterCall\run | `int: gotFirst := 0, betweenFirst := 0, afterFirst := 0, failedFirst := 0` |
| `lmx-dev/kernel-3/tests/catch_after_call.lm2:16` | method body: CatchAfterCall\run | `int: gotSecond := 0, betweenSecond := 0, afterSecond := 0, failedSecond := 0` |
| `lmx-dev/kernel-3/tests/catch_after_call_control.lm2:14` | method body: CatchAfterCallControl\run | `int: gotFirst := 0, betweenFirst := 0, afterFirst := 0, failedFirst := 0` |
| `lmx-dev/kernel-3/tests/catch_after_call_control.lm2:15` | method body: CatchAfterCallControl\run | `int: gotSecond := 0, betweenSecond := 0, afterSecond := 0, failedSecond := 0` |
| `lmx-dev/kernel-3/tests/catch_nested_blocks.lm2:18` | method body: CatchNestedBlocks\run | `int: count := 0, total := 0, loopHandled := 0, firstHandled := 0, secondHandled := 0` |
| `lmx-dev/kernel-3/tests/catch_nested_blocks_control.lm2:16` | method body: CatchNestedBlocks\run | `int: count := 0, total := 0, loopHandled := 0, firstHandled := 0, secondHandled := 0` |
| `lmx-dev/kernel-3/tests/extents.lm2:23` | method body: ExtentsCheck\run | `size_t: at := 0U, found := 0U, red := 0U` |
| `lmx-dev/kernel-3/tests/float_printer.lm2:101` | method body: FloatPrinterCheck\run | `@char: edges := "0 1 0x1p-149 0x1.fffffcp-127 0x1p-126 0x1.fffffep127 16777216 16777217 0.1 0.33333334"` |
| `lmx-dev/kernel-3/tests/fold_random.lm2:37` | method body: FoldRandomCheck\run | `size_t: differs := 0U` |
| `lmx-dev/kernel-3/tests/fold_random.lm2:38` | method body: FoldRandomCheck\run | `ulonglong: v1 := 0ULL, v2 := 0ULL, v3 := 0ULL, v4 := 0ULL` |
| `lmx-dev/kernel-3/tests/fold_random.lm2:39` | method body: FoldRandomCheck\run | `size_t: w1 := 0U, w2 := 0U, w3 := 0U, w4 := 0U` |
| `lmx-dev/kernel-3/tests/fold_random.lm2:40` | method body: FoldRandomCheck\run | `int: s1 := 0, s2 := 0, s3 := 0, s4 := 0` |
| `lmx-dev/kernel-3/tests/fold_random.lm2:1021` | method body: FoldRandomCheck\make | `size_t: count := 1U` |
| `lmx-dev/kernel-3/tests/fold_random.lm2:1026` | method body: FoldRandomCheck\make | `size_t: at := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:48` | method body: FoldRandomGen\gen | `size_t: obuf_used := 0U, obuf_room := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:51` | method body: FoldRandomGen\gen | `size_t: ncount := 0U, cur_class := 0U, pair_total := 60U, exact_total := 7U, kept_total := 8U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:52` | method body: FoldRandomGen\gen | `size_t: cond_gate := 1U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:149` | method body: FoldRandomGen\run | `size_t: k := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:164` | method body: FoldRandomGen\run | `size_t: pair_no := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:165` | method body: FoldRandomGen\run | `size_t: tree_root := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:166` | method body: FoldRandomGen\run | `size_t: tries := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:183` | method body: FoldRandomGen\run | `size_t: u_index := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:312` | method body: FoldRandomGen\make | `size_t: count := 1U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:317` | method body: FoldRandomGen\make | `size_t: at := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:352` | method body: FoldRandomGen\add | `size_t: digits_n := 1U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:656` | method body: FoldRandomGen\value | `size_t: t := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:657` | method body: FoldRandomGen\value | `ulonglong: b := 1ULL` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:685` | method body: FoldRandomGen\value | `size_t: t := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:686` | method body: FoldRandomGen\value | `ulonglong: b := 0ULL` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:726` | method body: FoldRandomGen\value | `ulonglong: b := 0ULL` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:761` | method body: FoldRandomGen\value | `size_t: right := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:787` | method body: FoldRandomGen\add | `size_t: prec := 0U` |
| `lmx-dev/kernel-3/tests/fold_random_gen.lm2:794` | method body: FoldRandomGen\add | `size_t: wrap := 0U` |
| `lmx-dev/kernel-3/tests/graph_dump.lm2:16` | method body: GraphDump\arena_structure | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/tests/graph_dump.lm2:196` | method body: GraphDump\fields | `size_t: total := 0U, i := 0U` |
| `lmx-dev/kernel-3/tests/kernel_lines_check.lm2:28` | method body: KernelLinesCheck\run | `size_t: at := 0U, files := 0U` |
| `lmx-dev/kernel-3/tests/kernel_lines_check.lm2:97` | method body: KernelLinesCheck\run | `size_t: key := 0U` |
| `lmx-dev/kernel-3/tests/kernel_lines_check.lm2:156` | method body: KernelLinesCheck\whole | `size_t: sign_count := 0U` |
| `lmx-dev/kernel-3/tests/kernel_lines_check.lm2:206` | method body: KernelLinesCheck\file | `size_t: i := 0U, number := 0U, sign_count := 0U` |
| `lmx-dev/kernel-3/tests/kernel_lines_check.lm2:333` | method body: KernelLinesCheck\check | `size_t: k := 0U, i := 0U` |
| `lmx-dev/kernel-3/tests/l1_emit_header.lm2:97` | method body: L1EmitHeaderCheck\run | `size_t: at := 0U, used := 0U` |
| `lmx-dev/kernel-3/tests/lexer.lm2:76` | method body: LexerCheck\compare | `size_t: at := 0U, files := 0U` |
| `lmx-dev/kernel-3/tests/losses.lm2:7` | DATA of Losses | `size_t: used := 0U, room := 0U` |
| `lmx-dev/kernel-3/tests/mail.lm2:227` | method body: MailCheck\selection | `@KernelArena: first_arena := 0, second_arena := 0` |
| `lmx-dev/kernel-3/tests/name_identity.lm2:101` | method body: NameIdentityCheck\body | `size_t: selves := 0U` |
| `lmx-dev/kernel-3/tests/numbers_pairs.lm2:22` | method body: NumbersPairsCheck\run | `size_t: failures := 0U` |
| `lmx-dev/kernel-3/tests/numbers_pairs.lm2:64` | method body: NumbersPairsCheck\show | `size_t: family_decimal := 0U, family_hex := 0U` |
| `lmx-dev/kernel-3/tests/numbers_pairs.lm2:117` | method body: NumbersPairsCheck\check | `size_t: bytes_same := 0U` |
| `lmx-dev/kernel-3/tests/numbers_pairs.lm2:126` | method body: NumbersPairsCheck\check | `size_t: verdict := 2U` |
| `lmx-dev/kernel-3/tests/ownership.lm2:526` | method body: OwnershipCheck\run_full_children | `size_t: capacity := 0U, filled := 0U` |
| `lmx-dev/kernel-3/tests/ownership.lm2:1005` | method body: OwnershipCheck\run_refused_allocations | `size_t: room := 0U, refused := 0U` |
| `lmx-dev/kernel-3/tests/parser_random.lm2:32` | method body: ParserRandomCheck\run | `size_t: failures := 0U, seed_index := 0U` |
| `lmx-dev/kernel-3/tests/parser_random.lm2:87` | method body: ParserRandomCheck\sequence | `size_t: text_used := 0U, text_room := 0U` |
| `lmx-dev/kernel-3/tests/parser_random.lm2:89` | method body: ParserRandomCheck\sequence | `size_t: dump_used := 0U, dump_room := 0U` |
| `lmx-dev/kernel-3/tests/parser_random.lm2:266` | method body: ParserRandomCheck\else | `size_t: go := 1U` |
| `lmx-dev/kernel-3/tests/parser_random.lm2:2190` | method body: ParserRandomCheck\size_t | `size_t: fr_i := 0U` |
| `lmx-dev/kernel-3/tests/parser_random.lm2:3246` | method body: ParserRandomCheck\draw | `size_t: code := 0U, tries := 0U` |
| `lmx-dev/kernel-3/tests/parser_set.lm2:116` | method body: ParserSetCheck\served | `size_t: at := 0U, failed := 0U` |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:32` | method body: ParserStreamCheck\cases | `size_t: at := 0U, found := 0U, unwritten := 0U, operations := 0U` |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:86` | method body: ParserStreamCheck\unescaped | `size_t: made := 0U, i := 0U` |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:114` | method body: ParserStreamCheck\signed | `size_t: i := 0U` |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:115` | method body: ParserStreamCheck\signed | `size_t: square_depth := 0U` |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:119` | method body: ParserStreamCheck\signed | `size_t: repeats := 0U` |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:238` | method body: ParserStreamCheck\files | `size_t: fence_size := 0U` |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:251` | method body: ParserStreamCheck\files | `size_t: absent_size := 0U` |
| `lmx-dev/kernel-3/tests/parser_stream.lm2:255` | method body: ParserStreamCheck\files | `size_t: long_size := 0U` |
| `lmx-dev/kernel-3/tests/physical.lm2:261` | method body: PhysicalCheck\stable | `size_t: i := 0U, k := 0U, chunks_before := 0U, chunks_after := 0U` |
| `lmx-dev/kernel-3/tests/platform_file.lm2:30` | method body: PlatformFileCheck\run | `size_t: count := 0U` |
| `lmx-dev/kernel-3/tests/platform_file.lm2:35` | method body: PlatformFileCheck\run | `size_t: known := 0U` |
| `lmx-dev/kernel-3/tests/reader_check.lm2:276` | method body: ReaderCheck\unescaped | `size_t: made := 0U, i := 0U` |
| `lmx-dev/kernel-3/tests/refused_catch_twice.lm2:11` | method body: RefusedCatchTwice\run | `int: value := 0` |
| `lmx-dev/kernel-3/tests/refused_throw_undeclared.lm2:11` | method body: RefusedThrowUndeclared\run | `int: value := 0` |
| `lmx-dev/kernel-3/tests/refused_throws_while.lm2:18` | method body: ThrowsWhile\run | `int: count := 0` |
| `lmx-dev/kernel-3/tests/repair_graph.lm2:9` | method body: RepairGraphCheck\run | `int: one := 1, two := 2` |
| `lmx-dev/kernel-3/tests/running.lm2:380` | method body: RunningCheck\write | `size_t: chunks := 0U` |
| `lmx-dev/kernel-3/tests/running.lm2:381` | method body: RunningCheck\write | `size_t: capacity := 0U` |
| `lmx-dev/kernel-3/tests/running.lm2:382` | method body: RunningCheck\write | `size_t: used := 0U` |
| `lmx-dev/kernel-3/tests/running.lm2:383` | method body: RunningCheck\write | `size_t: owned := 0U` |
| `lmx-dev/kernel-3/tests/syntax_check.lm2:82` | method body: SyntaxCheck\read | `size_t: capacity := 4096U, bytes := 0U` |
| `lmx-dev/kernel-3/tests/test_file.lm2:20` | method body: TestFile\read | `size_t: capacity := 4096U, bytes := 0U` |
| `lmx-dev/kernel-3/tests/thread.lm2:133` | method body: ThreadCheck\timing | `@KernelArena: parent_arena := 0, child_arena := 0` |
| `lmx-dev/kernel-3/tests/thread.lm2:169` | method body: ThreadCheck\zero_time | `@KernelArena: parent_arena := 0, child_arena := 0` |
| `lmx-dev/kernel-3/tests/thread.lm2:279` | method body: ThreadCheck\settle_mail | `@KernelArena: parent_arena := 0, child_arena := 0` |
| `lmx-dev/kernel-3/tests/thread.lm2:357` | method body: ThreadCheck\settle_refused | `@KernelArena: parent_arena := 0, child_arena := 0` |
| `lmx-dev/kernel-3/tests/thread_methods.lm2:42` | method body: ThreadMethodsCheck\all | `@KernelArena: parent_arena := 0, child_arena := 0` |
| `lmx-dev/kernel-3/tests/throws_depth.lm2:53` | method body: ThrowsDepth\run | `int: hit := 0, again := 0` |
| `lmx-dev/kernel-3/tests/throws_depth_control.lm2:41` | method body: ThrowsDepth\run | `int: hit := 0, again := 0` |
| `lmx-dev/kernel-3/tests/throws_in_argument.lm2:27` | method body: ThrowsInArgument\run | `int: x := -7, handled := 0` |
| `lmx-dev/kernel-3/tests/throws_in_argument_control.lm2:24` | method body: ThrowsInArgumentControl\run | `int: x := -7, handled := 0, r := 0` |
| `lmx-dev/kernel-3/tests/throws_in_condition.lm2:21` | method body: ThrowsInCondition\run | `int: taken := 0, other := 0, handled := 0` |
| `lmx-dev/kernel-3/tests/throws_in_condition_control.lm2:18` | method body: ThrowsInConditionControl\run | `int: taken := 0, other := 0, handled := 0, r := 0` |
| `lmx-dev/kernel-3/tests/throws_in_sum.lm2:20` | method body: ThrowsInSum\run | `int: x := -7, handled := 0` |
| `lmx-dev/kernel-3/tests/throws_in_sum_control.lm2:17` | method body: ThrowsInSumControl\run | `int: x := -7, handled := 0, r := 0` |
| `lmx-dev/kernel-3/tests/throws_in_two.lm2:26` | method body: ThrowsInTwo\run | `int: x := -7, firstHandled := 0, secondHandled := 0` |
| `lmx-dev/kernel-3/tests/throws_in_two_control.lm2:22` | method body: ThrowsInTwoControl\run | `int: x := -7, firstHandled := 0, secondHandled := 0, a := 0, b := 0` |
| `lmx-dev/kernel-3/tests/throws_propagate.lm2:20` | method body: ThrowsPropagate\run | `int: got := -1, handled := 0` |
| `lmx-dev/kernel-3/tests/throws_propagate.lm2:31` | method body: ThrowsPropagate\run | `int: chosenGot := -1, chosenHandled := 0` |
| `lmx-dev/kernel-3/tests/throws_propagate_control.lm2:17` | method body: ThrowsPropagateControl\run | `int: got := -1, handled := 0` |
| `lmx-dev/kernel-3/tests/throws_propagate_control.lm2:27` | method body: ThrowsPropagateControl\run | `int: chosenGot := -1, chosenHandled := 0` |
| `lmx-dev/kernel-3/tests/throws_value.lm2:24` | method body: Block98Hello\run | `int: first := 0, second := 0` |
| `lmx-dev/kernel-3/tests/throws_value_taken.lm2:28` | method body: TakenHello\run | `int: first := -3, second := 0` |
| `lmx-dev/kernel-3/tests/walk_check.lm2:127` | method body: WalkCheck\walked | `size_t: lines := 0U, tree_end := 0U, at := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:38` | method body: WalkRandomGen\gen | `size_t: obuf_used := 0U, tbuf_used := 0U, hbuf_used := 0U, fallbacks := 0U, refused := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:39` | method body: WalkRandomGen\gen | `longlong: tval := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:40` | method body: WalkRandomGen\gen | `size_t: evwhy := 0U, tsfx := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:73` | method body: WalkRandomGen\run | `size_t: k := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:152` | method body: WalkRandomGen\add | `size_t: at := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:180` | method body: WalkRandomGen\write | `ulonglong: mag := 0ULL` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:185` | method body: WalkRandomGen\write | `size_t: len := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:353` | method body: WalkRandomGen\value | `size_t: at := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:354` | method body: WalkRandomGen\value | `longlong: sign := 1LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:355` | method body: WalkRandomGen\value | `longlong: acc := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:356` | method body: WalkRandomGen\value | `size_t: ndig := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:458` | method body: WalkRandomGen\make | `longlong: v := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:505` | method body: WalkRandomGen\build | `size_t: opn := 3U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:603` | method body: WalkRandomGen\build | `size_t: mixedcond := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:631` | method body: WalkRandomGen\build | `size_t: opn := 3U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:635` | method body: WalkRandomGen\build | `size_t: computed := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:639` | method body: WalkRandomGen\build | `longlong: litval := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:692` | method body: WalkRandomGen\build | `size_t: it := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:693` | method body: WalkRandomGen\build | `size_t: okflag := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:737` | method body: WalkRandomGen\build | `size_t: turn := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:738` | method body: WalkRandomGen\build | `size_t: okflag := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:751` | method body: WalkRandomGen\build | `size_t: t2 := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:811` | method body: WalkRandomGen\build | `size_t: ip := 3U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:812` | method body: WalkRandomGen\build | `size_t: iq := 3U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:813` | method body: WalkRandomGen\build | `size_t: k := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:1064` | method body: WalkRandomGen\build | `size_t: opn := 3U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:1199` | method body: WalkRandomGen\write | `size_t: i := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:1231` | method body: WalkRandomGen\write | `size_t: m := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:1263` | method body: WalkRandomGen\write | `size_t: s := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen.lm2:1316` | method body: WalkRandomGen\write | `size_t: fail2 := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:38` | method body: WalkV3Gen\gen | `size_t: obuf_used := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:40` | method body: WalkV3Gen\gen | `longlong: x0 := 0LL, n0 := 0LL, nl0 := 0LL, y0 := 0LL, c0 := 0LL, c1 := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:80` | method body: WalkV3Gen\run | `size_t: m := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:123` | method body: WalkV3Gen\run | `size_t: k := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:167` | method body: WalkV3Gen\add | `size_t: at := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:180` | method body: WalkV3Gen\write | `ulonglong: mag := 0ULL` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:185` | method body: WalkV3Gen\write | `size_t: len := 1U` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:215` | method body: WalkV3Gen\open | `size_t: at := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:222` | method body: WalkV3Gen\line | `size_t: at := 0U` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:243` | method body: WalkV3Gen\write | `longlong: ctl := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:244` | method body: WalkV3Gen\write | `longlong: nw := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:272` | method body: WalkV3Gen\write | `longlong: ny := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:297` | method body: WalkV3Gen\write | `longlong: ny := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:322` | method body: WalkV3Gen\write | `longlong: nx := 0LL` |
| `lmx-dev/kernel-3/tests/walk_random_gen3.lm2:364` | method body: WalkV3Gen\write | `longlong: nx := 0LL` |
| `lmx-dev/kernel-3/tests/writer_marks.lm2:18` | method body: WriterMarksCheck\run | `size_t: at := 0U` |
| `lmx-dev/kernel-3/tests/writer_marks.lm2:61` | method body: WriterMarksCheck\records | `size_t: at := 0U, cursor := 0U, first := 0U, second := 0U, name := 0U, name_count := 0U, scan := 0U` |
