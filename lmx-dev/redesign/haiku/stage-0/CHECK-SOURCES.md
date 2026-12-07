# Список проверочных исходников новой линии (раздел 5 плана этапа 0)

Исполнитель: Haiku. Источник: пакеты автора в [`tests/`](../../../../tests/) и примеры
[`docs/spec/examples/`](../../../../docs/spec/examples/). Программы — `.lm2`, `.lmx`, `.lm3`, `.lm1`.

**Как получены столбцы.** «Отвергаемые формы» — построчное сканирование каждой программы по шести строкам
[§0.8 формы, которые отвергает ворота](../../../../docs/spec/L2_L3_CODING_INSTRUCTION.md#form-gate) и по
списку носителей [`BANNED.txt`](../../../../lmx-dev/gate/BANNED.txt) (комментарии и строки пропущены;
сканер `check_sources_scan.py` (в этой папке), результат `CHECK-SOURCES-SCAN.json`). Строка 6 §0.8
(фиксированный предел) в программах автора не отвергаемая форма: массив с литеральной протяжённостью
(`[2][2][2]int: arr`) — действующая префиксная форма; предел таблицы ядра проверяет ворота только в `src/`.
Ограничение сканера: строка 2 §0.8 проверяется частично (тип после основы и `T[...]:`); «отдельное слово типа между именем и значением» и «приведение к такому типу» не сканируются. Строка 6 учитывается только как сведение; в программах автора фиксированная протяжённость массива — действующая форма.
Ожидания выводятся из правил документов, а не из прогона: программа не запускалась. Этап — тот, на
котором по [плану работ](../../../../work_plan.md#stages) появляется её тема; для тем, которые план
не называет прямо, этап назначен по имени пакета и отмечен как «по имени пакета».

## Итог

| Статус | Пакетов |
| --- | ---: |
| current | 42 |
| discarded | 3 |
| history | 17 |
| negative example | 3 |
| not current | 12 |
| retired | 2 |
| всего | 79 |

Программ всего: 2749.

## Пакеты

| Пакет | Программ | Отвергаемые формы (сканирование) | Статус | Правило, снимающее форму | Ожидание по правилам | Этап | Тема |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| `tests/array_pointer_revision/src` | 9 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 1 storage, 4 pointers (arrays and pointers; тема в плане) | arrays and pointers |
| `tests/catch_groups/src` | 2 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (catch and throw on the common call model; тема в плане) | catch and throw on the common call model |
| `tests/doc_examples/retired/src` | 971 | R3 private receiver 1469 | retired | not in the check set: retired revision of the author's examples | not checked; kept as history | none | retired revision of the author's examples |
| `tests/doc_examples/src` | 488 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 semantics, 2 parse (observations of the author's documents; тема в плане) | observations of the author's documents |
| `tests/draft_examples/src/com.mtk.map/examples` | 2 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 5 (message cases; тема в плане) | message cases |
| `tests/draft_examples/src/com.mtk.map/p0` | 2 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 2 (P0 parser cases; тема в плане) | P0 parser cases |
| `tests/draft_examples/src/core_catalog` | 1 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 7 (catalogue wrappers (API); тема в плане) | catalogue wrappers (API) |
| `tests/draft_examples/src/runtime_server` | 3 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 7 (runtime server (API for agents); тема в плане) | runtime server (API for agents) |
| `tests/history/source_mirrors_2026-12-02_v5/draft_examples/src/com.mtk.map/examples` | 2 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/history/source_mirrors_2026-12-02_v5/draft_examples/src/com.mtk.map/p0` | 2 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/history/source_mirrors_2026-12-02_v5/draft_examples/src/core_catalog` | 1 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/history/source_mirrors_2026-12-02_v5/draft_examples/src/runtime_server` | 1 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/history/source_mirrors_2026-12-02_v5/l2/current/data_frames/src` | 1 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/history/source_mirrors_2026-12-02_v5/parser/current/data_frames` | 1 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/history/source_mirrors_2026-12-02_v5/parser/current/dynamic_binding` | 3 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/current/bits` | 3 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 1 (primitive values (records); тема в плане) | primitive values (records) |
| `tests/l2/current/cdoor` | 3 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 3 (record of the C interface (cdoor); тема в плане) | record of the C interface (cdoor) |
| `tests/l2/current/data_frames/src` | 12 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (DATA frames; тема в плане) | DATA frames |
| `tests/l2/current/lib` | 1 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (qualified pointers (pointer semantics); тема в плане) | qualified pointers (pointer semantics) |
| `tests/l2/current/native_pending` | 1 | R4 predef: 5, R5 carrier LMX_WALK_OP_* 12, R5 carrier LmxOp 2 | not current (1 of 1 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h; CORE 0.2 and ban list: a carrier identifier (LmxOp, LMX_WALK_OP_*) | record of the C interface (cdoor, stage 3); walk over the common graph (stage 4 interpreter) | 3 (cdoor record for predef:); 4 (walk of the graph); 4 (native pending call with walk operations (LmxOp); по имени пакета) | native pending call with walk operations (LmxOp) |
| `tests/l2/current/native_pending/call` | 1 | R4 predef: 3 | not current (1 of 1 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h | record of the C interface (cdoor, stage 3) | 3 (cdoor record for predef:); 4 (call semantics; тема в плане) | call semantics |
| `tests/l2/current/native_pending/child` | 1 | R4 predef: 3 | not current (1 of 1 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h | record of the C interface (cdoor, stage 3) | 3 (cdoor record for predef:); 5 (child Thread; тема в плане) | child Thread |
| `tests/l2/current/native_pending/lib` | 6 | R4 predef: 2 | not current (1 of 6 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h | record of the C interface (cdoor, stage 3) | 3 (cdoor record for predef:); 6 (library; тема в плане) | library |
| `tests/l2/current/native_pending/mail` | 1 | R4 predef: 3 | not current (1 of 1 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h | record of the C interface (cdoor, stage 3) | 3 (cdoor record for predef:); 5 (mail between Threads; тема в плане) | mail between Threads |
| `tests/l2/current/native_pending/manager` | 1 | R4 predef: 5 | not current (1 of 1 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h | record of the C interface (cdoor, stage 3) | 3 (cdoor record for predef:); 5 (manager of Threads; тема в плане) | manager of Threads |
| `tests/l2/current/native_pending/settle` | 1 | R4 predef: 11 | not current (1 of 1 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h | record of the C interface (cdoor, stage 3) | 3 (cdoor record for predef:); 5 (settle of a Message (collection); тема в плане) | settle of a Message (collection) |
| `tests/l2/current/native_pending/sha` | 2 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 6 (library: SHA-256 vectors; тема в плане) | library: SHA-256 vectors |
| `tests/l2/current/native_pending/timing` | 1 | R4 predef: 4 | not current (1 of 1 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h | record of the C interface (cdoor, stage 3) | 3 (cdoor record for predef:); 5 (threads and time; тема в плане) | threads and time |
| `tests/l2/current/os` | 13 | R4 predef: 1 | not current (1 of 13 programs) | 0.8 row 4: a predef: header or a file .lm1 / .c / .h | record of the C interface (cdoor, stage 3) | 3 (cdoor record for predef:); 3 (os: branches; по имени пакета) | os: branches |
| `tests/l2/current/os_twins` | 22 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 3 (os: branches (only the explicit target's branch is translated); по имени пакета) | os: branches (only the explicit target's branch is translated) |
| `tests/l2/current/rr2` | 3 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (merge of qualified values (copy and merge); тема в плане) | merge of qualified values (copy and merge) |
| `tests/l2/current/suite` | 2 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 3 (entry programs of the suite (first build entry); тема в плане) | entry programs of the suite (first build entry) |
| `tests/l2/history/array_link_revision_2026-12-02/src/native_pending` | 1 | R4 predef: 5, R5 carrier LMX_WALK_OP_* 12, R5 carrier LmxOp 2 | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/array_link_revision_2026-12-02/src/native_pending/call` | 1 | R4 predef: 3 | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/array_link_revision_2026-12-02/src/native_pending/child` | 1 | R4 predef: 3 | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/array_link_revision_2026-12-02/src/native_pending/lib` | 2 | R4 predef: 2 | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/array_link_revision_2026-12-02/src/native_pending/manager` | 1 | R4 predef: 5 | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/array_link_revision_2026-12-02/src/native_pending/settle` | 1 | R4 predef: 11 | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/array_link_revision_2026-12-02/src/os` | 6 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/array_link_revision_2026-12-02/src/os_twins` | 6 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/array_link_revision_2026-12-02/src/rr2` | 2 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/l2/history/call_data_revision_2026-11-30/rr2` | 1 | none | history | not in the check set: history of an older revision | not checked; kept as history | none | history of an older revision |
| `tests/lmx_link_revision/src` | 10 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (links, splices and names; по имени пакета) | links, splices and names |
| `tests/parser/current` | 597 | R2 type after base 2 | not current (2 of 597 programs) | 0.8 row 2: a type constructor after its base (T[...]: or T@:) | prefix type forms ([]T: a, @T: p), stage 2 parser acceptance | 2 (prefix form); 2 (parser acceptance set of the author (grammar, P0 and clean graph); тема в плане) | parser acceptance set of the author (grammar, P0 and clean graph) |
| `tests/parser/current/call_data_revision` | 52 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 2 parse, 4 semantics (call and DATA revision; тема в плане) | call and DATA revision |
| `tests/parser/current/data_frames` | 12 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 2 parse, 4 semantics (DATA frames; тема в плане) | DATA frames |
| `tests/parser/current/dynamic_binding` | 12 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 2 parse, 4 semantics (dynamic binding; тема в плане) | dynamic binding |
| `tests/parser/current/imported_revision_2026-12-01/src` | 55 | R2 type after base 1, R4 predef: 8 | not current (7 of 55 programs) | 0.8 row 2: a type constructor after its base (T[...]: or T@:); 0.8 row 4: a predef: header or a file .lm1 / .c / .h | prefix type forms ([]T: a, @T: p), stage 2 parser acceptance; record of the C interface (cdoor, stage 3) | 2 (prefix form); 3 (cdoor record for predef:); 2 parse; 3 for predef (imported revision of the parser tests; тема в плане) | imported revision of the parser tests |
| `tests/parser/current/prefix_revision_2026-12-01` | 1 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 2 (prefix type forms (parser); тема в плане) | prefix type forms (parser) |
| `tests/parser/imported/01-old-worked/tests` | 101 | R1 call with three arguments 1 | not current (1 of 101 programs) | 0.8 row 1: a definition fn/sub, fncall, call with three arguments, data\ step | structural call and DATA (stage 3 translates the structural call; fn/sub are replaced by methods) | 3 (structural call); 2 (parser tests imported from the former line (P0 accepts, grammar); тема в плане) | parser tests imported from the former line (P0 accepts, grammar) |
| `tests/parser/imported/01-old-worked/tests/fixtures` | 3 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 2 (parser tests imported from the former line (P0 accepts, grammar); тема в плане) | parser tests imported from the former line (P0 accepts, grammar) |
| `tests/parser/imported/01-old-worked/tests/p0_tree_contract` | 17 | none | discarded | CORE 0.2 #12 (the P0 tree as a second input is removed) | not carried: the clean graph replaces the P0 tree check (stage 2) | none | P0 tree as a second input of the translator: CORE 0.2 #12 removes it |
| `tests/parser/imported/02-lingvamyxa/tests` | 4 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 2 (parser tests imported from the former line (P0 accepts, grammar); тема в плане) | parser tests imported from the former line (P0 accepts, grammar) |
| `tests/parser/imported/02-lingvamyxa/tests/l1` | 1 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 3 (L1 expressions of the former line (translator, L1 to C); тема в плане) | L1 expressions of the former line (translator, L1 to C) |
| `tests/parser/imported/02-lingvamyxa/tests/p0_tree_contract` | 8 | none | discarded | CORE 0.2 #12 (the P0 tree as a second input is removed) | not carried: the clean graph replaces the P0 tree check (stage 2) | none | P0 tree as a second input of the translator: CORE 0.2 #12 removes it |
| `tests/parser/imported/03-l1/tests/p0_tree_contract` | 15 | none | discarded | CORE 0.2 #12 (the P0 tree as a second input is removed) | not carried: the clean graph replaces the P0 tree check (stage 2) | none | P0 tree as a second input of the translator: CORE 0.2 #12 removes it |
| `tests/required_actual` | 1 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (required actuals (explicit actual of each call); тема в плане) | required actuals (explicit actual of each call) |
| `tests/required_actual/rows` | 16 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (required actuals (explicit actual of each call); тема в плане) | required actuals (explicit actual of each call) |
| `tests/spec_revision_examples/retired/src` | 32 | none | retired | not in the check set: retired revision of the spec examples | not checked; kept as history | none | retired revision of the spec examples |
| `tests/spec_revision_examples/src` | 43 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (revision examples of the specification; по имени пакета) | revision examples of the specification |
| `docs/spec/examples` | 1 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (catch example at the root of the examples; по имени пакета) | catch example at the root of the examples |
| `docs/spec/examples/array_expressions` | 7 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 6 (array expressions and tensor-like operations; по имени пакета) | array expressions and tensor-like operations |
| `docs/spec/examples/array_expressions/doc_examples/src` | 8 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 6 (array expressions and tensor-like operations; по имени пакета) | array expressions and tensor-like operations |
| `docs/spec/examples/array_expressions/negative` | 1 | none | negative example (expected refusal) | negative example: the README of its folder names the expected refusal | refusal recorded in the README of the example folder (expected refusal, NOT_RUN) | 6 (array expressions and tensor-like operations; по имени пакета) | array expressions and tensor-like operations |
| `docs/spec/examples/array_storage` | 15 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 1 (arrays: storage and flat coordinates (records); тема в плане) | arrays: storage and flat coordinates (records) |
| `docs/spec/examples/array_storage/doc_examples/src` | 23 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 1 (arrays: storage and flat coordinates (records); тема в плане) | arrays: storage and flat coordinates (records) |
| `docs/spec/examples/array_storage/negative` | 8 | none | negative example (expected refusal) | negative example: the README of its folder names the expected refusal | refusal recorded in the README of the example folder (expected refusal, NOT_RUN) | 1 (arrays: storage and flat coordinates (records); тема в плане) | arrays: storage and flat coordinates (records) |
| `docs/spec/examples/assignment_forms` | 17 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (assignment forms; по имени пакета) | assignment forms |
| `docs/spec/examples/assignment_forms/doc_examples/src` | 23 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (assignment forms; по имени пакета) | assignment forms |
| `docs/spec/examples/assignment_forms/negative` | 6 | none | negative example (expected refusal) | negative example: the README of its folder names the expected refusal | refusal recorded in the README of the example folder (expected refusal, NOT_RUN) | 4 (assignment forms; по имени пакета) | assignment forms |
| `docs/spec/examples/data_frames` | 12 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (DATA frames; тема в плане) | DATA frames |
| `docs/spec/examples/data_frames/doc_examples/src` | 12 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (DATA frames; тема в плане) | DATA frames |
| `docs/spec/examples/dynamic_binding` | 9 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (dynamic binding; тема в плане) | dynamic binding |
| `docs/spec/examples/dynamic_binding/doc_examples/src` | 9 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 4 (dynamic binding; тема в плане) | dynamic binding |
| `docs/spec/examples/expression_slices` | 10 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 6 (expression slices; тема в плане) | expression slices |
| `docs/spec/examples/expression_slices/doc_examples/src` | 10 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 6 (expression slices; тема в плане) | expression slices |
| `docs/spec/examples/lmx_expression_revision` | 3 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 6 (expression revision; тема в плане) | expression revision |
| `docs/spec/examples/operator_depth` | 5 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 6 (operator depth; по имени пакета) | operator depth |
| `docs/spec/examples/operator_depth/doc_examples/src` | 5 | none | current | - | accepted by the grammar of the current forms (no form of CORE 0.8 is used) | 6 (operator depth; по имени пакета) | operator depth |

