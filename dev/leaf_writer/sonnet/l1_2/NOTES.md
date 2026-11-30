# L1.2: ядро общего писателя листа (код Sonnet, не собирался и не запускался)

30 ноября 2026. Спецификация — `dev/leaf_writer/opus/SPEC-L1-2.md` (`dcfb0ace4`), части 1–5, печать из части 6 и
самопроверка части 7. Основа: `dev/leaf_writer/opus/l1/tree1b` (L1.1a и L1.1b) для `lmx_types`, `lmx_graph`,
`l2_graph_build`, `tools/build.lm2`, `graph_leaf_rows`; `selfbuild` для `lmx_pool`, `lmx_arena`, `lmx_checks`,
`lmx_range`, `lmx_gc_graph`. В самопроверке повторена правка Opus `1e33548f6` (приведение ответа `abi\receive`).
Кусок о графовом фронтенде — поверх `tree1c`; `l2_frontend_graph.lm2` взят из `selfbuild`.

## Сборка: нужен build-self

Меняются записи заголовка (`LmxPool.record_pad`, `LmxType.LMX_TYPE_LEAF`) и списки экспорта в `tools/build.lm2`:
`pool_names` 22 → 23, `arena_names` 38 → 39, `graph_names` 116 → 128 (`types_names` 23 — уже в L1.1b).

## Что изменено

`tools/build.lm2`: `:1157` `LMX_TYPE_LEAF 41` в конце `LmxType`; `:1181` поле `record_pad`; `:1214` прототип
`lmx_arena_take_leaf`; `:2339`, `:2341`, `:2376` размеры списков; `:2515-2526`, `:3260`, `:3305` имена;
`:3462`, `:3470`, `:3496` счётчики.

`src/l2src/lmx_pool.lm2`: `record_pad` обнуляется (`:258`, `:492`, `:618`); значение типизированной записи — после
добивки и TypeRef (`:405`); новая `lmx_pool_make_leaf` (`:578`).

`src/l2src/lmx_arena.lm2:589`: `lmx_arena_take_leaf`.

`src/l2src/lmx_checks.lm2:55`: вид 10.

`src/l2src/lmx_types.lm2:63`: код листа — известный тип.

`src/l2src/lmx_range.lm2:459-464`, `:518`: адрес и размер типизированной записи учитывают добивку.

`src/l2src/lmx_gc_graph.lm2:53`, `:112`: лист — скалярный пул; префикс с добивкой.

`src/l2src/lmx_graph.lm2`:

- `:1212` `lmx_graph_number_scan` — общий разбор записи числа; `lmx_graph_number_read` (`:1313`) переведён на него,
  ответы прежние; `:1489` `lmx_graph_char_scan`, `lmx_graph_char_read` зовёт его;
- `:1504` `lmx_graph_row_description`, `:1524` `lmx_graph_literal_read`;
- `:1559-1573` отсутствие, каноническое описание, приём литерала в новую память;
- `:1598` `lmx_graph_leaf_write`, `:1641` `lmx_graph_leaf_record`, `:1660` `lmx_graph_leaf_read`, `:1671` переходник
  `lmx_graph_leaf_walk_value`;
- запись в лист: `:1703` `lmx_graph_int_row`, `:1716` `lmx_graph_leaf_value_row`, `:1742` `lmx_graph_leaf_store_in`,
  `:1774` `lmx_graph_leaf_store`, `:1781` `lmx_graph_leaf_record_literal`, `:1806` `lmx_graph_leaf_store_literal`,
  `:1818` `lmx_graph_leaf_store_atom_in`, `:1866` `lmx_graph_leaf_store_atom`;
- `:1926` `lmx_graph_row_word`, `:2081` `lmx_graph_dump_leaf`; вид 10 в `dump_token` (`:3567`), `dump_formal`
  (`:3685`), `dump_block` (`:3814`), `dump_at` (`:4026`);
- `:2589` вид 10 в `lmx_graph_declaration_parts`: объявление со значением (1) или без него (0);
- графовому фронтенду: `:1939` `lmx_graph_leaf_word` (экспорт), `:1948` `lmx_graph_row_cell_is`, `:1967`
  `lmx_graph_leaf_literal`; `:2012` `lmx_graph_scalar_typed_text` отвечает листу со значением.

`lmx_graph_value_int` вид 10 не читает (решение Opus): до L1.3 потребители int берут только вид 1 и прежние ячейки,
а лист другой строки не становится int без конвертации.

`src/l2src/l2_graph_build.lm2`: `:976` `lm_graph_former_head`, `:988` `lm_graph_build_leaf`, выбор `:1444`.

`tests/dyn/graph_leaf_rows.lm2`: `glr_leaf`, `glr_record`, `glr_holds`, `glr_leaves` (`:178-420`), вызов `:425`.
Коды отказа 149–162. Случаи 18–21 берут величины через `c.strtoull` (правка Opus `e93b95543`).

## Отличия от спецификации

1. `lmx_range.lm2` и `lmx_gc_graph.lm2` в списке файлов не названы, но добивка `flong` (8 байт) ломает без них поиск
   записи по адресу и обход сборщика; `lmx_types.lm2` — код листа в `lmx_types_fixed`.
2. Запись нулевого размера занимает один байт полезной части: по формуле шага (8) адрес значения последней записи
   совпал бы с концом куска, и поиск по адресу её не нашёл бы.
3. Писатель принимает литерал во временную память и берёт запись только после согласия строки; отката арены нет —
   отклонённый литерал записи не занимает.
4. Переходник: для строк без кода ядра вид значения — `FOREIGN` (в спецификации `NUMBER`): `lmx_walk_value_storage`
   для `NUMBER` с типом `FOREIGN` даёт 0, а ячейки `FOREIGN` сегодня дают именно этот вид.
5. Новые куски пула листьев — по 16 записей; запечатанный пул и простая арена пропускаются, заводится новый пул
   (в простой арене это пул на запись после первой, как у типизированных записей массивов).
6. Печать — отдельная `lmx_graph_dump_leaf` с ветвями вида 10 в четырёх местах печати, а не внутри
   `lmx_graph_dump_typed`: старые ячейки печатаются как прежде.
7. Ответ писателя 2 (литерал строке не подходит, например дробный в целую) оставляет объявление Structure по
   голове, как прежний путь.

## `sys\typeof` и прочие читатели ячеек в `lmx_graph.lm2`

- `sys\typeof(имя)` листа отвечает его описанием (у листа без значения — описанием отсутствия) уже сейчас:
  `lmx_graph_array_typeof` зовёт `lmx_types_record_reference`, а тот читает TypeRef перед значением любой
  типизированной записи, в том числе листа. `lmx_graph_address_type` отвечает числом (кодом области) и ссылку на
  описание вернуть не может; не менялась.
- Не отвечают (не мои файлы): операнд-путь (`lmx_graph_array_typeof` в `lmx_graph_run.lm2` разбирает только слово;
  путь уходит в числовой расчёт и получает 5) и текст транслятора (`l2_graph_tool.lm2` пишет вызов
  `lmx_graph_address_type`).
- `lmx_graph_scalar_pool` и `scalar_snapshot` в `lmx_graph.lm2` нет. `lmx_graph_scalar_text` листьев не читает;
  `lmx_graph_scalar_typed_text` читает и лист (ниже).

## Графовый фронтенд (поручение Opus: rt02 остановился на `lmx_clock.lm2`)

`src/l2src/l2_frontend_graph.lm2`: `:182` `formal_type` — лист без значения даёт `T: ` со словом строки, лист со
значением — значение по умолчанию (ответ 1); `:301` лист со значением идёт как типизированная ячейка (форма 2);
`:305` лист без значения — место `T: name` без значения (форма 1); `number_out` пишет лист его C-литералом, `:944`
и ветвь формы 2 берут вид 10 вместе с видом 0. Допуск слова строки — прежний (`lm_compiler_graph_number`,
`lm_compiler_graph_scalar`).

C-литерал листа: текст `abi\text` с суффиксом по клеткам строки профиля `integer`, `floating`, `signed`,
`spelling` и размеру: целая без знака — U, 8 байт — LL и ULL; float — f; long double — L; флаги — без суффикса.

Проверено: `check_dedent.py` — 0; `l2_check.sh` по стадии `lw12f` — `ok lmx_graph`; фронтенд — `ok` по копии
стадии в scratch, где в `lmx_graph.h.lm1` добавлен прототип `lmx_graph_leaf_word`. Сборки не было.

Следствия, не проверенные сборкой:

- у `size_t` литерал стал `0ULL` (было `0U`): текст машинных модулей изменится. Транслятор L2 такой литерал в
  исходнике отвергает; в `l1src/l1trans.lm1` проверки чисел не найдено. Opus: изменение ожидаемо.

## Образ листа в трансляторе (поручение Opus; исправлено после `lw12g`)

`dev/leaf_writer/haiku/l1_2_sites/src/l2src/l2_graph_tool.lm2`, `lm_graph_emit_node`, вид 10: лист эмитируется заново
писателем `lmx_graph_leaf_write` над `lmx_graph_row_description` по слову строки (`lmx_graph_leaf_word`): без значения
— без литерала, со значением — через `lmx_graph_literal_read` из C-литерала `lmx_graph_scalar_typed_text`; затем
строка имени. Две ветви образа ячеек берут только вид 0.

- Было (ветвь R10): описание отсутствия эмитировалось обычным узлом. Это описание семейства типов, не узел графа:
  эмиссия отказывала на первом его поле (все шесть строк с `emit answered 5`).
- Было: `c.free` брал `l2_litN\text` у локали по значению (C отверг `->`); теперь через указатель `l2_litpN`.
- `lm_graph_emit_block` не изменён: его список объявлений не включает вид 10, но вид 10 проходит ветвью
  `kind != 4` (пропуск) — так же, как в `lmx_graph_block_body` (`lmx_graph_run.lm2`); ветви вида 10 у
  `lm_graph_emit_declaration` нет, отказа здесь не возникает.
- Нативного понижения листа не добавлено: `lm_graph_emit_model_kind` отдаёт виду 10 динамический путь.
- Проверено: `check_dedent.py` — 0; `l2_check.sh` по копии стадии — `ok l2_graph_tool`. Эмитированный текст не
  транслировался.

## Самопроверки после `lw12g` (поручение Opus)

- `tests/dyn/graph_leaf_rows.lm2`: без `predef` тела профиля (двойные таблицы при связывании); таблицы читаются
  аксессорами `lmx_primitive_profile_rows`, `_name`, `_cell` (`31010747f`).
- `tests/dyn/graph_typed_terminal.lm2` (поверх `selfbuild`): `r` и `n` — лист вида 10; значение читает восстановитель
  (`gt_leaf`: описание строки `size_t`, её ABI, ширина, величина). Коды 80–87 и ответ 7 прежние.
- `check_dedent.py` — 0. `l2_check.sh` тесты не проверяет; не транслировались.

## Запись по пути: значение описания и атом-число (поручение Opus, Fable 19)

- `lmx_graph_leaf_store` литерал по данным не угадывает. Описание значения: зарегистрированное (источник);
  иначе строка по `lmx_graph_leaf_value_row` — текст строки профиля в источнике прежней ячейки или `int` для целого
  `NUMBER` без источника; прочее — `convert` (11). Затем то же каноническое описание — копия. Проверка регистрации
  идёт до чтения полей источника.
- Новый вход `lmx_graph_leaf_store_atom(c.LmxGraph@: g; @: place; @: cell) int` — правая часть записи есть атом-число
  графа (ячейка `lmx_graph_number`: `int` — вид 1 или неизменяемая ячейка вида 0, прочие — ячейка `FOREIGN` с
  контекстом): текст по `abi\text` строки ячейки, `lmx_graph_literal_read`, `lmx_graph_leaf_store_literal`. Ответы —
  как у `leaf_store`: 0; 4 — другая ячейка или без памяти; `LMX_WALK_THROWN + LMX_WALK_NAME_CONVERT` — строка места
  литерал не берёт (1 и 2 от входа литерала).
- Обходчик (`SET_ARG`) графа не имеет. Тела — уровня арены, экспорт: `lmx_graph_leaf_store_in(c.LmxArena@: arena;
  @: place; c.LmxWalkValue@: value)` и `lmx_graph_leaf_store_atom_in(c.LmxArena@: arena; @: place; @: cell)`; графовые
  входы зовут их с `g\arena`. От `g` телам не нужно ничего: запись читает `lmx_graph_leaf_record`, строка `int`
  берётся по имени из профиля (`lmx_graph_int_row`) — без интернирования и состояния графа.
- Проверено: `check_dedent.py` — 0; `l2_check.sh` по стадии `lw12i` — `ok lmx_graph`. Сборки и прогона не было.

## Для мест чтения (часть 6) и сборки

- Вид 10 прочие читатели пока не знают: до их перевода строки набора с готовыми объявлениями не `int` разойдутся.
- `lmx_walk_value_scalar_storage` и копия (`lmx_graph_copy_owned`) ждут пул `FOREIGN`; значение `FOREIGN` из листа
  указывает в пул `LEAF`.
- Не проверено без сборки: принимает ли транслятор весь этот текст (в `L1.1b` он отверг присваивание ответа вызова
  через поле без приведения — все такие присваивания здесь с приведением).
