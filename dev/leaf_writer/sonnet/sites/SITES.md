# SITES — как получен список

Скрипт: temp sites_final.py (python -I -B). Полнота повторяется запуском скрипта по восьми файлам selfbuild/src/l2src.
Одна строка таблицы — одна строка исходника; колонка test перечисляет все метки строки.
role и leaf решены по функции целиком (одно решение на функцию), построчные отклонения — в note.

Метки-вызовы: kind-get — место получения вида листа (сам lmx_l3_type обёрнут в lmx_graph_kind,
lmx_graph.lm2:603); lmx_graph_scalar_pool(, lmx_int_value_known(, lmx_int_store_known(, lmx_graph_int(,
lmx_graph_uninit_int(, lmx_graph_value_int, lmx_graph_assign_int — пул и int-доступ к листу.

Метки-сравнения: kind=N / kind!=N — сравнения вида листа с голой цифрой, все вхождения строки
объединены (сравнения kind и target_kind дают одну метку). Значения вида (l2_graph_tool.lm2:174-183):
0 скаляр/имя, 1 int, 2 слово, 3 ссылка без int-значения, 4 Structure, 5 ссылка на int, 6 ссылка на Lmx,
8/9 те же без адреса. Проверки вида узла P0 и внутренних записей (Value, активация, рабочая строка)
попадают в таблицу только через имя kind; их смысл назван в note (не виды листа).

leaf: yes — проверяемое значение может быть листом графа (int/word/скаляр-ячейка); no — только
ссылки, Structure или виды внутренних записей. Построчное отклонение от решения функции объяснено в note.
role: print, typeof, copy, gc, emitter, path write, path read, frame fill, builder; other — с именованной
ролью в note («роль: …» — функция не из перечня: инспекторы записей, разборы, свидетели, диагностика).

Атрибуция функций: заголовки fn: и sub: (sub: исправлен по lm_graph_launch_actual,
lm_graph_context_scan — 4 строки 51efdc39c были приписаны прежней fn:-функции). Добавлена строка
lmx_graph.lm2:2229 (end: lmx_graph_value_int), пропуск первого выпуска.

Файлы: lmx_graph.lm2, lmx_graph_run.lm2, l2_graph_tool.lm2, lmx_walk_values.lm2, l2_graph_build.lm2, lmx_gc_graph.lm2, lmx_value_owned.lm2, lmx_graph_copy_owned.lm2

## Счётчики по файлам
- l2_graph_build.lm2: 21
- l2_graph_tool.lm2: 109
- lmx_gc_graph.lm2: 2
- lmx_graph.lm2: 162
- lmx_graph_copy_owned.lm2: 1
- lmx_graph_run.lm2: 430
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
- kind-get: 369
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
- lmx_graph_scalar_pool: 31
- lmx_graph_uninit_int(: 3
- lmx_graph_value_int: 19
- lmx_int_store_known: 11
- lmx_int_value_known: 27

## Счётчики по role
- builder: 141
- copy: 1
- emitter: 70
- frame fill: 117
- gc: 2
- other: 172
- path read: 115
- path write: 56
- print: 60
- typeof: 4

## Счётчики по leaf
- no: 386
- yes: 352

## Найдено, но не включено

- Комментарии (строки, начинающиеся с #): 4616
- Объявления самих функций (fn:/sub: с именем из перечня): 19
- kind=N, где kind получен не из lmx_graph_kind/lmx_l3_type (категории number_kind, виды P0,
  работы/Value/записей активации): метка not-leaf-kind, leaf=no (sonnet-03 п.1).
- Вид через переменную с другим именем: все точки получения вида пишут kind/target_kind (grep).
