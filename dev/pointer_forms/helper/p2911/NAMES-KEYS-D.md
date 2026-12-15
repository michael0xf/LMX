# NAMES-KEYS-D — машинерия имён ядра: intern, таблица «адрес → имя», sys (CODER-HELPER-S2-NAMES-KEYS-20261204-S2)

helper, 4 декабря 2026. Раздел D запроса CODER-HELPER-S2-NAMES-KEYS-20261204-S2. Прогоны — кандидат
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`; логи в
`dev/pointer_forms/helper/p2911/names-cases/nc-*.log`. Действующие копии: `lmx_graph.lm2` —
dev/pointer_forms/sonnet/s5 (в helper/s5 этого файла нет), `lmx_graph_run.lm2` — dev/pointer_forms/helper/s5;
обе SAME на tree-win и tree-linux (shadow_check, shadowed: 0).

## 1. lmx_graph_intern / lmx_graph_intern_find — по ДЛИНЕ И БАЙТАМ

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Поиск канонической копии: `state\sizes[i] = nb && (nb = 0U \|\| memcmp(texts[i], text, nb) = 0)` — длина и байты, пустой ключ (nb=0) допустим | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:56-65 (`lmx_graph_intern_find`, сравнение :59) | sonnet/s5 | чтение + shadow_check |
| Новая каноническая копия — NUL-терминированная ячейка региона `spellings` арены состояния; таблица `texts`/`sizes` растёт вдвое | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:68-87 (`lmx_graph_intern_room`), :91-109 (`lmx_graph_intern_in`, копия и запись :98-107) | sonnet/s5 | чтение |
| Точка входа `lmx_graph_intern(text, nb)` → `intern_in`; «interning, the only operation that compares bytes» | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:315-322 | sonnet/s5 | чтение |
| Каноничность адреса проверяется классом/типом региона spellings (без сравнения байт) | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:326-335 (`lmx_graph_intern_owned`) | sonnet/s5 | чтение |
| Потребители в run сравнивают слова по каноническим АДРЕСАМ (`state\w_node`, `state\w_assign` и т.п.; интернирование слов состояния — :229 и далее) | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:229; dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13274, 13292 | sonnet/s5 + helper/s5 | чтение |

Ответ: да — intern ищет по длине И по байтам (memcmp), включая допустимый пустой ключ.

## 2. Таблица «адрес → имя»

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Строки `{address, name}` в записи графа (`g\names`, `g\names_len`), индекс открытой адресацией по АДРЕСУ — состояние арены, «never a table of a traversal» | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:820-824 (комментарий), :826-830 (`lmx_graph_name_hash` — хеш от адреса, не от имени), :833-854 (`lmx_graph_name_row`) | sonnet/s5 | чтение |
| Ввод строки в индекс; рост строк и индекса до публикации | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:857-871 (`lmx_graph_name_index_put`), :875-912 (`lmx_graph_name_room`) | sonnet/s5 | чтение |
| Публикация: `lmx_graph_name(g, address, text, nb)` = intern(text, nb) → `name_address`; публикация НЕ переинтернирует и не сравнивает байты | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:1027-1030, :1032-1033 (комментарий) | sonnet/s5 | чтение |
| Одна строка на адрес: повтор с тем же адресом и другим каноном — отказ (`row\name != canon` → 1); «registration never silently renames one» | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:1044-1047 (`lmx_graph_name_address`) | sonnet/s5 | чтение |
| Чтение имени адреса: 0, когда строки нет | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:1059-1069 (`lmx_graph_name_of`) | sonnet/s5 | чтение |
| Имя слота: ячейка объявления → ссылка → описание; поиск слота по имени — сравнение канонических АДРЕСОВ (`lmx_graph_slot_name(g,lmx,i) = name`, указатели) | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:1082-1098 (`lmx_graph_slot_name`), :1102-1114 (`lmx_graph_named`, сравнение :1108) | sonnet/s5 | чтение |
| Имена освобождённых интервалов арены снимаются (weak metadata) | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:917-955 (`lmx_graph_names_drop`) | sonnet/s5 | чтение |

Ответ: ключ таблицы — АДРЕС ячейки графа; значение — канонический адрес написания; сравнение имён — по
каноническим адресам, байты сравнивает только intern на входной границе. Это соответствует книге
(docs/spec/LMX_semantics.ru.md:338-340).

## 3. `sys\name`: реализации НЕТ

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| `lmx_graph_sys_member(g, head)` — распознавание ЛЮБОЙ головы `sys\имя`: анонимная Structure из 3 слов («sys», `\`, ИМЯ), возвращает слово-имя | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13269-13277 (`lmx_graph_sys_member`) | helper/s5 | чтение |
| Диспетчируется только `priority`: сравнения `lmx_graph_sys_member(...) != c.lmx_graph_intern("priority", 8U)` — других потребителей sys_member нет | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13366, :13687 | helper/s5 | grep по файлу |
| Зарегистрированные члены пространства sys — ровно два: `check` и `translate` | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:16894-16908 (`lmx_graph_system_open`; члены :16905, :16907) | helper/s5 | чтение + grep `lmx_graph_system_member(` |
| `name` среди диспетчеризуемых имён sys отсутствует; `sys\name(...)` падает в обычное разрешение вызова | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13697-13702 (ветка после priority: `lmx_graph_eval_selected`/`lmx_graph_application_head`) | helper/s5 | чтение |
| Проба nc_sys_name_plain (`sys\name(x)`, имя x нигде не объявлено): run-3, seen 0 | проба dev/pointer_forms/helper/p2911/probes/names/cases/nc_sys_name_plain.lm3 | — | nc_sys_name_plain.log (`graph: run answered 3`; на `--entry none` тоже 3) |
| Проба nc_sys_name_exact (`` sys\name(`x`) ``): run-3, seen 0; в печати графа запись уже `sys\name(x)` — кавычки сняты строителем, `` `x` `` и x схлопнулись | проба nc_sys_name_exact.lm3 | — | nc_sys_name_exact.log |
| Норма (не выполняется): `sys\name(x)` → `[]char` байт `78`, `` sys\name(`x`) `` → `60 78 60`, на необъявлённом имени, без исполнения | docs/spec/LMX_semantics.ru.md:956-961 (#string-identifier), docs/spec/reference/field-name-keys.md:41 | — | сопоставление с прогоном |

## 4. `sys\priority`: реализован как специальная форма

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Ключ запроса: 1 actual; письменная форма `name := ключ` (Structure с `:=` и словом `name` посередине) принимает элемент 2; строковый литерал — его байты (`lmx_graph_string_value`, NUL внутри — отказ 3); иначе вычисленное значение `[]char` (без NUL, не пустое) → intern | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13281-13318 (`lmx_graph_priority_key`; литерал :13298-13302, вычисление :13305-13316) | helper/s5 | чтение |
| Поиск: пользовательский кандидат по ключу (0/1; больше одного — отказ 3); иначе `lmx_expr_row` builtin-таблицы; нет ни того ни другого — отказ 3 | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13320-13349 (`lmx_graph_priority_lookup`; :13332-13334, :13346-13347) | helper/s5 | чтение |
| Статический (ready) запрос константы PRIORITY — без исполнения операнда | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13353-13372 (`lmx_graph_ready_priority`) | helper/s5 | чтение |
| Исполнение: ветка `sys\priority` в значении приложения | dev/pointer_forms/helper/s5/src/l2src/lmx_graph_run.lm2:13687-13695 (`lmx_graph_eval_application_value`) | helper/s5 | чтение |
| Проба nc_priority_plus: `sys\priority("+")` — 0, seen 100 | проба nc_priority_plus.lm3 | — | nc_priority_plus.log (после GRAPH-AFTER: `int: seen 100`) |
| Проба nc_priority_exact_plus: `` sys\priority("`+`") `` — run-3 (литерал держит байты 60 2B 60 — в печати графа кавычки литерала сохранены) | проба nc_priority_exact_plus.lm3 | — | nc_priority_exact_plus.log |
| Проба nc_priority_coloncolon: `sys\priority("::")` — run-3 | проба nc_priority_coloncolon.lm3 | — | nc_priority_coloncolon.log |
| Builtin-таблица приоритетов `lmx_expr_row` не содержит строки `::` (0 вхождений `intern("::`) в файле; `:=` интернирован только как `state\w_assign`, :229, в таблице приоритетов его нет) — поэтому 3 закономерен сегодня | dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6535-6616 (`lmx_expr_row`; строки-приоритеты :6544-6616), :229 | sonnet/s5 | grep `intern("::` → 0; grep `":="` → только :229 |
| Норма: `sys\priority("+")` — сложение; строка `60 2B 60` — другое имя по обычному разрешению; подпись `PrioritySignature :: ([]char: name; return: int)` | docs/spec/LMX_semantics.ru.md:963-970 (#expression-priority) | — | сопоставление: «+» → 100 отвечает; «`+`» → 3 отвечает; «::» → 3 сегодня (норма ждёт приоритет `::`, равный `:=`) |

## Непроверяемое / оговорки

- Число 100 для `+` — факт таблицы кандидата (lmx_expr_row, ряд с приоритетом 100); норма в процитированных
  строках само число не фиксирует.
- На маршруте `--entry none` все пять проб D отвечают 3 и на контроле (см. NAMES-KEYS-C.md, «Непроверяемое»);
  решающие ответы — маршрут `Case\run`, оба маршрута записаны в логах.
- Внутреннее распределение отказа `sys\name` между «нет члена» и «нет имени x» прогон не разделяет (единый
  код 3 без диагностического текста); по коду оба шага дают 3 (отсутствие члена → обычное разрешение →
  operand_read :3168-3169).
