# Сплайны

Сплайны — библиотека TinySpline.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\spline`.

Сплайн задаётся степенью, размерностью, узлами и контрольными точками. Сначала создайте или интерполируйте сплайн, затем вычисляйте значения и производные; объект результата вычисления освобождается отдельно от самого сплайна.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySpline | [Справка](../../docs/core_catalog/bindings/base_tinyspline.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L50925) | Построение и вычисление B-сплайнов, операции с узлами и контрольными точками. |

## Содержание

- [Вычисление сплайна](#purpose-evaluation)
- [Производные](#purpose-derivatives)
- [Узлы и контрольные точки](#purpose-knots)
- [Построение и параметры сплайна](#purpose-construction)

<a id="purpose-evaluation"></a>
## Вычисление сплайна

Значение вычисляется для параметра внутри области сплайна. Одна точка, набор параметров и выборка по длине дуги решают разные задачи получения результата.

| Аргументы | Назначение и использование |
| --- | --- |
| `spline` | Сплайн с сохранёнными контрольными точками, узлами, степенью и размерностью. |
| `knot`, `knots`, `num` | Параметр вычисления либо массив из num параметров в допустимом диапазоне узлов. |
| `net`, `points`, `actual_num` | Результат De Boor либо массив вычисленных точек и фактическое число точек. |
| `index`, `value`, `epsilon`, `persnickety`, `ascending`, `max_iter` | Координата и целевое значение поиска, допуск, направление монотонности и условия остановки поиска. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math\spline\ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L52811) — Попытаться найти точку `P` на сплайне.
- [`math\spline\ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L52824) — Вычислить сплайн в узле `knot` и сохранить результат `tsDeBoorNet` в `net`.
- [`math\spline\ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L52825)
- [`math\spline\ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L52832)
- [`math\spline\ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L52845) — Создать `num` различных узлов, передать их в `ts_bspline_eval_all` и сохранить полученные точки в `points`.

<a id="purpose-derivatives"></a>
## Производные

| Аргументы | Назначение и использование |
| --- | --- |
| `spline`, `n` | Исходный сплайн и порядок производной. |
| `epsilon` | Допуск при проверке совпадающих точек/узлов. |
| `deriv`, `status` | Выходной сплайн производной и подробный статус. |

- [`math\spline\ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L52819)

<a id="purpose-knots"></a>
## Узлы и контрольные точки

Узлы делят область параметра на участки, а контрольные точки определяют форму кривой. Вставка узла и изменение контрольной точки — разные операции над представлением сплайна.


<a id="family-spline"></a>
### Операции над сплайном

| Аргументы | Назначение и использование |
| --- | --- |
| `spline` | Сплайн для чтения/изменения, источник/назначение копирования либо два объединяемых сплайна. |
| `ctrlp`, `num_control_points`, `dimension` | Контрольные/интерполируемые точки и их число; каждая точка содержит `dimension` координат. |
| `knots`, `knot`, `knot0`, `knot1`, `index`, `num`, `degree`, `type` | Узлы и индексы, число вставок, степень и тип размещения узлов. |
| `result`, `split`, `beziers` | Место для нового сплайна/результата выбранного преобразования. |
| `status` | Файл/JSON-представление и подробный статус операции. |

- [`math\spline\ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L52849) — Задать узел сплайна по индексу.
- [`math\spline\ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L52847) — Задать контрольную точку сплайна по индексу.
- [`math\spline\ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L52814)
- [`math\spline\ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L52815)
- [`math\spline\ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L52816)
- [`math\spline\ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L52823) — Упрощённый вызов `ts_chord_lengths_equidistant_knot_seq`.
- [`math\spline\ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L52828) — Вставить узел `knot` в узловой вектор сплайна `num` раз.
- [`math\spline\ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L52833)
- [`math\spline\ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L52834)
- [`math\spline\ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L52835)
- [`math\spline\ts_bspline_new_with_control_points`](../../docs/core_catalog/bindings/math.lm2#L52840) — Создать сплайн из контрольных точек, переданных переменным числом аргументов, и сохранить его в `spline`.
- [`math\spline\ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L52841)
- [`math\spline\ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L52842)
- [`math\spline\ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L52848) — Задать контрольные точки сплайна.
- [`math\spline\ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L52850) — Задать узлы сплайна.
- [`math\spline\ts_bspline_set_knots_varargs`](../../docs/core_catalog/bindings/math.lm2#L52851) — Задать узлы сплайна переменным числом аргументов.
- [`math\spline\ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L52852)
- [`math\spline\ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L52853)
- [`math\spline\ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L52854) — Разделить сплайн в узле `knot`.
- [`math\spline\ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L52857) — Разбить сплайн во внутренних узлах на последовательность кривых Безье.
- [`math\spline\ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L52859) — Создать последовательность из `num` равномерно распределённых узлов.


<a id="family-numeric-helper"></a>
### Числовые вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `knots`, `lengths`, `num` | Параметры сплайна, соответствующие накопленные длины и число записей таблицы. |
| `knot`, `len`, `t`, `knot_seq`, `num_knot_seq` | Искомый параметр/длина или нормированная доля длины; массив выходных параметров и его размер. |
| `x`, `y`, `status` | Входные значения сравнения и место для подробного статуса. |

- [`math\spline\ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L52860) — Создать последовательность из `num_knot_seq` равноотстоящих узлов.
- [`math\spline\ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L52861) — Найти узел `k`, для которого `ts_bspline_eval(..., k, ...)` даёт точку на расстоянии, близком к `len`, от `knots[0]`.
- [`math\spline\ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L52862) — Найти узел, как `ts_chord_lengths_length_to_knot`, по доле `t` полной длины `lengths[num-1]`; `t` ограничивается диапазоном `[0, 1]`.
- [`math\spline\ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L52883)


<a id="family-evaluation"></a>
### Результат вычисления сплайна

| Аргументы | Назначение и использование |
| --- | --- |
| `net` | Результат De Boor, из которого читают размерность, узел, точки и вычисленное значение. |
| `points` | Назначение копирования или массив результата. Формы `_ptr` возвращают внутренний массив; копирующие getters выделяют отдельный массив. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math\spline\ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L52868)
- [`math\spline\ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L52869)
- [`math\spline\ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L52873)
- [`math\spline\ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L52874)
- [`math\spline\ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L52876)
- [`math\spline\ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L52877)
- [`math\spline\ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L52880)


<a id="purpose-construction"></a>
## Построение и параметры сплайна


<a id="family-spline-2"></a>
### Операции над сплайном

| Аргументы | Назначение и использование |
| --- | --- |
| `spline`, `src`, `dest`, `s1`, `s2` | Сплайн для чтения/изменения, источник/назначение копирования либо два объединяемых сплайна. |
| `points`, `num_control_points`, `num_points`, `dimension` | Контрольные/интерполируемые точки и их число; каждая точка содержит `dimension` координат. |
| `knots`, `knot0`, `knot1`, `num`, `degree`, `type` | Узлы и индексы, число вставок, степень и тип размещения узлов. |
| `elevated`, `out` | Место для нового сплайна/результата выбранного преобразования. |
| `epsilon`, `alpha`, `amount` | Допуск, параметр интерполяции или величина изменения согласно операции. |
| `path`, `json`, `status` | Файл/JSON-представление и подробный статус операции. |

- [`math\spline\ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L52830) — Интерполировать кубическим сплайном с естественными граничными условиями.
- [`math\spline\ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L52829) — Построить кусочно-кубический сплайн, преобразовав контрольные точки Catmull–Rom в последовательность кривых Безье.
- [`math\spline\ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L52822) — Повысить степень сплайна на `amount` и сохранить результат в `elevated`.
- [`math\spline\ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L52810) — Привести сплайны `s1` и `s2` к одинаковой степени и числу контрольных точек и узлов, сохранив их форму.
- [`math\spline\ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L52812)
- [`math\spline\ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L52813) — Вычислить последовательность трёхмерных реперов `tsFrame` для сплайна `spline`.
- [`math\spline\ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L52817) — Создать глубокую копию `src` в `dest`; они могут быть одним экземпляром.
- [`math\spline\ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L52818)
- [`math\spline\ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L52820)
- [`math\spline\ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L52821)
- [`math\spline\ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L52826) — Освободить данные сплайна.
- [`math\spline\ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L52827) — Создать новый сплайн с указателем данных `NULL`.
- [`math\spline\ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L52831) — Проверить, что расстояние между концами сплайна не больше `epsilon` для первых `ts_bspline_degree - 1` производных, начиная с нулевой.
- [`math\spline\ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L52836) — Загрузить сплайн из файла JSON в ASCII.
- [`math\spline\ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L52837)
- [`math\spline\ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L52838) — Передать владение данными из `src` в `dest`.
- [`math\spline\ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L52839) — Создать новый сплайн и сохранить его в `spline`.
- [`math\spline\ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L52843)
- [`math\spline\ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L52844) — Разобрать JSON и сохранить результат в `spline`.
- [`math\spline\ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L52846) — Сохранить сплайн в файл JSON в ASCII.
- [`math\spline\ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L52855) — Извлечь часть сплайна на интервале `[knot0, knot1]`.
- [`math\spline\ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L52856) — Выпрямить контрольные точки сплайна по `beta`: `0` даёт отрезок между первой и последней точками, `1` сохраняет исходную форму.
- [`math\spline\ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L52858) — Сериализовать сплайн в строку JSON с завершающим нулём и сохранить в `json`.

<a id="example-capi_b9568333041150bd"></a>
#### Пример: `math\spline\ts_bspline_degree`

Чтение степени подготовленного кубического сплайна.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: math\spline\tinyspline\prepared\ts_bspline_degree(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `spline` | Успешно созданный `tsBSpline`: 4 контрольные точки, размерность 2, степень 3 и зажатый узловой вектор. |

Условия примера:

- Создайте корректный сплайн через `ts_bspline_new`, сохраняйте его до завершения запроса и затем освободите через `ts_bspline_free`.

В проверке примера ожидается: `3`.

[Пример на LMX](../../docs/core_catalog/bindings/base_tinyspline.help.lmx#L46) · [Тест на LMX](../../docs/core_catalog/bindings/base_tinyspline.help.lmx#L62)


<a id="family-numeric-helper-2"></a>
### Числовые вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `dim` | Векторы из dim координат для расстояний, нормализации и интерполяции. |
| `out` | Массив dim координат результата. |
| `val`, `w` | Скалярный множитель или вес выбранной векторной операции. |
| `arr`, `num`, `buf` | Массив чисел, его длина и выходной буфер вспомогательной операции. |

- [`math\spline\ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L52809) — Заполнить массив `arr` значением `val`.
- [`math\spline\ts_distance`](../../docs/core_catalog/bindings/math.lm2#L52882)
- [`math\spline\ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L52884) — Инициализировать вектор `out` значениями `x` и `y`.
- [`math\spline\ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L52885) — Скопировать значения вектора `x` размерности `dim` в двумерный вектор `out`.
- [`math\spline\ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L52886) — Вычислить векторное произведение `x` и `y`.
- [`math\spline\ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L52887) — Инициализировать вектор `out` значениями `x`, `y` и `z`.
- [`math\spline\ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L52888) — Скопировать значения вектора `x` размерности `dim` в трёхмерный вектор `out`.
- [`math\spline\ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L52889) — Инициализировать вектор `out` значениями `x`, `y`, `z` и `w`.
- [`math\spline\ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L52890) — Скопировать значения вектора `x` размерности `dim` в четырёхмерный вектор `out`.
- [`math\spline\ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L52891) — Сложить векторы `x` и `y`, сохранив результат в `out`.
- [`math\spline\ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L52892) — Вычислить угол между векторами `x` и `y` в градусах.
- [`math\spline\ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L52893) — Вычислить скалярное произведение `x` и `y`.
- [`math\spline\ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L52894) — Вычислить длину вектора `x`.
- [`math\spline\ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L52895) — Умножить вектор `x` на скаляр `val` и сохранить в `out`.
- [`math\spline\ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L52896)
- [`math\spline\ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L52897) — Вычесть вектор `y` из `x` и сохранить в `out`.


<a id="family-evaluation-2"></a>
### Результат вычисления сплайна

| Аргументы | Назначение и использование |
| --- | --- |
| `net`, `src` | Результат De Boor, из которого читают размерность, узел, точки и вычисленное значение. |
| `dest`, `result` | Назначение копирования или массив результата. Формы `_ptr` возвращают внутренний массив; копирующие getters выделяют отдельный массив. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math\spline\ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L52863) — Создать глубокую копию `src` в `dest`; они могут быть одним экземпляром.
- [`math\spline\ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L52864)
- [`math\spline\ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L52865) — Освободить данные `net`.
- [`math\spline\ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L52866)
- [`math\spline\ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L52867) — Создать новую сетку с указателем данных `NULL`.
- [`math\spline\ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L52870)
- [`math\spline\ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L52871) — Передать владение данными из `src` в `dest`.
- [`math\spline\ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L52872)
- [`math\spline\ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L52875)
- [`math\spline\ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L52878)
- [`math\spline\ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L52879)
- [`math\spline\ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L52881)


[Все группы операторов](../operators.ru.md)
