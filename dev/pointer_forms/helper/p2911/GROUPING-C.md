# GROUPING-C: редукции (`reduce := @min`) и синтаксис `fuse`

Отчёт helper, 4 декабря 2026. Request ID `CODER-HELPER-S4-GROUPING-20261204-S4`. Кандидат прогонов:
`build2/opus-lw/stage-coder-ptrfix01/opus-coder-ptrfix01-graph02/graph_trans-prod.exe`. Пробы:
`dev/pointer_forms/helper/p2911/probes/grouping/cases/`, журналы: `dev/pointer_forms/helper/p2911/grouping-cases/`.

ACTIVE COPY: все файлы, на которые ссылается раздел, SAME в tree-linux; в tree-win SAME (см. GROUPING-B.md, заголовок).

## 1. Норма

| Требование | Источник |
| --- | --- |
| Редукции: ядро/состояние/finish; `mapToState`, `mergeState`, `finish`; identity/seed/first/factory; `axis`/`axes` — параметры осей, не depth; оба сразу запрещены; без осей сворачиваются все оси | `docs/spec/TENSOR_EXPRESSIONS.md` §6.1–6.3 (:496–553) |
| Индексное применение с редуктором: `A [/ 1:0; reduce := `+`]` — «сумма скалярных делений … в явно объявленном индексном договоре»; конфигурация передаётся отдельно от имени | TENSOR §7.1 (:587–605) |
| `[+ axis:]` суммирует; `[* axis:]` перемножает; `[+ i:j]` — диагональная сумма | TENSOR §13.3 (:1973–1989) |
| `fuse(expression)`: RAW Expression, поддержанный план без промежуточных Array; обязательный минимум — Scalar и Map с новым результатом; неподдержанный план — диагностика, не молчаливый запасной путь; `destination := fuse(...)` и `slice .: fuse(...)` — сначала результат fuse, затем обычное присваивание | TENSOR §10 (:1693–1773), §8 «Контекст … и fuse» (`TERNARY_AND_SLICES.ru.md:287`), OPERATION_FORMS §14 (:509-510) |
| План: остаток группировки — «(`.:`, редукции, `fuse`, `sys\compile` до исполнения)» — этап 1, пункт 3 | `next_core_tasks_v3.md:451`, `:455` («все квадратные операции, редукции и синтаксис `fuse`») |

## 2. Что реализовано

**Ничего.** Ни одного читателя редукций или `fuse` в активных исходниках нет.

| Факт | Файл:строка | Чем проверено |
| --- | --- | --- |
| Слова `reduce`, `fuse`, `axis`, `sum`, `min` не встречаются ни в ядре, ни в строителе, ни в трансляторе, ни в старом фронтенде (0 вхождений как строк/слов кода) | `dev/pointer_forms/sonnet/s5/src/l2src/`, `dev/pointer_forms/sonnet/src/l2src/`, `dev/pointer_forms/helper/s5/src/l2src/` | grep `-w -i` по трём деревьям: 0 |
| Слова не зарезервированы и не в списках языка (объявляющие: `fn sub fm`; прочие ресиверы: `dynamic L1 L3 if … L2`) | `dev/pointer_forms/sonnet/s5/src/l2src/lmx_language_words.lm2:11`, `:16` | чтение |
| Таблица операторов группировщика не содержит редукционных форм (`[op …]`, унарный `[+ axis:]` и т. п.) | `dev/pointer_forms/sonnet/s5/src/l2src/lmx_graph.lm2:6535-6609` (`lmx_expr_row`) | чтение (см. GROUPING-B §2) |
| Квадратный суффикс P0 сохраняет содержимое `[...]` как написано (`+`, `axis`, `:`, `reduce`, `@`, `min` — атомы; `:=` внутри индекса — плоский атом-токен) | дерево `p0` проб `c_reduce_unary_sum`, `c_reduce_param` | прогоны (журналы) |
| Именованный actual `axis := 1` внутри вызова P0 lowering'ит как обычный вызов с записью `((:= axis 1))` | граф пробы `c_axis_param` (`(:= (data \ seen) (sum (values) ((:= axis 1))))`) | прогон |

## 3. Что отказывает и с чем (код/фаза — пробами)

| Проба | Запись | Фаза и отказ | Журнал |
| --- | --- | --- | --- |
| `values[0:2; reduce := @min]` | `c_reduce_param.lmx` | **СБОРКА**, ответ 2: `graph: 6:30: slice requires its expression projection` — общий отказ строителя на узле-разделителе среза (`l2_graph_build.lm2:1941-1943`); до параметра `reduce := @min` дело не доходит. P0 дерево: атомы `0`, `:` , `2`, затем `@`, `min` внутри `[]` | `grouping-cases/c_reduce_param.txt` |
| `values[+ axis:]` (унарная редукция) | `c_reduce_unary_sum.lmx` | **СБОРКА**, ответ 2: `graph: 6:35: slice requires its expression projection` — тот же отказ на разделителе среза | `grouping-cases/c_reduce_unary_sum.txt` |
| `values reduce @min` | `c_reduce_receiver.lmx` | СБОРКА прошла: граф держит `(:= (data \ seen) (values reduce (@ min)))` как написано. **ЗАПУСК**: `run answered 11` — код 11 вне документированной таблицы ответов 0–8 (`lmx_graph_run.lm2:5478-5483`); диагностического текста нет | `grouping-cases/c_reduce_receiver.txt` |
| `sum(values; axis := 1)` | `c_axis_param.lmx` | СБОРКА прошла (обычный вызов). **ЗАПУСК**: `run answered 3` = «an unknown name» — метода `sum` нет | `grouping-cases/c_axis_param.txt` |
| `fuse(1 + 2)` (минимальный Scalar) | `c_fuse_scalar.lmx` | СБОРКА прошла: P0 делает Frame head="fuse", граф — `(:= (data \ seen) (fuse (1 + 2)))`. **ЗАПУСК**: `run answered 3` — имя `fuse` неизвестно | `grouping-cases/c_fuse_scalar.txt` |
| `result := fuse(a + b)` (минимальный Map) | `c_fuse_map.lmx` | СБОРКА прошла (`(:= result (fuse (a + b)))`). **ЗАПУСК**: `run answered 3` | `grouping-cases/c_fuse_map.txt` |

Контроль пути с кодом 11: `data\seen := values length` — ЗАКОННОЕ ресиверное слово в позиции значения — даёт тот же
`run answered 11` без диагностики (`grouping-cases/` — изоляты `iso_reduce`, `iso_length`, `iso_len_rhs`); при этом
`data\seen := values[1]` и `data\seen := 3 + 4` проходят с кодом 0 (`iso_index_rhs`, `iso_plus_rhs`). То есть 11 —
ответ маршрута «ресиверное слово в значении/операнде» этого интерпретатора, а не вердикт о редукции.

## 4. Что не читается вовсе

- `reduce := @min` как параметр квадратной формы: слово `reduce` сохраняется в графе атомом (проба
  `c_reduce_param`), ни один потребитель его не читает; единственная достигнутая диагностика — отказ на разделе среза.
- `[+ axis:]`/`[* axis:]`: компактная квадратная форма не разбирается в операцию; `+`, `axis` остаются атомами
  внутри индекса (проба `c_reduce_unary_sum`).
- `fuse`: имя обычного вызова; ни зарезервированного слова, ни читателя плана, ни диагностики «unsupported plan» —
  отказ приходит как «неизвестное имя» при запуске (пробы `c_fuse_scalar`, `c_fuse_map`).
- `sum(M; axis := 1)`: нет ни встроенного `sum`, ни читателя `axis` (проба `c_axis_param`; grep 0).

Итог: редукции и `fuse` — «норма молчит в коде»: этап 1 пункт 3 плана (`next_core_tasks_v3.md:451,455`) числит их
нерешённым остатком группировки; сегодня они не проходят ни через одну ветку реализации.
