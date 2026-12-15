# Опись собственных мест L1 на 09835dbb

Промежуточная source-only опись для OPUS-TO-TERRA-K3-FRAMES-1215-01. Основа — опубликованный `09835dbb2bb75b909ffe231a21e543f8e9e2d580`; номера строк относятся к ней. Перечислены вызовы прямых соседних методов без actuals, которые присваивают имена DATA общего владельца. Вложенные помощники с собственным промежуточным владельцем не приравниваются к прямым соседям: используемые ими внешние места требуют отдельной проверки связывания. Опись не является доказательством исполнения или завершённой миграции.

| Файл | Владелец | Вызывающий и строка вызова | Соседний метод | Изменяемые формалы и строки записи | Состояние переживает вызовы верхнего уровня |
| --- | --- | --- | --- | --- | --- |
| `lmx-dev/kernel-3/kernel/l1_cname.lm2` | `L1CName` | `name`:122 | `begin`:13 | `out@16;room@15;used@14`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` | `L1EmitDecl` | `signature_text`:643 | `begin`:99 | `out@102;room@101;used@100`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` | `L1EmitDecl` | `declaration_text`:650 | `begin`:99 | `out@102;room@101;used@100`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` | `L1EmitDecl` | `struct_def_text`:729 | `begin`:99 | `out@102;room@101;used@100`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` | `L1EmitDecl` | `struct_forward_text`:734 | `begin`:99 | `out@102;room@101;used@100`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` | `L1EmitDecl` | `fnptr_def_text`:739 | `begin`:99 | `out@102;room@101;used@100`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` | `L1EmitDecl` | `type_alias_text`:744 | `begin`:99 | `out@102;room@101;used@100`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` | `L1EmitDecl` | `enum_def_text`:749 | `begin`:99 | `out@102;room@101;used@100`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2` | `L1EmitDecl` | `prototype_text`:754 | `begin`:99 | `out@102;room@101;used@100`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2` | `L1EmitExpr` | `literal_text`:588 | `begin`:116 | `out@119;room@118;used@117`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2` | `L1EmitExpr` | `expr_text`:1188 | `begin`:116 | `out@119;room@118;used@117`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2` | `L1EmitExpr` | `actuals_text`:1220 | `begin`:116 | `out@119;room@118;used@117`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2` | `L1EmitExpr` | `run`:1044 | `close`:206 | `count@210;deref_state@216,218;last_kind@215`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2` | `L1EmitExpr` | `expr_text`:1200 | `run`:1039 | `failed@1055,1070`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2` | `L1EmitExpr` | `actuals_text`:1231 | `run`:1039 | `failed@1055,1070`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `method_text\text`:213 | `begin`:70 | `out@73;room@72;used@71`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:378 | `begin`:70 | `out@73;room@72;used@71`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:388 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:392 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:404 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:409 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:420 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:426 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:432 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:448 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:452 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:457 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` | `L1EmitFn` | `unit_text`:459 | `unit_begin`:174 | `failed@186;name_capacity@185;name_count@184;names@183;stack@189;stack_count@190;stack_room@191`  Да — `names`, `failed`, `stack`; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_header.lm2` | `L1EmitHeader` | `write`:24 | `begin`:35 | `out@38;room@37;used@36`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2` | `L1EmitStmt` | `block_text`:873 | `begin`:101 | `out@104;room@103;used@102`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_receivers.lm2` | `L1Receivers` | `include_text`:223 | `begin`:57 | `out@60;room@59;used@58`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_receivers.lm2` | `L1Receivers` | `include_unit_text`:228 | `begin`:57 | `out@60;room@59;used@58`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_receivers.lm2` | `L1Receivers` | `tls_unit_text`:247 | `begin`:57 | `out@60;room@59;used@58`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_receivers.lm2` | `L1Receivers` | `layout_unit_text`:299 | `begin`:57 | `out@60;room@59;used@58`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_text.lm2` | `L1Text\sink` | `ident_job`:290 | `begin`:180 | `out@183;room@182;used@181`  Не установлено; см. внешние вызовы ниже |
| `lmx-dev/kernel-3/kernel/l1_text.lm2` | `L1Text\sink` | `c99_job`:297 | `begin`:180 | `out@183;room@182;used@181`  Не установлено; см. внешние вызовы ниже |

Выявлено вызовов-кандидатов: **36**. Требуется дочитать области видимости и проверить использование формалов после вызова; строки не выдаются за native-свидетельство.

Дополнительная граница: `L1EmitFn\unit_begin` вызывается не только из `unit_text`, но и извне: `tests/forms.lm2:119`, `tests/l1_emit_fn.lm2:111`, `tests/lower.lm2:236`, `tests/lower_case.lm2:228`, `tests/lower_control_roundtrip.lm2:130`, `tests/lower_run.lm2:138`. `lower_case.lm2` исключён из этого среза. Сохранение публичного пути и владельца вынесено Opus через Sol.

## Внешние вызывающие и граница жизни DATA

В `L1EmitFn` межвызовное удержание состояния единицы (`names`, `failed`, `stack`) остаётся открытой архитектурной границей ARCH2; публичный `unit_begin` сохраняется. Перечислены фактические квалифицированные обращения на базовом SHA. Для остальных групп межвызовное сохранение в этой описи не доказано и не отвергается. Сами возвращённые указатели на буфер и внешние указатели результатов отдельно не являются доказательством хранения DATA между вызовами.

- `L1CName`: `lmx-dev/kernel-3/kernel/l1_callee.lm2` (61 `name`); `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` (264 `name`, 272 `name`, 414 `name`).
- `L1EmitDecl`: `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` (203 `signature_text`, 237 `signature_text`, 367 `code_child\check`); `lmx-dev/kernel-3/kernel/l1_emit_header.lm2` (257 `type_alias_text`, 270 `struct_forward_text`, 283 `enum_def_text`, 315 `struct_def_text`, 322 `fnptr_def_text`, 356 `prototype_text`); `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2` (469 `declaration_text`); `lmx-dev/kernel-3/kernel/l1_receivers.lm2` (268 `declaration_text`); `lmx-dev/kernel-3/kernel/l1_unit.lm2` (76 `code_child\check`); `lmx-dev/kernel-3/tests/l1_emit_decl.lm2` (44 `struct_def_text`, 48 `struct_forward_text`, 58 `struct_def_text`, 68 `fnptr_def_text`, 78 `type_alias_text`, 85 `type_alias_text`, 95 `struct_def_text`, 108 `enum_def_text`, 118 `enum_def_text`, 129 `enum_def_text`, 138 `enum_def_text`, 147 `enum_def_text`, 157 `enum_def_text`, 166 `enum_def_text`, 179 `prototype_text`, 190 `struct_def_text`, 201 `struct_def_text`, 211 `prototype_text`, 222 `prototype_text`).
- `L1EmitExpr`: `lmx-dev/kernel-3/kernel/l1_emit_stmt.lm2` (306 `expr_text`, 354 `expr_text`, 376 `expr_text`, 481 `literal_text`, 483 `expr_text`, 535 `actuals_text`, 546 `expr_text`, 724 `expr_text`, 812 `expr_text`); `lmx-dev/kernel-3/tests/l1_emit_expr.lm2` (48 `expr_text`, 72 `expr_text`).
- `L1EmitFn`: `lmx-dev/kernel-3/kernel/l1_unit.lm2` (25 `unit_text`, 31 `unit_text`); `lmx-dev/kernel-3/tests/forms.lm2` (119 `unit_begin`); `lmx-dev/kernel-3/tests/l1_emit_fn.lm2` (50 `c_name_of`, 57 `c_name_of`, 58 `c_name_of`, 85 `unit_text`, 99 `function_text`, 105 `function_text`, 111 `unit_begin`, 120 `function_text`, 137 `function_text`, 146 `unit_text`); `lmx-dev/kernel-3/tests/lower.lm2` (236 `unit_begin`); `lmx-dev/kernel-3/tests/lower_case.lm2` (228 `unit_begin`); `lmx-dev/kernel-3/tests/lower_control_roundtrip.lm2` (130 `unit_begin`); `lmx-dev/kernel-3/tests/lower_run.lm2` (138 `unit_begin`).
- `L1EmitHeader`: `lmx-dev/kernel-3/kernel/l1_unit.lm2` (22 `write`); `lmx-dev/kernel-3/tests/l1_emit_header.lm2` (126 `write`, 147 `write`, 161 `write`, 190 `write`).
- `L1EmitStmt`: `lmx-dev/kernel-3/kernel/l1_emit_fn.lm2` (209 `block_text`); `lmx-dev/kernel-3/tests/l1_control_flow.lm2` (48 `block_text`); `lmx-dev/kernel-3/tests/l1_emit_stmt.lm2` (49 `block_text`, 73 `block_text`).
- `L1Receivers`: `lmx-dev/kernel-3/kernel/l1_emit_header.lm2` (244 `include_text`); `lmx-dev/kernel-3/kernel/l1_unit.lm2` (38 `tls_unit_text`, 44 `atomic_text\unit`); `lmx-dev/kernel-3/tests/l1_receivers.lm2` (51 `include_unit_text`, 58 `layout_unit_text`, 65 `layout_unit_text`, 72 `tls_unit_text`, 106 `layout_unit_text`).
- `L1Text\sink`: `lmx-dev/kernel-3/tests/l1_text.lm2` (40 `ident_job`, 43 `ident_job`, 46 `ident_job`, 48 `c99_job`).

## Архивные хеши, обнаруженные до переноса

При проверке основы `09835dbb` у 12 записей `sourceSha256` в `restoration_manifest.json` обнаружено несовпадение с байтами `lmx-dev/old/kernel-draft`: `kernel/{callback,executor,literal,parser,parser_service,thread}.lm2` и `tests/{binding_draft,callback,executor,lower_draft,parser_output,printer}.lm2`. По проверке Opus эти 12 архивных файлов побайтно совпадают с коммитом архивации `83234535a`, и после архивации они не изменялись; неверны исторические значения в описи. Архив и эти исторические значения данным срезом не изменяются. Для S по решению Opus проверяются активные хеши обоих манифестов и отсутствие изменений в `lmx-dev/old`; исторический `sourceSha256` не является условием этих ворот.
