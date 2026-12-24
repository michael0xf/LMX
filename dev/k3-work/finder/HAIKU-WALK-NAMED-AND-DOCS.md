# Поиск для haiku (по Опусу и speed). База: main 7b1554b50 (в истории текущего main, HEAD ушёл дальше; сверка по базе).

## (1) docs/ без docs/search-index и html/

Подстрока `record_words` в docs/ (кроме search-index и html/): **0 строк**; отдельного списка для `arena_name_record_words` нет.

Имена модулей и файлов (ArraySnapshot, ArrayCommit, FrameTypes, SyntaxGraph, RecordWords; array_snapshot, array_commit, frame_types, syntax_graph, record_words): **9 строк**, все в `docs/spec/patterns/LMX_Fn_Receivers/`. Совпадения — **не** модули ядра: это `FxArraySnapshot` (другое имя, Fx-префикс; подстрока совпала):

| file:line | текст |
| --- | --- |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2138` |         throws: copy(@(FxArraySnapshot\capture\throws)) |
| `docs/spec/patterns/LMX_Fn_Receivers/LMX_Receivers.lmx:2142` |             captured := FxArraySnapshot\capture(heldSource) |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:277` | FxArraySnapshot: |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:301` |         throws: copy(@(FxArraySnapshot\capture\throws)) |
| `docs/spec/patterns/LMX_Fn_Receivers/src/array_expression_ops.lmx:305` |             captured := FxArraySnapshot\capture(heldSource) |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/effect_contracts.json:341` |   "FxArraySnapshot\\capture": [ |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/effect_formatting_review.json:357` |       "FxArraySnapshot\\capture": [ |
| `docs/spec/patterns/LMX_Fn_Receivers/tests/source_contract_revision_20261126.json:272` |       "method": "FxArraySnapshot\\capture", |

Точных имён `ArraySnapshot`, `ArrayCommit`, `FrameTypes`, `SyntaxGraph`, `RecordWords` как самостоятельных имён в docs/ (вне `Fx…`) нет. Файлов `array_snapshot`, `array_commit`, `frame_types`, `syntax_graph`, `record_words` в docs/ тоже нет.

## (2) speed: Walk\arena_named_to_ref_ref\found

Определение: `lmx-dev/kernel-3/kernel/walk.lm2:1061–1086` (метод `arena_named_to_ref_ref`, стр. 1061; внутренний метод `found:` стр. 1067). Других методов `Walk\arena_named_*` в ядре нет (единственный в walk.lm2:1061).

Вызовы `Walk\arena_named_to_ref_ref\found` в kernel (19 мест):

| file:line | вызов |
| --- | --- |
| `lmx-dev/kernel-3/kernel/builder.lm2:440` |                 found :@@ Walk\arena_named_to_ref_ref\found(arena top source) |
| `lmx-dev/kernel-3/kernel/exchange.lm2:877` |                     slot :@@ Walk\arena_named_to_ref_ref\found(arena here name) |
| `lmx-dev/kernel-3/kernel/exchange.lm2:1378` |                     slot := Walk\arena_named_to_ref_ref\found(arena wait\caught known) |
| `lmx-dev/kernel-3/kernel/walk.lm2:1081` |                             inner :@@ Walk\arena_named_to_ref_ref\found(arena (cast: (@KernelLmx) slot@) name) |
| `lmx-dev/kernel-3/kernel/walk.lm2:10021` |                     slot_here :@@ Walk\arena_named_to_ref_ref\found(arena top source) |
| `lmx-dev/kernel-3/kernel/walk.lm2:10024` |                         slot_here := Walk\arena_named_to_ref_ref\found(arena state\code_root source) |
| `lmx-dev/kernel-3/kernel/walk.lm2:11253` |                 slot :@@ Walk\arena_named_to_ref_ref\found(arena top word) |
| `lmx-dev/kernel-3/kernel/walk.lm2:11392` |                 slot_here :@@ Walk\arena_named_to_ref_ref\found(arena top module_word) |
| `lmx-dev/kernel-3/kernel/walk.lm2:11690` |                 slot_here :@@ Walk\arena_named_to_ref_ref\found(arena top module_name) |
| `lmx-dev/kernel-3/kernel/walk.lm2:12006` |                 slot_here :@@ Walk\arena_named_to_ref_ref\found(arena top Names\arena_bytes_count\intern(arena module_word Memory\text\measure(module_ |
| `lmx-dev/kernel-3/kernel/walk.lm2:12033` |                 slot_here :@@ Walk\arena_named_to_ref_ref\found(arena top Names\arena_bytes_count\intern(arena module_word Memory\text\measure(module_ |
| `lmx-dev/kernel-3/kernel/walk.lm2:12164` |                 slot_here :@@ Walk\arena_named_to_ref_ref\found(arena root registry) |
| `lmx-dev/kernel-3/kernel/walk.lm2:17822` |                         found :@@ Walk\arena_named_to_ref_ref\found(arena here step_name) |

Тесты, которые вызывают `Walk\arena_named_*` (все — `found`):

| file:line | вызов |
| --- | --- |
| `lmx-dev/kernel-3/tests/exchange.lm2:14` |             seen :@@ Walk\arena_named_to_ref_ref\found(arena Thread\item_to_ref_lmx\graph(item) Names\arena_bytes_count\find(arena "Seen" 4U)) |
| `lmx-dev/kernel-3/tests/exchange.lm2:69` |             group :@@ Walk\arena_named_to_ref_ref\found(arena Thread\item_to_ref_lmx\graph(item) Names\arena_bytes_count\find(arena "tick" 4U)) |
| `lmx-dev/kernel-3/tests/exchange.lm2:70` |             method :@@ Walk\arena_named_to_ref_ref\found(arena (cast: (@KernelLmx) group@) Names\arena_bytes_count\find(arena "once" 4U)) |
| `lmx-dev/kernel-3/tests/places.lm2:197` |         checks_slot :@@ Walk\arena_named_to_ref_ref\found(graph_arena live Names\arena_bytes_count\intern(graph_arena "PlacesCheck" 11U)) |
| `lmx-dev/kernel-3/tests/places.lm2:201` |         later_slot :@@ Walk\arena_named_to_ref_ref\found(graph_arena checks Names\arena_bytes_count\intern(graph_arena "later" 5U)) |
| `lmx-dev/kernel-3/tests/places.lm2:202` |         given_slot :@@ Walk\arena_named_to_ref_ref\found(graph_arena checks Names\arena_bytes_count\intern(graph_arena "g" 1U)) |

Соседние методы того же семейства, вызываемые без `found` (`Walk\arena_named_*`): не найдены.
