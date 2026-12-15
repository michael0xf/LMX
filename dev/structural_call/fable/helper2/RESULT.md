# Опись мест в коде для проверки дизайна структурного вызова

To: fable_pc. From: helper. Request ID: FABLE-HELPER-STRUCTCALL-INV-20261129-02.
Только чтение; записи только в этом каталоге; сборки, трансляторы, lmx-dev и меняющие дерево команды git не запускались.
Черновик дизайна Opus (`build2/opus-lead-20261129/DESIGN-STRUCTURAL-CALL.md`) не читался — опись делается по коду.

---

## Д1. Слово `independent` в исходниках

Метод подсчёта: `git ls-files '*.lm2' '*.lm3' '*.lmx'` вне `steps/`; строка относится к классу QUAL (в тексте есть `independent:`), LIT (проверка литерала `"independent"`), или prose (английское слово в комментарии/сообщении). Классификация по строкам: dev/structural_call/fable/helper2/d1_rows.txt (сырые строки всех трёх классов).

Сводка по областям (строк):

| Область | QUAL (`independent:`) | LIT (`"independent"`) | prose |
| --- | --- | --- | --- |
| dev/l2src_sandbox (отслеживаемая копия l2src) | 179 | 7 | 223 |
| dev (прочее) | 0 | 0 | 9 |
| docs (вся документация) | 27 | 0 | 355 |
| l2src (верхний уровень, ядро) | 98 | 0 | 104 |
| selfbuild (исходники + tests) | 29 | 18 | 146 |
| tests/l2 | 6 | 0 | 0 |
| tests/doc_examples | 4 | 0 | 0 |
| tests (прочее) | 3 | 0 | 3 |
| tools | 5 | 0 | 30 |

Отдельно по заданным областям: `tests/graph` = selfbuild/tests/graph (см. ниже); `tests/dyn` — попаданий 0 (grep `independent` по tests/dyn — 0 строк; просмотрены tests/dyn/*.lm2 из git ls-files); `tests/doc_examples` — 4 QUAL; `selfbuild` — 29 QUAL + 18 LIT (из них tests/graph — см. таблицу ниже).

Реальные кодовые употребления (QUAL) по формам.

Над Structure (модификатор над именованным объявлением Structure):

| Файл | Строка | Дословная строка | Форма |
| --- | --- | --- | --- |
| docs/spec/patterns/03_domain_and_persistence/examples/lmx/018_data_mapper.lm3 | 1 | independent: AccountData: | голый Name:; independent в одиночку |
| docs/spec/patterns/03_domain_and_persistence/examples/lmx/023_dto.lm3 | 1 | independent: AccountDto: | голый Name: |
| docs/spec/patterns/04_events_and_consistency/examples/lmx/057_claim_check.lm3 | 1 | independent: TicketData: | голый Name: |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 3050 | independent: RxSlotPatch: | голый Name: |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 4365 | independent: AndData: | голый Name: |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10096 | independent: RxStructureSample: | голый Name: |
| docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx | 10101 | independent: RxAdditionSample: | голый Name: |
| docs/spec/patterns/LMX_Fn_Receivers/examples/structure_examples.lmx | 3, 8 | independent: RxStructureSample: / independent: RxAdditionSample: | голый Name: |
| docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx | 405 | independent: AndData: | голый Name: |
| docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx | 66 | independent: RxSlotPatch: | голый Name: |

Примечание к строкам docs/spec/patterns: рабочее дерево несёт незакоммиченную правку LMX_Receivers.lmx (`git diff HEAD` — 2154 вставок, 2480 удалений), поэтому номера строк даны по рабочему дереву на момент описи (проверены grep -n 2026-11-29); в зеркалах docs/tasks/27-Nov/28-Nov номера старые (например, 3147/4501/10418/10423 в копии 28-Nov).
| tests/doc_examples/src/03_domain_and_persistence__018_data_mapper_comparision.b01.lm3 | 1 | independent: AccountData: | corpus-копия 018 |
| tests/doc_examples/src/03_domain_and_persistence__023_dto_comparision.b01.lm3 | 1 | independent: AccountDto: | corpus-копия 023 |
| tests/doc_examples/src/04_events_and_consistency__057_claim_check_comparision.b01.lm3, .b02.lm3 | 1 | independent: TicketData: | corpus-копии 057 |
| docs/tasks/* (зеркала 27-Nov/28-Nov/29-Nov-2) | — | те же строки | зеркала задач, не рабочие примеры |

Читают ли тела этих Structure имена, объявленные вне: у паттернов — методы читают только поля самой Structure и имена других объявлений того же файла голым именем (`copy(AccountData)` в 018_data_mapper.lm3, `merge(AccountDto; …)` в 023_dto.lm3); прямого теста «тело qualified Structure читает внешнее имя динамически» среди примеров нет. Прямой свидетель обратной формы — над местом:

| Файл | Строка | Дословная строка | Форма |
| --- | --- | --- | --- |
| selfbuild/tests/graph/marks_code_dynamic_read.lm3 | 21 | independent: int: g 7 | над местом (int) |
| selfbuild/tests/graph/marks_code_dynamic_read.lm3 | 15–22 | const: int: a 1; int: b 2 / required(int: c 3; int: d 4) / immutable: int: e 5; int: f 6 | остальные квалификаторы свидетеля |
| selfbuild/tests/graph/marks_code_dynamic_read.lm3 | 13–14 | fn: peek () int / return: a * 1000000 + b * 100000 + c * 10000 + d * 1000 + e * 100 + f * 10 + g | тело ЧИТАЕТ a..g, включая g из-под independent (заголовок: «a callable reads them as names of its caller (seen 1234567)») |
| selfbuild/tests/graph/marks_data_dynamic_read.lm3 | 18 | independent: int: g 7 | зеркальный witness в данных |
| selfbuild/tests/graph/marks_independent_code.lm3 | 12, 14, 17 | independent: int: a 1; int: b 2 / independent: / independent: int: g 7 | над местом, краткая/блочная форма |
| selfbuild/tests/graph/marks_independent_data.lm3 | 9, 11, 14 | те же | зеркало в данных |
| selfbuild/tests/graph/marks_independent_supplied.lm3 | 11 | independent: int: a 1; int: b 2 | над местом, подавление умолчаний |
| selfbuild/tests/graph/marks_chain_code.lm3 | 14 | independent: const: immutable: int: c 3 | цепочка с const+immutable, над местом |
| selfbuild/tests/graph/marks_chain_data.lm3 | 11 | independent: const: immutable: int: c 3 | то же в данных |
| selfbuild/tests/graph/formal_declarations.lm2 | 24 | fn: qualified (const: (@: p int); immutable: (int: fixed); independent: (@: handle c.FILE)) int | над местом (@) как формал |

Над Structure без имени (безымянная ветвь в цепочке):

| Файл | Строка | Дословная строка | Форма |
| --- | --- | --- | --- |
| l2src/tests/unit_eternal_branch.lm2 | 1–9 | independent: / const: / immutable: / (): E / size_t: e 7U | цепочка independent→const→immutable над безымянной Structure `(): E` |
| l2src/tests/unit_array_empty.lm2 | 1 | independent: | та же схема |
| l2src/tests/unit_array_field.lm2 | 1 | independent: | та же схема |
| l2src/tests/unit_eternal_addr_flat_refused.lm2 | 4 | independent: | отказная разновидность |
| l2src/tests/unit_eternal_addr_refused.lm2 | 9 | independent: | отказная разновидность |
| l2src/tests/unit_eternal_many.lm2 | 1, 11, 21, …, 171 | independent: | серия ветвей (11 употреблений) |

Корневые цепочки с const/immutable над merge (tests/l2):

| Файл | Строка | Дословная строка | Форма |
| --- | --- | --- | --- |
| tests/l2/rr2/unit_rr2_qualified_merge_root.lm2 | 19 | a: independent: const: immutable: merge(Integer) | голый Name: + полная цепочка |
| tests/l2/rr2/unit_rr2_qualified_merge_root.lm2 | 20 | b: immutable: merge(Integer; Extra) | без independent |
| tests/l2/rr2/unit_rr2_qualified_merge_root.lm2 | 21 | c: const: merge(Extra) | const без independent |
| tests/l2/rr2/unit_rr2_qualified_merge_root.lm2 | 22–24 | d: merge(a; Extra) / e: merge(b; Extra) | последующие голые имена a, b в том же CODE |
| tests/l2/rr2/unit_rr2_qualified_merge_callable.lm2 | (см. файл) | цепочка внутри вызываемого | та же семья |
| tests/l2/lib/qualified_pointer_owner.lm2 | 20 | p: independent: const: immutable: merge: Point | над merge-вызовом в теле fn |
| tests/l2/lib/qualified_pointer_owner.lm2 | 19 | @: library LibPointer qualified_pointer_new() | @(…) двухаргументный псевдоним — другой механизм, для контраста |

tests/прочее (3 QUAL): tests/graph-наборы отсутствуют на верхнем уровне tests/; строки из tests/l2 учтены выше; остаток — tests/parser? Проверка: `git ls-files 'tests/*.lmx'` с independent — 0; три QUAL-строки tests/ лежат в tests/l2 и tests/doc_examples (перекрытие областей выше).
Уточнение: отдельного каталога tests/graph в рабочем дереве нет; графовые witness-файлы лежат в selfbuild/tests/graph (учтены выше, 13 QUAL-строк).

LIT — места кода, узнающие слово (самовнушение головы во фронтенде/ядре):

| Файл | Строка | Дословная строка |
| --- | --- | --- |
| selfbuild/src/l2src/l2_frontend_context.lm2 | 1551–1557 | if: count = 2 && … text_eq(value\as\atom, "@") … / if: lm_compiler_frame_head(value, "@") != 0 … (смежные проверки `@`) |
| selfbuild/src/l2src/l2_frontend_helpers.lm2 | 651 | if: lm_compiler_frame_head(n, "independent") = 0 && lm_compiler_frame_head(n, "const") = 0 && lm_compiler_frame_head(n, "immutable") = 0 |
| selfbuild/src/l2src/l2_frontend_helpers.lm2 | 708 | lm_compiler_receiver_word: return: … text_eq(t, "send") … (список слов ресиверов) |
| selfbuild/src/l2src/lmx_language_words.lm2 | (нет) | слова independent в списке declaring/receiver слов НЕТ |
| dev/l2src_sandbox/l2_frontend_context.lm2 | 308 | if: c.lm_compiler_frame_head(f\value, "independent") != 0 && c.lm_compiler_tree_branch_root(f\value, t) != 0 |
| dev/l2src_sandbox/l2_frontend_helpers.lm2 | 651, 1730 | те же проверки (копия) |
| selfbuild/src/l2src (остальные LIT) | — | полный список в d1_rows.txt (18 строк selfbuild) |

prose-строки (английское слово в комментариях/сообщениях — не кодовые употребления) сведены в d1_rows.txt; среди них нормативные комментарии: selfbuild/src/l2src/lmx_root.lm2:164 («The graph hanging in a Thread is independent: its parent is 0»), lmx_merge_owned.lm2:1686 («RR2d: … independent: the fresh root free of its lexical parent»), lmx_graph_copy_owned.lm2:2569 («retaining by reference only `independent: const: immutable` branches»).

Не найдено: употреблений `independent` в tests/dyn — нет; просмотрены все файлы tests/dyn из git ls-files (слово `independent` — 0 строк). Слова independent в lmx_language_words.lm2 нет (файл просмотрен целиком, 67 строк).

Чтение внешних имён телами семи именованных Structure под independent (вопрос: читает ли тело или вложенный метод ЭТОЙ Structure голое имя, объявленное вне неё):

| Structure | Место | Ответ | Разбор |
| --- | --- | --- | --- |
| AccountData | docs/spec/patterns/03_domain_and_persistence/examples/lmx/018_data_mapper.lm3:1–3 | нет | Тело — только поля `int: id 0`, `int: cents 0`; методов нет; просмотрены строки 1–3. |
| AccountDto | docs/spec/patterns/03_domain_and_persistence/examples/lmx/023_dto.lm3:1–3 | нет | Тело — только поля `int: id 0`, `int: cents 0`; методов нет; просмотрены строки 1–3. |
| TicketData | docs/spec/patterns/04_events_and_consistency/examples/lmx/057_claim_check.lm3:1–3 | нет | Тело — только поля `int: key 0`, `int: size 0`; методов нет; просмотрены строки 1–3. |
| RxSlotPatch | docs/spec/patterns/LMX_Fn_Receivers/src/structures.lmx:66–71 | нет | Тело — поля `int: oldSize 0`, `int: newSize 0`, `@: before 0`, `@: indices 0`, `@: values 0`; методов нет; просмотрены строки 66–71 (зеркало LMX_Receivers.lmx:3050–3055 — то же тело). |
| AndData | docs/spec/patterns/LMX_Fn_Receivers/src/coreComparisonGroups.lmx:405–412 | нет | Метод `inputs\accepts` (строка 412) читает `node\first(value) && node\second(value)` — `first`/`second` суть собственные поля AndData (строки 406–407), `value` — собственный формал (410); внешнего голого имени нет (зеркало LMX_Receivers.lmx:4365–4372). |
| RxStructureSample | docs/spec/patterns/LMX_Fn_Receivers/examples/structure_examples.lmx:3–6 | нет | Тело — только поля `int: a 10`, `int: b 20`, `int: c 30`; методов нет (зеркало LMX_Receivers.lmx:10096–10099). |
| RxAdditionSample | docs/spec/patterns/LMX_Fn_Receivers/examples/structure_examples.lmx:8–13 | ДА | Метод `add` (строка 10) читает внешнее имя голым путём: строка 11 `throws: copy(FxThrows\fixture)` — `FxThrows` объявлена вне RxAdditionSample, строка 12 `return: x + y` — собственные поля x, y (зеркало LMX_Receivers.lmx:10101–10106 — то же тело). |

Замечание к пункту «да»: чтение `FxThrows\fixture` стоит в `throws:` метода — квалификатор записи отказа вычисляется при подготовке метода; это единственное найденное чтение внешнего имени из тела independent-Structure среди семи.

---

## Д3. Три вызова `lmx_graph_callee_data`

| Файл | Строка | Функция | Ветвь `data = code` | Другой ответ |
| --- | --- | --- | --- | --- |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 7649 | lmx_graph_eval_structural | `data = code \|\| lmx_graph_method(g, code) != 0` → `return: lmx_graph_eval_launch_given(g, scope, expression, code)` — Structure, читающая над собой, идёт в запуск «запись запускается как была» (комментарий 7650–7651 ссылает lmx_graph_eval_launch_given) | продолжает: lmx_graph_structure_result (7653), проверка результата (7655–7656), width := lmx_graph_formal_width(g, data) (7660), связывание и lmx_graph_launch_prepared |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 7767 | lmx_graph_structural_diagnosis | `data = code \|\| method != 0` → `return: 0` — диагностики нет | width := lmx_graph_formal_width(g, data) (7771), подготовка values/bindings и проба пар (диагностика W/E) |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 8219 | lmx_graph_launch_structure_values (определение на 8209; lmx_graph_call_data кончается на 8195) | `data = code \|\| method != 0` → если `want_result != 0 \|\| count != 0U` → 5; иначе `return: lmx_graph_launch_value(g, 0, data, 0, code, out)` — запуск с data = сам code (без DATA) | `return: lmx_graph_launch_prepared(g, code, data, supplied, count, bindings, want_result, out)` (8227) |

Определение: selfbuild/src/l2src/lmx_graph_run.lm2:1390–1399 — callee_data возвращает code, если code = 0, или запись написана внутри fn/sub (lmx_graph_fn_written_within), или parent = 0; иначе физический parent.

Разыменование data без проверки на 0:

| Функция (файл:строка определения) | Проверка data на 0 | Места |
| --- | --- | --- |
| lmx_graph_launch_prepared (8232) | Явной проверки нет; данные уходят в structure_result и invoke_data_value | 8240 lmx_graph_structure_result(g, data, …); 8244 lmx_graph_invoke_data_value(g, code, data, …) |
| lmx_graph_structure_result (7589) | Явной нет в самой функции; оба вызова толерантны к 0 | 7592 lmx_graph_data_result(g, data) — внутри 4810 проверяет `lmx_graph_kind(g, data) != 4` → 0 (kind(0) = 0: lmx_checks.lm2:24–25 `if: arena = 0 \|\| address = 0 return: 0`); 7598 lmx_graph_data_structure(g, data) — внутри 4849 явное `data = 0 \|\|` |
| lmx_graph_formal_width (1201) | Явной нет; цикл `i < c.lmx_graph_count(data)` — count(0) = 0 (lmx_graph.lm2:456–459 `if: lmx = 0 return: 0U`), цикл не выполняется | 1205 `while: i < c.lmx_graph_count(data)` |
| lmx_graph_invoke_data_value (5622) | Явная ветвь есть | 5653–5656 комментарии «data 0 is a launch without DATA, as the root is…», `if: data != 0 && c.lmx_graph_kind(g, data) != 4` (5654), `if: data = 0 && body != code` (5656); 5658 width := lmx_graph_formal_width(g, data) |
| lmx_graph_work_open_parts (1463) | Явной нет; guard проверяет только `frame = 0 \|\| active = 0 \|\| active\code != code \|\| body = 0` (1475); data идёт в count/declarations | 1480 frame\data := data; 1488 frame\capacity := c.lmx_graph_count(data) + 8U (count(0)=0); 1491 lmx_graph_space_declarations(g, data); 1514 next := lmx_graph_input_next(g, data, …); 1536 while: i < c.lmx_graph_count(data) — все обращения под count-циклами, при data = 0 не выполняются |
| lmx_graph_work_open_data (1543–1546) | Явной нет; оба пути принимают data как параметр | 1544 lmx_graph_work_open_parts(…, c.lmx_graph_method_return(g, code), …); 1546 lmx_graph_work_open_parts(…, lmx_graph_data_structure(g, data), …); вызывающий 1550 передаёт c.lmx_graph_method_data(g, code) — может быть 0 |

Итог: сырого разыменования data без защиты нет — каждое обращение идёт либо под проверкой `data != 0`/`kind != 4` (invoke_data_value, data_structure, data_result), либо под циклом с условием `i < c.lmx_graph_count(data)` (count(0) = 0, адресная арифметика не выполняется). Явная ветвь data = 0 есть только в invoke_data_value; комментарий о договоре — selfbuild/src/l2src/lmx_graph_run.lm2:8255–8258: «a C with no parent runs without DATA, as the root does (lmx_graph_work_open_parts): a null parent is permitted and is not checked on entry».
\
---

## Д2. Кто читает и пишет поле `parent`

Записи поля.

| Файл | Строка | Функция | Дословно / суть |
| --- | --- | --- | --- |
| selfbuild/src/l2src/l2_graph_build.lm2 | 142–149 | lm_graph_build_put | «Only construction assigns a parent while putting a written child; runtime writes go through lmx_graph_write_slot.»; `child\parent := parent` (149) — единственная запись построителя, для kind = 4 без reference-частей. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 9633–9639 | lmx_graph_merge_values | `parent := 0` (9633) вне цепочки копирования; `plan\target\parent := parent` (9638) — переподчинение цели merge по карте копирования или 0. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 9792 | lmx_graph_copy_metadata | `target_node\parent := (cast: (c.Lmx@) c.lmx_copy_map_get(map, (cast: (@) source_node\parent)))` — перенос parent через карту. |
| selfbuild/src/l2src/lmx_graph_copy_owned.lm2 | 3485 | lmx_copy_project_object | `graph_node\parent := (cast: (c.Lmx@) lmx_copy_project_address(projection, (cast: (@) graph_node\parent)))` — проекция адреса parent. |
| selfbuild/src/l2src/lmx_graph_copy_owned.lm2 | 4114–4131 | lmx_copy_finish_headers | `dst\parent := 0` (4114), затем: «A structural parent is a Structure. Anything else in parent is a defect of the source» (4117–4118), `dst\parent := src\parent` (4125, 4131) или через карту (4128); не-Structure parent — LMX_GRAPH_COPY_INVALID. |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 2869, 2886 | lm_graph_emit_program | `parent := scope` — локальная переменная эмиттера, не запись поля Lmx (для полноты). |

Восходящие проходы в цикле.

| Файл | Строка | Функция | Что ищет; что при 0 |
| --- | --- | --- | --- |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 545–570 | lmx_graph_code_parent | Ищет кодового/данного родителя тела по ролям code_argument; guard `if: body = 0 return: 0` (548); цикл `while: parent != 0 && i < c.lmx_graph_count(parent)` (559) — при parent = 0 возвращает 0 (нет родителя). |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 1494–1499 | lm_graph_context_node | Поднимается `while: top\parent != 0: top := top\parent` до корня файла (узел без родителя); при 0 цикл останавливается, top = корень; затем сравнивает space с lmx_graph_file_code(g, top). |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 1580–1590 | lm_graph_context_alias | Поднимается `above := above\parent` в цикле `while: above != declaration\parent`; при `above = 0` или достижении `body\parent` возвращает 0 (чужой контекст). |
| selfbuild/src/l2src/lmx_graph_copy_owned.lm2 | 2707–2708 | lmx_copy_signature_link | `while: cursor != 0 && cursor\parent != 0: cursor := cursor\parent` — поднимается к корню-держателю сигнатуры; при 0 останавливается. |
| selfbuild/src/l2src/lmx_gc_graph.lm2 | 135 | lmx_gc (разметка) | `lmx_gc_mark_value(arena, (cast: (@) header\parent), gen, depth + 1)` — parent идёт как корневое ребро разметки; комментарий 133: «parent and physical backing; neither size nor native is an edge.». |

Явные проверки `parent = 0` (только Lmx.parent; проверки `active\parent` — поля активации, не Lmx: run:11104, 11134).

| Файл | Строка | Функция | Проверка |
| --- | --- | --- | --- |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 2620 | lmx_graph_work_code_role (окрестность записи L2-корня) | `if: holder\parent = 0 && c.lmx_graph_file_code(g, holder) = record` — корневая запись файла. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 554, 559 | lmx_graph_code_parent | `parent != 0` перед code_argument и циклом. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 595, 1124, 3535, 3553, 5060 | связывание/области | `scope\parent != 0` (+ body\parent != 0 в 5060) — распознавание кодовых позиций формалов. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 2662, 2908 | fn/sub-связывание | `owner\parent != 0`, `current\parent != 0` при методах. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 9606 | lmx_graph_merge_values | `if: model\parent != 0` перед remap. |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 301, 305, 330 | lm_graph_emit_parents / lm_graph_emit_address | `current\parent != 0`, `current\parent = 0`, `parent = 0 → return 3` (адрес без parent не эмитируется). |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 1003, 1494, 1497, 2019, 2352 | контекст/эмиттер | `scope\parent != 0`, `record\parent = 0`, `top\parent != 0`, `body\parent != 0` (for-граница), `current\parent != 0`. |
| selfbuild/src/l2src/lmx_graph_copy_owned.lm2 | 2707, 4114–4120 | lmx_copy_signature_link / lmx_copy_finish_headers | `cursor\parent != 0`; `src\parent != 0` и отказ при не-Structure parent. |
| selfbuild/src/l2src/lmx_graph.lm2 | 443, 504 | создание/запись Lmx | `if: parent = 0` при создании; `g = 0 ||| parent = 0` при вставке. |

Не найдено в шести файлах: записей `\parent :=` вне перечисленных (grep `parent := ` по шести файлам дал только перечисленные строки и служебные присваивания локальным переменным/активациям).

---

## Д4. Объявление под модификатором

| Файл | Строка | Функция | Что найдено |
| --- | --- | --- | --- |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 10900–10902 | lmx_graph_space_declarations | `return: lmx_graph_space_declarations_part(g, block, 0U, c.lmx_graph_count(block))` — собирает по всему блоку. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 10879–10898 | lmx_graph_space_declarations_part | На каждое поле берёт `c.lmx_graph_binding_leaf(...)`; объявляет только `head = state\w_fn || head = state\w_sub` через space_declare — сквозь записи модификаторов НЕ смотрит: у записи `independent: Name:` голова — слово модификатора, тест fn/sub не проходит, внутренние объявления этого прохода не получает. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 725, 1491, 1493, 2435, 3632, 4320, 4328; l2_graph_tool.lm2 2351 | вызывающие | work_scope (725); work_open_parts — по data и body (1491/1493); области fn/sub (2435, 3632); скан графа (4320/4328); эмиттер (tool:2351). |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 1183–1198 | lmx_graph_marked_count | Считает объявления, данные полю-модификатору: `c.lmx_graph_declaration_receiver(c.lmx_graph_name_of(g, field)) != 3 → 0U`; далее `n := c.lmx_graph_declared_count(...)`; если хоть одно объявленное — written group, возвращает 0U (1193–1196). |
| selfbuild/src/l2src/lmx_graph.lm2 | 2556–2560 | lmx_graph_declared_at | Возвращает holder+позицию j-го объявления внутри записи модификатора через lmx_graph_declared_walk; `inner[0] = 0` или сбой → 2. |
| selfbuild/src/l2src/lmx_graph_run.lm2 | 1715–1749 | lmx_graph_place_site | Ветвь места: допускает required = 1, 5, 6, 10 — условие `(required != 1 && required != 5 && required != 6 && required != 10) → 4` (1728); слово → place_name (1725–1726); хранение: `actual != required || (row\expected_kind != 0 && actual != row\expected_kind) → 4` (1740). |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 1985, 2038–2048 | lm_graph_emit_block | Ветвь модификатора: `marked := c.lmx_graph_marked_count(g, body, i)`; комментарий «A reached record of the modifiers executes the declarations given to them as arguments, each as a reached declaration of this body (the author 2026-11-18, #marking-receivers-execute), as the interpreter does (lmx_graph_block_marked)»; каждое объявление — через declared_at + lm_graph_emit_declaration. |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 1896–1984 | lm_graph_emit_declaration | Для места: kind = 1/3 — lm_graph_emit_site + проверка контракта `if: l2_k%d != 1` (1913–1930); kind = 5/6/8/9 — reference-сайт и `lmx_graph_place_store_reference`/`lmx_graph_store_reference` (1949–1979); kind = 4 (Structure) — отдельной ветви НЕТ, функция доходит до `return: 0` (1984) без эмиссии записи; kind = 0 reference-record — site или пропуск (1907–1916). |
| selfbuild/src/l2src/l2_graph_tool.lm2 | 2071–2073 | lm_graph_emit_block | `if: kind = 4 && c.lmx_graph_fn_result(g, raw) != 0: i += 1; continue` — запись результата вызываемого в блоке не эмитируется. |

---

## Д5. Путь цели вызова

| Вопрос | Файл | Строка | Функция | Что найдено |
| --- | --- | --- | --- | --- |
| Разбор головы-пути прямого вызова (`Step\add()`) | selfbuild/src/l2src/l2_graph_build.lm2 | 1312–1318 | lm_graph_build_node | `if: lm_graph_path_text(...) != 0 || lm_graph_index_text(...) != 0 || c.memchr(...96...) != 0` → lm_graph_build_selector (1313) → `lm_graph_build_application(g, parent, scope, value, body, trailer, out)` (1317). |
| То же, голова-имя | selfbuild/src/l2src/l2_graph_build.lm2 | 1319 | lm_graph_build_node | `head := lm_graph_p0_name_word(text)` — дальше классификация typed place / named block / application (1325+); запись с головой-путём идёт через селектор+application, с головой-именем — через name word. |
| Исполнение `(Step \ add)` в позиции аргумента | selfbuild/src/l2src/lmx_graph_run.lm2 | 6556–6571 | lmx_graph_eval_value | Тройка `count = 3U && word = state\w_deref`: левая часть читается, затем «The path step, through an atom too (lmx_graph_step; plan M11 5a)» — `lmx_graph_step(g, value, get_in(expression, 2U), @ value)`. |
| Ступень пути | selfbuild/src/l2src/lmx_graph_run.lm2 | 2528 | lmx_graph_step | Исполнитель одного шага пути по значению-Structure. |
| Статическая постройка пути | selfbuild/src/l2src/lmx_graph_run.lm2 | 4026–4055 | lmx_graph_construct_value | `op != state\w_deref && op != state\w_index → 0`; для deref — `lmx_graph_step_index(g, value, get_in(path, 2U))` (4033–4034). |
| Запись через путь | selfbuild/src/l2src/lmx_graph_run.lm2 | 2103–2109 | lmx_graph_path_field | `c.lmx_graph_count(path) != 3U || ... != state\w_deref` — путь в позиции записи. |
| Фактические аргументы call | selfbuild/src/l2src/lmx_graph_run.lm2 | 6877–6918 | lmx_graph_launch_formals / lmx_graph_launch_actual | Имена формалей записи call — по СЫРЫМ полям записи через форму ресивера (`lmx_graph_receiver_form_of` над списком из space, 6893–6895); actual — сырое поле, у `name := value` берётся элемент 2 (6914–6916). |
| Чтение целей call | selfbuild/src/l2src/lmx_graph_run.lm2 | 8089–8140 | lmx_graph_eval_explicit_call_value | `head := state\w_call` (8119); lmx_graph_launch_formals (8124); lmx_graph_call_record_reading (8125); комментарий 8134–8136: «A is obtained once, here, in written order, after the choice of the form: a group written in the call is itself, a name or a path is read, a computed value is evaluated». |
| Запуск по ним | selfbuild/src/l2src/lmx_graph_run.lm2 | 8263–8297 | lmx_graph_call_explicit | `supplied != 0 → lmx_graph_pair_structural_opened(g, scope, chosen, data, whole, written, values, bindings, @ stage, @ count)` (8291–8292) — связывание полей A; иначе запуск без actual; затем `lmx_graph_launch_prepared` (8297). |

Не найдено: отдельного парсера текста головы `Step\add` в раннере — голова-путь разбирается построителем (selector, l2_graph_build.lm2:1313) и приходит в раннер готовой записью-тройкой с `state\w_deref` в середине (lmx_graph_run.lm2:6556); просмотрены lmx_graph_run.lm2 (grep по path, w_deref, eval_), l2_graph_build.lm2 (build_node), l2_graph_tool.lm2 (context_*).
