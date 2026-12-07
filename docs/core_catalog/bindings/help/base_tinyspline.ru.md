# base:tinyspline — справка по методам

Закреплённая версия исходников: `0.6.0`. Лицензия: MIT.

После аргументов приведены описание использования, результаты и примеры из исходников. Формы вызова с подготовленными аргументами отмечены отдельно от полных примеров. Примеры не запускались.

[Типы аргументов и код их реализации](../../types/README.ru.md#type-registry).

<a id="method-capi_aefed93ad97c6831"></a>
## `ts_arr_fill`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `arr` | `@c.tsReal` | [in] array, который необходимо заполнить. |
| `num` | `size_t` | [in] Длина заполнения. |
| `val` | `c.tsReal` | [in] Значение для заполнения в `arr.`. |

```c
void TINYSPLINE_API ts_arr_fill ( tsReal * arr , size_t num , tsReal val )
```

Заполняет заданный array `arr` `val.`.

**Native result:** `void`.

**Форма вызова [`ts_arr_fill`](../math.lm2#L36913):**

```lm2
math\spline\tinyspline\ts_arr_fill(input_arr input_num input_val)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3075) · [tinyspline.h:3086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3086)


<a id="method-capi_7b6db2ab32a288d0"></a>
## `ts_bspline_align`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `s1` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, который необходимо совместить с `s2.`. |
| `s2` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, который необходимо совместить с `s1.`. |
| `epsilon` | `c.tsReal` | [in] alignment сплайна зависит от угла наклона. Этот parameter используется в ::ts_bspline_elevate_degree для проверки того, являются ли две контрольные точки, `p1` и `p2`, "equal", то есть расстояние между `p1` и `p2` меньше или равно `epsilon.`. Допустимое значение по умолчанию: ::TS_POINT_EPSILON. |
| `s1_out` | `@c.tsBSpline` | [out] Согласованная версия `s1.`. |
| `s2_out` | `@c.tsBSpline` | [out] Согласованная версия `s2.`. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_align ( const tsBSpline * s1 , const tsBSpline * s2 , tsReal epsilon , tsBSpline * s1_out , tsBSpline * s2_out , tsStatus * status )
```

Изменяет сплайны `s1` и `s2` так, чтобы они имели одинаковую степень и количество контрольных точек/узлов (без изменения формы `s1` и s2). Полученные сплайны сохраняются в `s1_out` и `s2_out.`. Если s1 != `s1_out`, внутреннее состояние `s1` не изменяется, то есть s1_out является новым независимым instance ::tsBSpline. То же самое справедливо для s2 и `s2_out.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если не удалось выделить memory.

**Форма вызова [`ts_bspline_align`](../math.lm2#L36030):**

```lm2
math\spline\tinyspline\ts_bspline_align(input_s1 input_s2 input_epsilon input_s1_out input_s2_out input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2424) · [tinyspline.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2454)


<a id="method-capi_a837e2c0527b211c"></a>
## `ts_bspline_bisect`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для оценки |
| `value` | `c.tsReal` | [in] Значение (укажите на компонент `index`), которое нужно найти. |
| `epsilon` | `c.tsReal` | [in] Максимальное расстояние (включительно). |
| `persnickety` | `int` | [in] Указывает, следует ли возвращать TS_NO_RESULT, если нет точки P, удовлетворяющей условию расстояния (!= 0 для включения, == 0 для отключения). Если отключено, возвращается лучшая точка подгонки. |
| `index` | `size_t` | [in] Компонент точки. |
| `ascending` | `int` | [in] Указывает, сортируются ли контрольные точки `spline` в восходящем (!= 0) или в нисходящем (== 0) порядке в компоненте `index.`. |
| `max_iter` | `size_t` | [in] Максимальное количество итераций (30 — разумное значение по умолчанию). |
| `net` | `@c.tsDeBoorNet` | [out] Выходной parameter. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_bisect`](../math.lm2#L36062):**

```lm2
math\spline\tinyspline\ts_bspline_bisect(input_spline input_value input_epsilon input_persnickety input_index input_ascending input_max_iter input_net input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1817) · [tinyspline.h:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1873)


<a id="method-capi_c5e2a8abe1aefce7"></a>
## `ts_bspline_chord_lengths`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для запроса. |
| `knots` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Узлы для оценки `spline`. |
| `num` | `size_t` | [in] Количество узлов в `knots.` |
| `lengths` | `@c.tsReal` | [out] Суммарная длина хорд. <tt>lengths[i]</tt> — длина \p сплайна в узле <tt>i</tt> (<tt>knots[i]</tt>). |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_chord_lengths`](../math.lm2#L36002):**

```lm2
math\spline\tinyspline\ts_bspline_chord_lengths(input_spline input_knots input_num input_lengths input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2005) · [tinyspline.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2037)


<a id="method-capi_b32bba86cf117101"></a>
## `ts_bspline_compute_rmf`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для запроса. |
| `knots` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Узлы для запроса `spline`. |
| `num` | `size_t` | [in] Количество элементов в `knots` и `frames.` Может быть `0.` |
| `has_first_normal` | `int` | [in] Указывает, следует ли использовать нормаль первого элемента `frames` в качестве начального значения для алгоритма. Если `0`, начальная нормаль определяется на основе тангенса `spline` к `knots`[0]. . Обратите внимание, что если значение argument не `0`, то вызывающий объект должен убедиться, что предоставленная нормаль действительна. function только нормализует предоставленное значение. |
| `frames` | `@c.tsFrame` | [in, out] Сохраняет вычисленные frame. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_compute_rmf`](../math.lm2#L35937):**

```lm2
math\spline\tinyspline\ts_bspline_compute_rmf(input_spline input_knots input_num input_has_first_normal input_frames input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1922) · [tinyspline.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1998)


<a id="method-capi_e19fa71767afcd8f"></a>
## `ts_bspline_control_point_at_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, возвращающий pointer на контрольную точку `index`. |
| `index` | `size_t` | [in] index возвращаемой контрольной точки, отсчитываемый от нуля. |
| `ctrlp` | `c.lmx_base_tinyspline_readonly_tsReal_cca051a663` | [out] pointer на контрольную точку `spline` по адресу `index.`. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_control_point_at_ptr ( const tsBSpline * spline , size_t index , const tsReal * * ctrlp , tsStatus * status )
```

Возвращает pointer на контрольную точку `spline` по адресу `index.`. Обратите внимание, что type выходного parameter `ctrlp` не зря равен `const`. Клиенты должны только читать возвращенный array. При подавлении константности \p ctrlp и записи в array для получения более подробной информации клиент остается сам по себе в отношении согласованности внутреннего состояния \p сплайна. Если одну из контрольных точек сплайна необходимо изменить, используйте ::ts_bspline_set_control_points, чтобы скопировать новую контрольную точку в сплайн.

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если `index` находится вне диапазона.

**Форма вызова [`ts_bspline_control_point_at_ptr`](../math.lm2#L36310):**

```lm2
math\spline\tinyspline\ts_bspline_control_point_at_ptr(input_spline input_index input_ctrlp input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L827) · [tinyspline.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L850)


<a id="method-capi_6f87a8888e8bc9cd"></a>
## `ts_bspline_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, контрольные точки которого считываются. |
| `ctrlp` | `@@c.tsReal` | [out] Выходной array. `Note`: Клиент несет ответственность за освобождение выделенной memory после использования. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_control_points ( const tsBSpline * spline , tsReal * * ctrlp , tsStatus * status )
```

Возвращает глубокую копию контрольных точек `spline.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_control_points`](../math.lm2#L36258):**

```lm2
math\spline\tinyspline\ts_bspline_control_points(input_spline input_ctrlp input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L807) · [tinyspline.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L823)


<a id="method-capi_84de9b6415bcccab"></a>
## `ts_bspline_control_points_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, для которого возвращается pointer на array контрольных точек. |

```c
const tsReal TINYSPLINE_API * ts_bspline_control_points_ptr ( const tsBSpline * spline )
```

Возвращает pointer на array контрольных точек `spline.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно обеспечивает согласованность внутреннего состояния `spline.`. Если необходимо изменить контрольные точки сплайна, используйте ::ts_bspline_control_points для получения копии array контрольных точек и ::ts_bspline_set_control_points для копирования измененных значений обратно в сплайн.

**Результат:** pointer на array контрольных точек `spline.`.

**Форма вызова [`ts_bspline_control_points_ptr`](../math.lm2#L35643):**

```lm2
math\spline\tinyspline\ts_bspline_control_points_ptr(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L789) · [tinyspline.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L805)


<a id="method-capi_0eae1124a01e6d90"></a>
## `ts_bspline_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для глубокого копирования. |
| `dest` | `@c.tsBSpline` | [out] Выходной сплайн. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_copy ( const tsBSpline * src , tsBSpline * dest , tsStatus * status )
```

Создает глубокую копию `src` и сохраняет скопированные данные в `dest.` `src` , причем `dest` может быть одним и тем же instance.

Примечание. В отличие от `memcpy` и `memmove`, первый parameter является источником, а второй parameter — местом назначения.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_copy`](../math.lm2#L36227):**

```lm2
math\spline\tinyspline\ts_bspline_copy(input_src input_dest input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1179) · [tinyspline.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1198)


<a id="method-capi_b9568333041150bd"></a>
## `ts_bspline_degree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, степень которого считывается. |

```c
size_t TINYSPLINE_API ts_bspline_degree ( const tsBSpline * spline )
```

Возвращает степень `spline.`.

**Результат:** Степень `spline.`

**Форма вызова [`ts_bspline_degree`](../math.lm2#L35663):**

```lm2
math\spline\tinyspline\ts_bspline_degree(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L720) · [tinyspline.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L729)


<a id="method-capi_cc7b674cff9a5f6d"></a>
## `ts_bspline_derive`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, который необходимо вывести. |
| `n` | `size_t` | [in] Количество дериваций. |
| `epsilon` | `c.tsReal` | [in] Максимальное расстояние между точками разрыва. Если отрицательное значение, разрыв игнорируется и производная вычисляется на основе первого результата соответствующего ::tsDeBoorNet. |
| `deriv` | `@c.tsBSpline` | [out] Производное от `spline.` |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_derive`](../math.lm2#L36358):**

```lm2
math\spline\tinyspline\ts_bspline_derive(input_spline input_n input_epsilon input_deriv input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2175) · [tinyspline.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2228)


<a id="method-capi_8404a984ba4244d3"></a>
## `ts_bspline_dimension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, размер которого считывается. |

```c
size_t TINYSPLINE_API ts_bspline_dimension ( const tsBSpline * spline )
```

Возвращает размерность `spline`, то есть количество компонентов его контрольных точек (::ts_bspline_control_points). Одномерные сплайны возможны, хотя их польза может быть сомнительной.

**Результат:** Размер `spline` (>= 1).

**Форма вызова [`ts_bspline_dimension`](../math.lm2#L35671):**

```lm2
math\spline\tinyspline\ts_bspline_dimension(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L742) · [tinyspline.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L753)


<a id="method-capi_72e6f7af0c67fd49"></a>
## `ts_bspline_domain`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для запроса. |
| `min` | `@c.tsReal` | [out] Нижняя граница домена `spline.`. |
| `max` | `@c.tsReal` | [out] Верхняя граница домена `spline.`. |

```c
void TINYSPLINE_API ts_bspline_domain ( const tsBSpline * spline , tsReal * min , tsReal * max )
```

Возвращает домен `spline.`.

**Native result:** `void`.

**Форма вызова [`ts_bspline_domain`](../math.lm2#L36241):**

```lm2
math\spline\tinyspline\ts_bspline_domain(input_spline input_min input_max)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1883) · [tinyspline.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1894)


<a id="method-capi_d523bff22a06794d"></a>
## `ts_bspline_elevate_degree`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, который необходимо поднять. |
| `amount` | `size_t` | [in] Как часто повышать градус `spline.` |
| `epsilon` | `c.tsReal` | [in] Чтобы повысить степень сплайна, его необходимо разложить на последовательность кривых Безье (см. ::ts_bspline_to_beziers). После повышения уровня точки разделения кривых Безье снова объединяются. Этот parameter используется для различения точек разделения процесса декомпозиции и точек разрыва, которые следует сохранить. Подходящим значением по умолчанию является::TS_POINT_EPSILON. Если значение отрицательное, результирующий сплайн `elevated` образует последовательность кривых Безье. |
| `elevated` | `@c.tsBSpline` | [out] Приподнятый сплайн. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_elevate_degree ( const tsBSpline * spline , size_t amount , tsReal epsilon , tsBSpline * elevated , tsStatus * status )
```

Повышает степень `spline` на `amount` и сохраняет результат в повышенном. Если `spline` != `elevated`, внутреннее состояние `spline` не изменяется, то есть `elevated` является новым, независимым instance ::tsBSpline.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если не удалось выделить memory.

**Форма вызова [`ts_bspline_elevate_degree`](../math.lm2#L36335):**

```lm2
math\spline\tinyspline\ts_bspline_elevate_degree(input_spline input_amount input_epsilon input_elevated input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2390) · [tinyspline.h:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2418)


<a id="method-capi_3187c083f3c9565d"></a>
## `ts_bspline_equidistant_knot_seq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для запроса. |
| `num` | `size_t` | [in] Количество узлов в `knots.` |
| `knots` | `@c.tsReal` | [out] Сохраняет сгенерированную последовательность узлов. |
| `num_samples` | `size_t` | [in] Количество узлов, подлежащих выборке для «перепараметризации по длине дуги». |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_equidistant_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots , size_t num_samples , tsStatus * status )
```

function быстрого доступа для ::ts_chord_lengths_equidistant_knot_seq. Порядок parameter (в частности, `num_samples` после `knots`) приведен в соответствие с ::ts_bspline_uniform_knot_seq, чтобы пользователям было проще заменить один вызов другим.

200 дает довольно точное отображение (с точностью до субпикселя). Для очень и очень высоких требований точности `500` должно быть достаточно. Если `0`, в качестве резервного используется значение по умолчанию `200`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если не удалось выделить memory.

**Форма вызова [`ts_bspline_equidistant_knot_seq`](../math.lm2#L36435):**

```lm2
math\spline\tinyspline\ts_bspline_equidistant_knot_seq(input_spline input_num input_knots input_num_samples input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2094) · [tinyspline.h:2119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2119)


<a id="method-capi_37afc99e7f92c7fc"></a>
## `ts_bspline_eval`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для оценки. |
| `knot` | `c.tsReal` | [in] Узел для оценки `spline`. |
| `net` | `@c.tsDeBoorNet` | [out] Сохраняет результат оценки. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_eval ( const tsBSpline * spline , tsReal knot , tsDeBoorNet * net , tsStatus * status )
```

Оценивает `spline` как `knot` и сохраняет результат (см.::tsDeBoorNet) в net.

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `spline` не определен в `knot.`
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_eval`](../math.lm2#L36126):**

```lm2
math\spline\tinyspline\ts_bspline_eval(input_spline input_knot input_net input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1721) · [tinyspline.h:1741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1741)


<a id="method-capi_a0ea985dde9d99b2"></a>
## `ts_bspline_eval_all`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для оценки. |
| `knots` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Значения узла для оценки. |
| `num` | `size_t` | [in] Количество узлов в `us.` |
| `points` | `@@c.tsReal` | [out] Выходной parameter. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_eval_all ( const tsBSpline * spline , const tsReal * knots , size_t num , tsReal * * points , tsStatus * status )
```

Оценивает `spline` в каждом узле в `knots` и сохраняет вычисленные точки (см. ::ts_deboornet_result) в `points.`. Если `knots` содержит один или несколько узлов, в которых `spline` является разрывным, берется только первая точка соответствующего результата оценки. После вызова этой function \p Points содержит ровно \code num * ts_bspline_dimension(spline) \endcode значения.

Эта function особенно полезна в случаях, когда необходимо оценить множество узлов, поскольку создается и повторно используется для всех задач оценки только один instance ::tsDeBoorNet (поэтому объем memory сокращается до минимума).

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `spline` не определен ни в одном из значений узла в `us.`
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_eval_all`](../math.lm2#L35960):**

```lm2
math\spline\tinyspline\ts_bspline_eval_all(input_spline input_knots input_num input_points input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1746) · [tinyspline.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1777)


<a id="method-capi_8657027055ba7ff5"></a>
## `ts_bspline_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@c.tsBSpline` | [out] Сплайн, который будет выпущен. |

```c
void TINYSPLINE_API ts_bspline_free ( tsBSpline * spline )
```

Освобождает данные `spline.`. После вызова этой function данные сплайна \p указывают на NULL.

**Native result:** `void`.

**Форма вызова [`ts_bspline_free`](../math.lm2#L36968):**

```lm2
math\spline\tinyspline\ts_bspline_free(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1217) · [tinyspline.h:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1225)


<a id="method-capi_f4652f5971a4ed11"></a>
## `ts_bspline_init`

### Аргументы

Без аргументов.

```c
tsBSpline TINYSPLINE_API ts_bspline_init ( void )
```

Создает новый сплайн, данные которого указывают на NULL.

**Результат:** Новый сплайн, данные которого указывают на NULL.

**Форма вызова [`ts_bspline_init`](../math.lm2#L36948):**

```lm2
math\spline\tinyspline\ts_bspline_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tinyspline.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1089) · [tinyspline.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1096)


<a id="method-capi_0e97972d6b897f17"></a>
## `ts_bspline_insert_knot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, в который `knot` вставлен `num` раз. |
| `knot` | `c.tsReal` | [in] Узел, который нужно вставить. |
| `num` | `size_t` | [in] Количество вставок. |
| `result` | `@c.tsBSpline` | [out] Выходной сплайн. |
| `k` | `@size_t` | [out] Сохраняет последний index `knot` в `result.`. |
| `status` | `@c.tsStatus` | Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_insert_knot`](../math.lm2#L36194):**

```lm2
math\spline\tinyspline\ts_bspline_insert_knot(input_spline input_knot input_num input_result input_k input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2234) · [tinyspline.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2264)


<a id="method-capi_894237e6d03e2d01"></a>
## `ts_bspline_interpolate_catmull_rom`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `points` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Точки для интерполяции. |
| `num_points` | `size_t` | [in] Число точек в `points.`. Если `1`, создается кубическая точка (т. е. сплайн с четырьмя одинаковыми контрольными точками). |
| `dimension` | `size_t` | [in] Размерность точек. |
| `alpha` | `c.tsReal` | [in] Параметризация узла: 0 => равномерный, 0.5 => центростремительный, 1 => хордальный. Входное значение ограничено доменом [0, 1]. |
| `first` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Первая контрольная точка последовательности catmull-rom. Если NULL, соответствующая точка создается на основе первых двух точек в |
| `last` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Последняя контрольная точка последовательности catmull-rom. Если NULL, соответствующая точка создается на основе двух последних точек в |
| `epsilon` | `c.tsReal` | [in] Максимальное расстояние между точками с координатами "same". То есть, если расстояние между соседними точками меньше или равно |
| `spline` | `@c.tsBSpline` | [out] Интерполированный сплайн. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_interpolate_catmull_rom`](../math.lm2#L36723):**

```lm2
math\spline\tinyspline\ts_bspline_interpolate_catmull_rom(input_points input_num_points input_dimension input_alpha input_first input_last input_epsilon input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1651) · [tinyspline.h:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1702)


<a id="method-capi_22bf8697fa005b0a"></a>
## `ts_bspline_interpolate_cubic_natural`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `points` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Точки для интерполяции. |
| `num_points` | `size_t` | [in] Число точек в `points.`. Если `1`, создается кубическая точка (т. е. сплайн с четырьмя одинаковыми контрольными точками). |
| `dimension` | `size_t` | [in] Размерность точек. |
| `spline` | `@c.tsBSpline` | [out] Интерполированный сплайн. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_interpolate_cubic_natural`](../math.lm2#L36745):**

```lm2
math\spline\tinyspline\ts_bspline_interpolate_cubic_natural(input_points input_num_points input_dimension input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1604) · [tinyspline.h:1645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1645)


<a id="method-capi_a4d026b7b3872551"></a>
## `ts_bspline_is_closed`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для запроса. |
| `epsilon` | `c.tsReal` | [in] Максимальное расстояние. |
| `closed` | `@int` | [out] Выходной parameter. 1, если истинно, 0 в противном случае. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_is_closed ( const tsBSpline * spline , tsReal epsilon , int * closed , tsStatus * status )
```

Проверяет, меньше ли расстояние между конечными точками `spline` или равно `epsilon` для первых производных 'ts_bspline_degree - 1' (начиная с нулевой производной).

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_is_closed`](../math.lm2#L36168):**

```lm2
math\spline\tinyspline\ts_bspline_is_closed(input_spline input_epsilon input_closed input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1898) · [tinyspline.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1917)


<a id="method-capi_5170e724aa0e6df2"></a>
## `ts_bspline_knot_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, узел которого читается по адресу `index.`. |
| `index` | `size_t` | [in] Нулевой index считываемого узла. |
| `knot` | `@c.tsReal` | [out] Выходное значение. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_knot_at ( const tsBSpline * spline , size_t index , tsReal * knot , tsStatus * status )
```

Возвращает узел `spline` по адресу `index.`.

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если `index` находится вне диапазона.

**Форма вызова [`ts_bspline_knot_at`](../math.lm2#L36413):**

```lm2
math\spline\tinyspline\ts_bspline_knot_at(input_spline input_index input_knot input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L960) · [tinyspline.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L977)


<a id="method-capi_522631c370b9ea3e"></a>
## `ts_bspline_knots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, узлы которого считываются. |
| `knots` | `@@c.tsReal` | [out] Выходной array. `Note`: Клиент несет ответственность за освобождение выделенной memory после использования. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_knots ( const tsBSpline * spline , tsReal * * knots , tsStatus * status )
```

Возвращает глубокую копию узлов `spline.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_knots`](../math.lm2#L36274):**

```lm2
math\spline\tinyspline\ts_bspline_knots(input_spline input_knots input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L940) · [tinyspline.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L956)


<a id="method-capi_d4dc7982c5ac9af7"></a>
## `ts_bspline_knots_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, для которого возвращается pointer на вектор узла. |

```c
const tsReal TINYSPLINE_API * ts_bspline_knots_ptr ( const tsBSpline * spline )
```

Возвращает pointer на вектор узла `spline.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более полной информации клиент сам обеспечивает согласованность внутреннего состояния `spline.`. Если необходимо изменить вектор узла сплайна, используйте ::ts_bspline_knots для получения копии вектора узла и ::ts_bspline_set_knots для копирования измененных значений обратно в сплайн.

**Результат:** pointer на вектор узла `spline.`

**Форма вызова [`ts_bspline_knots_ptr`](../math.lm2#L35652):**

```lm2
math\spline\tinyspline\ts_bspline_knots_ptr(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L922) · [tinyspline.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L938)


<a id="method-capi_e52f4f9af1a708ed"></a>
## `ts_bspline_len_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, длина которого считывается из array контрольных точек. |

```c
size_t TINYSPLINE_API ts_bspline_len_control_points ( const tsBSpline * spline )
```

Возвращает длину array контрольных точек `spline.`.

**Результат:** Длина array контрольных точек `spline.`.

**Форма вызова [`ts_bspline_len_control_points`](../math.lm2#L35678):**

```lm2
math\spline\tinyspline\ts_bspline_len_control_points(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L755) · [tinyspline.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L764)


<a id="method-capi_d30a210085c3ff5b"></a>
## `ts_bspline_load`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `path` | `c.lmx_base_tinyspline_readonly_char_dc91cf4635` | [in] Путь к файлу JSON, который необходимо загрузить. |
| `spline` | `@c.tsBSpline` | [out] Выходной сплайн. |
| `status` | `@c.tsStatus` | [ou] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_load`](../math.lm2#L35884):**

```lm2
math\spline\tinyspline\ts_bspline_load(input_path input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2597) · [tinyspline.h:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2629)


<a id="method-capi_1c956098b7f6f2cd"></a>
## `ts_bspline_morph`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `origin` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Исходный сплайн. |
| `target` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Целевой сплайн. |
| `t` | `c.tsReal` | [in] parameter времени. Если 0, `out`  становится `origin.` Если 1, `out`  становится |
| `epsilon` | `c.tsReal` | [in] Если `origin` и `target` должны быть выровнены, этот parameter передается ::ts_bspline_elevate_degree, чтобы проверить, являются ли две контрольные точки, `p1` и `p2`, "equal", то есть расстоянием между `p1` и `p2` меньше или равен `epsilon.`. Подходящим значением по умолчанию является::TS_POINT_EPSILON. |
| `out` | `@c.tsBSpline` | [out] Полученный сплайн. |
| `status` | `@c.tsStatus` | — |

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

**Форма вызова [`ts_bspline_morph`](../math.lm2#L35911):**

```lm2
math\spline\tinyspline\ts_bspline_morph(input_origin input_target input_t input_epsilon input_out input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2461) · [tinyspline.h:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2504)


<a id="method-capi_503dc6452e631239"></a>
## `ts_bspline_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@c.tsBSpline` | [in, out] Сплайн, данные которого перемещаются в `dest.`. |
| `dest` | `@c.tsBSpline` | [out] Сплайн, получающий данные `src.`. |

```c
void TINYSPLINE_API ts_bspline_move ( tsBSpline * src , tsBSpline * dest )
```

Переносит право собственности на данные `src` на `dest.`. После вызова этой function данные `src` указывают на NULL. Не освобождает данные \p dest. `src` и `dest` могут быть одним и тем же instance (в этом случае данные src остаются).

**Native result:** `void`.

**Форма вызова [`ts_bspline_move`](../math.lm2#L36981):**

```lm2
math\spline\tinyspline\ts_bspline_move(input_src input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1202) · [tinyspline.h:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1214)


<a id="method-capi_9764fc9f72f28155"></a>
## `ts_bspline_new`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_control_points` | `size_t` | [in] Количество точек управления `spline.` |
| `dimension` | `size_t` | [in] Размер контрольных точек `spline.` |
| `degree` | `size_t` | [in] Степень `spline.` |
| `type` | `c.tsBSplineType` | [in] Как настроить вектор узла `spline.` |
| `spline` | `@c.tsBSpline` | [out] Выходной сплайн. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_new`](../math.lm2#L36937):**

```lm2
math\spline\tinyspline\ts_bspline_new(input_num_control_points input_dimension input_degree input_type input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1098) · [tinyspline.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1126)


<a id="method-capi_24c2519de7526684"></a>
## `ts_bspline_new_with_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `num_control_points` | `size_t` | [in] Количество точек управления `spline.` |
| `dimension` | `size_t` | [in] Размер контрольных точек `spline.` |
| `degree` | `size_t` | [in] Степень `spline.` |
| `type` | `c.tsBSplineType` | [in] Как настроить вектор узла `spline.` |
| `spline` | `@c.tsBSpline` | [out] Выходной сплайн. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |
| `first` | `double` | [in] Первый компонент первой контрольной точки. |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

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

Источник: [tinyspline.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1133) · [tinyspline.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1170)


<a id="method-capi_7b197ea5261c1951"></a>
## `ts_bspline_num_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, количество контрольных точек которого считывается. |

```c
size_t TINYSPLINE_API ts_bspline_num_control_points ( const tsBSpline * spline )
```

Возвращает количество контрольных точек `spline.`.

**Результат:** Количество точек управления `spline.`

**Форма вызова [`ts_bspline_num_control_points`](../math.lm2#L35685):**

```lm2
math\spline\tinyspline\ts_bspline_num_control_points(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L766) · [tinyspline.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L775)


<a id="method-capi_0e7bd610b395c7f5"></a>
## `ts_bspline_num_knots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, количество узлов которого считывается. |

```c
size_t TINYSPLINE_API ts_bspline_num_knots ( const tsBSpline * spline )
```

Возвращает количество узлов `spline.`.

**Результат:** Количество узлов `spline.`

**Форма вызова [`ts_bspline_num_knots`](../math.lm2#L35692):**

```lm2
math\spline\tinyspline\ts_bspline_num_knots(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L899) · [tinyspline.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L908)


<a id="method-capi_69578d70d1f9f4d1"></a>
## `ts_bspline_order`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, порядок которого считывается. |

```c
size_t TINYSPLINE_API ts_bspline_order ( const tsBSpline * spline )
```

Возвращает порядок (градус + 1) `spline.`.

**Результат:** Заказ `spline.`

**Форма вызова [`ts_bspline_order`](../math.lm2#L35699):**

```lm2
math\spline\tinyspline\ts_bspline_order(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L731) · [tinyspline.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L740)


<a id="method-capi_c87a34de1164300d"></a>
## `ts_bspline_parse_json`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `json` | `c.lmx_base_tinyspline_readonly_char_dc91cf4635` | [in] string JSON, подлежащая анализу. |
| `spline` | `@c.tsBSpline` | [out] Выходной сплайн. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_parse_json`](../math.lm2#L35864):**

```lm2
math\spline\tinyspline\ts_bspline_parse_json(input_json input_spline input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2542) · [tinyspline.h:2572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2572)


<a id="method-capi_fac91a60d66a3c93"></a>
## `ts_bspline_sample`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для оценки. |
| `num` | `size_t` | [in] Количество узлов, которые необходимо сгенерировать. |
| `points` | `@@c.tsReal` | [out] Выходной parameter. |
| `actual_num` | `@size_t` | [out] Фактическое количество сгенерированных узлов. Отличается от `num` только в том случае, если |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_sample ( const tsBSpline * spline , size_t num , tsReal * * points , size_t * actual_num , tsStatus * status )
```

Генерирует последовательность различных узлов `num`, передает эту последовательность в ::ts_bspline_eval_all и сохраняет результирующие точки в `points.`. Последовательность узлов генерируется с использованием ::ts_bspline_uniform_knot_seq. Если \p num равен 0, в качестве резервного используется значение по умолчанию `100`.

В целях стабильности будущих изменений фактическое количество сгенерированных узлов (которое отличается от `num` только в том случае, если `num` равно 0) сохраняется в actual_num. Если `num` равен 1, оценивается точка, расположенная в минимуме области `spline`.

номер 0. Не должно быть NULL.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_sample`](../math.lm2#L36380):**

```lm2
math\spline\tinyspline\ts_bspline_sample(input_spline input_num input_points input_actual_num input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1783) · [tinyspline.h:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1811)


<a id="method-capi_204054b3e0e0b02f"></a>
## `ts_bspline_save`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, который необходимо сохранить. |
| `path` | `c.lmx_base_tinyspline_readonly_char_dc91cf4635` | [in] Путь к файлу JSON. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_save ( const tsBSpline * spline , const char * path , tsStatus * status )
```

Сохраняет `spline` как файл JSON ASCII .

**Результат:** TS_SUCCESS Об успехе.
TS_IO_ERROR Если при сохранении произошла ошибка `spline.`
TS_MALLOC
Если не удалось выделить memory.

**Форма вызова [`ts_bspline_save`](../math.lm2#L35977):**

```lm2
math\spline\tinyspline\ts_bspline_save(input_spline input_path input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2576) · [tinyspline.h:2593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2593)


<a id="method-capi_82a94117953eb0b9"></a>
## `ts_bspline_set_control_point_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@c.tsBSpline` | [out] Сплайн, контрольная точка которого установлена в `index.`. |
| `index` | `size_t` | [in] Нулевой index устанавливаемой контрольной точки. |
| `ctrlp` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Значение. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_set_control_point_at ( tsBSpline * spline , size_t index , const tsReal * ctrlp , tsStatus * status )
```

Устанавливает контрольную точку `spline` на `index.`. Создает глубокую копию ctrlp.

ctrlp имеет длину ::ts_bspline_dimension.

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если `index` находится вне диапазона.

предварительно:

**Форма вызова [`ts_bspline_set_control_point_at`](../math.lm2#L36795):**

```lm2
math\spline\tinyspline\ts_bspline_set_control_point_at(input_spline input_index input_ctrlp input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L874) · [tinyspline.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L894)


<a id="method-capi_6940683127885d1b"></a>
## `ts_bspline_set_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@c.tsBSpline` | [out] Сплайн, для которого заданы контрольные точки. |
| `ctrlp` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Значение. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_set_control_points ( tsBSpline * spline , const tsReal * ctrlp , tsStatus * status )
```

Устанавливает контрольные точки `spline.`. Создает глубокую копию `ctrlp.`.

ctrlp имеет длину ::ts_bspline_len_control_points.

**Результат:** TS_SUCCESS Об успехе.

предварительно:

**Форма вызова [`ts_bspline_set_control_points`](../math.lm2#L36761):**

```lm2
math\spline\tinyspline\ts_bspline_set_control_points(input_spline input_ctrlp input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L855) · [tinyspline.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L870)


<a id="method-capi_af9820033ee8c061"></a>
## `ts_bspline_set_knot_at`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@c.tsBSpline` | [in] Сплайн, узел которого установлен на `index.`. |
| `index` | `size_t` | [in] Нулевой index узла, который необходимо установить. |
| `knot` | `c.tsReal` | [in] Значение. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_set_knot_at ( tsBSpline * spline , size_t index , tsReal knot , tsStatus * status )
```

Устанавливает узел `spline` на `index.`.

узел кратностью больше порядка `spline.`

**Результат:** TS_SUCCESS Об успехе.
TS_INDEX_ERROR Если `index` находится вне диапазона.
TS_KNOTS_DECR Если установка узла `index` приводит к уменьшению вектора узла.
TS_MULTIPLICITY Если установка узла по адресу `index` приводит к получению вектора узла, содержащего

**Форма вызова [`ts_bspline_set_knot_at`](../math.lm2#L36815):**

```lm2
math\spline\tinyspline\ts_bspline_set_knot_at(input_spline input_index input_knot input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1039) · [tinyspline.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1061)


<a id="method-capi_8c03d25cc10c2567"></a>
## `ts_bspline_set_knots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@c.tsBSpline` | [out] Сплайн, узлы которого установлены. |
| `knots` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Значение. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_set_knots ( tsBSpline * spline , const tsReal * knots , tsStatus * status )
```

Устанавливает узлы `spline.`. Создает глубокую копию `knots.`.

узлы имеют длину ::ts_bspline_num_knots.

**Результат:** TS_SUCCESS Об успехе.
TS_KNOTS_DECR Если вектор узла уменьшается.
TS_MULTIPLICITY Если есть узел с кратностью > заказывайте

предварительно:

**Форма вызова [`ts_bspline_set_knots`](../math.lm2#L36777):**

```lm2
math\spline\tinyspline\ts_bspline_set_knots(input_spline input_knots input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L982) · [tinyspline.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1001)


<a id="method-capi_d76819be90614b1f"></a>
## `ts_bspline_set_knots_varargs`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `@c.tsBSpline` | [out] Сплайн, узлы которого установлены. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |
| `knot0` | `c.tsReal` | [in] Первый узел. |
| `knot1` | `double` | [in] второй узел. |
| `varargs` | `[]lmx` | — |

Переменная часть C-вызова передаётся одним аргументом-массивом `[]lmx`. [Привязка к C](../../types/README.ru.md#c-varargs).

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

Источник: [tinyspline.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1005) · [tinyspline.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1033)


<a id="method-capi_7a6f044689f7e607"></a>
## `ts_bspline_sof_control_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, размер array контрольных точек которого считывается. |

```c
size_t TINYSPLINE_API ts_bspline_sof_control_points ( const tsBSpline * spline )
```

Возвращает размер array контрольных точек `spline.`. Эта function может быть полезна при копировании контрольных точек с помощью `memcpy` или `memmove.`.

**Результат:** Размер array контрольных точек `spline.`.

**Форма вызова [`ts_bspline_sof_control_points`](../math.lm2#L35707):**

```lm2
math\spline\tinyspline\ts_bspline_sof_control_points(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L777) · [tinyspline.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L787)


<a id="method-capi_0c096a11049bf1f0"></a>
## `ts_bspline_sof_knots`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, размер array узлов которого считывается. |

```c
size_t TINYSPLINE_API ts_bspline_sof_knots ( const tsBSpline * spline )
```

Возвращает размер array узлов `spline.`. Эта function может быть полезна при копировании узлов с использованием `memcpy` или `memmove.`.

**Результат:** TS_SUCCESS Размер узла array `spline.`

**Форма вызова [`ts_bspline_sof_knots`](../math.lm2#L35715):**

```lm2
math\spline\tinyspline\ts_bspline_sof_knots(input_spline)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L910) · [tinyspline.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L920)


<a id="method-capi_01f096ef287d5061"></a>
## `ts_bspline_split`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, который нужно разделить. |
| `knot` | `c.tsReal` | [in] Точка разделения (узел). |
| `split` | `@c.tsBSpline` | [out] Разъемный сплайн. |
| `k` | `@size_t` | [out] Сохраняет последний index `knot` в `split.`. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_split ( const tsBSpline * spline , tsReal knot , tsBSpline * split , size_t * k , tsStatus * status )
```

Разбивает `spline` на `knot.`. То есть `knot` вставляется в `spline` \c n раз так, что кратность `knot` равна порядку сплайна. Если `spline` != `split`, внутреннее состояние `spline` не изменяется, то есть `split` является новым, независимым instance ::tsBSpline.

**Результат:** TS_SUCCESS Об успехе.
TS_U_UNDEFINED Если `spline` не определен в `knot.`
TS_MALLOC
Если выделение memory не удалось.

**Форма вызова [`ts_bspline_split`](../math.lm2#L36149):**

```lm2
math\spline\tinyspline\ts_bspline_split(input_spline input_knot input_split input_k input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2270) · [tinyspline.h:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2294)


<a id="method-capi_cba29c1ba89ed05a"></a>
## `ts_bspline_sub_spline`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для запроса. |
| `knot0` | `c.tsReal` | [in] Нижняя граница области запрашиваемого субсплайна, если `knot0` меньше `knot1.` Верхняя граница в противном случае. |
| `knot1` | `c.tsReal` | [in] Верхняя граница области запрашиваемого субсплайна, если `knot1` больше, чем `knot0.`. Нижняя граница в противном случае. |
| `sub` | `@c.tsBSpline` | [out] Запрошенный субсплайн. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_sub_spline`](../math.lm2#L36087):**

```lm2
math\spline\tinyspline\ts_bspline_sub_spline(input_spline input_knot0 input_knot1 input_sub input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2043) · [tinyspline.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2072)


<a id="method-capi_7f3c3fef0d0b83dd"></a>
## `ts_bspline_tension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Шлица, которую необходимо выпрямить. |
| `beta` | `c.tsReal` | [in] Коэффициент выпрямления. Значение привязано к домену [0, 1]. |
| `out` | `@c.tsBSpline` | [out] Выпрямленный шлиц. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_bspline_tension`](../math.lm2#L36107):**

```lm2
math\spline\tinyspline\ts_bspline_tension(input_spline input_beta input_out input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2300) · [tinyspline.h:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2363)


<a id="method-capi_916c92613fb4dca3"></a>
## `ts_bspline_to_beziers`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн, который необходимо разложить. |
| `beziers` | `@c.tsBSpline` | [out] Разложение Безье `spline.` |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_to_beziers ( const tsBSpline * spline , tsBSpline * beziers , tsStatus * status )
```

Разлагает `spline` на последовательность кривых Безье, разделяя ее на каждом внутреннем узле. Если `spline` != `beziers`, внутреннее состояние сплайна \p не изменяется, то есть `beziers` является новым, независимым instance ::tsBSpline.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_to_beziers`](../math.lm2#L36212):**

```lm2
math\spline\tinyspline\ts_bspline_to_beziers(input_spline input_beziers input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2368) · [tinyspline.h:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2386)


<a id="method-capi_b989097404b3469d"></a>
## `ts_bspline_to_json`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для сериализации. |
| `json` | `@@char` | [out] Сериализованная string JSON. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_bspline_to_json ( const tsBSpline * spline , char * * json , tsStatus * status )
```

Сериализует `spline` в string JSON с нулевым завершением и сохраняет результат в `json.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_bspline_to_json`](../math.lm2#L36290):**

```lm2
math\spline\tinyspline\ts_bspline_to_json(input_spline input_json input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2522) · [tinyspline.h:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2538)


<a id="method-capi_7da49a458f204949"></a>
## `ts_bspline_uniform_knot_seq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `spline` | `c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578` | [in] Сплайн для запроса. |
| `num` | `size_t` | [in] Количество узлов в `knots.` |
| `knots` | `@c.tsReal` | [out] Сохраняет сгенерированную последовательность узлов. |

```c
void TINYSPLINE_API ts_bspline_uniform_knot_seq ( const tsBSpline * spline , size_t num , tsReal * knots )
```

Генерирует последовательность узлов `num` с равномерным распределением. `Uniform` означает, что последовательные узлы в `knots` имеют одинаковое расстояние.

**Native result:** `void`.

**Форма вызова [`ts_bspline_uniform_knot_seq`](../math.lm2#L36395):**

```lm2
math\spline\tinyspline\ts_bspline_uniform_knot_seq(input_spline input_num input_knots)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2078) · [tinyspline.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2090)


<a id="method-capi_ff2f536d6bf71f54"></a>
## `ts_chord_lengths_equidistant_knot_seq`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `knots` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Узлы, которые были переданы в ::ts_bspline_chord_lengths. |
| `lengths` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Суммарная длина хорд, вычисленная ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Количество значений в `knots` и `lengths.` |
| `num_knot_seq` | `size_t` | [in] Количество узлов в `knot_seq.` |
| `knot_seq` | `@c.tsReal` | [out] Сохраняет сгенерированную последовательность узлов. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_chord_lengths_equidistant_knot_seq ( const tsReal * knots , const tsReal * lengths , size_t num , size_t num_knot_seq , tsReal * knot_seq , tsStatus * status )
```

Генерирует последовательность узлов `num_knot_seq` с равноотстоящим распределением. Эквидистантность означает, что точки, рассчитанные по последовательным узлам в \p knot_seq, имеют одинаковое расстояние вдоль сплайна. Это также известно как «репараметризация по длине дуги».

длины монотонно возрастает и содержит только неотрицательные значения (расстояния не могут быть отрицательными).

**Результат:** TS_SUCCESS Об успехе.
TS_NO_RESULT Если `num` — `0.`

предварительно:

**Форма вызова [`ts_chord_lengths_equidistant_knot_seq`](../math.lm2#L36543):**

```lm2
math\spline\tinyspline\ts_chord_lengths_equidistant_knot_seq(input_knots input_lengths input_num input_num_knot_seq input_knot_seq input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:3016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3016) · [tinyspline.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3043)


<a id="method-capi_41cfd8d301e8c6d3"></a>
## `ts_chord_lengths_length_to_knot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `knots` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Узлы, которые были переданы в ::ts_bspline_chord_lengths. |
| `lengths` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Суммарная длина хорд, вычисленная ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Количество значений в `knots` и `lengths.` |
| `len` | `c.tsReal` | [in] Длина для сопоставления. Прижат к домену `lengths.` |
| `knot` | `@c.tsReal` | [out] Узел такой, что <tt>ts_bspline_eval(..., knot ...)</tt> дает точку, длина которой относительно <tt>knots[0]</tt>,  близка к \p len. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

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

**Форма вызова [`ts_chord_lengths_length_to_knot`](../math.lm2#L36618):**

```lm2
math\spline\tinyspline\ts_chord_lengths_length_to_knot(input_knots input_lengths input_num input_len input_knot input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2935) · [tinyspline.h:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2972)


<a id="method-capi_afc6e9ad862f41c0"></a>
## `ts_chord_lengths_t_to_knot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `knots` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Узлы, которые были переданы в ::ts_bspline_chord_lengths. |
| `lengths` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Суммарная длина хорд, вычисленная ::ts_bspline_chord_lengths. |
| `num` | `size_t` | [in] Количество значений в `knots` и `lengths.` |
| `t` | `c.tsReal` | [in] parameter длины хорды (относительная доля общей длины). Прижат к домену [0, 1]. |
| `knot` | `@c.tsReal` | [out] Узел такой, что <tt>ts_bspline_eval(..., knot ...)</tt> дает точку, длина которой относительно <tt>knots[0]</tt>, близка к <tt>t * lengths[num-1]<tt> |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_chord_lengths_t_to_knot ( const tsReal * knots , const tsReal * lengths , size_t num , tsReal t , tsReal * knot , tsStatus * status )
```

То же, что ::ts_chord_lengths_length_to_knot, за исключением того, что эта function принимает parameter длины хорды `t` с доменом [0, 1] (clamped), который указывает подлежащую оценке относительную долю общей длины (<tt>lengths[num-1]</tt>).

длины монотонно возрастает и содержит только неотрицательные значения (расстояния не могут быть отрицательными).

**Результат:** TS_SUCCESS Об успехе.
TS_NO_RESULT Если `num` — `0.`

предварительно:

**Форма вызова [`ts_chord_lengths_t_to_knot`](../math.lm2#L36643):**

```lm2
math\spline\tinyspline\ts_chord_lengths_t_to_knot(input_knots input_lengths input_num input_t input_knot input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2979) · [tinyspline.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3009)


<a id="method-capi_0226c6eb97a130a3"></a>
## `ts_deboornet_copy`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть для глубокого копирования. |
| `dest` | `@c.tsDeBoorNet` | [out] Выходная сеть. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_deboornet_copy ( const tsDeBoorNet * src , tsDeBoorNet * dest , tsStatus * status )
```

Создает глубокую копию `src` и сохраняет скопированные данные в `dest.` `src` , причем `dest` может быть одним и тем же instance.

Примечание. В отличие от `memcpy` и `memmove`, первый parameter является источником, а второй parameter — местом назначения.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_deboornet_copy`](../math.lm2#L36451):**

```lm2
math\spline\tinyspline\ts_deboornet_copy(input_src input_dest input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1543) · [tinyspline.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1562)


<a id="method-capi_4c3418ee73e68b5b"></a>
## `ts_deboornet_dimension`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, размер которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_dimension ( const tsDeBoorNet * net )
```

Возвращает размерность `net`, то есть количество составляющих его точек (::ts_deboornet_points) и результата (::ts_deboornet_result). Одномерные сети возможны, хотя их польза может быть сомнительной.

**Результат:** Размерность `net` (>= 1).

**Форма вызова [`ts_deboornet_dimension`](../math.lm2#L35763):**

```lm2
math\spline\tinyspline\ts_deboornet_dimension(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1356) · [tinyspline.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1368)


<a id="method-capi_c122e749cb3877d8"></a>
## `ts_deboornet_free`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `@c.tsDeBoorNet` | [out] Сеть, которая будет выпущена. |

```c
void TINYSPLINE_API ts_deboornet_free ( tsDeBoorNet * net )
```

Освобождает данные `net.`. После вызова этой function данные `net` указывают на NULL.

**Native result:** `void`.

**Форма вызова [`ts_deboornet_free`](../math.lm2#L36991):**

```lm2
math\spline\tinyspline\ts_deboornet_free(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1581) · [tinyspline.h:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1589)


<a id="method-capi_89c6be87f7acbfb0"></a>
## `ts_deboornet_index`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, index которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_index ( const tsDeBoorNet * net )
```

Возвращает index узла `net.`.

**Результат:** index [u_k, u_k+1) , где `u` является узлом `net.`.

**Форма вызова [`ts_deboornet_index`](../math.lm2#L35770):**

```lm2
math\spline\tinyspline\ts_deboornet_index(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1321) · [tinyspline.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1330)


<a id="method-capi_b573617556259361"></a>
## `ts_deboornet_init`

### Аргументы

Без аргументов.

```c
tsDeBoorNet TINYSPLINE_API ts_deboornet_init ( void )
```

Создает новую сеть, данные которой указывают на NULL.

**Результат:** Новая сеть, данные которой указывают на NULL.

**Форма вызова [`ts_deboornet_init`](../math.lm2#L36958):**

```lm2
math\spline\tinyspline\ts_deboornet_init()
```

У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

Источник: [tinyspline.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1534) · [tinyspline.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1541)


<a id="method-capi_c8ff36c353804dc7"></a>
## `ts_deboornet_knot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, узел которой считывается. |

```c
tsReal TINYSPLINE_API ts_deboornet_knot ( const tsDeBoorNet * net )
```

Возвращает узел (иногда также называемый `u` или `t`) `net.`.

**Результат:** Узел `net.`

**Форма вызова [`ts_deboornet_knot`](../math.lm2#L35751):**

```lm2
math\spline\tinyspline\ts_deboornet_knot(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1310) · [tinyspline.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1319)


<a id="method-capi_bd316808e8f29b56"></a>
## `ts_deboornet_len_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Цепь, длина array точек которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_len_points ( const tsDeBoorNet * net )
```

Возвращает длину array точек `net.`.

**Результат:** Длина array точек `net.`

**Форма вызова [`ts_deboornet_len_points`](../math.lm2#L35777):**

```lm2
math\spline\tinyspline\ts_deboornet_len_points(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1370) · [tinyspline.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1379)


<a id="method-capi_82f91564951781e9"></a>
## `ts_deboornet_len_result`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, длина результирующего array которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_len_result ( const tsDeBoorNet * net )
```

Возвращает длину результирующего array `net.`.

**Результат:** Длина результирующего array `net.`

**Форма вызова [`ts_deboornet_len_result`](../math.lm2#L35784):**

```lm2
math\spline\tinyspline\ts_deboornet_len_result(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1440) · [tinyspline.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1449)


<a id="method-capi_b9943cd4b522823b"></a>
## `ts_deboornet_move`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `src` | `@c.tsDeBoorNet` | [out] Сеть, данные которой перемещены в `dest.`. |
| `dest` | `@c.tsDeBoorNet` | [out] Сеть, получающая данные `src.`. |

```c
void TINYSPLINE_API ts_deboornet_move ( tsDeBoorNet * src , tsDeBoorNet * dest )
```

Переносит право собственности на данные `src` на `dest.`. После вызова этой function данные `src` указывают на NULL. Не освобождает данные \p dest. `src` и `dest` могут быть одним и тем же instance (в этом случае данные src остаются).

**Native result:** `void`.

**Форма вызова [`ts_deboornet_move`](../math.lm2#L37004):**

```lm2
math\spline\tinyspline\ts_deboornet_move(input_src input_dest)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1566) · [tinyspline.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1578)


<a id="method-capi_327a15fa40419f0a"></a>
## `ts_deboornet_multiplicity`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, кратность которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_multiplicity ( const tsDeBoorNet * net )
```

Возвращает кратность узла `net.`.

**Результат:** Кратность узла `net.`

**Форма вызова [`ts_deboornet_multiplicity`](../math.lm2#L35791):**

```lm2
math\spline\tinyspline\ts_deboornet_multiplicity(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1332) · [tinyspline.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1341)


<a id="method-capi_9dea3e64d3857fc3"></a>
## `ts_deboornet_num_insertions`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, количество вставок узла которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_num_insertions ( const tsDeBoorNet * net )
```

Возвращает количество вставок, необходимых для оценки узла сети.

**Результат:** Число вставок, необходимых для оценки узла сети \p.

**Форма вызова [`ts_deboornet_num_insertions`](../math.lm2#L35798):**

```lm2
math\spline\tinyspline\ts_deboornet_num_insertions(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1343) · [tinyspline.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1354)


<a id="method-capi_af70ee10e6bb6d9a"></a>
## `ts_deboornet_num_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, количество точек которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_num_points ( const tsDeBoorNet * net )
```

Возвращает количество баллов `net.`.

**Результат:** Количество баллов `net.`

**Форма вызова [`ts_deboornet_num_points`](../math.lm2#L35805):**

```lm2
math\spline\tinyspline\ts_deboornet_num_points(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1381) · [tinyspline.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1390)


<a id="method-capi_ae9eb1c9b5d8f34f"></a>
## `ts_deboornet_num_result`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, количество точек в array результатов которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_num_result ( const tsDeBoorNet * net )
```

Возвращает количество точек в array результатов `net` (1 <= num_result <= 2)..

**Результат:** Количество точек в array результатов `net.`

**Форма вызова [`ts_deboornet_num_result`](../math.lm2#L35812):**

```lm2
math\spline\tinyspline\ts_deboornet_num_result(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1451) · [tinyspline.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1461)


<a id="method-capi_21321713ff2d87ff"></a>
## `ts_deboornet_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, точки которой считываются. |
| `points` | `@@c.tsReal` | [out] Выходной array. `Note`: Клиент несет ответственность за освобождение выделенной memory после использования. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_deboornet_points ( const tsDeBoorNet * net , tsReal * * points , tsStatus * status )
```

Возвращает глубокую копию точек `net.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_deboornet_points`](../math.lm2#L36468):**

```lm2
math\spline\tinyspline\ts_deboornet_points(input_net input_points input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1420) · [tinyspline.h:1436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1436)


<a id="method-capi_4ca3b621019c8fb2"></a>
## `ts_deboornet_points_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, pointer которой возвращается на array точек. |

```c
const tsReal TINYSPLINE_API * ts_deboornet_points_ptr ( const tsDeBoorNet * net )
```

Возвращает pointer на array точек `net.`. Обратите внимание, что type возвращаемого значения этой function — `const` не просто так. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно следит за согласованностью внутреннего состояния `net.`. Чтобы получить копию точек `net`, используйте ::ts_deboornet_points.

**Результат:** pointer на array точек `net.`

**Форма вызова [`ts_deboornet_points_ptr`](../math.lm2#L35730):**

```lm2
math\spline\tinyspline\ts_deboornet_points_ptr(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1404) · [tinyspline.h:1418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1418)


<a id="method-capi_12a3d0efd1a73671"></a>
## `ts_deboornet_result`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, результат которой считывается. |
| `result` | `@@c.tsReal` | [out] Выходной array. `Note`: Клиент несет ответственность за освобождение выделенной memory после использования. |
| `status` | `@c.tsStatus` | [out] Статус этой function. Может быть NULL. |

```c
tsError TINYSPLINE_API ts_deboornet_result ( const tsDeBoorNet * net , tsReal * * result , tsStatus * status )
```

Возвращает глубокую копию результата `net.`.

**Результат:** TS_SUCCESS Об успехе.
TS_MALLOC Если выделение memory не удалось.

**Форма вызова [`ts_deboornet_result`](../math.lm2#L36484):**

```lm2
math\spline\tinyspline\ts_deboornet_result(input_net input_result input_status)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1491) · [tinyspline.h:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1507)


<a id="method-capi_ee9a252266b30df6"></a>
## `ts_deboornet_result_ptr`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, pointer которой на array результатов возвращается. |

```c
const tsReal TINYSPLINE_API * ts_deboornet_result_ptr ( const tsDeBoorNet * net )
```

Возвращает pointer на array результатов `net.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно следит за согласованностью внутреннего состояния `net.`. Чтобы получить копию результата `net`, используйте ::ts_deboornet_result.

**Результат:** pointer на array результатов `net.`

**Форма вызова [`ts_deboornet_result_ptr`](../math.lm2#L35740):**

```lm2
math\spline\tinyspline\ts_deboornet_result_ptr(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1475) · [tinyspline.h:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1489)


<a id="method-capi_1fd79a9387494c7a"></a>
## `ts_deboornet_sof_points`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, размер array точек которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_sof_points ( const tsDeBoorNet * net )
```

Возвращает размер array точек `net.`. Эта function может быть полезна при копировании точек с использованием `memcpy` или `memmove.`.

**Результат:** Размер array точек `net.`

**Форма вызова [`ts_deboornet_sof_points`](../math.lm2#L35820):**

```lm2
math\spline\tinyspline\ts_deboornet_sof_points(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1392) · [tinyspline.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1402)


<a id="method-capi_5b523ea906c4d164"></a>
## `ts_deboornet_sof_result`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `net` | `c.lmx_base_tinyspline_readonly_tsDeBoorNet_bdac05d53a` | [in] Сеть, размер результирующего array которой считывается. |

```c
size_t TINYSPLINE_API ts_deboornet_sof_result ( const tsDeBoorNet * net )
```

Возвращает размер результирующего array `net.`. Эта function может быть полезна при копировании результатов с использованием `memcpy` или `memmove.`.

**Результат:** TS_SUCCESS Размер результирующего array `net.`.

**Форма вызова [`ts_deboornet_sof_result`](../math.lm2#L35828):**

```lm2
math\spline\tinyspline\ts_deboornet_sof_result(input_net)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1463) · [tinyspline.h:1473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1473)


<a id="method-capi_11cf973f7a63348a"></a>
## `ts_distance`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Первый пункт. |
| `y` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Второй пункт. |
| `dim` | `size_t` | [in] Размерность `x` и `y.` |

```c
tsReal TINYSPLINE_API ts_distance ( const tsReal * x , const tsReal * y , size_t dim )
```

Возвращает евклидово расстояние между точками `x` и `y.`.

**Результат:** Евклидово расстояние точек `x` и `y.`

**Форма вызова [`ts_distance`](../math.lm2#L36559):**

```lm2
math\spline\tinyspline\ts_distance(input_x input_y input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3090) · [tinyspline.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3103)


<a id="method-capi_469ec2746db6e862"></a>
## `ts_knots_equal`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.tsReal` | [in] Первый узел. |
| `y` | `c.tsReal` | [in] Второй узел. |

```c
int TINYSPLINE_API ts_knots_equal ( tsReal x , tsReal y )
```

Возвращает информацию о том, равны ли узлы `x` и `y` относительно эпсилон-среды ::TS_KNOT_EPSILON (т. е. их расстояние равно <u>less</u>, чем ::TS_KNOT_EPSILON).

**Результат:** 1 Если `x` и `y` равны.
0 Если `x` и `y` не равны.

**Форма вызова [`ts_knots_equal`](../math.lm2#L35843):**

```lm2
math\spline\tinyspline\ts_knots_equal(input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3057) · [tinyspline.h:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3072)


<a id="method-capi_923e11b4323d2be7"></a>
## `ts_vec2_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@c.tsReal` | [out] Целевой вектор. |
| `x` | `c.tsReal` | [in] Значение x. |
| `y` | `c.tsReal` | [in] Значение y. |

```c
void TINYSPLINE_API ts_vec2_init ( tsReal * out , tsReal x , tsReal y )
```

Инициализирует вектор `out` с помощью `x` и `y.`.

out имеет размерность `2.`

**Native result:** `void`.

предварительно:

**Форма вызова [`ts_vec2_init`](../math.lm2#L36865):**

```lm2
math\spline\tinyspline\ts_vec2_init(input_out input_x input_y)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2646) · [tinyspline.h:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2659)


<a id="method-capi_71da2152710458bf"></a>
## `ts_vec2_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@c.tsReal` | [out] Целевой вектор. |
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Вектор для чтения значений. |
| `dim` | `size_t` | [in] Размерность `x.` |

```c
void TINYSPLINE_API ts_vec2_set ( tsReal * out , const tsReal * x , size_t dim )
```

Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `2`). Если `dim` меньше \c 2, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `2`) игнорируются.

out имеет размерность `2.`

**Native result:** `void`.

предварительно:

**Форма вызова [`ts_vec2_set`](../math.lm2#L36831):**

```lm2
math\spline\tinyspline\ts_vec2_set(input_out input_x input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2706) · [tinyspline.h:2722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2722)


<a id="method-capi_8519118d6296158d"></a>
## `ts_vec3_cross`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Первый вектор. |
| `y` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Второй вектор. |
| `out` | `@c.tsReal` | [out] Вектор результата. Может быть таким же, как `x` или `y`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec3_cross ( const tsReal * x , const tsReal * y , tsReal * out )
```

Вычисляет векторное произведение (также известное как векторное произведение или произведение направленной площади) векторов `x` и `y.`.

**Native result:** `void`.

до: `x` и `y` имеют размерность `3.`.

**Форма вызова [`ts_vec3_cross`](../math.lm2#L36498):**

```lm2
math\spline\tinyspline\ts_vec3_cross(input_x input_y input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2854) · [tinyspline.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2868)


<a id="method-capi_f378123879926c64"></a>
## `ts_vec3_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@c.tsReal` | [out] Целевой вектор. |
| `x` | `c.tsReal` | [in] Значение x. |
| `y` | `c.tsReal` | [in] Значение y. |
| `z` | `c.tsReal` | [in] Значение z. |

```c
void TINYSPLINE_API ts_vec3_init ( tsReal * out , tsReal x , tsReal y , tsReal z )
```

Инициализирует вектор `out` с помощью `x`, `y`,  и `z.`.

out имеет размерность `3.`

**Native result:** `void`.

предварительно:

**Форма вызова [`ts_vec3_init`](../math.lm2#L36881):**

```lm2
math\spline\tinyspline\ts_vec3_init(input_out input_x input_y input_z)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2663) · [tinyspline.h:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2678)


<a id="method-capi_8a20ae5ad8133ebe"></a>
## `ts_vec3_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@c.tsReal` | [out] Целевой вектор. |
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Вектор для чтения значений. |
| `dim` | `size_t` | [in] Размерность `x.` |

```c
void TINYSPLINE_API ts_vec3_set ( tsReal * out , const tsReal * x , size_t dim )
```

Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `3`). Если `dim` меньше \c 3, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `3`) игнорируются.

out имеет размерность `3.`

**Native result:** `void`.

предварительно:

**Форма вызова [`ts_vec3_set`](../math.lm2#L36841):**

```lm2
math\spline\tinyspline\ts_vec3_set(input_out input_x input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2726) · [tinyspline.h:2742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2742)


<a id="method-capi_dbe6ab8567f68cdb"></a>
## `ts_vec4_init`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@c.tsReal` | [out] Целевой вектор. |
| `x` | `c.tsReal` | [in] Значение x. |
| `y` | `c.tsReal` | [in] Значение y. |
| `z` | `c.tsReal` | [in] Значение z. |
| `w` | `c.tsReal` | [in] Значение w. |

```c
void TINYSPLINE_API ts_vec4_init ( tsReal * out , tsReal x , tsReal y , tsReal z , tsReal w )
```

Инициализирует вектор `out` с помощью `x`, `y`, `z`,  и `w.`.

out имеет размерность `4.`

**Native result:** `void`.

предварительно:

**Форма вызова [`ts_vec4_init`](../math.lm2#L36899):**

```lm2
math\spline\tinyspline\ts_vec4_init(input_out input_x input_y input_z input_w)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2683) · [tinyspline.h:2700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2700)


<a id="method-capi_5b2487291c05da22"></a>
## `ts_vec4_set`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `out` | `@c.tsReal` | [out] Целевой вектор. |
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Вектор для чтения значений. |
| `dim` | `size_t` | [in] Размерность `x.` |

```c
void TINYSPLINE_API ts_vec4_set ( tsReal * out , const tsReal * x , size_t dim )
```

Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `4`). Если `dim` меньше \c 4, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `4`) игнорируются.

out имеет размерность `4.`

**Native result:** `void`.

предварительно:

**Форма вызова [`ts_vec4_set`](../math.lm2#L36851):**

```lm2
math\spline\tinyspline\ts_vec4_set(input_out input_x input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2746) · [tinyspline.h:2762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2762)


<a id="method-capi_b3777778aa982c37"></a>
## `ts_vec_add`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Первый вектор. |
| `y` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Второй вектор. |
| `dim` | `size_t` | [in] Размерность `x`, `y`,  и `out.` |
| `out` | `@c.tsReal` | [out] Вектор результата. Может быть таким же, как `x` или `y`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec_add ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )
```

Добавляет вектор `y` к вектору `x` и сохраняет результат в векторе `out.`.

**Native result:** `void`.

**Форма вызова [`ts_vec_add`](../math.lm2#L36584):**

```lm2
math\spline\tinyspline\ts_vec_add(input_x input_y input_dim input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2766) · [tinyspline.h:2780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2780)


<a id="method-capi_2cf94013f85c7b9c"></a>
## `ts_vec_angle`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Первый вектор. |
| `y` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Второй вектор. |
| `buf` | `@c.tsReal` | [out] buffer, в котором хранятся нормализованные векторы `x` и \y. Если |
| `dim` | `size_t` | [in] Размерность `x` и `y.` |

```c
tsReal TINYSPLINE_API ts_vec_angle ( const tsReal * x , const tsReal * y , tsReal * buf , size_t dim )
```

Вычисляет угол в градусах между векторами `x` и `y.` Угол возвращается без знака: выбирается меньший из двух возможных углов. parameter `buf`, который допускает NULL, задаёт buffer на случай, если `x`, y или оба вектора не нормализованы. Если `buf` равен `NULL`, предполагается, что x и `y` уже нормализованы. Если `buf` не равен `NULL`, он должен указывать на storage размером вдвое больше `dim`; туда записываются нормализованные векторы `x` и `y`.

buf имеет либо `NULL`, либо длину <tt>2 * dim</tt>.
NULL, . Ожидается, что `x` и `y` уже нормализованы.

**Результат:** Угол между `x` и \y с <tt>0.0 <= angle <= 180.0</tt>.

предварительно:

**Форма вызова [`ts_vec_angle`](../math.lm2#L36519):**

```lm2
math\spline\tinyspline\ts_vec_angle(input_x input_y input_buf input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2825) · [tinyspline.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2849)


<a id="method-capi_ad6807bb3254aaed"></a>
## `ts_vec_dot`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Первый вектор. |
| `y` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Второй вектор. |
| `dim` | `size_t` | [in] Размерность `x` и `y.` |

```c
tsReal TINYSPLINE_API ts_vec_dot ( const tsReal * x , const tsReal * y , size_t dim )
```

Вычисляет скалярное произведение (также известное как скалярное произведение) векторов `x` и `y.`.

0, если `dim` равен `0.`

**Результат:** Скалярное произведение `x` и \y.

сообщение:

**Форма вызова [`ts_vec_dot`](../math.lm2#L36568):**

```lm2
math\spline\tinyspline\ts_vec_dot(input_x input_y input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2805) · [tinyspline.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2821)


<a id="method-capi_f9d257dbf8abb87c"></a>
## `ts_vec_mag`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Вектор. |
| `dim` | `size_t` | [in] Размерность `x.` |

```c
tsReal TINYSPLINE_API ts_vec_mag ( const tsReal * x , size_t dim )
```

Определяет длину вектора `x.`.

0, если `dim` равен `0.`

**Native result:** `tsReal`.

сообщение:

**Форма вызова [`ts_vec_mag`](../math.lm2#L36656):**

```lm2
math\spline\tinyspline\ts_vec_mag(input_x input_dim)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2891) · [tinyspline.h:2902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2902)


<a id="method-capi_4cf8935b54fa8dfb"></a>
## `ts_vec_mul`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Вектор. |
| `dim` | `size_t` | [in] Размерность `x.` |
| `val` | `c.tsReal` | [in] Скалярное значение. |
| `out` | `@c.tsReal` | [out] Вектор результата. Может быть таким же, как `x`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec_mul ( const tsReal * x , size_t dim , tsReal val , tsReal * out )
```

Умножает вектор `x` на скаляр `val` и сохраняет результат в векторе \p out.

**Native result:** `void`.

**Форма вызова [`ts_vec_mul`](../math.lm2#L36672):**

```lm2
math\spline\tinyspline\ts_vec_mul(input_x input_dim input_val input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2905) · [tinyspline.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2920)


<a id="method-capi_36c6b931971c960a"></a>
## `ts_vec_norm`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Вектор. |
| `dim` | `size_t` | [in] Размерность `x.` |
| `out` | `@c.tsReal` | [out] Вектор результата. Может быть таким же, как `x`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec_norm ( const tsReal * x , size_t dim , tsReal * out )
```

Нормализует вектор `x.`

0, если длина `x` (см. ::ts_vec_mag) меньше ::TS_LENGTH_ZERO.

**Native result:** `void`.

сообщение:

**Форма вызова [`ts_vec_norm`](../math.lm2#L36686):**

```lm2
math\spline\tinyspline\ts_vec_norm(input_x input_dim input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2872) · [tinyspline.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2887)


<a id="method-capi_17a52aac4cc7c273"></a>
## `ts_vec_sub`

### Аргументы

| Имя | Тип LMX | Назначение |
|---|---|---|
| `x` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Первый вектор. |
| `y` | `c.lmx_base_tinyspline_readonly_tsReal_8648134a41` | [in] Второй вектор. |
| `dim` | `size_t` | [in] Размерность `x`, `y`,  и `out.` |
| `out` | `@c.tsReal` | [out] Вектор результата. Может быть таким же, как `x` или `y`, т. е. результат можно сохранить на месте. |

```c
void TINYSPLINE_API ts_vec_sub ( const tsReal * x , const tsReal * y , size_t dim , tsReal * out )
```

Вычитает вектор `y` из вектора `x` и сохраняет результат в векторе \p out.

**Native result:** `void`.

**Форма вызова [`ts_vec_sub`](../math.lm2#L36593):**

```lm2
math\spline\tinyspline\ts_vec_sub(input_x input_y input_dim input_out)
```

Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

Источник: [tinyspline.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2785) · [tinyspline.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2800)
