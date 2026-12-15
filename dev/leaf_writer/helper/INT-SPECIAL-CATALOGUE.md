# INT-SPECIAL-CATALOGUE — где графовый маршрут обращается с int иначе, чем с другими примитивами

База: selfbuild/src/l2src на HEAD main. Только чтение. Колонки: файл:строка и функция | что делает для int | что делает/отказывает другому примитиву | роль читателя.

| Файл:строка | Функция | Для int | Для другого примитива | Роль |
| --- | --- | --- | --- | --- |
| lmx_checks.lm2:19-21 | lmx_l3_type | kind 1 — int-примитив; kind 5 — указатель на int; 8/9 — указатели на int/Lmx без адреса | kind 0 прочее/void; 2-4, 6-7 другие регионы и нетипизированная ссылка | классификация ячеек (все читатели через неё) |
| lmx_graph.lm2:600-603 | lmx_graph_kind | возвращает lmx_l3_type — int-ячейка получает kind 1 | та же функция, разделение по kind делает вызывающий | классификация |
| lmx_graph.lm2:2213 | scalar pool | `pool\type = 0 - c.LMX_TYPE_INT && pool\stride = c.sizeof(c.int)` — пул допускается только для int с C-размером int | другой примитив: ветки нет — пул не допускается | scalar pool (builder/число) |
| lmx_graph.lm2:2218 | scalar pool | сравнение `lmx_graph_scalar_type(pool\scalar_abi) != c.LMX_TYPE_INT` | FOREIGN-пул проверяется по scalar_abi\size и базовому типу; не-int отказывает | scalar pool |
| lmx_graph.lm2:2276-2277 | lmx_graph_assign_int | запись int в слот; комментарий: «0, or 1 when the slot holds no int place. This operation never changes the signature/default declaration shape» | для double/char/u8… отдельной assign-функции нет | path write (int) |
| lmx_graph.lm2:2880 | (ветка базового типа) | `if: base = c.LMX_TYPE_INT` — отдельная ветка для базового int | другие базовые типы идут мимо ветки | ветка ядра |
| lmx_graph.lm2:4244-4251 | (чтение числа) | `lmx_type_base(value\type) != c.LMX_TYPE_INT` отказывает; затем `lmx_walk_value_load(0, …, c.LMX_TYPE_INT, out)` | другой примитив через эту пару не читается | path read числа |
| lmx_graph.lm2:220 | (intern слов) | `state\w_int := lmx_graph_intern_in(state, "int", 3U)` — слово «int» отдельным слотом состояния | другие имена типов слов-слотов не получают | builder |
| l2_graph_build.lm2:532, 747, 773 | builder | `head = state\w_int` — три отдельные проверки головы «int» при построении типизированного места | «double»/«u8»… таких проверок не имеют | builder |
| lmx_graph_run.lm2:2733 | (документ отказов) | ответ 4 — «a slot that holds no int place» | для других примитивов формулировки отказа нет | run (отказы) |
| lmx_graph.lm2:1411 | lmx_graph_number_in | вход числа: `declared` берётся до выбора C99-типа; int-литерал строится построителем | C99-суффиксы дают типы строки каталога (см. :1129-1142) | builder (число) |
| lmx_graph.lm2:1129-1142 | (каталог литералов) | «The literal kind of a catalog row: 2 unsigned, 3 long, 4 ulong, 5 llong, 6 ullong, 7 float, 8 double, 9 flong» — C99-типы числовой константы, отличной от int | сами ряды каталога; int — «0 for any other row» | builder (число) |
| lmx_graph.lm2:1204-1206 | (C99-написания) | «A C99 number spelling (the grammar :77): an integer constant — decimal, octal 0…, hex 0x…, with a suffix of [U/L/UL]; float…» | написания для double/float/… — общие C99-правила, отдельного кода int нет | builder (число) |
| lmx_graph.lm2:1172, 1408 | lmx_graph_scalar_pool / проверка диапазона | «lmx_graph_scalar_pool proves and the interpreter reads»; «1 for an integral literal out of the range of the row» | диапазон берётся из ряда каталога (range) | builder (число) |
| lmx_graph.lm2 (expr) | lmx_expr_apply_int, lmx_expr_apply_unary_int, lmx_expr_int_of, lmx_expr_make_int | четыре int-операции выражения | отдельные *_double/*_char выражений не именованы так | emitter/expr |
| lmx_graph.lm2 | lmx_array_new_int_with_reference | создание Array int со ссылкой | Array другого примитива — без именованного аналога | copy/создание |
| lmx_graph.lm2:1999, 266 | typeof | `fields = 1U && head = lmx_graph_intern("typeof", 6U)`; слово typeof интернировано | typeof возвращает тип любой ячейки, но приёмник выделен словом | typeof |
| primitive.lm2:1-52 | primitive.description | 33 ряда переводчика; int — «C99-int(profile)», keyed | каждый примитив — свой ряд (char…FILE), keyed по имени | источник таблицы переводчика |

## Активная таблица примитивов (l2_pr_t)

- Доступ: l2_frontend_emit.lm2:838, 876, 902, 926 — `int@: pr_t (cast: (int@) (@ c.l2_pr_t))` — фронтенд читает C-массив `c.l2_pr_t`.
- Ряды: primitive.lm2 (таблица primitive.description, 33 ряда переводчика; примечание: «The active profile includes the original 23 rows and the C99/profile aliases…»); генерация профиля — l2_frontend_emit.lm2:968 (predef l2src/lmx_primitive_profile.h.lm1), :1008-1019 (fn lmx_primitive_profile_scalar (size_t: row) → LmxScalarABI; size — её поле).
- Колонки primitive.description (primitive.lm2, строка columns): class, cell, semantic, numeric, integer, floating, reference, opaque, callable, descriptor, signed, width, range, spelling, convert (класс, флаги категорий, width=profile/fixedNN, range=C99-диапазон или фикс, spelling=C-написание, convert=keyed/forbidden).
- Достижимость из графового ядра сегодня: НЕТ прямого доступа к c.l2_pr_t из lmx_graph*.lm2 / l2_graph_build.lm2 (grep — только l2_frontend_emit). Ядро получает размеры иначе: для int жёстко `c.sizeof(c.int)` (lmx_graph.lm2:2213); для FOREIGN-пулов через `pool\scalar_abi` (LmxScalarABI.size, lmx_graph.lm2:2218). Профиль генерируется фронтендом (l2_frontend_emit.lm2:968-1019), а не читается ядром из l2_pr_t.
