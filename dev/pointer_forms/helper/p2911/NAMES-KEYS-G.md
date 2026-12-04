# NAMES-KEYS — секция G: профили примитивов (таблицы и чтение ключей)

Запрос CODER-HELPER-S2-NAMES-KEYS-20261204-S2, секция G. helper, 4 декабря 2026.

Норма: docs/spec/reference/field-name-keys.md :43 (таблицы), LMX_semantics #registries;
projects/graph-input.md #names-rollout шаг 4 (:14).

## Действующие копии

shadow_check.py по обоим деревьям (tree-win и tree-linux): `src/l2src/primitive.lm2` и
`src/l2src/convert.lm2` — «from base» в обоих деревьях; ни одна папка оверлея цепочки
(tree1c, l1_3 ×3, pointer_forms ×3, их s5 ×3, astra_port) файла не держит. Действующие копии:

| файл | действующая копия |
| --- | --- |
| primitive.lm2 | selfbuild/src/l2src/primitive.lm2 |
| convert.lm2 | selfbuild/src/l2src/convert.lm2 |
| l2_frontend_lower.lm2 (table_find/table_col) | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2 == dev/linux_bootstrap/sonnet/astra_port/src/l2src/l2_frontend_lower.lm2 == копия дерева (SHADOWED, содержимое совпадает) |
| l2_frontend_core.lm2 (загрузчик таблиц) | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2 (SHADOWED) |
| l2_frontend_helpers.lm2 (payload_eq) | dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2 (SHADOWED) |

## Как написаны имена таблиц, столбцов и цели `end`

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Объявление таблицы | `table:` | selfbuild/src/l2src/primitive.lm2:12; selfbuild/src/l2src/convert.lm2:1 | чтение |
| ИМЯ таблицы — точный идентификатор В ОБРАТНЫХ КАВЫЧКАХ | `name: `primitive.description`` | primitive.lm2:14 | чтение |
| ИМЯ таблицы (вторая) | `name: `primitive.convert`` | convert.lm2:3 | чтение |
| СТОЛБЦЫ — простые идентификаторы после `class:`/`categoryFlag:` | `columns: (class: class) (categoryFlag: cell) (class: semantic) … (class: spelling) (class: convert)` | primitive.lm2:15 | чтение |
| Столбцы второй таблицы: простые + типизированные `(@: char: kind)` и т.п. | `columns: (class: from) (class: to) (categoryFlag: forbidden) (@: char: kind) (@: char: receiver) (@: char: impl)` | convert.lm2:4 | чтение |
| ЦЕЛЬ `end` — точный идентификатор в кавычках, совпадающий с именем | `end: `primitive.description`` | primitive.lm2:52 | чтение |
| Цель `end` второй таблицы | `end: `primitive.convert`` | convert.lm2:126 | чтение |
| Ключи строк — простые идентификаторы (int, long, u32, …); значения-строки — литералы | строки `rows:` | primitive.lm2:17-51; convert.lm2:6-125 | чтение |

## Как читается ключ: `lm_compiler_table_find` и `lm_compiler_table_col`

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Найденная сторона хранится как БАЙТЫ ТОКЕНА: загрузчик кладёт сырой атом `tb_name_cell[0][t] := (cast: (c.LmP0Text@) f\value\as\atom)` — для `` `primitive.description` `` это 23 байта с кавычками | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_core.lm2:3274 | sonnet/s5 == дерево | чтение |
| Имена столбцов хранятся так же сырыми атомами | core.lm2:3297 (`name := (cast: (c.LmP0Text@) v\as\atom)`) и :3301 (`name := column\name`) | та же | чтение |
| Проверка дублей таблиц и столбцов — через `lm_compiler_payload_same` (снятие по одной внешней паре с каждой стороны) | core.lm2:3278 (таблицы), core.lm2:3310 (столбцы) | та же | чтение |
| Сравнение в `lm_compiler_table_find` — `c.lm_compiler_payload_eq(tb_name_cell[0][t], name)` | dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_lower.lm2:1091 | sonnet/s5 == astra_port == дерево | чтение |
| Сравнение в `lm_compiler_table_col` — `c.lm_compiler_payload_eq(tbc_name_cell[0][tb_col0_cell[0][t] + k], name)` | lower.lm2:1104 | та же | чтение |
| `lm_compiler_payload_eq` снимает ОДНУ внешнюю пару кавычек со стороны ТОКЕНА и сравнивает с байтами ЗНАЧЕНИЯ аргумента (`strlen` + `memcmp`) | dev/pointer_forms/sonnet/src/l2src/l2_frontend_helpers.lm2:2560-2566 | sonnet/src == дерево | чтение |
| Аргументы поиска — значения без кавычек: `"primitive.description"`, `"primitive.convert"`, столбцы `"class"`, `"cell"`, `"from"`, `"to"`, `"forbidden"`, `"receiver"`, `"range"`, `"spelling"`, `"reference"`, `"opaque"`, `"callable"`, `"descriptor"` | lower.lm2:1140, 1146, 1194, 1198 (через `lm_compiler_convert_colname`/`lm_compiler_prim_colname`); dev/pointer_forms/sonnet/s5/src/l2src/l2_frontend_emit.lm2:853, 891, 1021, 1130, 1250, 1271-1274, 1381, 1401-1405, 1678 | sonnet/s5 == дерево | grep по активным копиям |

## Вердикт чтения

Ключ читается как **ЗНАЧЕНИЕ СО СНЯТОЙ ВНЕШНЕЙ ПАРОЙ**, а не как байты токена: сохранённый токен
`` `primitive.description` `` (23 байта) сопоставляется со значением `"primitive.description"` (21 байт),
потому что payload_eq снимает внешние кавычки на стороне токена. По норме (field-name-keys.md :13-18,
:38) ключ написанного точного идентификатора включает обе кавычки, и выбрать его должна строка
`` "`primitive.description`" `` — теперешнее чтение и есть «старое равенство», замену которого
назначает шаг 4 плана (projects/graph-input.md :14: «перенести `name` таблиц `primitive.description` и
`primitive.convert` на строки, согласовать их закрывающие `end` с договором этой формы»). Отдельные
ключи с кавычками и без сегодня НЕ различаются этим сравнением (половина «отдельные ключи с кавычками
и без выбирают разные записи» приёмки :31 на этом слое не выполняется).

## Цель `end` (общий механизм)

| факт | файл:строка | действующая копия | чем проверено |
| --- | --- | --- | --- |
| Общая проверка цели `end` — `lm_compiler_fn_close` сопоставляет атом цели с открывшим именем через `lm_compiler_text_same` — СЫРЫЕ байты, без снятия | helpers.lm2:490-514 (сравнение :509); text_same helpers.lm2:793-799 | sonnet/src == дерево | чтение |
| Диагностика «end target does not match close target» | core.lm2:9270, 9408, 9976; emit.lm2:5161-5163 | sonnet/s5 == дерево | чтение |

Прobe-наблюдение маршрутов на coder-ptrfix01 (дополнение к чтению): маршрут emit (native/forced) зонда
отвечает 5 равномерно для всех файлов, включая заведомо проходимые (nh_10) — таблицы через фронтенд на
зонде не исполнялись; конверсия int→long на маршруте run отвечает 7 (nh_08). Вердикт чтения выше — из
действующих исходников (файл:строка), не из прогона.
