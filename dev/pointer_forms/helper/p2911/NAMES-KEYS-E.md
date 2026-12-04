# NAMES-KEYS-E — явный выбор по строке (CODER-HELPER-S2-NAMES-KEYS-20261204-S2)

helper, 4 декабря 2026. Раздел E запроса CODER-HELPER-S2-NAMES-KEYS-20261204-S2. Прогоны — кандидат
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`; логи в
`dev/pointer_forms/helper/p2911/names-cases/nc-*.log`. Действующие копии проверены shadow_check (SAME на
tree-win и tree-linux): p0_parser.lm2 — dev/pointer_forms/sonnet/src; lmx_graph.lm2 и l2_graph_emit.lm2 —
dev/pointer_forms/sonnet/s5; lmx_graph_run.lm2 — dev/pointer_forms/helper/s5.

## 1. Какое написание даёт грамматика — «норма молчит»

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| §5 даёт только правило ПОТРЕБИТЕЛЯ: «В позиции, где потребитель явно принимает название строкой, ключом служат длина и байты значения `[]char` … В обычной позиции значения строка остаётся данными» — написанной формы шага пути со строкой нет | docs/spec/LMX_grammar.ru.md:129 (§5 :119-131) | — | чтение |
| Ссылка на договор операции: «Владелец или область поиска задаётся договором операции»; содержимое строки не дробится | docs/spec/reference/field-name-keys.md:40 («Явный выбор по тексту»), :45 (создание: «принимаются владелец и точные байты названия») | — | чтение |
| OPERATION_FORMS: «Явный строковый поиск разрешает передать его как текст в позиции имени» и «не вводит превращение строки в имя в зависимости от успеха lookup» — тоже без написания шага | docs/spec/OPERATION_FORMS.md:20, :48 | — | чтение |
| BRACKET_SUBPARSER знает только шаг вхождения `struct\[myIndex()]field` (позиция после скобки указывает на `field`) | docs/spec/BRACKET_SUBPARSER.ru.md:125, :121 | — | чтение |
| Структур BRACKET_SUBPARSER / OPERATION_FORMS в действующем P0 нет (grep: 0 вхождений обоих имён) | dev/pointer_forms/sonnet/src/l2src/p0_parser.lm2 | sonnet/src | grep |
| Шаги пути, которые сегодня существуют письменно: слово (голое или точное) и пара вхождения «десятичный порядковый слово + каноническое имя» — «A WORD itself is always a literal name. No text opcode…» | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:5101-5131 (`lmx_graph_occurrence`; комментарий :5101-5102), :5134-5148 (`lmx_graph_occurrence_expr`) | sonnet/s5 | чтение |

**Вывод: написанной формы строкового шага пути (или строкового имени в объявлении) норма не даёт — «норма
молчит».** Ключ строкой существует только как договор потребителя (sys\name, sys\priority, таблицы).

## 2. Что есть в ядре сегодня

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Шаг пути: только слово (`lmx_graph_word_text`) или пара вхождения (`c.lmx_graph_occurrence`); ветки для строки нет | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:5192-5226 (`lmx_graph_step_index`; слово :5193, пара :5204-5209) | helper/s5 | чтение + grep |
| Вычисляемый шаг: вычисляется ТОЛЬКО порядковый (выражение), имя поля литеральное | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:5228-5259 (`lmx_graph_step_slot`; :5246-5258), :7830-7831 («Only the ordinal of a computed occurrence is evaluated; the field name is literal») | helper/s5 | чтение |
| Эмиссия читает ту же пару | dev/pointer_forms/sonnet/s5/src/l2src/l2_graph_emit.lm2:1947 | sonnet/s5 | grep |
| Проба nc_string_step (`Owner:\"x"` — самое естественное написание): отказ P0 «missing separator before quoted token» (источник 9:29), build-2 на обоих маршрутах | проба dev/pointer_forms/helper/p2911/probes/names/cases/nc_string_step.lm3 | — | nc_string_step.log |
| Создание именованного места из строки существует в ОДНОМ месте — договор имени части ресивера: `fn: name := "test"` создаёт test; идентификатор — своё написание, строковый литерал — значение без кавычек; слово с кавычкой внутри, int, Structure — 0 | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:17251-17270 (`lmx_graph_name_value`; комментарий-пример :17252), потребление `lmx_graph_receiver_parts` :17503, :17528 | helper/s5 | чтение |
| Служебные записи хоста получают имена через `lmx_graph_name(g, …, "const"/"code"/"l1"/…)` — это внутренние записи, не программный API создания внешнего поля | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:12929, :13233, :16742, :16746, :16765, :16772 | helper/s5 | grep |
| Публикатор строки «адрес → имя» (`lmx_graph_name`/`lmx_graph_name_address`) вызывается только строителем/кодеком и хостом; sys-обёртки нет | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:1027-1056; вызовы — l2_graph_build.lm2 (31 вхождение в двух копиях) | sonnet/s5 | grep |
| `S\[n]field` — реализован: письменная пара (десятичный порядковый + имя) и вычисляемый порядковый; чтение и запись | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:5103-5131, :5134-5148; потребление dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:5204 (статический), :5246-5258 (вычисляемый), :7318; эмиссия l2_graph_emit.lm2:1947 | sonnet/s5 + helper/s5 | чтение + прогон |
| Проба nc_occurrence: два поля `x` (11 и 22), `data\seen := Owner\[1]x` → 22, `Owner\[0]x := 33`, итог seen 2233 — ровно по норме; печать графа держит `(Owner \ [1]x)` | проба nc_occurrence.lm3 | — | nc_occurrence.log (0, `int: seen 2233`) |
| `moveField`, `sys\changeParent`, `sys\moveStruct` — в коде отсутствуют (0 вхождений в selfbuild/src/l2src и во всех dev/pointer_forms/*/s5/src; в dev/ только поисковые отчёты по документам) | grep по dev/ и selfbuild/ | — | grep |
| «Edit API» — только члены sys `check` и `translate` + спец-форма `sys\priority`; вставки/правки графа из программы нет; книга прямо говорит: принятая спецификация интерфейса «не служит свидетельством того, что её реализация или приёмочные тесты завершены» | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:16905-16907, :13366, :13687; docs/spec/LMX_semantics.ru.md:3093 (#edit-api-status) | helper/s5 | grep + чтение |

## 3. Исполнимость приёмочных строк 3-5 (projects/graph-input.md:26-28)

| проверка | вердикт | основание |
| --- | --- | --- |
| 3. Настоящие дубли | ЧАСТИЧНО исполнима: дубли в DATA и раздельный доступ `\[0]`/`\[1]` работают (nc_occurrence, seen 2233); неоднозначность голого имени видна (два вхождения без индекса — отказ; `lmx_graph_step_index` :5210-5214). Часть «Поиск `"x"` без индекса» — строкового поиска нет, эта половина неисполнима | nc_occurrence.log; lmx_graph_run.lm2:5188-5226 |
| 4. Внешнее имя | НЕ исполнима как записано: ключ `60 61 2B 62` (`a+b` без кавычек) не имеет письменной формы создания; ключ `60 61 2B 62 60` (`` `a+b` ``) сегодня схлопывается с `a+b` (NAMES-KEYS-C.md, l2_graph_build.lm2:1093-1100), «получить разные места» невозможно; «Поиск по их тексту» — строкового поиска нет | l2_graph_build.lm2:1085-1116; отсутствие API создания (выше) |
| 5. Строка и имя | НЕ исполнима: нет ни одной операции, принимающей вычисленную строку как ключ поля (шаг без строковой ветки, sys без члена); единственный строковый ключ сегодня — `sys\priority` (ключ операции, не поля) | lmx_graph_run.lm2:5192-5226; sys-члены :16905-16907, :13366, :13687 |

## Непроверяемое / оговорки

- Маршрут `--entry none` отказывает и на контроле (run-3; см. NAMES-KEYS-C.md), поэтому обе пробы E решены на
  маршруте `Case\run`; оба маршрута в логах.
- Отказ nc_string_step — диагностика P0 («missing separator before quoted token»), т.е. написание не доходит
  до строительства; другие возможные написания строкового шага нормой не заданы, проверить нечего.
- Существование `lmx_graph_string_value`/`lmx_graph_literal_chars` (helper/s5 lmx_graph_run.lm2:17179-17233)
  — значение строки как `[]char` данные — работает (П1), но к выбору поля строки отношения не имеет.
