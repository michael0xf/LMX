# base:tinyspline — справка по методам

Закреплённая версия исходников: `0.6.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

† — назначение восстановлено по имени аргумента, его типу и контексту функции; источники приведены у соответствующей функции.

<a id="method-capi_aefed93ad97c6831"></a>
## `ts_arr_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@tsReal` | [in] array, который необходимо заполнить. |
| `num` | `size_t` | [in] Длина заполнения. |
| `val` | `tsReal` | [in] Значение для заполнения в `arr.`. |

```c
void TINYSPLINE_API ts_arr_fill ( tsReal * arr , size_t num , tsReal val )
```

Заполняет заданный array `arr` `val.`.

**Нативный результат:** `void`.

**Форма вызова [`ts_arr_fill`](../math.lm2#L39426):**

```lm2
math\spline\tinyspline\ts_arr_fill(input_arr input_num input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3457](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3457)

Источник: [tinyspline.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3075) · [tinyspline.h:3086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3086)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7b6db2ab32a288d0"></a>
## `ts_bspline_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `@const_tsBSpline` | [in] Сплайн, который необходимо совместить с `s2.`. |
| `s2` | `@const_tsBSpline` | [in] Сплайн, который необходимо совместить с `s1.`. |
| `epsilon` | `tsReal` | [in] alignment сплайна зависит от угла наклона. Этот parameter используется в ::ts_bspline_elevate_degree для проверки того, являются ли две контрольные точки, `p1` и `p2`, "equal", то есть расстояние между `p1` и `p2` меньше или равно `epsilon.`. Допустимое значение по умолчанию: ::TS_POINT_EPSILON. |
| `s1_out` | `@tsBSpline` | [out] Согласованная версия `s1.`. |
| `s2_out` | `@tsBSpline` | [out] Согласованная версия `s2.`. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_align ( const tsBSpline * s1 , const tsBSpline * s2 , tsReal epsilon , tsBSpline * s1_out , tsBSpline * s2_out , tsStatus * status )
```

Изменяет сплайны `s1` и `s2` так, чтобы они имели одинаковую степень и количество контрольных точек/узлов (без изменения формы `s1` и s2). Полученные сплайны сохраняются в `s1_out` и `s2_out.`. Если s1 != `s1_out`, внутреннее состояние `s1` не изменяется, то есть s1_out является новым независимым instance ::tsBSpline. То же самое справедливо для s2 и `s2_out.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если не удалось выделить memory.

**Форма вызова [`ts_bspline_align`](../math.lm2#L38490):**

```lm2
math\spline\tinyspline\ts_bspline_align(input_s1 input_s2 input_epsilon input_s1_out input_s2_out input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:2630](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2630)

Источник: [tinyspline.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2424) · [tinyspline.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2454)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_a837e2c0527b211c"></a>
## `ts_bspline_bisect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для оценки |
| `value` | `tsReal` | [in] Значение (укажите на компонент `index`), которое нужно найти. |
| `epsilon` | `tsReal` | [in] Максимальное расстояние (включительно). |
| `persnickety` | `int` | [in] Указывает, следует ли возвращать TS_NO_RESULT, если нет точки P, удовлетворяющей условию расстояния (!= 0 для включения, == 0 для отключения). Если отключено, возвращается лучшая точка подгонки. |
| `index` | `size_t` | [in] Компонент точки. |
| `ascending` | `int` | [in] Указывает, сортируются ли контрольные точки `spline` в восходящем (!= 0) или в нисходящем (== 0) порядке в компоненте `index.`. |
| `max_iter` | `size_t` | [in] Максимальное количество итераций (30 — разумное значение по умолчанию). |
| `net` | `@tsDeBoorNet` | [out] Выходной parameter. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_bisect ( const tsBSpline * spline , tsReal value , tsReal epsilon , int persnickety , size_t index , int ascending , size_t max_iter , tsDeBoorNet * net , tsStatus * status )
```

Пытается найти точку P на `spline` такую, что:

ts_distance(P[index], значение, 1) <= fabs(эпсилон)

Эта function использует method деления пополам для определения P. Соответственно, ожидается, что контрольные точки `spline` отсортированы по index компонента либо в порядке возрастания (если `ascending` != 0), либо в порядке убывания (если `ascending` == 0). , если контрольные точки `spline` не отсортированы по компоненту). `index`, поведение этой function не определено.
В целях безопасности расстояние P[index] и `value` сравнивается с абсолютным значением `epsilon` (с использованием fabs).

method деления пополам представляет собой итерационный подход, который минимизирует ошибку (`epsilon`) на каждом шаге итерации, пока не будет найден "optimum". Однако может не быть точки P, удовлетворяющей условию расстояния. Таким образом, количество итераций должно быть ограничено (`max_iter`). В зависимости от домена контрольных точек `spline` у компонентов `index` и `epsilon`,
max_iter  варьируется от 7 до 50. Однако в большинстве случаев с `max_iter` == 30  должно быть все в порядке. parameter `persnickety` позволяет определить поведение этой function в случае, если после итераций `max_iter` не было найдено ни одной точки. Если включено (!= 0), TS_NO_RESULT , возвращается. Если отключено (== 0), возвращается наилучшая точка подгонки.

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если размер контрольных точек `spline` <= `index.`
TS_NO_RESULT
Если `persnickety` включен (!= 0) и нет точки P, удовлетворяющей условию расстояния.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_bisect`](../math.lm2#L38971):**

```lm2
math\spline\tinyspline\ts_bspline_bisect(input_spline input_value input_epsilon input_persnickety input_index input_ascending input_max_iter input_net input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1419](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1419)

Источник: [tinyspline.h:1817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1817) · [tinyspline.h:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1873)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c5e2a8abe1aefce7"></a>
## `ts_bspline_chord_lengths`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для запроса. |
| `knots` | `@const_tsReal` | [in] Узлы для оценки `spline`. |
| `num` | `size_t` | [in] Количество узлов в `knots.` |
| `lengths` | `@tsReal` | [out] Суммарная длина хорд. <tt>lengths[i]</tt> — длина \p сплайна в узле <tt>i</tt> (<tt>knots[i]</tt>). |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_chord_lengths ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * lengths , tsStatus * status )
```

Вычисляет совокупные длины хорд точек заданных узлов. Обратите внимание, что первая длина (т. е. <tt>lengths[0]</tt>) ) всегда равна `0`, даже если минимум домена `spline` меньше первого узла (т. е. <tt>knots[0]</tt>). ). Кроме того, возвращаемые длины могут быть неточно, если `spline` является разрывным (т. е. кратность одного из внутренних узлов равна порядку сплайна) с неравными точками оценки - в таком случае в расчет включается только первый результат оценки.

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `spline` не определен ни в одном из узлов в `knots.`
TS_KNOTS_DECR
, Если `knots` не монотонно возрастает.
TS_MALLOC Если не удалось выделить memory.

pre: `knots` и `lengths` имеют длину `num.`.

**Форма вызова [`ts_bspline_chord_lengths`](../math.lm2#L38591):**

```lm2
math\spline\tinyspline\ts_bspline_chord_lengths(input_spline input_knots input_num input_lengths input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1691](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1691)

Источник: [tinyspline.h:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2005) · [tinyspline.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2037)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b32bba86cf117101"></a>
## `ts_bspline_compute_rmf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для запроса. |
| `knots` | `@const_tsReal` | [in] Узлы для запроса `spline`. |
| `num` | `size_t` | [in] Количество элементов в `knots` и `frames.` Может быть `0.` |
| `has_first_normal` | `int` | [in] Указывает, следует ли использовать нормаль первого элемента `frames` в качестве начального значения для алгоритма. Если `0`, начальная нормаль определяется на основе тангенса `spline` к `knots`[0]. . Обратите внимание, что если значение argument не `0`, то вызывающий объект должен убедиться, что предоставленная нормаль действительна. function только нормализует предоставленное значение. |
| `frames` | `@tsFrame` | [in, out] Сохраняет вычисленные frame. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_compute_rmf ( const tsBSpline * spline , const tsReal * knots , size_t num , int has_first_normal , tsFrame * frames , tsStatus * status )
```

Вычисляет последовательность трехмерных frame (см. ::tsFrame) для сплайна `spline.`. Положение frame соответствует узлам в \p узлах. Реализация основана на:

{10.1145/1330511.1330513,
author = {Ван, Вэньпин и J\"{u}ttler, Берт и Чжэн, Дайю и Лю, Ян}, title = {Вычисление фреймов, минимизирующих вращение}, год = {2008}, issue_date = {Март 2008}, издатель = {Association for Computing Machinery}, адрес = {Нью-Йорк, NY, USA}, том = {27}, номер = {1}, issn = {0730-0301}, url = {https://doi.org/10.1145/1330511.1330513}, doi = {10.1145/1330511.1330513}, абстракт = {Из-за минимального поворота, вращение минимизирующий frame (RMF) широко используется в компьютерной графике, включая моделирование поверхности с разверткой или смешиванием, проектирование и управление движением в компьютерной анимации и робототехнике, оптимизацию визуализации и планирование траектории инструмента в CAD/CAM. . Мы представляем новый простой и эффективный method для точного и стабильного расчета RMF кривой в 3D. Этот method, называемый method отражения double, использует. два отражения для вычисления каждого frame из предыдущего, чтобы получить последовательность frame для аппроксимации точного RMF. method отражения double имеет глобальную ошибку аппроксимации четвертого порядка, поэтому он намного точнее, чем два преобладающих в настоящее время method с ошибкой аппроксимации второго порядка - method проекции Клока и method вращения Блументаля, хотя все эти method имеют почти одинаковую вычислительную стоимость каждого frame. method отражения double намного проще и быстрее, чем использование стандартного method Рунге-Кутты четвертого порядка для интеграции определяющих ODE из RMF, хотя они имеют одинаковую точность. Мы также исследуем дополнительные свойства и расширения method отражения double и обсуждаем вариационные принципы проектирования движущихся frame с граничными условиями на основе. RMF.}, журнал = {ACM График.}, месяц = март,
номер статьи = {2}, numpages = {18}, ключевые слова = {дизайн движения, поверхность развертки, движение, дифференциальная геометрия, кривая, рама, минимизирующая вращение} }

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если не удалось выделить memory.

pre: `knots` и `frames` имеют записи `num`.

**Форма вызова [`ts_bspline_compute_rmf`](../math.lm2#L38543):**

```lm2
math\spline\tinyspline\ts_bspline_compute_rmf(input_spline input_knots input_num input_has_first_normal input_frames input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1537](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1537)

Источник: [tinyspline.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1922) · [tinyspline.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1998)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_e19fa71767afcd8f"></a>
## `ts_bspline_control_point_at_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, возвращающий pointer на контрольную точку `index`. |
| `index` | `size_t` | [in] index возвращаемой контрольной точки, отсчитываемый от нуля. |
| `ctrlp` | `@@const_tsReal` | [out] pointer на контрольную точку `spline` по адресу `index.`. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_control_point_at_ptr ( const tsBSpline * spline , size_t index , const tsReal * * ctrlp , tsStatus * status )
```

Возвращает pointer на контрольную точку `spline` по адресу `index.`. Обратите внимание, что type выходного parameter `ctrlp` не зря равен `const`. Клиенты должны только читать возвращенный array. При подавлении константности \p ctrlp и записи в array для получения более подробной информации клиент остается сам по себе в отношении согласованности внутреннего состояния \p сплайна. Если одну из контрольных точек сплайна необходимо изменить, используйте ::ts_bspline_set_control_points, чтобы скопировать новую контрольную точку в сплайн.

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если `index` находится вне диапазона.

**Форма вызова [`ts_bspline_control_point_at_ptr`](../math.lm2#L38707):**

```lm2
math\spline\tinyspline\ts_bspline_control_point_at_ptr(input_spline input_index input_ctrlp input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:220](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-220)

Источник: [tinyspline.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L827) · [tinyspline.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L850)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_6f87a8888e8bc9cd"></a>
## `ts_bspline_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, контрольные точки которого считываются. |
| `ctrlp` | `@@tsReal` | [out] Выходной array. `Note`: Клиент несет ответственность за освобождение выделенной memory после использования. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_control_points ( const tsBSpline * spline , tsReal * * ctrlp , tsStatus * status )
```

Возвращает глубокую копию контрольных точек `spline.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_control_points`](../math.lm2#L38624):**

```lm2
math\spline\tinyspline\ts_bspline_control_points(input_spline input_ctrlp input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:208](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-208)

Источник: [tinyspline.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L807) · [tinyspline.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L823)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_84de9b6415bcccab"></a>
## `ts_bspline_control_points_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, для которого возвращается pointer на array контрольных точек. |

**Тип результата LMX:** `@const_tsReal`.

```c
const tsReal TINYSPLINE_API * ts_bspline_control_points_ptr ( const tsBSpline * spline )
```

Возвращает pointer на array контрольных точек `spline.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно обеспечивает согласованность внутреннего состояния `spline.`. Если необходимо изменить контрольные точки сплайна, используйте ::ts_bspline_control_points для получения копии array контрольных точек и ::ts_bspline_set_control_points для копирования измененных значений обратно в сплайн.

**Результат:** pointer на array контрольных точек `spline.`.

**Форма вызова [`ts_bspline_control_points_ptr`](../math.lm2#L39534):**

```lm2
math\spline\tinyspline\ts_bspline_control_points_ptr(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:202](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-202)

Источник: [tinyspline.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L789) · [tinyspline.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L805)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0eae1124a01e6d90"></a>
## `ts_bspline_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_tsBSpline` | [in] Сплайн для глубокого копирования. |
| `dest` | `@tsBSpline` | [out] Выходной сплайн. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_copy ( const tsBSpline * src , tsBSpline * dest , tsStatus * status )
```

Создает глубокую копию `src` и сохраняет скопированные данные в `dest.` `src` , причем `dest` может быть одним и тем же instance.

Примечание. В отличие от `memcpy` и `memmove`, первый parameter является источником, а второй parameter — местом назначения.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_copy`](../math.lm2#L38673):**

```lm2
math\spline\tinyspline\ts_bspline_copy(input_src input_dest input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:544](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-544)

Источник: [tinyspline.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1179) · [tinyspline.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1198)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b9568333041150bd"></a>
## `ts_bspline_degree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, степень которого считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_degree ( const tsBSpline * spline )
```

Возвращает степень `spline.`.

**Результат:** Степень `spline.`

**Форма вызова [`ts_bspline_degree`](../math.lm2#L39554):**

```lm2
math\spline\tinyspline\ts_bspline_degree(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:165](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-165)

Источник: [tinyspline.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L720) · [tinyspline.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L729)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_cc7b674cff9a5f6d"></a>
## `ts_bspline_derive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, который необходимо вывести. |
| `n` | `size_t` | [in] Количество дериваций. |
| `epsilon` | `tsReal` | [in] Максимальное расстояние между точками разрыва. Если отрицательное значение, разрыв игнорируется и производная вычисляется на основе первого результата соответствующего ::tsDeBoorNet. |
| `deriv` | `@tsBSpline` | [out] Производное от `spline.` |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_derive ( const tsBSpline * spline , size_t n , tsReal epsilon , tsBSpline * deriv , tsStatus * status )
```

Возвращает производную порядка `n` от `spline` как instance ::tsBSpline. Производная spline `s` степени `d` (`d` > 0) с `m` control points и `n` knots — другой spline `s`' степени `d`-1 с `m`-1 control points и `n`-2 knots, определённый на `s` следующим образом:

{eqnarray*}{ s'(u) &=& \sum_{i=0}^{n-1} N_{i+1,p-1}(u) * (P_{i+1} - P_{i}) * p / (u_{i+p+1}-u_{i+1}) \\ &=& \sum_{i=1}^{n} N_{i,p-1}(u) * (P_{i} - P_{i-1}) * p / (u_{i+p}-u_{i}) }

Если `s` имеет вектор зажатого узла, можно показать, что:

{eqnarray*}{ s'(u) &=& \sum_{i=0}^{n-1} N_{i,p-1}(u) * (P_{i+1} - P_{i}) * p / (u_{i+p+1}-u_{i+1}) }

где кратность первого и последнего значения узла `u` равна `p`, а не `p`+1. . Производная точки (степень 0) представляет собой другую точку с координатой 0. Более подробную информацию см.:

http://www.cs.mtu.edu/~shene/COURSES/cs3621/NOTES/spline/B-spline/bspline-derv.html

Если `spline` != `deriv`, внутреннее состояние `spline` не изменяется, то есть `deriv` является новым, независимым instance ::tsBSpline.

**Результат:** TS_SUCCESS Об успехе.
TS_UNDERIVABLE Если `spline` разрывается во внутреннем узле и расстояние между соответствующими точками больше `epsilon.`
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_derive`](../math.lm2#L38832):**

```lm2
math\spline\tinyspline\ts_bspline_derive(input_spline input_n input_epsilon input_deriv input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1988](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1988)

Источник: [tinyspline.h:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2175) · [tinyspline.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2228)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8404a984ba4244d3"></a>
## `ts_bspline_dimension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, размер которого считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_dimension ( const tsBSpline * spline )
```

Возвращает размерность `spline`, то есть количество компонентов его контрольных точек (::ts_bspline_control_points). Одномерные сплайны возможны, хотя их польза может быть сомнительной.

**Результат:** Размер `spline` (>= 1).

**Форма вызова [`ts_bspline_dimension`](../math.lm2#L39562):**

```lm2
math\spline\tinyspline\ts_bspline_dimension(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:177](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-177)

Источник: [tinyspline.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L742) · [tinyspline.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L753)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_72e6f7af0c67fd49"></a>
## `ts_bspline_domain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для запроса. |
| `min` | `@tsReal` | [out] Нижняя граница домена `spline.`. |
| `max` | `@tsReal` | [out] Верхняя граница домена `spline.`. |

```c
void TINYSPLINE_API ts_bspline_domain ( const tsBSpline * spline , tsReal * min , tsReal * max )
```

Возвращает домен `spline.`.

**Нативный результат:** `void`.

**Форма вызова [`ts_bspline_domain`](../math.lm2#L38687):**

```lm2
math\spline\tinyspline\ts_bspline_domain(input_spline input_min input_max)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1482](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1482)

Источник: [tinyspline.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1883) · [tinyspline.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1894)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d523bff22a06794d"></a>
## `ts_bspline_elevate_degree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, который необходимо поднять. |
| `amount` | `size_t` | [in] Как часто повышать градус `spline.` |
| `epsilon` | `tsReal` | [in] Чтобы повысить степень сплайна, его необходимо разложить на последовательность кривых Безье (см. ::ts_bspline_to_beziers). После повышения уровня точки разделения кривых Безье снова объединяются. Этот parameter используется для различения точек разделения процесса декомпозиции и точек разрыва, которые следует сохранить. Подходящим значением по умолчанию является::TS_POINT_EPSILON. Если значение отрицательное, результирующий сплайн `elevated` образует последовательность кривых Безье. |
| `elevated` | `@tsBSpline` | [out] Приподнятый сплайн. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_elevate_degree ( const tsBSpline * spline , size_t amount , tsReal epsilon , tsBSpline * elevated , tsStatus * status )
```

Повышает степень `spline` на `amount` и сохраняет результат в повышенном. Если `spline` != `elevated`, внутреннее состояние `spline` не изменяется, то есть `elevated` является новым, независимым instance ::tsBSpline.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если не удалось выделить memory.

**Форма вызова [`ts_bspline_elevate_degree`](../math.lm2#L38809):**

```lm2
math\spline\tinyspline\ts_bspline_elevate_degree(input_spline input_amount input_epsilon input_elevated input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:2377](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2377)

Источник: [tinyspline.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2390) · [tinyspline.h:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2418)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_3187c083f3c9565d"></a>
## `ts_bspline_equidistant_knot_seq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для запроса. |
| `num` | `size_t` | [in] Количество узлов в `knots.` |
| `knots` | `@tsReal` | [out] Сохраняет сгенерированную последовательность узлов. |
| `num_samples` | `size_t` | [in] Количество узлов, подлежащих выборке для «перепараметризации по длине дуги». |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_equidistant_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots , size_t num_samples , tsStatus * status )
```

function быстрого доступа для ::ts_chord_lengths_equidistant_knot_seq. Порядок parameter (в частности, `num_samples` после `knots`) приведен в соответствие с ::ts_bspline_uniform_knot_seq, чтобы пользователям было проще заменить один вызов другим.

200 дает довольно точное отображение (с точностью до субпикселя). Для очень и очень высоких требований точности `500` должно быть достаточно. Если `0`, в качестве резервного используется значение по умолчанию `200`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если не удалось выделить memory.

**Форма вызова [`ts_bspline_equidistant_knot_seq`](../math.lm2#L38784):**

```lm2
math\spline\tinyspline\ts_bspline_equidistant_knot_seq(input_spline input_num input_knots input_num_samples input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1896](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1896)

Источник: [tinyspline.h:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2094) · [tinyspline.h:2119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2119)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_37afc99e7f92c7fc"></a>
## `ts_bspline_eval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для оценки. |
| `knot` | `tsReal` | [in] Узел для оценки `spline`. |
| `net` | `@tsDeBoorNet` | [out] Сохраняет результат оценки. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_eval ( const tsBSpline * spline , tsReal knot , tsDeBoorNet * net , tsStatus * status )
```

Оценивает `spline` как `knot` и сохраняет результат (см.::tsDeBoorNet) в net.

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `spline` не определен в `knot.`
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_eval`](../math.lm2#L38913):**

```lm2
math\spline\tinyspline\ts_bspline_eval(input_spline input_knot input_net input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1338)

Источник: [tinyspline.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1721) · [tinyspline.h:1741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1741)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_a0ea985dde9d99b2"></a>
## `ts_bspline_eval_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для оценки. |
| `knots` | `@const_tsReal` | [in] Значения узла для оценки. |
| `num` | `size_t` | [in] Количество узлов в `us.` |
| `points` | `@@tsReal` | [out] Выходной parameter. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_eval_all ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * * points , tsStatus * status )
```

Оценивает `spline` в каждом узле в `knots` и сохраняет вычисленные точки (см. ::ts_deboornet_result) в `points.`. Если `knots` содержит один или несколько узлов, в которых `spline` является разрывным, берется только первая точка соответствующего результата оценки. После вызова этой function \p Points содержит ровно \code num * ts_bspline_dimension(spline) \endcode значения.

Эта function особенно полезна в случаях, когда необходимо оценить множество узлов, поскольку создается и повторно используется для всех задач оценки только один instance ::tsDeBoorNet (поэтому объем memory сокращается до минимума).

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `spline` не определен ни в одном из значений узла в `us.`
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_eval_all`](../math.lm2#L38566):**

```lm2
math\spline\tinyspline\ts_bspline_eval_all(input_spline input_knots input_num input_points input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1356](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1356)

Источник: [tinyspline.h:1746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1746) · [tinyspline.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1777)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8657027055ba7ff5"></a>
## `ts_bspline_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@tsBSpline` | [out] Сплайн, который будет выпущен. |

```c
void TINYSPLINE_API ts_bspline_free ( tsBSpline * spline )
```

Освобождает данные `spline.`. После вызова этой function данные сплайна \p указывают на NULL.

**Нативный результат:** `void`.

**Форма вызова [`ts_bspline_free`](../math.lm2#L39729):**

```lm2
math\spline\tinyspline\ts_bspline_free(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:568](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-568)

Источник: [tinyspline.h:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1217) · [tinyspline.h:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1225)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f4652f5971a4ed11"></a>
## `ts_bspline_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `tsBSpline`.

```c
tsBSpline TINYSPLINE_API ts_bspline_init ( void )
```

Создает новый сплайн, данные которого указывают на NULL.

**Результат:** Новый сплайн, данные которого указывают на NULL.

**Форма вызова [`ts_bspline_init`](../math.lm2#L39509):**

```lm2
math\spline\tinyspline\ts_bspline_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tinyspline.c:401](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-401)

Источник: [tinyspline.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1089) · [tinyspline.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1096)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0e97972d6b897f17"></a>
## `ts_bspline_insert_knot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, в который `knot` вставлен `num` раз. |
| `knot` | `tsReal` | [in] Узел, который нужно вставить. |
| `num` | `size_t` | [in] Количество вставок. |
| `result` | `@tsBSpline` | [out] Выходной сплайн. |
| `k` | `@size_t` | [out] Сохраняет последний index `knot` в `result.`. |
| `status` | `@tsStatus` | Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_insert_knot ( const tsBSpline * spline , tsReal knot , size_t num , tsBSpline * result , size_t * k , tsStatus * status )
```

Вставляет `knot` `num` times в вектор узла `spline.`. Операция завершится неудачно, если `result` будет иметь недопустимый вектор узла (т. е. кратность(узел) > порядок(результат)). Если `spline` != `result`, внутреннее состояние `spline` не изменяется, то есть `result` является новым, независимым instance ::tsBSpline.

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `knot` не находится в домене `spline.`
TS_MULTIPLICITY
Если кратность `knot` в `spline` плюс `num` больше порядка `spline.`
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_insert_knot`](../math.lm2#L38939):**

```lm2
math\spline\tinyspline\ts_bspline_insert_knot(input_spline input_knot input_num input_result input_k input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:2211](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2211)

Источник: [tinyspline.h:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2234) · [tinyspline.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2264)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_894237e6d03e2d01"></a>
## `ts_bspline_interpolate_catmull_rom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `points` | `@const_tsReal` | [in] Точки для интерполяции. |
| `num_points` | `size_t` | [in] Число точек в `points.`. Если `1`, создается кубическая точка (т. е. сплайн с четырьмя одинаковыми контрольными точками). |
| `dimension` | `size_t` | [in] Размерность точек. |
| `alpha` | `tsReal` | [in] Параметризация узла: 0 => равномерный, 0.5 => центростремительный, 1 => хордальный. Входное значение ограничено доменом [0, 1]. |
| `first` | `@const_tsReal` | [in] Первая контрольная точка последовательности catmull-rom. Если NULL, соответствующая точка создается на основе первых двух точек в |
| `last` | `@const_tsReal` | [in] Последняя контрольная точка последовательности catmull-rom. Если NULL, соответствующая точка создается на основе двух последних точек в |
| `epsilon` | `tsReal` | [in] Максимальное расстояние между точками с координатами "same". То есть, если расстояние между соседними точками меньше или равно |
| `spline` | `@tsBSpline` | [out] Интерполированный сплайн. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_interpolate_catmull_rom ( const tsReal * points , size_t num_points , size_t dimension , tsReal alpha , const tsReal * first , const tsReal * last , tsReal epsilon , tsBSpline * spline , tsStatus * status )
```

Интерполирует кусочно-кубический сплайн путем перевода заданных контрольных точек катмулл-рома в последовательность кривых Безье. Чтобы избежать деления на ноль, отфильтровываются последовательные контрольные точки с расстоянием, меньшим или равным \p эпсилон. Если результирующая последовательность содержит только одну точку, создается кубическая точка (т. е. сплайн с четырьмя одинаковыми контрольными точками). При желании можно указать первую и последнюю контрольную точку (см. `first` и `last`).

точки. Если расстояние между `first` и первой контрольной точкой в ​​`points` меньше или равно `epsilon`, `first` , оно рассматривается как NULL. Это необходимо, чтобы избежать деления на ноль.
точки. Если расстояние между `last` и последней контрольной точкой в ​​`points` меньше или равно `epsilon`, `last` , оно рассматривается как NULL. Это необходимо, чтобы избежать деления на ноль.
эпсилон, они считаются равными. В целях надежности табличка с фабов убрана. Желательно передать значение больше нуля, однако это не обязательно.

**Результат:** TS_SUCCESS Об успехе.
TS_DIM_ZERO Если `dimension` — 0.
TS_NUM_POINTS
Если `num_points` — 0.
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_interpolate_catmull_rom`](../math.lm2#L39290):**

```lm2
math\spline\tinyspline\ts_bspline_interpolate_catmull_rom(input_points input_num_points input_dimension input_alpha input_first input_last input_epsilon input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1036](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1036)

Источник: [tinyspline.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1651) · [tinyspline.h:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1702)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_22bf8697fa005b0a"></a>
## `ts_bspline_interpolate_cubic_natural`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `points` | `@const_tsReal` | [in] Точки для интерполяции. |
| `num_points` | `size_t` | [in] Число точек в `points.`. Если `1`, создается кубическая точка (т. е. сплайн с четырьмя одинаковыми контрольными точками). |
| `dimension` | `size_t` | [in] Размерность точек. |
| `spline` | `@tsBSpline` | [out] Интерполированный сплайн. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_interpolate_cubic_natural ( const tsReal * points , size_t num_points , size_t dimension , tsBSpline * spline , tsStatus * status )
```

Интерполирует кубический сплайн с естественными конечными условиями. Более подробную информацию см.:

https://en.wikipedia.org/wiki/Tridiagonal_matrix_algorithm
http://www.math.ucla.edu/~baker/149.1.02w/handouts/dd_splines.pdf
http://www.bakoma-tex.com/doc/generic/pst-bspline/pst-bspline-doc.pdf

Интерполированный сплайн представляет собой последовательность кривых Безье, соединяющих каждую точку в `points.`. Каждая кривая Безье имеет степень `3` с размерностью \p. Общее количество контрольных точек составляет:

min(1, `num_points` - 1) * 4

Примечание: `num_points` — это количество точек в `points`, а не длина `points.`. Например, следующий вектор точек имеет num_points = 4  и `dimension` = 2:

[x0, y0, x1, y1, x2, y2, x3, y3]

**Результат:** TS_SUCCESS Об успехе.
TS_DIM_ZERO Если `dimension` — 0.
TS_NUM_POINTS
Если `num_points` — 0.
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_interpolate_cubic_natural`](../math.lm2#L39253):**

```lm2
math\spline\tinyspline\ts_bspline_interpolate_cubic_natural(input_points input_num_points input_dimension input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:946](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-946)

Источник: [tinyspline.h:1604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1604) · [tinyspline.h:1645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1645)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_a4d026b7b3872551"></a>
## `ts_bspline_is_closed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для запроса. |
| `epsilon` | `tsReal` | [in] Максимальное расстояние. |
| `closed` | `@int` | [out] Выходной parameter. 1, если истинно, 0 в противном случае. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_is_closed ( const tsBSpline * spline , tsReal epsilon , int * closed , tsStatus * status )
```

Проверяет, меньше ли расстояние между конечными точками `spline` или равно `epsilon` для первых производных 'ts_bspline_degree - 1' (начиная с нулевой производной).

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_is_closed`](../math.lm2#L38851):**

```lm2
math\spline\tinyspline\ts_bspline_is_closed(input_spline input_epsilon input_closed input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1493](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1493)

Источник: [tinyspline.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1898) · [tinyspline.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1917)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5170e724aa0e6df2"></a>
## `ts_bspline_knot_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, узел которого читается по адресу `index.`. |
| `index` | `size_t` | [in] Нулевой index считываемого узла. |
| `knot` | `@tsReal` | [out] Выходное значение. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_knot_at ( const tsBSpline * spline , size_t index , tsReal * knot , tsStatus * status )
```

Возвращает узел `spline` по адресу `index.`.

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если `index` находится вне диапазона.

**Форма вызова [`ts_bspline_knot_at`](../math.lm2#L38762):**

```lm2
math\spline\tinyspline\ts_bspline_knot_at(input_spline input_index input_knot input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:294](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-294)

Источник: [tinyspline.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L960) · [tinyspline.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L977)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_522631c370b9ea3e"></a>
## `ts_bspline_knots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, узлы которого считываются. |
| `knots` | `@@tsReal` | [out] Выходной array. `Note`: Клиент несет ответственность за освобождение выделенной memory после использования. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_knots ( const tsBSpline * spline , tsReal * * knots , tsStatus * status )
```

Возвращает глубокую копию узлов `spline.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_knots`](../math.lm2#L38640):**

```lm2
math\spline\tinyspline\ts_bspline_knots(input_spline input_knots input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:282](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-282)

Источник: [tinyspline.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L940) · [tinyspline.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L956)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d4dc7982c5ac9af7"></a>
## `ts_bspline_knots_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, для которого возвращается pointer на вектор узла. |

**Тип результата LMX:** `@const_tsReal`.

```c
const tsReal TINYSPLINE_API * ts_bspline_knots_ptr ( const tsBSpline * spline )
```

Возвращает pointer на вектор узла `spline.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более полной информации клиент сам обеспечивает согласованность внутреннего состояния `spline.`. Если необходимо изменить вектор узла сплайна, используйте ::ts_bspline_knots для получения копии вектора узла и ::ts_bspline_set_knots для копирования измененных значений обратно в сплайн.

**Результат:** pointer на вектор узла `spline.`

**Форма вызова [`ts_bspline_knots_ptr`](../math.lm2#L39543):**

```lm2
math\spline\tinyspline\ts_bspline_knots_ptr(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:276](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-276)

Источник: [tinyspline.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L922) · [tinyspline.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L938)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_e52f4f9af1a708ed"></a>
## `ts_bspline_len_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, длина которого считывается из array контрольных точек. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_len_control_points ( const tsBSpline * spline )
```

Возвращает длину array контрольных точек `spline.`.

**Результат:** Длина array контрольных точек `spline.`.

**Форма вызова [`ts_bspline_len_control_points`](../math.lm2#L39569):**

```lm2
math\spline\tinyspline\ts_bspline_len_control_points(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:183](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-183)

Источник: [tinyspline.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L755) · [tinyspline.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L764)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d30a210085c3ff5b"></a>
## `ts_bspline_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `const_char_ptr` | [in] Путь к файлу JSON, который необходимо загрузить. |
| `spline` | `@tsBSpline` | [out] Выходной сплайн. |
| `status` | `@tsStatus` | [ou] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_load ( const char * path , tsBSpline * spline , tsStatus * status )
```

Загружает `spline` из файла JSON ASCII .

**Результат:** TS_SUCCESS Об успехе.
TS_IO_ERROR Если `path` не существует.
TS_PARSE_ERROR Если при анализе содержимого `path.`
TS_DIM_ZERO
 произошла ошибка, если размерность равна `0.`
TS_LCTRLP_DIM_MISMATCH
, если длина размера array контрольных точек по модулю не равна `0.`
TS_DEG_GE_NCTRLP
, если степень больше или равна количеству контрольных точек.
TS_NUM_KNOTS Если количество узлов не соответствует количеству контрольных точек плюс степень сплайна.
TS_KNOTS_DECR Если вектор узла уменьшается.
TS_MULTIPLICITY Если имеется узел кратностью больше порядка.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_load`](../math.lm2#L38445):**

```lm2
math\spline\tinyspline\ts_bspline_load(input_path input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3112](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3112)

Источник: [tinyspline.h:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2597) · [tinyspline.h:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2629)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_1c956098b7f6f2cd"></a>
## `ts_bspline_morph`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `@const_tsBSpline` | [in] Исходный сплайн. |
| `target` | `@const_tsBSpline` | [in] Целевой сплайн. |
| `t` | `tsReal` | [in] parameter времени. Если 0, `out`  становится `origin.` Если 1, `out`  становится |
| `epsilon` | `tsReal` | [in] Если `origin` и `target` должны быть выровнены, этот parameter передается ::ts_bspline_elevate_degree, чтобы проверить, являются ли две контрольные точки, `p1` и `p2`, "equal", то есть расстоянием между `p1` и `p2` меньше или равен `epsilon.`. Подходящим значением по умолчанию является::TS_POINT_EPSILON. |
| `out` | `@tsBSpline` | [out] Полученный сплайн. |
| `status` | `@tsStatus` | Необязательная запись статуса с кодом ошибки и пояснением операции преобразования сплайна. † |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_morph ( const tsBSpline * origin , const tsBSpline * target , tsReal t , tsReal epsilon , tsBSpline * out , tsStatus * status )
```

Интерполирует между `origin` и `target` относительно parameter времени `t` (домен: [0, 1]; , при необходимости фиксируется). Результирующий сплайн сохраняется в `out.`. Поскольку следует ожидать, что эта function будет вызываться несколько раз подряд (например, для плавного перехода от одного сплайна к другому), memory для `out` выделяется только в том случае, если она указывает на NULL или если ее необходимо увеличить для хранения результата интерполяции (что может произойти только в случае, если `origin` или `target` — или оба — были изменены с момента последнего вызова). Таким образом, эту function можно использовать следующим образом:

tsReal т; tsBSpline происхождение = ...
tsBSpline цель = ...
tsBSpline морф = ts_bspline_init(); for (t = (tsReal) 0.0; t <= (tsReal) 1.0; t += (tsReal) 0.001)
ts_bspline_morph(&origin, &target, t, ..., &morph, ...); ts_bspline_free(&morph);

Следует отметить, что эта function при необходимости выравнивает `origin` и цель \p с помощью ::ts_bspline_align. Чтобы избежать дополнительных затрат на alignment шлицев, `origin` и `target` следует выровнять заранее.

цель. Обратите внимание, что передаваемое значение привязано к домену [0, 1].

**Результат:** [out] TS_SUCCESS
Об успехе.
TS_MALLOC Если не удалось выделить memory.

**Форма вызова [`ts_bspline_morph`](../math.lm2#L38517):**

```lm2
math\spline\tinyspline\ts_bspline_morph(input_origin input_target input_t input_epsilon input_out input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:2730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2730)

Источник: [tinyspline.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2461) · [tinyspline.h:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2504)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_503dc6452e631239"></a>
## `ts_bspline_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@tsBSpline` | [in, out] Сплайн, данные которого перемещаются в `dest.`. |
| `dest` | `@tsBSpline` | [out] Сплайн, получающий данные `src.`. |

```c
void TINYSPLINE_API ts_bspline_move ( tsBSpline * src , tsBSpline * dest )
```

Переносит право собственности на данные `src` на `dest.`. После вызова этой function данные `src` указывают на NULL. Не освобождает данные \p dest. `src` и `dest` могут быть одним и тем же instance (в этом случае данные src остаются).

**Нативный результат:** `void`.

**Форма вызова [`ts_bspline_move`](../math.lm2#L39742):**

```lm2
math\spline\tinyspline\ts_bspline_move(input_src input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:559](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-559)

Источник: [tinyspline.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1202) · [tinyspline.h:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1214)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_9764fc9f72f28155"></a>
## `ts_bspline_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_control_points` | `size_t` | [in] Количество точек управления `spline.` |
| `dimension` | `size_t` | [in] Размер контрольных точек `spline.` |
| `degree` | `size_t` | [in] Степень `spline.` |
| `type` | `tsBSplineType` | [in] Как настроить вектор узла `spline.` |
| `spline` | `@tsBSpline` | [out] Выходной сплайн. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_new ( size_t num_control_points , size_t dimension , size_t degree , tsBSplineType type , tsBSpline * spline , tsStatus * status )
```

Создает новый сплайн и сохраняет результат в `spline.`.

**Результат:** TS_SUCCESS Об успехе.
TS_DIM_ZERO Если `dimension` — это `0.`
TS_DEG_GE_NCTRLP
If `degree` >= `num_control_points.`
TS_NUM_KNOTS
Если `type` — ::TS_BEZIERS и (`num_control_points` % `degree` + 1) != 0.
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_new`](../math.lm2#L39498):**

```lm2
math\spline\tinyspline\ts_bspline_new(input_num_control_points input_dimension input_degree input_type input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:459](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-459)

Источник: [tinyspline.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1098) · [tinyspline.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1126)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_24c2519de7526684"></a>
## `ts_bspline_new_with_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_control_points` | `size_t` | [in] Количество точек управления `spline.` |
| `dimension` | `size_t` | [in] Размер контрольных точек `spline.` |
| `degree` | `size_t` | [in] Степень `spline.` |
| `type` | `tsBSplineType` | [in] Как настроить вектор узла `spline.` |
| `spline` | `@tsBSpline` | [out] Выходной сплайн. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |
| `first` | `double` | [in] Первый компонент первой контрольной точки. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_new_with_control_points ( size_t num_control_points , size_t dimension , size_t degree , tsBSplineType type , tsBSpline * spline , tsStatus * status , double first , ... )
```

Создаёт новый сплайн с заданными контрольными точками, переданными как varargs, и сохраняет результат в `spline.` У любого сплайна есть хотя бы одна контрольная точка размерности не менее одного, поэтому первая компонента первой контрольной точки передаётся именованным parameter. Из-за устройства varargs в C последний именованный parameter не может иметь type float. Поэтому `first` имеет type double, а не ::tsReal.

[in] ...
Остальные components (control points).

**Результат:** TS_SUCCESS Об успехе.
TS_DIM_ZERO Если `dimension` — это `0.`
TS_DEG_GE_NCTRLP
If `degree` >= `num_control_points.`
TS_NUM_KNOTS
Если `type` — ::TS_BEZIERS и (`num_control_points` % `degree` + 1) != 0.
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова `ts_bspline_new_with_control_points`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tinyspline.c:511](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-511)

Источник: [tinyspline.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1133) · [tinyspline.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1170)

**По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7b197ea5261c1951"></a>
## `ts_bspline_num_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, количество контрольных точек которого считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_num_control_points ( const tsBSpline * spline )
```

Возвращает количество контрольных точек `spline.`.

**Результат:** Количество точек управления `spline.`

**Форма вызова [`ts_bspline_num_control_points`](../math.lm2#L39576):**

```lm2
math\spline\tinyspline\ts_bspline_num_control_points(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:190](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-190)

Источник: [tinyspline.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L766) · [tinyspline.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L775)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0e7bd610b395c7f5"></a>
## `ts_bspline_num_knots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, количество узлов которого считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_num_knots ( const tsBSpline * spline )
```

Возвращает количество узлов `spline.`.

**Результат:** Количество узлов `spline.`

**Форма вызова [`ts_bspline_num_knots`](../math.lm2#L39583):**

```lm2
math\spline\tinyspline\ts_bspline_num_knots(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:264](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-264)

Источник: [tinyspline.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L899) · [tinyspline.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L908)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_69578d70d1f9f4d1"></a>
## `ts_bspline_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, порядок которого считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_order ( const tsBSpline * spline )
```

Возвращает порядок (градус + 1) `spline.`.

**Результат:** Заказ `spline.`

**Форма вызова [`ts_bspline_order`](../math.lm2#L39590):**

```lm2
math\spline\tinyspline\ts_bspline_order(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:171](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-171)

Источник: [tinyspline.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L731) · [tinyspline.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L740)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c87a34de1164300d"></a>
## `ts_bspline_parse_json`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `const_char_ptr` | [in] string JSON, подлежащая анализу. |
| `spline` | `@tsBSpline` | [out] Выходной сплайн. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_parse_json ( const char * json , tsBSpline * spline , tsStatus * status )
```

Анализирует `json` и сохраняет результат в `spline.`.

**Результат:** TS_SUCCESS Об успехе.
TS_PARSE_ERROR Если при синтаксическом анализе произошла ошибка `json.`
TS_DIM_ZERO
Если размерность равна `0.`
TS_LCTRLP_DIM_MISMATCH
Если длина размера array контрольных точек по модулю не равна `0.`
TS_DEG_GE_NCTRLP
Если степень больше или равна количеству контрольных точек.
TS_NUM_KNOTS Если количество узлов не соответствует количеству контрольных точек плюс степень сплайна.
TS_KNOTS_DECR Если вектор узла уменьшается.
TS_MULTIPLICITY Если имеется узел кратностью больше порядка.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_parse_json`](../math.lm2#L38425):**

```lm2
math\spline\tinyspline\ts_bspline_parse_json(input_json input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3074](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3074)

Источник: [tinyspline.h:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2542) · [tinyspline.h:2572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2572)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_fac91a60d66a3c93"></a>
## `ts_bspline_sample`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для оценки. |
| `num` | `size_t` | [in] Количество узлов, которые необходимо сгенерировать. |
| `points` | `@@tsReal` | [out] Выходной parameter. |
| `actual_num` | `@size_t` | [out] Фактическое количество сгенерированных узлов. Отличается от `num` только в том случае, если |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_sample ( const tsBSpline * spline , size_t num , tsReal * * points , size_t * actual_num , tsStatus * status )
```

Генерирует последовательность различных узлов `num`, передает эту последовательность в ::ts_bspline_eval_all и сохраняет результирующие точки в `points.`. Последовательность узлов генерируется с использованием ::ts_bspline_uniform_knot_seq. Если \p num равен 0, в качестве резервного используется значение по умолчанию `100`.

В целях стабильности будущих изменений фактическое количество сгенерированных узлов (которое отличается от `num` только в том случае, если `num` равно 0) сохраняется в actual_num. Если `num` равен 1, оценивается точка, расположенная в минимуме области `spline`.

номер 0. Не должно быть NULL.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_sample`](../math.lm2#L38729):**

```lm2
math\spline\tinyspline\ts_bspline_sample(input_spline input_num input_points input_actual_num input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1393](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1393)

Источник: [tinyspline.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1783) · [tinyspline.h:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1811)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_204054b3e0e0b02f"></a>
## `ts_bspline_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, который необходимо сохранить. |
| `path` | `const_char_ptr` | [in] Путь к файлу JSON. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_save ( const tsBSpline * spline , const char * path , tsStatus * status )
```

Сохраняет `spline` как файл JSON ASCII .

**Результат:** TS_SUCCESS Об успехе.
TS_IO_ERROR Если при сохранении произошла ошибка `spline.`
TS_MALLOC
Если не удалось выделить memory.

**Форма вызова [`ts_bspline_save`](../math.lm2#L38462):**

```lm2
math\spline\tinyspline\ts_bspline_save(input_spline input_path input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3096](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3096)

Источник: [tinyspline.h:2576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2576) · [tinyspline.h:2593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2593)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_82a94117953eb0b9"></a>
## `ts_bspline_set_control_point_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@tsBSpline` | [out] Сплайн, контрольная точка которого установлена в `index.`. |
| `index` | `size_t` | [in] Нулевой index устанавливаемой контрольной точки. |
| `ctrlp` | `@const_tsReal` | [in] Значение. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_control_point_at ( tsBSpline * spline , size_t index , const tsReal * ctrlp , tsStatus * status )
```

Устанавливает контрольную точку `spline` на `index.`. Создает глубокую копию ctrlp.

ctrlp имеет длину ::ts_bspline_dimension.

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если `index` находится вне диапазона.

предварительно:

**Форма вызова [`ts_bspline_set_control_point_at`](../math.lm2#L39356):**

```lm2
math\spline\tinyspline\ts_bspline_set_control_point_at(input_spline input_index input_ctrlp input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:247](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-247)

Источник: [tinyspline.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L874) · [tinyspline.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L894)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_6940683127885d1b"></a>
## `ts_bspline_set_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@tsBSpline` | [out] Сплайн, для которого заданы контрольные точки. |
| `ctrlp` | `@const_tsReal` | [in] Значение. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_control_points ( tsBSpline * spline , const tsReal * ctrlp , tsStatus * status )
```

Устанавливает контрольные точки `spline.`. Создает глубокую копию `ctrlp.`.

ctrlp имеет длину ::ts_bspline_len_control_points.

**Результат:** TS_SUCCESS Об успехе.

предварительно:

**Форма вызова [`ts_bspline_set_control_points`](../math.lm2#L39322):**

```lm2
math\spline\tinyspline\ts_bspline_set_control_points(input_spline input_ctrlp input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:237](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-237)

Источник: [tinyspline.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L855) · [tinyspline.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L870)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_af9820033ee8c061"></a>
## `ts_bspline_set_knot_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@tsBSpline` | [in] Сплайн, узел которого установлен на `index.`. |
| `index` | `size_t` | [in] Нулевой index узла, который необходимо установить. |
| `knot` | `tsReal` | [in] Значение. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_knot_at ( tsBSpline * spline , size_t index , tsReal knot , tsStatus * status )
```

Устанавливает узел `spline` на `index.`.

узел кратностью больше порядка `spline.`

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если `index` находится вне диапазона.
TS_KNOTS_DECR Если установка узла `index` приводит к уменьшению вектора узла.
TS_MULTIPLICITY Если установка узла по адресу `index` приводит к получению вектора узла, содержащего

**Форма вызова [`ts_bspline_set_knot_at`](../math.lm2#L39376):**

```lm2
math\spline\tinyspline\ts_bspline_set_knot_at(input_spline input_index input_knot input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:368](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-368)

Источник: [tinyspline.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1039) · [tinyspline.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1061)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8c03d25cc10c2567"></a>
## `ts_bspline_set_knots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@tsBSpline` | [out] Сплайн, узлы которого установлены. |
| `knots` | `@const_tsReal` | [in] Значение. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_knots ( tsBSpline * spline , const tsReal * knots , tsStatus * status )
```

Устанавливает узлы `spline.`. Создает глубокую копию `knots.`.

узлы имеют длину ::ts_bspline_num_knots.

**Результат:** TS_SUCCESS Об успехе.
TS_KNOTS_DECR Если вектор узла уменьшается.
TS_MULTIPLICITY Если есть узел с кратностью > заказывайте

предварительно:

**Форма вызова [`ts_bspline_set_knots`](../math.lm2#L39338):**

```lm2
math\spline\tinyspline\ts_bspline_set_knots(input_spline input_knots input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:303](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-303)

Источник: [tinyspline.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L982) · [tinyspline.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1001)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_d76819be90614b1f"></a>
## `ts_bspline_set_knots_varargs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@tsBSpline` | [out] Сплайн, узлы которого установлены. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |
| `knot0` | `tsReal` | [in] Первый узел. |
| `knot1` | `double` | [in] второй узел. |
| `varargs` | `[]lmx` | Массив дополнительных типизированных аргументов данного нативного вызова. † |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_set_knots_varargs ( tsBSpline * spline , tsStatus * status , tsReal knot0 , double knot1 , ... )
```

Устанавливает узлы `spline`, поставляемые как переменные аргументы. Поскольку все сплайны имеют как минимум два узла, первые два узла имеют именованный parameter. Обратите внимание, что по замыслу varargs в C последний именованный parameter не должен быть float. Таким образом, knot1 имеет type double вместо ::tsReal.

[in] ...
Оставшиеся knots.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.
TS_KNOTS_DECR Если вектор узла уменьшается.
TS_MULTIPLICITY Если есть узел с кратностью > заказывайте

предварительно:
::Узлы ts_bspline_num_knots поставляются как varargs.

**Форма вызова `ts_bspline_set_knots_varargs`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

**Реализация C:** [tinyspline.c:338](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-338)

Источник: [tinyspline.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1005) · [tinyspline.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1033)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7a6f044689f7e607"></a>
## `ts_bspline_sof_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, размер array контрольных точек которого считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_sof_control_points ( const tsBSpline * spline )
```

Возвращает размер array контрольных точек `spline.`. Эта function может быть полезна при копировании контрольных точек с помощью `memcpy` или `memmove.`.

**Результат:** Размер array контрольных точек `spline.`.

**Форма вызова [`ts_bspline_sof_control_points`](../math.lm2#L39598):**

```lm2
math\spline\tinyspline\ts_bspline_sof_control_points(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:196](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-196)

Источник: [tinyspline.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L777) · [tinyspline.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L787)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0c096a11049bf1f0"></a>
## `ts_bspline_sof_knots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, размер array узлов которого считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_bspline_sof_knots ( const tsBSpline * spline )
```

Возвращает размер array узлов `spline.`. Эта function может быть полезна при копировании узлов с использованием `memcpy` или `memmove.`.

**Результат:** TS_SUCCESS Размер узла array `spline.`

**Форма вызова [`ts_bspline_sof_knots`](../math.lm2#L39606):**

```lm2
math\spline\tinyspline\ts_bspline_sof_knots(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:270](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-270)

Источник: [tinyspline.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L910) · [tinyspline.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L920)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_01f096ef287d5061"></a>
## `ts_bspline_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, который нужно разделить. |
| `knot` | `tsReal` | [in] Точка разделения (узел). |
| `split` | `@tsBSpline` | [out] Разъемный сплайн. |
| `k` | `@size_t` | [out] Сохраняет последний index `knot` в `split.`. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_split ( const tsBSpline * spline , tsReal knot , tsBSpline * split , size_t * k , tsStatus * status )
```

Разбивает `spline` на `knot.`. То есть `knot` вставляется в `spline` \c n раз так, что кратность `knot` равна порядку сплайна. Если `spline` != `split`, внутреннее состояние `spline` не изменяется, то есть `split` является новым, независимым instance ::tsBSpline.

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `spline` не определен в `knot.`
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_split`](../math.lm2#L38874):**

```lm2
math\spline\tinyspline\ts_bspline_split(input_spline input_knot input_split input_k input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:2239](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2239)

Источник: [tinyspline.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2270) · [tinyspline.h:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2294)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_cba29c1ba89ed05a"></a>
## `ts_bspline_sub_spline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для запроса. |
| `knot0` | `tsReal` | [in] Нижняя граница области запрашиваемого субсплайна, если `knot0` меньше `knot1.` Верхняя граница в противном случае. |
| `knot1` | `tsReal` | [in] Верхняя граница области запрашиваемого субсплайна, если `knot1` больше, чем `knot0.`. Нижняя граница в противном случае. |
| `sub` | `@tsBSpline` | [out] Запрошенный субсплайн. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_sub_spline ( const tsBSpline * spline , tsReal knot0 , tsReal knot1 , tsBSpline * sub , tsStatus * status )
```

Извлекает подсплайн из `spline` относительно заданного домена <tt>[knot0, knot1]</tt>. Узлы `knot0` и `knot1` должны находиться в пределах домена `spline` и не должны быть равными согласно ::ts_knots_equal. Однако `knot0` может быть больше, чем `knot1.`. В этом случае контрольные точки субсплайна меняются местами.

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `spline` не определен в `knot0` или `knot1.`
TS_NO_RESULT
Если `knot0` и `knot1` равны в соответствии с ::ts_knots_equal.
TS_MALLOC
Если memory allocation не удалось.

**Форма вызова [`ts_bspline_sub_spline`](../math.lm2#L38996):**

```lm2
math\spline\tinyspline\ts_bspline_sub_spline(input_spline input_knot0 input_knot1 input_sub input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1743](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1743)

Источник: [tinyspline.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2043) · [tinyspline.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2072)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7f3c3fef0d0b83dd"></a>
## `ts_bspline_tension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Шлица, которую необходимо выпрямить. |
| `beta` | `tsReal` | [in] Коэффициент выпрямления. Значение привязано к домену [0, 1]. |
| `out` | `@tsBSpline` | [out] Выпрямленный шлиц. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_tension ( const tsBSpline * spline , tsReal beta , tsBSpline * out , tsStatus * status )
```

Выпрямляет контрольные точки `spline` в соответствии с `beta` (0 . Получает линию, соединяющую первую и последнюю контрольные точки; 1 сохраняет первоначальную форму). Значение `beta` фиксируется как [0, 1]. . Если `spline` != `out`, внутреннее состояние `spline` не изменяется, то есть `out` является новым независимым instance ::tsBSpline.

Эта function основана на:

{10.1109/TVCG.2006.147,
author = {Холтен, Дэнни}, журнал = {IEEE Транзакции по визуализации и компьютерной графике}, title = {Hierarchical Edge Bundles: визуализация отношений смежности в иерархических данных}, год = {2006}, том = {12}, номер = {5}, страницы = {741-748}, абстракт = {Составной график — это часто встречающийся type dataset. Между элементами задаются отношения, а также для элементов определяется иерархия. Мы представляем новый method визуализации таких составных графов. Наш подход основан на визуальном объединении ребер смежности, то есть неиерархических ребер, вместе. Мы понимаем это следующим образом. Мы предполагаем, что иерархия отображается с помощью стандартного method визуализации дерева. Затем мы сгибаем каждое ребро смежности, смоделированное как кривая B-сплайна, к полилинии, определяемой путем через ребра включения от одного узла к другому. Такое иерархическое объединение уменьшает визуальный беспорядок, а также визуализирует неявные ребра смежности между родительскими узлами, которые являются результатом явных ребер смежности между соответствующими дочерними узлами. Более того, иерархическое объединение ребер — это универсальный method, который можно использовать в сочетании с существующими method визуализации дерева. Мы иллюстрируем нашу технику, предоставляя примеры визуализаций, и обсуждаем результаты на основе неформальной оценки, предоставленной потенциальными пользователями таких визуализаций.}, ключевые слова = {}, doi = {10.1109/TVCG.2006.147}, ISSN = {1941-0506}, месяц = {Сентябрь}, }

Холтен называет его "straightening" (страница 744, уравнение 1).

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_tension`](../math.lm2#L38894):**

```lm2
math\spline\tinyspline\ts_bspline_tension(input_spline input_beta input_out input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:2273](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2273)

Источник: [tinyspline.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2300) · [tinyspline.h:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2363)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_916c92613fb4dca3"></a>
## `ts_bspline_to_beziers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн, который необходимо разложить. |
| `beziers` | `@tsBSpline` | [out] Разложение Безье `spline.` |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_to_beziers ( const tsBSpline * spline , tsBSpline * beziers , tsStatus * status )
```

Разлагает `spline` на последовательность кривых Безье, разделяя ее на каждом внутреннем узле. Если `spline` != `beziers`, внутреннее состояние сплайна \p не изменяется, то есть `beziers` является новым, независимым instance ::tsBSpline.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_to_beziers`](../math.lm2#L38658):**

```lm2
math\spline\tinyspline\ts_bspline_to_beziers(input_spline input_beziers input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:2306](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2306)

Источник: [tinyspline.h:2368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2368) · [tinyspline.h:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2386)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b989097404b3469d"></a>
## `ts_bspline_to_json`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для сериализации. |
| `json` | `@@char` | [out] Сериализованная string JSON. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_bspline_to_json ( const tsBSpline * spline , char * * json , tsStatus * status )
```

Сериализует `spline` в string JSON с нулевым завершением и сохраняет результат в `json.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_to_json`](../math.lm2#L38607):**

```lm2
math\spline\tinyspline\ts_bspline_to_json(input_spline input_json input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3058](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3058)

Источник: [tinyspline.h:2522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2522) · [tinyspline.h:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2538)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_7da49a458f204949"></a>
## `ts_bspline_uniform_knot_seq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@const_tsBSpline` | [in] Сплайн для запроса. |
| `num` | `size_t` | [in] Количество узлов в `knots.` |
| `knots` | `@tsReal` | [out] Сохраняет сгенерированную последовательность узлов. |

```c
void TINYSPLINE_API ts_bspline_uniform_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots )
```

Генерирует последовательность узлов `num` с равномерным распределением. `Uniform` означает, что последовательные узлы в `knots` имеют одинаковое расстояние.

**Нативный результат:** `void`.

**Форма вызова [`ts_bspline_uniform_knot_seq`](../math.lm2#L38744):**

```lm2
math\spline\tinyspline\ts_bspline_uniform_knot_seq(input_spline input_num input_knots)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:1876](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1876)

Источник: [tinyspline.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2078) · [tinyspline.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2090)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ff2f536d6bf71f54"></a>
## `ts_chord_lengths_equidistant_knot_seq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `knots` | `@const_tsReal` | [in] Узлы, которые были переданы в ::ts_bspline_chord_lengths. |
| `lengths` | `@const_tsReal` | [in] Суммарная длина хорд, вычисленная ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Количество значений в `knots` и `lengths.` |
| `num_knot_seq` | `size_t` | [in] Количество узлов в `knot_seq.` |
| `knot_seq` | `@tsReal` | [out] Сохраняет сгенерированную последовательность узлов. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_chord_lengths_equidistant_knot_seq ( const tsReal * knots , const tsReal * lengths , size_t num , size_t num_knot_seq , tsReal * knot_seq , tsStatus * status )
```

Генерирует последовательность узлов `num_knot_seq` с равноотстоящим распределением. Эквидистантность означает, что точки, рассчитанные по последовательным узлам в \p knot_seq, имеют одинаковое расстояние вдоль сплайна. Это также известно как «репараметризация по длине дуги».

длины монотонно возрастает и содержит только неотрицательные значения (расстояния не могут быть отрицательными).

**Результат:** TS_SUCCESS Об успехе.
TS_NO_RESULT Если `num` — `0.`

предварительно:

**Форма вызова [`ts_chord_lengths_equidistant_knot_seq`](../math.lm2#L39154):**

```lm2
math\spline\tinyspline\ts_chord_lengths_equidistant_knot_seq(input_knots input_lengths input_num input_num_knot_seq input_knot_seq input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3418](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3418)

Источник: [tinyspline.h:3016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3016) · [tinyspline.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3043)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_41cfd8d301e8c6d3"></a>
## `ts_chord_lengths_length_to_knot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `knots` | `@const_tsReal` | [in] Узлы, которые были переданы в ::ts_bspline_chord_lengths. |
| `lengths` | `@const_tsReal` | [in] Суммарная длина хорд, вычисленная ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Количество значений в `knots` и `lengths.` |
| `len` | `tsReal` | [in] Длина для сопоставления. Прижат к домену `lengths.` |
| `knot` | `@tsReal` | [out] Узел такой, что <tt>ts_bspline_eval(..., knot ...)</tt> дает точку, длина которой относительно <tt>knots[0]</tt>,  близка к \p len. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError ts_chord_lengths_length_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal len , tsReal * knot , tsStatus * status )
```

Сопоставляет `len` с узлом `k` так, что <tt>ts_bspline_eval(..., k ...)</tt> дает точку, длина которой по отношению к <tt>knots[0]</tt>,  близка к len. Обратите внимание, что `len` привязан к домену `lengths.`. Домен результата `knot` — <tt>[knots[0], nodes[num-1]]</tt>.

Точность отображения зависит от разрешения длин `knots` и \p. То есть, чем больше длин хорд было вычислено, тем точнее становится сопоставление длины с узлом. Как правило, длины хорд `200` дают довольно точное отображение (с точностью до субпикселя). Для очень и очень высоких требований точности длины хорды `500` должно быть достаточно.

длины монотонно возрастает и содержит только неотрицательные значения (расстояния не могут быть отрицательными).

**Результат:** :TS_NO_RESULT, если `num` равен `0.`

TS_SUCCESS
При успехе.
TS_NO_RESULT Если `num` — `0.`

предварительно:

**Форма вызова [`ts_chord_lengths_length_to_knot`](../math.lm2#L39179):**

```lm2
math\spline\tinyspline\ts_chord_lengths_length_to_knot(input_knots input_lengths input_num input_len input_knot input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3336](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3336)

Источник: [tinyspline.h:2935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2935) · [tinyspline.h:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2972)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_afc6e9ad862f41c0"></a>
## `ts_chord_lengths_t_to_knot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `knots` | `@const_tsReal` | [in] Узлы, которые были переданы в ::ts_bspline_chord_lengths. |
| `lengths` | `@const_tsReal` | [in] Суммарная длина хорд, вычисленная ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Количество значений в `knots` и `lengths.` |
| `t` | `tsReal` | [in] parameter длины хорды (относительная доля общей длины). Прижат к домену [0, 1]. |
| `knot` | `@tsReal` | [out] Узел такой, что <tt>ts_bspline_eval(..., knot ...)</tt> дает точку, длина которой относительно <tt>knots[0]</tt>, близка к <tt>t * lengths[num-1]<tt> |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_chord_lengths_t_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal t , tsReal * knot , tsStatus * status )
```

То же, что ::ts_chord_lengths_length_to_knot, за исключением того, что эта function принимает parameter длины хорды `t` с доменом [0, 1] (clamped), который указывает подлежащую оценке относительную долю общей длины (<tt>lengths[num-1]</tt>).

длины монотонно возрастает и содержит только неотрицательные значения (расстояния не могут быть отрицательными).

**Результат:** TS_SUCCESS Об успехе.
TS_NO_RESULT Если `num` — `0.`

предварительно:

**Форма вызова [`ts_chord_lengths_t_to_knot`](../math.lm2#L39204):**

```lm2
math\spline\tinyspline\ts_chord_lengths_t_to_knot(input_knots input_lengths input_num input_t input_knot input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3399](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3399)

Источник: [tinyspline.h:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2979) · [tinyspline.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3009)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_0226c6eb97a130a3"></a>
## `ts_deboornet_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@const_tsDeBoorNet` | [in] Сеть для глубокого копирования. |
| `dest` | `@tsDeBoorNet` | [out] Выходная сеть. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_copy ( const tsDeBoorNet * src , tsDeBoorNet * dest , tsStatus * status )
```

Создает глубокую копию `src` и сохраняет скопированные данные в `dest.` `src` , причем `dest` может быть одним и тем же instance.

Примечание. В отличие от `memcpy` и `memmove`, первый parameter является источником, а второй parameter — местом назначения.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_deboornet_copy`](../math.lm2#L39045):**

```lm2
math\spline\tinyspline\ts_deboornet_copy(input_src input_dest input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:737](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-737)

Источник: [tinyspline.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1543) · [tinyspline.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1562)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4c3418ee73e68b5b"></a>
## `ts_deboornet_dimension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, размер которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_dimension ( const tsDeBoorNet * net )
```

Возвращает размерность `net`, то есть количество составляющих его точек (::ts_deboornet_points) и результата (::ts_deboornet_result). Одномерные сети возможны, хотя их польза может быть сомнительной.

**Результат:** Размерность `net` (>= 1).

**Форма вызова [`ts_deboornet_dimension`](../math.lm2#L39643):**

```lm2
math\spline\tinyspline\ts_deboornet_dimension(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:606](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-606)

Источник: [tinyspline.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1356) · [tinyspline.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1368)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c122e749cb3877d8"></a>
## `ts_deboornet_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@tsDeBoorNet` | [out] Сеть, которая будет выпущена. |

```c
void TINYSPLINE_API ts_deboornet_free ( tsDeBoorNet * net )
```

Освобождает данные `net.`. После вызова этой function данные `net` указывают на NULL.

**Нативный результат:** `void`.

**Форма вызова [`ts_deboornet_free`](../math.lm2#L39752):**

```lm2
math\spline\tinyspline\ts_deboornet_free(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:730](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-730)

Источник: [tinyspline.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1581) · [tinyspline.h:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1589)

**По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_89c6be87f7acbfb0"></a>
## `ts_deboornet_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, index которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_index ( const tsDeBoorNet * net )
```

Возвращает index узла `net.`.

**Результат:** index [u_k, u_k+1) , где `u` является узлом `net.`.

**Форма вызова [`ts_deboornet_index`](../math.lm2#L39650):**

```lm2
math\spline\tinyspline\ts_deboornet_index(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:588](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-588)

Источник: [tinyspline.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1321) · [tinyspline.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1330)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b573617556259361"></a>
## `ts_deboornet_init`

### Аргументы

Без аргументов.

**Тип результата LMX:** `tsDeBoorNet`.

```c
tsDeBoorNet TINYSPLINE_API ts_deboornet_init ( void )
```

Создает новую сеть, данные которой указывают на NULL.

**Результат:** Новая сеть, данные которой указывают на NULL.

**Форма вызова [`ts_deboornet_init`](../math.lm2#L39519):**

```lm2
math\spline\tinyspline\ts_deboornet_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

**Реализация C:** [tinyspline.c:693](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-693)

Источник: [tinyspline.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1534) · [tinyspline.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1541)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_c8ff36c353804dc7"></a>
## `ts_deboornet_knot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, узел которой считывается. |

**Тип результата LMX:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_deboornet_knot ( const tsDeBoorNet * net )
```

Возвращает узел (иногда также называемый `u` или `t`) `net.`.

**Результат:** Узел `net.`

**Форма вызова [`ts_deboornet_knot`](../math.lm2#L39719):**

```lm2
math\spline\tinyspline\ts_deboornet_knot(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:582](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-582)

Источник: [tinyspline.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1310) · [tinyspline.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1319)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_bd316808e8f29b56"></a>
## `ts_deboornet_len_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Цепь, длина array точек которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_len_points ( const tsDeBoorNet * net )
```

Возвращает длину array точек `net.`.

**Результат:** Длина array точек `net.`

**Форма вызова [`ts_deboornet_len_points`](../math.lm2#L39657):**

```lm2
math\spline\tinyspline\ts_deboornet_len_points(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:612](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-612)

Источник: [tinyspline.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1370) · [tinyspline.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1379)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_82f91564951781e9"></a>
## `ts_deboornet_len_result`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, длина результирующего array которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_len_result ( const tsDeBoorNet * net )
```

Возвращает длину результирующего array `net.`.

**Результат:** Длина результирующего array `net.`

**Форма вызова [`ts_deboornet_len_result`](../math.lm2#L39664):**

```lm2
math\spline\tinyspline\ts_deboornet_len_result(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:649](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-649)

Источник: [tinyspline.h:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1440) · [tinyspline.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1449)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b9943cd4b522823b"></a>
## `ts_deboornet_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@tsDeBoorNet` | [out] Сеть, данные которой перемещены в `dest.`. |
| `dest` | `@tsDeBoorNet` | [out] Сеть, получающая данные `src.`. |

```c
void TINYSPLINE_API ts_deboornet_move ( tsDeBoorNet * src , tsDeBoorNet * dest )
```

Переносит право собственности на данные `src` на `dest.`. После вызова этой function данные `src` указывают на NULL. Не освобождает данные \p dest. `src` и `dest` могут быть одним и тем же instance (в этом случае данные src остаются).

**Нативный результат:** `void`.

**Форма вызова [`ts_deboornet_move`](../math.lm2#L39765):**

```lm2
math\spline\tinyspline\ts_deboornet_move(input_src input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:752](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-752)

Источник: [tinyspline.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1566) · [tinyspline.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1578)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_327a15fa40419f0a"></a>
## `ts_deboornet_multiplicity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, кратность которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_multiplicity ( const tsDeBoorNet * net )
```

Возвращает кратность узла `net.`.

**Результат:** Кратность узла `net.`

**Форма вызова [`ts_deboornet_multiplicity`](../math.lm2#L39671):**

```lm2
math\spline\tinyspline\ts_deboornet_multiplicity(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:594](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-594)

Источник: [tinyspline.h:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1332) · [tinyspline.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1341)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_9dea3e64d3857fc3"></a>
## `ts_deboornet_num_insertions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, количество вставок узла которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_insertions ( const tsDeBoorNet * net )
```

Возвращает количество вставок, необходимых для оценки узла сети.

**Результат:** Число вставок, необходимых для оценки узла сети \p.

**Форма вызова [`ts_deboornet_num_insertions`](../math.lm2#L39678):**

```lm2
math\spline\tinyspline\ts_deboornet_num_insertions(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:600](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-600)

Источник: [tinyspline.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1343) · [tinyspline.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1354)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_af70ee10e6bb6d9a"></a>
## `ts_deboornet_num_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, количество точек которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_points ( const tsDeBoorNet * net )
```

Возвращает количество баллов `net.`.

**Результат:** Количество баллов `net.`

**Форма вызова [`ts_deboornet_num_points`](../math.lm2#L39685):**

```lm2
math\spline\tinyspline\ts_deboornet_num_points(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:619](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-619)

Источник: [tinyspline.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1381) · [tinyspline.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1390)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ae9eb1c9b5d8f34f"></a>
## `ts_deboornet_num_result`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, количество точек в array результатов которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_num_result ( const tsDeBoorNet * net )
```

Возвращает количество точек в array результатов `net` (1 <= num_result <= 2)..

**Результат:** Количество точек в array результатов `net.`

**Форма вызова [`ts_deboornet_num_result`](../math.lm2#L39692):**

```lm2
math\spline\tinyspline\ts_deboornet_num_result(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:656](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-656)

Источник: [tinyspline.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1451) · [tinyspline.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1461)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_21321713ff2d87ff"></a>
## `ts_deboornet_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, точки которой считываются. |
| `points` | `@@tsReal` | [out] Выходной array. `Note`: Клиент несет ответственность за освобождение выделенной memory после использования. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_points ( const tsDeBoorNet * net , tsReal * * points , tsStatus * status )
```

Возвращает глубокую копию точек `net.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_deboornet_points`](../math.lm2#L39013):**

```lm2
math\spline\tinyspline\ts_deboornet_points(input_net input_points input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:637](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-637)

Источник: [tinyspline.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1420) · [tinyspline.h:1436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1436)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4ca3b621019c8fb2"></a>
## `ts_deboornet_points_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, pointer которой возвращается на array точек. |

**Тип результата LMX:** `@const_tsReal`.

```c
const tsReal TINYSPLINE_API * ts_deboornet_points_ptr ( const tsDeBoorNet * net )
```

Возвращает pointer на array точек `net.`. Обратите внимание, что type возвращаемого значения этой function — `const` не просто так. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно следит за согласованностью внутреннего состояния `net.`. Чтобы получить копию точек `net`, используйте ::ts_deboornet_points.

**Результат:** pointer на array точек `net.`

**Форма вызова [`ts_deboornet_points_ptr`](../math.lm2#L39621):**

```lm2
math\spline\tinyspline\ts_deboornet_points_ptr(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:631](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-631)

Источник: [tinyspline.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1404) · [tinyspline.h:1418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1418)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_12a3d0efd1a73671"></a>
## `ts_deboornet_result`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, результат которой считывается. |
| `result` | `@@tsReal` | [out] Выходной array. `Note`: Клиент несет ответственность за освобождение выделенной memory после использования. |
| `status` | `@tsStatus` | [out] Статус этой function. Может быть NULL. |

**Тип результата LMX:** `tsError`.

```c
tsError TINYSPLINE_API ts_deboornet_result ( const tsDeBoorNet * net , tsReal * * result , tsStatus * status )
```

Возвращает глубокую копию результата `net.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_deboornet_result`](../math.lm2#L39029):**

```lm2
math\spline\tinyspline\ts_deboornet_result(input_net input_result input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:674](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-674)

Источник: [tinyspline.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1491) · [tinyspline.h:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1507)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ee9a252266b30df6"></a>
## `ts_deboornet_result_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, pointer которой на array результатов возвращается. |

**Тип результата LMX:** `@const_tsReal`.

```c
const tsReal TINYSPLINE_API * ts_deboornet_result_ptr ( const tsDeBoorNet * net )
```

Возвращает pointer на array результатов `net.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно следит за согласованностью внутреннего состояния `net.`. Чтобы получить копию результата `net`, используйте ::ts_deboornet_result.

**Результат:** pointer на array результатов `net.`

**Форма вызова [`ts_deboornet_result_ptr`](../math.lm2#L39631):**

```lm2
math\spline\tinyspline\ts_deboornet_result_ptr(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:668](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-668)

Источник: [tinyspline.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1475) · [tinyspline.h:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1489)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_1fd79a9387494c7a"></a>
## `ts_deboornet_sof_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, размер array точек которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_sof_points ( const tsDeBoorNet * net )
```

Возвращает размер array точек `net.`. Эта function может быть полезна при копировании точек с использованием `memcpy` или `memmove.`.

**Результат:** Размер array точек `net.`

**Форма вызова [`ts_deboornet_sof_points`](../math.lm2#L39700):**

```lm2
math\spline\tinyspline\ts_deboornet_sof_points(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:625](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-625)

Источник: [tinyspline.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1392) · [tinyspline.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1402)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5b523ea906c4d164"></a>
## `ts_deboornet_sof_result`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@const_tsDeBoorNet` | [in] Сеть, размер результирующего array которой считывается. |

**Тип результата LMX:** `size_t`.

```c
size_t TINYSPLINE_API ts_deboornet_sof_result ( const tsDeBoorNet * net )
```

Возвращает размер результирующего array `net.`. Эта function может быть полезна при копировании результатов с использованием `memcpy` или `memmove.`.

**Результат:** TS_SUCCESS Размер результирующего array `net.`.

**Форма вызова [`ts_deboornet_sof_result`](../math.lm2#L39708):**

```lm2
math\spline\tinyspline\ts_deboornet_sof_result(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:662](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-662)

Источник: [tinyspline.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1463) · [tinyspline.h:1473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1473)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_11cf973f7a63348a"></a>
## `ts_distance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Первый пункт. |
| `y` | `@const_tsReal` | [in] Второй пункт. |
| `dim` | `size_t` | [in] Размерность `x` и `y.` |

**Тип результата LMX:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_distance ( const tsReal * x , const tsReal * y , size_t dim )
```

Возвращает евклидово расстояние между точками `x` и `y.`.

**Результат:** Евклидово расстояние точек `x` и `y.`

**Форма вызова [`ts_distance`](../math.lm2#L39096):**

```lm2
math\spline\tinyspline\ts_distance(input_x input_y input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3466](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3466)

Источник: [tinyspline.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3090) · [tinyspline.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3103)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_469ec2746db6e862"></a>
## `ts_knots_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `tsReal` | [in] Первый узел. |
| `y` | `tsReal` | [in] Второй узел. |

**Тип результата LMX:** `int`.

```c
int TINYSPLINE_API ts_knots_equal ( tsReal x , tsReal y )
```

Возвращает информацию о том, равны ли узлы `x` и `y` относительно эпсилон-среды ::TS_KNOT_EPSILON (т. е. их расстояние равно <u>less</u>, чем ::TS_KNOT_EPSILON).

**Результат:** 1 Если `x` и `y` равны.
0 Если `x` и `y` не равны.

**Форма вызова [`ts_knots_equal`](../math.lm2#L39840):**

```lm2
math\spline\tinyspline\ts_knots_equal(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3451](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3451)

Источник: [tinyspline.h:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3057) · [tinyspline.h:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3072)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_923e11b4323d2be7"></a>
## `ts_vec2_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@tsReal` | [out] Целевой вектор. |
| `x` | `tsReal` | [in] Значение x. |
| `y` | `tsReal` | [in] Значение y. |

```c
void TINYSPLINE_API ts_vec2_init ( tsReal * out , tsReal x , tsReal y )
```

Инициализирует вектор `out` с помощью `x` и `y.`.

out имеет размерность `2.`

**Нативный результат:** `void`.

предварительно:

**Форма вызова [`ts_vec2_init`](../math.lm2#L39440):**

```lm2
math\spline\tinyspline\ts_vec2_init(input_out input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3148](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3148)

Источник: [tinyspline.h:2646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2646) · [tinyspline.h:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2659)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_71da2152710458bf"></a>
## `ts_vec2_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@tsReal` | [out] Целевой вектор. |
| `x` | `@const_tsReal` | [in] Вектор для чтения значений. |
| `dim` | `size_t` | [in] Размерность `x.` |

```c
void TINYSPLINE_API ts_vec2_set ( tsReal * out , const tsReal * x , size_t dim )
```

Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `2`). Если `dim` меньше \c 2, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `2`) игнорируются.

out имеет размерность `2.`

**Нативный результат:** `void`.

предварительно:

**Форма вызова [`ts_vec2_set`](../math.lm2#L39392):**

```lm2
math\spline\tinyspline\ts_vec2_set(input_out input_x input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3181](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3181)

Источник: [tinyspline.h:2706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2706) · [tinyspline.h:2722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2722)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8519118d6296158d"></a>
## `ts_vec3_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Первый вектор. |
| `y` | `@const_tsReal` | [in] Второй вектор. |
| `out` | `@tsReal` | [out] Вектор результата. Может быть таким же, как `x` или `y`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec3_cross ( const tsReal * x , const tsReal * y , tsReal * out )
```

Вычисляет векторное произведение (также известное как векторное произведение или произведение направленной площади) векторов `x` и `y.`.

**Нативный результат:** `void`.

до: `x` и `y` имеют размерность `3.`.

**Форма вызова [`ts_vec3_cross`](../math.lm2#L39059):**

```lm2
math\spline\tinyspline\ts_vec3_cross(input_x input_y input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3278](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3278)

Источник: [tinyspline.h:2854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2854) · [tinyspline.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2868)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f378123879926c64"></a>
## `ts_vec3_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@tsReal` | [out] Целевой вектор. |
| `x` | `tsReal` | [in] Значение x. |
| `y` | `tsReal` | [in] Значение y. |
| `z` | `tsReal` | [in] Значение z. |

```c
void TINYSPLINE_API ts_vec3_init ( tsReal * out , tsReal x , tsReal y , tsReal z )
```

Инициализирует вектор `out` с помощью `x`, `y`,  и `z.`.

out имеет размерность `3.`

**Нативный результат:** `void`.

предварительно:

**Форма вызова [`ts_vec3_init`](../math.lm2#L39456):**

```lm2
math\spline\tinyspline\ts_vec3_init(input_out input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3157](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3157)

Источник: [tinyspline.h:2663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2663) · [tinyspline.h:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2678)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_8a20ae5ad8133ebe"></a>
## `ts_vec3_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@tsReal` | [out] Целевой вектор. |
| `x` | `@const_tsReal` | [in] Вектор для чтения значений. |
| `dim` | `size_t` | [in] Размерность `x.` |

```c
void TINYSPLINE_API ts_vec3_set ( tsReal * out , const tsReal * x , size_t dim )
```

Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `3`). Если `dim` меньше \c 3, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `3`) игнорируются.

out имеет размерность `3.`

**Нативный результат:** `void`.

предварительно:

**Форма вызова [`ts_vec3_set`](../math.lm2#L39402):**

```lm2
math\spline\tinyspline\ts_vec3_set(input_out input_x input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3192](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3192)

Источник: [tinyspline.h:2726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2726) · [tinyspline.h:2742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2742)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_dbe6ab8567f68cdb"></a>
## `ts_vec4_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@tsReal` | [out] Целевой вектор. |
| `x` | `tsReal` | [in] Значение x. |
| `y` | `tsReal` | [in] Значение y. |
| `z` | `tsReal` | [in] Значение z. |
| `w` | `tsReal` | [in] Значение w. |

```c
void TINYSPLINE_API ts_vec4_init ( tsReal * out , tsReal x , tsReal y , tsReal z , tsReal w )
```

Инициализирует вектор `out` с помощью `x`, `y`, `z`,  и `w.`.

out имеет размерность `4.`

**Нативный результат:** `void`.

предварительно:

**Форма вызова [`ts_vec4_init`](../math.lm2#L39474):**

```lm2
math\spline\tinyspline\ts_vec4_init(input_out input_x input_y input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3168](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3168)

Источник: [tinyspline.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2683) · [tinyspline.h:2700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2700)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_5b2487291c05da22"></a>
## `ts_vec4_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@tsReal` | [out] Целевой вектор. |
| `x` | `@const_tsReal` | [in] Вектор для чтения значений. |
| `dim` | `size_t` | [in] Размерность `x.` |

```c
void TINYSPLINE_API ts_vec4_set ( tsReal * out , const tsReal * x , size_t dim )
```

Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `4`). Если `dim` меньше \c 4, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `4`) игнорируются.

out имеет размерность `4.`

**Нативный результат:** `void`.

предварительно:

**Форма вызова [`ts_vec4_set`](../math.lm2#L39412):**

```lm2
math\spline\tinyspline\ts_vec4_set(input_out input_x input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3203](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3203)

Источник: [tinyspline.h:2746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2746) · [tinyspline.h:2762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2762)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_b3777778aa982c37"></a>
## `ts_vec_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Первый вектор. |
| `y` | `@const_tsReal` | [in] Второй вектор. |
| `dim` | `size_t` | [in] Размерность `x`, `y`,  и `out.` |
| `out` | `@tsReal` | [out] Вектор результата. Может быть таким же, как `x` или `y`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec_add ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )
```

Добавляет вектор `y` к вектору `x` и сохраняет результат в векторе `out.`.

**Нативный результат:** `void`.

**Форма вызова [`ts_vec_add`](../math.lm2#L39121):**

```lm2
math\spline\tinyspline\ts_vec_add(input_x input_y input_dim input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3214](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3214)

Источник: [tinyspline.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2766) · [tinyspline.h:2780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2780)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_2cf94013f85c7b9c"></a>
## `ts_vec_angle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Первый вектор. |
| `y` | `@const_tsReal` | [in] Второй вектор. |
| `buf` | `@tsReal` | [out] buffer, в котором хранятся нормализованные векторы `x` и \y. Если |
| `dim` | `size_t` | [in] Размерность `x` и `y.` |

**Тип результата LMX:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_angle ( const tsReal * x , const tsReal * y , tsReal * buf , size_t dim )
```

Вычисляет угол в градусах между векторами `x` и `y.` Угол возвращается без знака: выбирается меньший из двух возможных углов. parameter `buf`, который допускает NULL, задаёт buffer на случай, если `x`, y или оба вектора не нормализованы. Если `buf` равен `NULL`, предполагается, что x и `y` уже нормализованы. Если `buf` не равен `NULL`, он должен указывать на storage размером вдвое больше `dim`; туда записываются нормализованные векторы `x` и `y`.

buf имеет либо `NULL`, либо длину <tt>2 * dim</tt>.
NULL, . Ожидается, что `x` и `y` уже нормализованы.

**Результат:** Угол между `x` и \y с <tt>0.0 <= angle <= 180.0</tt>.

предварительно:

**Форма вызова [`ts_vec_angle`](../math.lm2#L39080):**

```lm2
math\spline\tinyspline\ts_vec_angle(input_x input_y input_buf input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3253](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3253)

Источник: [tinyspline.h:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2825) · [tinyspline.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2849)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_ad6807bb3254aaed"></a>
## `ts_vec_dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Первый вектор. |
| `y` | `@const_tsReal` | [in] Второй вектор. |
| `dim` | `size_t` | [in] Размерность `x` и `y.` |

**Тип результата LMX:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_dot ( const tsReal * x , const tsReal * y , size_t dim )
```

Вычисляет скалярное произведение (также известное как скалярное произведение) векторов `x` и `y.`.

0, если `dim` равен `0.`

**Результат:** Скалярное произведение `x` и \y.

сообщение:

**Форма вызова [`ts_vec_dot`](../math.lm2#L39105):**

```lm2
math\spline\tinyspline\ts_vec_dot(input_x input_y input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3241](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3241)

Источник: [tinyspline.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2805) · [tinyspline.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2821)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_f9d257dbf8abb87c"></a>
## `ts_vec_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Вектор. |
| `dim` | `size_t` | [in] Размерность `x.` |

**Тип результата LMX:** `tsReal`.

```c
tsReal TINYSPLINE_API ts_vec_mag ( const tsReal * x , size_t dim )
```

Определяет длину вектора `x.`.

0, если `dim` равен `0.`

**Нативный результат:** `tsReal`.

сообщение:

**Форма вызова [`ts_vec_mag`](../math.lm2#L39217):**

```lm2
math\spline\tinyspline\ts_vec_mag(input_x input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3307](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3307)

Источник: [tinyspline.h:2891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2891) · [tinyspline.h:2902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2902)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_4cf8935b54fa8dfb"></a>
## `ts_vec_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Вектор. |
| `dim` | `size_t` | [in] Размерность `x.` |
| `val` | `tsReal` | [in] Скалярное значение. |
| `out` | `@tsReal` | [out] Вектор результата. Может быть таким же, как `x`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec_mul ( const tsReal * x , size_t dim , tsReal val , tsReal * out )
```

Умножает вектор `x` на скаляр `val` и сохраняет результат в векторе \p out.

**Нативный результат:** `void`.

**Форма вызова [`ts_vec_mul`](../math.lm2#L39306):**

```lm2
math\spline\tinyspline\ts_vec_mul(input_x input_dim input_val input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3318](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3318)

Источник: [tinyspline.h:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2905) · [tinyspline.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2920)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_36c6b931971c960a"></a>
## `ts_vec_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Вектор. |
| `dim` | `size_t` | [in] Размерность `x.` |
| `out` | `@tsReal` | [out] Вектор результата. Может быть таким же, как `x`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec_norm ( const tsReal * x , size_t dim , tsReal * out )
```

Нормализует вектор `x.`

0, если длина `x` (см. ::ts_vec_mag) меньше ::TS_LENGTH_ZERO.

**Нативный результат:** `void`.

сообщение:

**Форма вызова [`ts_vec_norm`](../math.lm2#L39231):**

```lm2
math\spline\tinyspline\ts_vec_norm(input_x input_dim input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3292](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3292)

Источник: [tinyspline.h:2872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2872) · [tinyspline.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2887)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)


<a id="method-capi_17a52aac4cc7c273"></a>
## `ts_vec_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `@const_tsReal` | [in] Первый вектор. |
| `y` | `@const_tsReal` | [in] Второй вектор. |
| `dim` | `size_t` | [in] Размерность `x`, `y`,  и `out.` |
| `out` | `@tsReal` | [out] Вектор результата. Может быть таким же, как `x` или `y`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec_sub ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )
```

Вычитает вектор `y` из вектора `x` и сохраняет результат в векторе \p out.

**Нативный результат:** `void`.

**Форма вызова [`ts_vec_sub`](../math.lm2#L39130):**

```lm2
math\spline\tinyspline\ts_vec_sub(input_x input_y input_dim input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

**Реализация C:** [tinyspline.c:3225](../../../../html/read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3225)

Источник: [tinyspline.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2785) · [tinyspline.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2800)

**По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)
