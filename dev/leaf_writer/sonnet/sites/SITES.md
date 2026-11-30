# SITES — как получен список

Скрипт: temp leaf_sites.py (python -I -B). Полнота повторяется запуском скрипта по восьми файлам selfbuild/src/l2src.
Одна строка таблицы — одна строка исходника; колонка test перечисляет все метки, найденные в строке.

Метки-вызовы: lmx_graph_kind( — место получения вида листа (сам lmx_l3_type обёрнут в lmx_graph_kind,
lmx_graph.lm2:603); lmx_graph_scalar_pool(, lmx_int_value_known(, lmx_int_store_known(, lmx_graph_int(,
lmx_graph_uninit_int(, lmx_graph_value_int, lmx_graph_assign_int — пул и int-доступ к листу.

Метки-сравнения: kind=N / kind!=N — сравнения вида листа с голой цифрой, все вхождения в строку
объединены (например kind=1,5,6,8,9; сравнения kind и target_kind, lmx_graph_run.lm2:9549, дают одну общую метку).
Значения вида (l2_graph_tool.lm2:174-183): 0 скаляр/имя, 1 int, 2 слово, 3 ссылка без int-значения,
4 Structure, 5 ссылка на int, 6 ссылка на Lmx, 8/9 те же без адреса.
Сравнения вида узла P0 (kind != c.LM_P0_NODE_ATOM и т.п.) не имеют голой цифры и в таблицу не попадают.

Файлы: lmx_graph.lm2, lmx_graph_run.lm2, l2_graph_tool.lm2, lmx_walk_values.lm2, l2_graph_build.lm2, lmx_gc_graph.lm2, lmx_value_owned.lm2, lmx_graph_copy_owned.lm2

## Счётчики по файлам
- l2_graph_build.lm2: 21
- l2_graph_tool.lm2: 109
- lmx_gc_graph.lm2: 2
- lmx_graph.lm2: 162
- lmx_graph_copy_owned.lm2: 1
- lmx_graph_run.lm2: 431
- lmx_walk_values.lm2: 13

## Счётчики по test
- kind!=0: 6
- kind!=1: 7
- kind!=1,2: 1
- kind!=1,2,4: 1
- kind!=1,3: 3
- kind!=1,5,6: 1
- kind!=2: 3
- kind!=2,4: 1
- kind!=3: 1
- kind!=4: 16
- kind!=4,2: 2
- kind!=5: 2
- kind!=5,6: 5
- kind!=5,7,8: 1
- kind!=7: 1
- kind!=8,9: 1
- kind=0: 32
- kind=0,4: 1
- kind=1: 16
- kind=1,2,3,6: 1
- kind=1,2,5,6: 1
- kind=1,2,5,6,4: 1
- kind=1,3: 9
- kind=1,3,2: 1
- kind=1,3,5,6,8,9: 2
- kind=1,3,5,6,8,9,0: 2
- kind=1,5,6: 3
- kind=1,5,6,2: 1
- kind=1,5,6,8,9: 1
- kind=2: 20
- kind=2,1,4: 1
- kind=2,4: 1
- kind=2,4,5,6,1: 1
- kind=3: 18
- kind=3,!=3: 1
- kind=3,5,6,8,9: 1
- kind=3,5,6,8,9,1: 1
- kind=3,8,9: 4
- kind=4: 35
- kind=4,2: 4
- kind=5: 8
- kind=5,6: 5
- kind=5,6,7,8,9: 2
- kind=5,6,8,9: 3
- kind=6: 13
- kind=6,9: 1
- kind=7: 3
- kind=8: 8
- kind=8,9: 9
- kind=9: 6
- lmx_graph_assign_int: 5
- lmx_graph_int(: 22
- lmx_graph_kind(: 369
- lmx_graph_scalar_pool: 32
- lmx_graph_uninit_int(: 3
- lmx_graph_value_int: 19
- lmx_int_store_known: 11
- lmx_int_value_known: 27

## Счётчики по role
- builder: 10
- copy: 1
- emitter: 78
- gc: 3
- other: 425
- path read: 123
- path write: 48
- print: 50
- typeof: 1

## Найдено, но не включено

- Комментарии (строки, начинающиеся с #): 4616
- Объявления самих функций (fn: с именем из перечня): 18
- Сравнения вида узла P0 (LM_P0_NODE_*): другой вид, не вид листа.
- Вид через переменную с другим именем: все точки получения вида в восьми файлах пишут переменную
  kind (или target_kind, lmx_graph_run.lm2:9549) — проверено grep по (kind|k) := lmx_graph_kind/lmx_l3_type.
