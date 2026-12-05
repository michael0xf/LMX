# Сплайны

Сплайны — библиотека TinySpline.

[Все группы операторов](../operators.ru.md)

Группа: `math\spline`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| TinySpline | [Справка](../../docs/core_catalog/bindings/base_tinyspline.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_tinyspline.lm3) | [Каталог](../../docs/core_catalog/catalog/base_tinyspline.lmx) |

## Содержание

- [Вычисление сплайна](#purpose-evaluation)
- [Производные и интегралы](#purpose-derivatives)
- [Узлы и контрольные точки](#purpose-knots)
- [Построение и параметры сплайна](#purpose-construction)

<a id="purpose-evaluation"></a>
## Вычисление сплайна

- [`math\spline\ts_bspline_bisect`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L66) — Попытаться найти точку `P` на сплайне.
- [`math\spline\ts_bspline_control_point_at_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L69)
- [`math\spline\ts_bspline_elevate_degree`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L77) — Повысить степень сплайна на `amount` и сохранить результат в `elevated`.
- [`math\spline\ts_bspline_eval`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L79) — Вычислить сплайн в узле `knot` и сохранить результат `tsDeBoorNet` в `net`.
- [`math\spline\ts_bspline_eval_all`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L80)
- [`math\spline\ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L84) — Построить кусочно-кубический сплайн, преобразовав контрольные точки Catmull–Rom в последовательность кривых Безье.
- [`math\spline\ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L85) — Интерполировать кубическим сплайном с естественными граничными условиями.
- [`math\spline\ts_bspline_knot_at`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L87)
- [`math\spline\ts_bspline_sample`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L100) — Создать `num` различных узлов, передать их в `ts_bspline_eval_all` и сохранить полученные точки в `points`.
- [`math\spline\ts_bspline_set_control_point_at`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L102) — Задать контрольную точку сплайна по индексу.
- [`math\spline\ts_bspline_set_knot_at`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L104) — Задать узел сплайна по индексу.

<a id="purpose-derivatives"></a>
## Производные и интегралы

- [`math\spline\ts_bspline_derive`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L74)

<a id="purpose-knots"></a>
## Узлы и контрольные точки

- [`math\spline\ts_bspline_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L70)
- [`math\spline\ts_bspline_control_points_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L71)
- [`math\spline\ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L78) — Упрощённый вызов `ts_chord_lengths_equidistant_knot_seq`.
- [`math\spline\ts_bspline_insert_knot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L83) — Вставить узел `knot` в узловой вектор сплайна `num` раз.
- [`math\spline\ts_bspline_knots`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L88)
- [`math\spline\ts_bspline_knots_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L89)
- [`math\spline\ts_bspline_len_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L90)
- [`math\spline\ts_bspline_new_with_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L95) — Создать сплайн из контрольных точек, переданных переменным числом аргументов, и сохранить его в `spline`.
- [`math\spline\ts_bspline_num_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L96)
- [`math\spline\ts_bspline_num_knots`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L97)
- [`math\spline\ts_bspline_set_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L103) — Задать контрольные точки сплайна.
- [`math\spline\ts_bspline_set_knots`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L105) — Задать узлы сплайна.
- [`math\spline\ts_bspline_set_knots_varargs`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L106) — Задать узлы сплайна переменным числом аргументов.
- [`math\spline\ts_bspline_sof_control_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L107)
- [`math\spline\ts_bspline_sof_knots`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L108)
- [`math\spline\ts_bspline_split`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L109) — Разделить сплайн в узле `knot`.
- [`math\spline\ts_bspline_to_beziers`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L112) — Разбить сплайн во внутренних узлах на последовательность кривых Безье.
- [`math\spline\ts_bspline_uniform_knot_seq`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L114) — Создать последовательность из `num` равномерно распределённых узлов.
- [`math\spline\ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L115) — Создать последовательность из `num_knot_seq` равноотстоящих узлов.
- [`math\spline\ts_chord_lengths_length_to_knot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L116) — Найти узел `k`, для которого `ts_bspline_eval(..., k, ...)` даёт точку на расстоянии, близком к `len`, от `knots[0]`.
- [`math\spline\ts_chord_lengths_t_to_knot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L117) — Найти узел, как `ts_chord_lengths_length_to_knot`, по доле `t` полной длины `lengths[num-1]`; `t` ограничивается диапазоном `[0, 1]`.
- [`math\spline\ts_deboornet_knot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L123)
- [`math\spline\ts_deboornet_len_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L124)
- [`math\spline\ts_deboornet_num_insertions`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L128)
- [`math\spline\ts_deboornet_num_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L129)
- [`math\spline\ts_deboornet_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L131)
- [`math\spline\ts_deboornet_points_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L132)
- [`math\spline\ts_deboornet_sof_points`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L135)
- [`math\spline\ts_knots_equal`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L138)

<a id="purpose-construction"></a>
## Построение и параметры сплайна

- [`math\spline\ts_arr_fill`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L64) — Заполнить массив `arr` значением `val`.
- [`math\spline\ts_bspline_align`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L65) — Привести сплайны `s1` и `s2` к одинаковой степени и числу контрольных точек и узлов, сохранив их форму.
- [`math\spline\ts_bspline_chord_lengths`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L67)
- [`math\spline\ts_bspline_compute_rmf`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L68) — Вычислить последовательность трёхмерных реперов `tsFrame` для сплайна `spline`.
- [`math\spline\ts_bspline_copy`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L72) — Создать глубокую копию `src` в `dest`; они могут быть одним экземпляром.
- [`math\spline\ts_bspline_degree`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L73)
- [`math\spline\ts_bspline_dimension`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L75)
- [`math\spline\ts_bspline_domain`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L76)
- [`math\spline\ts_bspline_free`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L81) — Освободить данные сплайна.
- [`math\spline\ts_bspline_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L82) — Создать новый сплайн с указателем данных `NULL`.
- [`math\spline\ts_bspline_is_closed`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L86) — Проверить, что расстояние между концами сплайна не больше `epsilon` для первых `ts_bspline_degree - 1` производных, начиная с нулевой.
- [`math\spline\ts_bspline_load`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L91) — Загрузить сплайн из файла JSON в ASCII.
- [`math\spline\ts_bspline_morph`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L92)
- [`math\spline\ts_bspline_move`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L93) — Передать владение данными из `src` в `dest`.
- [`math\spline\ts_bspline_new`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L94) — Создать новый сплайн и сохранить его в `spline`.
- [`math\spline\ts_bspline_order`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L98)
- [`math\spline\ts_bspline_parse_json`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L99) — Разобрать JSON и сохранить результат в `spline`.
- [`math\spline\ts_bspline_save`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L101) — Сохранить сплайн в файл JSON в ASCII.
- [`math\spline\ts_bspline_sub_spline`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L110) — Извлечь часть сплайна на интервале `[knot0, knot1]`.
- [`math\spline\ts_bspline_tension`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L111) — Выпрямить контрольные точки сплайна по `beta`: `0` даёт отрезок между первой и последней точками, `1` сохраняет исходную форму.
- [`math\spline\ts_bspline_to_json`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L113) — Сериализовать сплайн в строку JSON с завершающим нулём и сохранить в `json`.
- [`math\spline\ts_deboornet_copy`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L118) — Создать глубокую копию `src` в `dest`; они могут быть одним экземпляром.
- [`math\spline\ts_deboornet_dimension`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L119)
- [`math\spline\ts_deboornet_free`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L120) — Освободить данные `net`.
- [`math\spline\ts_deboornet_index`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L121)
- [`math\spline\ts_deboornet_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L122) — Создать новую сетку с указателем данных `NULL`.
- [`math\spline\ts_deboornet_len_result`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L125)
- [`math\spline\ts_deboornet_move`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L126) — Передать владение данными из `src` в `dest`.
- [`math\spline\ts_deboornet_multiplicity`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L127)
- [`math\spline\ts_deboornet_num_result`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L130)
- [`math\spline\ts_deboornet_result`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L133)
- [`math\spline\ts_deboornet_result_ptr`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L134)
- [`math\spline\ts_deboornet_sof_result`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L136)
- [`math\spline\ts_distance`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L137)
- [`math\spline\ts_vec2_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L139) — Инициализировать вектор `out` значениями `x` и `y`.
- [`math\spline\ts_vec2_set`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L140) — Скопировать значения вектора `x` размерности `dim` в двумерный вектор `out`.
- [`math\spline\ts_vec3_cross`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L141) — Вычислить векторное произведение `x` и `y`.
- [`math\spline\ts_vec3_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L142) — Инициализировать вектор `out` значениями `x`, `y` и `z`.
- [`math\spline\ts_vec3_set`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L143) — Скопировать значения вектора `x` размерности `dim` в трёхмерный вектор `out`.
- [`math\spline\ts_vec4_init`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L144) — Инициализировать вектор `out` значениями `x`, `y`, `z` и `w`.
- [`math\spline\ts_vec4_set`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L145) — Скопировать значения вектора `x` размерности `dim` в четырёхмерный вектор `out`.
- [`math\spline\ts_vec_add`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L146) — Сложить векторы `x` и `y`, сохранив результат в `out`.
- [`math\spline\ts_vec_angle`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L147) — Вычислить угол между векторами `x` и `y` в градусах.
- [`math\spline\ts_vec_dot`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L148) — Вычислить скалярное произведение `x` и `y`.
- [`math\spline\ts_vec_mag`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L149) — Вычислить длину вектора `x`.
- [`math\spline\ts_vec_mul`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L150) — Умножить вектор `x` на скаляр `val` и сохранить в `out`.
- [`math\spline\ts_vec_norm`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L151)
- [`math\spline\ts_vec_sub`](../../docs/core_catalog/catalog/base_tinyspline.lmx#L152) — Вычесть вектор `y` из `x` и сохранить в `out`.

<a id="example-capi_b9568333041150bd"></a>
### Пример: `math\spline\ts_bspline_degree`

Чтение степени подготовленного кубического сплайна.

```lmx
Examples:
    usage:
        @BridgeData\CallRequest: request
        required: request
        return: @BridgeData\CallResult
        run:
            throws: BridgeLowerError
            @BridgeData\CallRequest: activeRequest request
            return: C99Calls_base_tinyspline\capi_b9568333041150bd(request := activeRequest)
```

Подготовленный request содержит следующие нативные аргументы:

| Аргумент | Значение и смысл |
| --- | --- |
| `spline` | Успешно созданный `tsBSpline`: 4 контрольные точки, размерность 2, степень 3 и зажатый узловой вектор. |

Условия примера:

- Создайте корректный сплайн через `ts_bspline_new`, сохраняйте его до завершения запроса и затем освободите через `ts_bspline_free`.

В проверке примера ожидается: `3`.

[Пример и проверка результата](../../docs/core_catalog/bindings/base_tinyspline.help.lmx)

[Все группы операторов](../operators.ru.md)
