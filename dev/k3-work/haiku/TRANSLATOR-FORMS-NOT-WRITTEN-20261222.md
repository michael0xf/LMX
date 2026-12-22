# Формы, которые переводчик ещё не пишет: порядок для Sonnet

Дата: 22 декабря 2026. Только чтение. Ядро читано в `main` aab5e62ef; файлы, которые печатают сообщения (`walk.lm2`, `unit.lm2`, `l1_emit_decl.lm2`, `l1_emit_expr.lm2`), не менялись до `cf3fde993` (проверено). Reader (`reader.lm2`) и writer менялись, поэтому прогон на текущем HEAD может дать иной результат для форм, которые читатель разбирает по-новому. Пункты 2 и 6 найдены перепрогоном трёх переписанных случаев на `0b4387cf2`.

## Как считано

- **Примеры автора** — 124 блока ```` ```lmx ```` в `html/LMX_grammar.en.md` и `html/LMX_semantics.en.md`. Это тот же набор, который читает `tests/doc_examples.lm2`.
- **Сайт** — 297 блоков ```` ```lmx ```` в 336 страницах `html/**/*.en.md`, кроме двух страниц автора. В него входит `html/LMX_semantics_guide.en.md`; если он авторский, счёт сайта надо пересчитать.
- Счёт — число блоков, где есть форма (шаблон по тексту блока). Строки прозы не считаются.

## Порядок (по числу примеров, автор и сайт вместе)

| № | форма | автор (из 124) | сайт (из 297) | всего |
|---|---|---|---|---|
| 1 | объявление с типом-массивом в голове (`x :[]char`, `x :[5]int`) — **не в списке Опуса**, ответ в `refused_shape_mismatch` | 4 | 9 | 13 |
| 2 | `type(...)` как вызов (`type(point)`, `type@(p)`) — **добавлено по указанию Опуса**, перепрогон `refused_pointer_variable` | 7 | 2 | 9 |
| 3 | `sys.*` | 3 | 5 | 8 |
| 4 | объявленный отказ (`fail:`, `throws:`, `throw:`) | 3 | 2 | 5 |
| 5 | `required:` (модификатор входа) | 3 | 1 | 4 |
| 6 | объявление как фактический аргумент вызова (`g(x :int f())`) — **добавлено по указанию Опуса**, перепрогон `refused_excess_argument` | 2 | 1 | 3 |
| 7 | запись `var@` в лист указателя (`result@ := …`) | 1 | 0 | 1 |
| 8 | `immutable` | 0 | 0 | 0 |
| 9 | модификатор глубины перед вызовом (`.(2) f(…)`) | 0 | 0 | 0 |
| 10 | массив `[n] @(N)T`, `[2] @(1)int` | 0 | 0 | 0 |

Нулевые строки (8–10) идут в порядке списка Опуса.

## Подробно

### 1. Объявление с типом-массивом в голове

- **Ядро:** `lmx-dev/kernel-3/kernel/l1_emit_decl.lm2:30`, метод `L1EmitDecl\rule\array`: «a head that is no word (a group or a language Array) has no C header form (L1_spec section 20)».
- **Спецификация:** `html/LMX_semantics.en.md` 7.5 (строка 1027), 11.2 «Arrays and pointers» (1819), 12.1 «Arrays, types, and element storage» (1899), 12.1.1 (1905); `html/LMX_grammar.en.md` 6.2 «Colons and declarations» (1122).
- **Примеры автора:** блоки 1037 (7.5), 1060 (7.5.1), 1856 (11.2), 2803 (15.3.2).
- **Сайт:** 9 блоков, первые — `LMX_semantics_guide.en.md:680`, `:1049`, `:1066`.
- **Прогон:** `refused_shape_mismatch` (вход `x :[5]int`). Другие объявления с такой головой не прогонялись.

### 2. `type(...)` как вызов

- **Ядро:** `lmx-dev/kernel-3/kernel/walk.lm2:5679`, метод `Walk\state_step_to_int\advance\else` (заметка «call_method», имя `type`); сообщение печатает `unit.lm2:1122`.
- **Спецификация:** `html/LMX_semantics.en.md` 12.1.6 «Inspecting a type» (2045): `type(x)` в строке 2047; пример с `T :lmx type(point)` в 2050–2057.
- **Примеры автора:** 7 блоков — `LMX_grammar.en.md:852` (4.1), `:1099` (6.1), `LMX_semantics.en.md:438` (Computed declaration types, 411), `:2063` (12.1.6), `:2081` (12.2), `:2104` (13.1), `:2142` (ветви `case`, 2123).
- **Сайт:** 2 блока — `LMX_semantics_guide.en.md:1139`, `operators/sys.en.md:22`.
- **Прогон:** `refused_pointer_variable` (`T :lmx type(point)`): код 15, «a form is not written yet: call_method type». Операция читается как вызов метода `type`.

### 3. `sys.*`

- **Ядро:** `lmx-dev/kernel-3/kernel/l1_emit_expr.lm2:72`, метод `L1EmitExpr\rule\sys_path`: «the sys operations are not written in this slice (section 7l)».
- **Спецификация:** `html/LMX_semantics.en.md` 7.5 (пример `sys.priority(name)`, 1046), 15.3.2 «Exposing constant declarations with `import`» (2775), 15.3.3 «Saving the current graph with `sys.toLmx`» (2828), 15.3.4 «Building and restoring with `sys.fromLmx`» (2841).
- **Примеры автора:** блоки 1037 (7.5), 2081 (12.2, `sys.descriptor(obj)`), 2803 (15.3.2).
- **Сайт:** 5 блоков, первые — `LMX_semantics_guide.en.md:680`, `:1139`, `:1223`.
- **Прогон:** `refused_nul_key` (`sys.priority`).

### 4. Объявленный отказ (`fail:`, `throws:`, `throw:`)

- **Ядро:** `lmx-dev/kernel-3/kernel/walk.lm2:4131` и `:4165`, метод `Walk\state_slot_out_to_int\word` (заметка «name»); сообщение печатает `unit.lm2:1122` (`Unit\state_to_int\refuse`).
- **Спецификация:** `html/LMX_semantics.en.md` 10 «Branches, loops and failures» (1598), 10.3.2 «Throwing and handling» (1692), 10.3.3 «Shared DATA and ordinary calls to handlers» (1715).
- **Примеры автора:** блоки 1198 (7.7.1), 1643 (пример «Evaluating the selected branch», 1639), 1725 (10.3.3).
- **Сайт:** 2 блока — `LMX_semantics_guide.en.md:829`, `operators/math.en.md:31`.
- **Прогон:** `refused_declared_failure`: «a form is not written yet: name int», в `RefusedFailure\Unselected\fail`.
- **Уточнение счёта:** шаблон `throws:` без имени типа ловит поле с именем `throws` (`copy(@`[*]`\throws)`, строки 782 и 806). Эти два блока не считаются.

### 5. `required:` (модификатор входа)

- **Ядро:** `lmx-dev/kernel-3/kernel/walk.lm2:5679`, метод `Walk\state_step_to_int\advance\else` (заметка «call_method»): модификатор читается как вызов метода `required`.
- **Спецификация:** `html/LMX_semantics.en.md` 6.2 «User operations and grouping» (586), 7.2.3 «Declarations under modifiers and explicit paths» (931), 17.3.10 «An explicit actual on every call: `required`» (3688); `html/LMX_grammar.en.md` 3.6 «A user operator» (786).
- **Примеры автора:** `LMX_grammar.en.md:790` (`required: left right`), `LMX_semantics.en.md:592` (`required: right`), `:3702` (`required: a :int 5`).
- **Сайт:** 1 блок — `LMX_semantics_guide.en.md:287`.
- **Прогоны:** `refused_required_call`, `refused_candidate_required`.

### 6. Объявление как фактический аргумент вызова

- **Ядро:** `lmx-dev/kernel-3/kernel/walk.lm2:4044`, метод `Walk\state_slot_out_to_int\literal` (заметка «declaration»; здесь задаётся `state\wanted := name`, в сообщении имя `go`). Две соседние ветки той же заметки — `walk.lm2:4002` (`Walk\state_slot_out_to_int\type`) и `walk.lm2:5961` (`Walk\state_slot_text_to_int\spelled`); в прогоне они не видны. Сообщение печатает `unit.lm2:1122`.
- **Спецификация:** `html/LMX_semantics.en.md` 7.7 «Passing a declaration for later execution» (1174): таблица 1180–1186 (`item :int producer()` как фактический аргумент); правило лишнего аргумента — в строке 1188.
- **Примеры автора:** 2 блока — `LMX_semantics.en.md:978` (7.4 «Named positional signatures», 969), `:1243` (7.7.1, 1196). **Сайт:** 1 блок — `LMX_semantics_guide.en.md:878`.
- **Прогон:** `refused_excess_argument` (`take\go(x :int producer())`): код 15, «a form is not written yet: declaration go». Правило :1188 не проверено.

### 7. Запись `var@` в лист указателя

- **Ядро:** `walk.lm2:5679` (та же ветка, имя `var@`).
- **Спецификация:** `html/LMX_semantics.en.md` 8.2 «Block levels, return and end» (1298; пример `result@ := item\length` в 1307–1309), 11.3 «What assignment copies» (1828), 17.3.11 «Initializers, names, and explicit paths» (3733).
- **Примеры автора:** 1 блок, `LMX_semantics.en.md:1304`. **Сайт:** 0.
- **Прогон:** `refused_pointer_leaf_write` (`S\n@ := 5`).

### 8. `immutable`

- **Ядро:** `walk.lm2:5679` (имя `immutable`).
- **Спецификация:** `html/LMX_semantics.en.md` 9.3 «`const`, `immutable`, `independent`» (1544), 9.3.2 «`immutable`» (1560).
- **Примеры:** 0 в авторе и 0 на сайте; только проза.
- **Прогон:** `refused_immutable_write` (`immutable: x :int 1`).

### 9. Модификатор глубины перед вызовом

- **Ядро:** `walk.lm2:4019`, метод `Walk\state_slot_out_to_int\type` (заметка «operand_field»).
- **Спецификация:** `html/LMX_semantics.en.md` 6.2.4 «Depth modifier» (668; в 670–672: «In `1 + .(2) myFunc(a b)` it goes to `myFunc`»); `html/LMX_grammar.en.md` 5.6 «The depth modifier» (1025).
- **Примеры:** 0 в авторе и 0 на сайте; только проза.
- **Прогон:** `refused_depth_method` (`1 + .(2) myFunc(1 2)`).

### 10. Массив `[n] @(N)T`

- **Ядро:** `walk.lm2:2363`, метод `Walk\state_slot_indent_text_to_int\declaration` (заметка «array_of_structure»).
- **Спецификация:** `html/LMX_grammar.en.md` 5.2 «Square prefixes» (904; правило в строке 913); `html/LMX_semantics.en.md` 12.1.2 «Axis requirements» (1922; строки 1952, 1957).
- **Примеры:** 0 в авторе и 0 на сайте; `[n]@(N)T` встречается только в прозе и инлайн-коде.
- **Прогон:** `refused_split_head_b` (`x :[2] @(1)int 5`: «array_of_structure x»).

## Примечания

- Вторая строка «a cast TYPE that is not one system TYPE name is not written in this slice» (`l1_emit_expr.lm2:75`, `L1EmitExpr\rule\cast_type`) была в трёх прогонах: `refused_excess_argument`, `refused_wrong_arity`, `refused_split_head`. По указанию Опуса это шум упавшего блока; в таблицу не включена, и её примеры не считались.
- Из списка Опуса все семь форм здесь: пп. 3, 4, 5, 7, 8, 9, 10. Добавлены: п. 1 (ответ в `refused_shape_mismatch`) и пп. 2 и 6 (перепрогон трёх переписанных случаев по указанию Опуса). Оставлять ли п. 1 — решает Опус.
