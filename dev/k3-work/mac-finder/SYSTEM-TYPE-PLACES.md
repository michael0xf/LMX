# Места, которые зависят от замкнутого набора системных TYPE (для 34-го TYPE `decimal`)

Запрос: mac-numbers (по поручению opus). Только поиск. main на `1bf34902f` (после pull, 2026-12-23). Всё — по тексту `lmx-dev/kernel-3/kernel/*.lm2`, без запуска. Номера строк — по grep на этом коммите.

Важно для постановки: `decimal` в ядре уже есть, но не как 34-е имя таблицы. Он создаётся отдельным корнем `roots\decimal` (`types.lm2:321–323`, 16 байт, выравнивание 8), не входит в 33 имени (`roots\types`), не попадает в `spelling_at` и не проверяется циклом «every name holds its description». Поэтому «34-е» — это либо добавление в таблицу имён, либо признание уже существующего корня. Ниже отмечено, где что.

Оговорки: (1) грепы по шаблонам, а не полный обход программы; (2) `lmx-dev/kernel-3/tests/`, `docs/spec/`, `tools/` не обходились; (3) семейства заданы числами 32–56 в нескольких местах — соответствие числа семейству не проверял.

## (a) Число 33, циклы и таблицы по набору

| Место | Что | Комментарий |
|---|---|---|
| `types.lm2:335` | `roots\types := …create_shape(arena arena\root 33U)` | Число слотов пространства имён, 33 |
| `types.lm2:340–344` | `while: i < 33U` → `spelling_at\of(i)` → `Names\arena_slot_bytes_count\bind` | Связывание каждого имени с его слотом |
| `types.lm2:382–385` | `while: i < 33U` → проверка `type_of(description) = roots\meta` | Все 33 имени должны иметь описание |
| `types.lm2:436–506` | `spelling_at` (индексы 0–32, `return: 0` в конце) | Каноническая таблица порядка смещений; 32 = `"lmx"` |
| `types.lm2:362–378` | `spelled_bytes_alignment\own(…)`, `spelled_description\put(…)`, `spelled_other\alias(…)` | Создание каждого имени: байты и выравнивание; `byte`, `sbyte`, `ssize_t` — алиасы |
| `types.lm2:403–424` | `spelled_numeric\mark(…)` по классам (`signed_class`, `unsigned_class`, `floating_class`, `logical_class`) | Классы числовых имён; `char`/`wchar_t` зависят от знака цели |
| `types.lm2:321–323` | `roots\decimal := …primary(arena 16U 8U)` | Отдельный корень, вне 33 имён |
| `types.lm2:625–636` | `system_types_offset`: `offset >= length(types)` → 0 | Выборка по смещению, без констант |
| `types.lm2:669–677` | обход `roots\types` для канонического имени | Поиск системного TYPE по строке |
| `types.lm2:722–724` | `system_name`: `while: i < length(roots\types)` | Имя TYPE по описанию (обратный поиск) |
| `arrays.lm2:492–493` | `offset != length(roots\types)` → `system_types_offset` | Массивы с системным элементом |
| `graph_put.lm2:116–121` | `index < 33U` → `system_types_offset`; `index = 33U` → `meta`; `index = 34U` → `size` | Число в графе → TYPE. Числа 33/34 — не имена таблицы, а `meta` и `size` |
| `graph_tool.lm2:96–103` | `while: i < length(roots\types)`; `return: 33` для `meta`, `return: 34` для `size` | Вид элемента графа: 33/34 — коды вне таблицы |
| `graph_tool.lm2:476, 2165, 2373` | сравнения `family = 33` / `!= 33` | Литерал семейства 33 |
| `graph_tool.lm2:2187` | `if: kind = 34` | Литерал вида 34 |
| `graph_tool.lm2:500, 1309, 1554, 1599, 1649, 2226, 2381` | `family = 32` (и `1482`: `35 \|\| 47 \|\| 48 \|\| 56 \|\| 32`) | Литералы семейств; совпадение с порядком `types.lm2:30–56` не проверял |

## (b) Печать C-имени системного TYPE в C / L1

Ядро печатает имена через `Types\arena_type_to_ref_lmx\system_name` и через список имён в L1.

| Место | Что печатает |
|---|---|
| `l1_emit_decl.lm2:271` (метод `declaration`, строка 220) | Объявление: `system_name(target_type)` — локальная переменная, вход |
| `printer.lm2:316` (метод `type`, строка 283) | Печать TYPE: `system_name(current)` |
| `printer.lm2:431` (метод `state_value`, строка 277) | Печать значения: `system_name(state\arena, value)` |
| `walk.lm2:1217` (метод `state_many_size_text_to_int`, строка 1182) | Текст ссылки на TYPE: `system_name(base)` |
| `types.lm2:926` (метод `arena_type_to_ref_lmx`, строка 710) | Каноническая текстовая форма TYPE |
| `l1_text.lm2:66–110` (метод `ctype`, строка 61) | Список имён → C-имя: `"unsigned char"` для `byte`, `"signed char"` для `sbyte`, `"ptrdiff_t"` для `ssize_t`, `"Lmx"` для `lmx` (`l1_text.lm2:126–130`) |
| `l1_emit_decl.lm2:377` (метод `write`, строка 376) | `lmx` → `Lmx` в тексте имени |
| `literal.lm2:596–618` (метод `of`, строка 594) | Имя числового литерала по семейству: `"int"`, `"uint"`, `"long"`, `"ulong"`, `"float"`, `"double"`, `"ldouble"` |
| `graph_tool.lm2:276–318` (метод `spelled`, строка 274) | Имя по коду команды: `"schar"`, `"uchar"`, `"short"`, `"ushort"`, `"int"`, `"uint"`, `"long"`, `"ulong"`, `"size_t"`, `"int8_t"`, `"int64_t"` |
| `printer.lm2:432–436` | Имена `"uint"`, `"long"`, `"ulong"` для сравнения в печати |
| `l1_emit_expr.lm2:683, 687` | `"int"`, `"long"` для суффикса литерала |
| `l1_emit_expr.lm2:770` | `integer_suffix\of("int" 3U)` |

Дополнительно: `l1_cname.lm2` — FNV-хеш пути (не имена TYPE); к TYPE не относится.

## (c) Предикаты классификации TYPE

Определения в `types.lm2`:

| Предикат | Место | Условие |
|---|---|---|
| `integral` | `types.lm2:984–989` | числовой класс = `signed_class` или `unsigned_class` |
| `scalar` | `types.lm2:991–1003` | собственное семейство, `bytes ≠ 0`, не `meta`, не `structure`, не указатель |
| `numeric` (TYPE числа) | `types.lm2:1005` и `1470` | `Types\item_to_ref_lmx\numeric(type)` |
| `floating` | `types.lm2:1244` | класс = `floating_class` |
| `pointer` / `structure` / `character` / `integer` / `unsigned_integer` / `long_integer` | `types.lm2:1384–1400` | возвращают корни `roots\pointer`, `roots\structure` и т. д. |
| `signed_class`, `unsigned_class`, `logical_class`, `floating_class`, `opaque_class` | `types.lm2:1450–1462` | возвращают корни классов |

Кто вызывает `scalar` (`arena_type_to_int\scalar`), 13 мест:

- `arrays.lm2:77`
- `collection.lm2:666`
- `graph_tool.lm2:838`, `graph_tool.lm2:2304`
- `interpreter.lm2:762`, `812`, `1134`, `1742`
- `records.lm2:263`
- `static.lm2:440`, `451`
- `types.lm2:1800`, `1814`

Примечание к `scalar`: `decimal` (16 байт, собственное семейство, `type != meta/structure/pointer`) под это условие подпадает. Если в `decimal` нет других исключений, он станет скаляром без явного правила. Это следует из текста условия, проверки не делал.

Вызовы `integral`, `floating`, `numeric` — `grep` не сводил по файлам (около 39 совпадений по `Types\arena_type_to_int\…`, `Types\item_to_ref_lmx\numeric`); их полный список можно собрать тем же шаблоном.

## (d) Места, которые переключаются по написанию имени

Списки имён, не таблица преобразований:

- `types.lm2:442–506` — `spelling_at` (см. (a)).
- `l1_text.lm2:66–110` — `ctype` (см. (b)), самый длинный список.
- `graph_tool.lm2:276–318` и `literal.lm2:596–618` — имя по коду/семейству.
- `printer.lm2:432–436`.
- `l1_emit_expr.lm2:683, 687`, `l1_emit_expr.lm2:1183` (`spelled := "void"`).
- `l1_emit_decl.lm2:264, 281, 292` (`base := "void"`), `352`, `669`, `735` (`text_put\add("void")`).
- `l1_receivers.lm2:172` — `"char"`.
- `walk.lm2:5226` (`"void"`), `walk.lm2:7071, 7133, 7189` (`note(state "lmx")` — текст, не имя).
- `interpreter.lm2:1146` — `intern(arena "size_t" 6U)`.

Вызовы `Literal\arena_spelled\system(arena "…")` (подсчёт по файлам): `admission.lm2` 11, `interpreter.lm2` 13, `static.lm2` 14, `walk.lm2` 13, `fold.lm2` 8, `literal.lm2` 10, `printer.lm2` 8, `arrays.lm2` 1, `builder.lm2` 1, `l1_emit_expr.lm2` 1. Все они задают имена, которые должны остаться в наборе.

`conversion_table.lm2:132–215` — строки таблицы преобразований по именам (`int`, `long`, `double`, `bool`, `int8_t` …). Это данные, а не набор; каждое новое имя нужно проверять на отсутствие строки.

## (e) Как добавлялись `char`, `double`, `lmx`, `decimal`

- В истории `kernel-3` первый коммит с `"char"`, `"double"`, `"ldouble"`, `return: "lmx"` и `roots\decimal` — `2787720cd` (2026-12-14, «redisign 5»). Это переписывание, поэтому по `-S` видна только дата появления пути, не автор имени.
- Комментария, объясняющего добавление `char`/`double`/`lmx`, в `types.lm2` не найдено. Есть комментарий про `decimal` (`types.lm2:312–322`): «the decimal TYPE is also the carrier of the exact number … its numeric class is itself».
- Слова автора о `decimal` как системном TYPE: `dev/k3-actors/fable/DECIMAL-IS-A-SYSTEM-TYPE-20261223.md` (пришло в `pull` вместе с этим коммитом; файл не читал подробно).
- Для `lmx` как места (`06613c4ca`): в коммите есть `Types\arena_to_ref_lmx\…` и `Builder\arena_place_declared_to_ref_lmx`, но точной строки о добавлении TYPE `lmx` не нашёл. Указанная в запросе связь (`06613c4ca`) — по тексту коммита, это «throws / catch without values».

## Что не просмотрено

- Семейства по числам 32–56 (сопоставление с `types.lm2:30–56` не проверял).
- Полный список вызовов `integral`/`floating`/`numeric`.
- `tests/`, `tools/`, `docs/spec/` и C-шаблоны в `seed/linux`.
- Проба `decimal` не запускалась.
