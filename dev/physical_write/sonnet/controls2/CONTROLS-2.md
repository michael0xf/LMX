# Контроли второго дизайна физической записи: программы и база

Sonnet, 30 ноября 2026. Request ID `FABLE-OPUS-PW-CORRECTED-RULE-20261130-01 (sonnet)`. Задание Opus: программы ровно
для мест черновика 1 (`dev/physical_write/opus/DESIGN-PHYSICAL-WRITE-2.md`, sha256 `5156678f96590a3d`) без `fn:` и
`sub:`; ожидаемые значения — только после принятого черновика. Ревью Fable 9.15 (`32f0a412`) учтено в заголовках
индексных программ. Проверялся только интерпретатор и перевод в L1; ядро, инструмент и `selfbuild/` не менялись.

## Запуск

```
python -I -B dev/physical_write/sonnet/controls2/run_controls2.py
```

| метка | graph tool | sha256 |
| --- | --- | --- |
| s2k04 (исходники — опубликованная база: `lmx_graph_run` `ea55840d`, `l2_graph_tool` `242bc66d`) | `build2/opus-s2/stage-s2k04/opus-s2k04-graph02/` | `b0fea39b` |
| pwn01 (счётчик Opus поверх базы; его строки `PW-…` показывают достигнутую ветвь) | `build2/opus-s2/stage-pwn01/opus-pwn01-graph02/` | `c2fc201b` |

Каждый прогон — слот `lmx-dev sandbox-build`. Таблица — `BASE.tsv` (sha256 `591ef461` для первых 23 строк, `e1dddb07` с двумя добавленными), логи —
`build2/sonnet-physw/controls2/<метка>/<каталог>/`. «exit N» — код выхода программы, «run N» —
`graph: run answered N`. Результаты s2k04 и pwn01 совпадают во всех строках.

## Чтение правой части (2.3): `programs/`

Наблюдение — `length(held)`: ссылка на `R` из двух полей даёт 42, группа из одного имени — 41.

| программа | место | база | строки pwn01 | по ревью 9.15 |
| --- | --- | --- | --- | --- |
| name_group | голое имя в R0, место-ссылка | exit 41 | — | место меняется |
| name_plain | близнец без скобок | exit 42 | — | |
| method_group | голое имя в коде метода области | exit 41 | — | место меняется |
| method_plain | близнец без скобок | exit 42 | — | |
| path_group | путь `D\held` | exit 41 | `PW-CONTRACT2`, `PW-ROUTE path` | место меняется |
| path_plain | близнец без скобок | exit 42 | `PW-ROUTE path` | |
| index_group | индекс, ссылка | exit 41 | `PW-ROUTE index` | как на базе |
| index_plain | близнец без скобок | exit 42 | `PW-ROUTE index` | как на базе |
| index_int_group | индекс, элемент int | exit 41: запись проходит, в графе перемена | `PW-ROUTE index` | как на базе |
| index_int_plain | близнец без скобок | run 4 | `PW-INDEX-NUMBER` | как на базе |
| int_name_group | место int, группа | exit 47 | — | не должно меняться |
| int_path_group | поле int, группа | exit 47 | `PW-ROUTE path` | не должно меняться |

Ожидаемые исходы записаны позже, после приёмки черновика 2: `EXPECTED.tsv` и `EXPECTED.md`. Тогда же в `reach/`
добавлены две программы с путём по слову головы: их исходы на базе есть в `BASE.tsv` и в `EXPECTED.md`, в таблицах
этой записки их нет. Таблица `BASE.tsv` после этого содержит 25 строк.

## Выпущенный код (только перевод в L1, без сборки)

`graph_trans-prod.exe 0 entry 0 -- emit <файл> <выход> native` инструментом s2k04, в том же слоте: все 12 программ из
`programs/` переводятся; тексты — `build2/sonnet-physw/controls2/emit-final/`.
- Корень R0 выпущен собственными инструкциями у `name_group`, `name_plain`, `int_name_group`, `method_group`,
  `method_plain`. У `path_*`, `index_*` и `int_path_group` корень исполняет обходчик (`lmx_graph_run`).
- В `name_group` выпущенный корень берёт `(k)` группой: `if: l2_k6 != 6 && lmx_graph_eval_value(…)`, затем
  `lmx_graph_place_store_reference` — это место `l2_graph_tool.lm2:1743-1744`.
- Эмиттер собирает только объявления с головами `fn` и `sub` (`lm_graph_collect_methods`, `l2_graph_tool.lm2:2352`),
  поэтому тело `method_group` исполняет обходчик.
- Выпущенную запись по пути с группой ни одна из этих программ не достигает; другие формы я не перебирал.

## Барьеры (2.1 и 2.2): `reach/`

| программа | что написано | база | строки pwn01 |
| --- | --- | --- | --- |
| immutable_path_write | `D\x := 7` над `immutable: int: x 1` | run 4 | `PW-KIND` |
| const_path_write | то же над `const: int: x 1` | run 4 | `PW-KIND` |
| immutable_size_path_write | `D\x := D\y` над `immutable: size_t: x 1` | run 4 | `PW-KIND` |
| plain_size_path_write | то же без модификатора | exit 41, запись проходит | `PW-ROUTE path` |
| plain_long_path_write | то же с `long`, без модификатора | run 4 | `PW-KIND` |
| immutable_head_read | чтение `D\immutable\x` | run 3 | — |
| immutable_short_read | чтение `D\x` | run 5 | — |
| immutable_index_read | чтение `D[0][0]` | exit 41 | — |
| immutable_index_write | `D[0][0] := 7` над неизменяемым int | run 4 | `PW-INDEX-NUMBER` |
| plain_index_write | `D[0][0] := 7` над int без модификатора | run 4 | `PW-INDEX-NUMBER` |
| group_assign | `(x y) := (y x)` | build answered 2: `bare := requires its Expression projection` | — |

- Ни одна программа не напечатала `PW-SLOT barrier`.
- Записи по пути над `immutable` и над `const` отказывают одной строкой, по виду места, раньше записи. Причина по
  коду базы (прочитано после первой записи): поиск имени шага выбирает в `D` поле с записью модификатора
  (`lmx_graph_step_index` → `lmx_graph_data_find_scope`, `lmx_graph_run.lm2:2520`, `:2394`), а
  `lmx_graph_binding_leaf` (`lmx_graph.lm2:1975-1982`) проходит внутрь только записи `private`; для `const` и
  `immutable` он возвращает саму запись, её вид не int и не ссылка. `lmx_graph_step_place` (`:2703-2728`) под запись
  не спускается.
- Поэтому исходной программы, доходящей до барьера 2.1 или 2.2 на этой базе, я не получил; их места проверяют две
  самопроверки из раздела 3 черновика. То же с пунктом 5 ревью 9.15 (тип `immutable int` после записи по пути).
- Скалярный маршрут по пути из программы достижим без модификатора (`size_t`); `long` отказывает и без него.
- Вне среза: запись числа по индексу отказывает 4 и без модификаторов; групповое присваивание не принимает построитель.
