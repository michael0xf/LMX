# Сплайны

Сплайны — библиотека TinySpline.

[Все группы операторов](../operators.ru.md)

Группа: `math\spline`.

Сплайн задаётся степенью, размерностью, узлами и контрольными точками. Сначала создайте или интерполируйте сплайн, затем вычисляйте значения и производные; объект результата вычисления освобождается отдельно от самого сплайна.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySpline | [Справка](../../docs/core_catalog/bindings/base_tinyspline.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_tinyspline.lm3) | Построение и вычисление B-сплайнов, операции с узлами и контрольными точками. |

## Содержание

- [Вычисление сплайна](#purpose-evaluation)
- [Производные](#purpose-derivatives)
- [Узлы и контрольные точки](#purpose-knots)
- [Построение и параметры сплайна](#purpose-construction)

<a id="purpose-evaluation"></a>
## Вычисление сплайна

Значение вычисляется для параметра внутри области сплайна. Одна точка, набор параметров и выборка по длине дуги решают разные задачи получения результата.

- `math\spline\ts_bspline_bisect` — Попытаться найти точку `P` на сплайне.
- `math\spline\ts_bspline_eval` — Вычислить сплайн в узле `knot` и сохранить результат `tsDeBoorNet` в `net`.
- `math\spline\ts_bspline_eval_all`
- `math\spline\ts_bspline_knot_at`
- `math\spline\ts_bspline_sample` — Создать `num` различных узлов, передать их в `ts_bspline_eval_all` и сохранить полученные точки в `points`.

<a id="purpose-derivatives"></a>
## Производные

- `math\spline\ts_bspline_derive`

<a id="purpose-knots"></a>
## Узлы и контрольные точки

Узлы делят область параметра на участки, а контрольные точки определяют форму кривой. Вставка узла и изменение контрольной точки — разные операции над представлением сплайна.


<a id="family-spline"></a>
### Операции над сплайном

- `math\spline\ts_bspline_set_knot_at` — Задать узел сплайна по индексу.
- `math\spline\ts_bspline_set_control_point_at` — Задать контрольную точку сплайна по индексу.
- `math\spline\ts_bspline_control_point_at_ptr`
- `math\spline\ts_bspline_control_points`
- `math\spline\ts_bspline_control_points_ptr`
- `math\spline\ts_bspline_equidistant_knot_seq` — Упрощённый вызов `ts_chord_lengths_equidistant_knot_seq`.
- `math\spline\ts_bspline_insert_knot` — Вставить узел `knot` в узловой вектор сплайна `num` раз.
- `math\spline\ts_bspline_knots`
- `math\spline\ts_bspline_knots_ptr`
- `math\spline\ts_bspline_len_control_points`
- `math\spline\ts_bspline_new_with_control_points` — Создать сплайн из контрольных точек, переданных переменным числом аргументов, и сохранить его в `spline`.
- `math\spline\ts_bspline_num_control_points`
- `math\spline\ts_bspline_num_knots`
- `math\spline\ts_bspline_set_control_points` — Задать контрольные точки сплайна.
- `math\spline\ts_bspline_set_knots` — Задать узлы сплайна.
- `math\spline\ts_bspline_set_knots_varargs` — Задать узлы сплайна переменным числом аргументов.
- `math\spline\ts_bspline_sof_control_points`
- `math\spline\ts_bspline_sof_knots`
- `math\spline\ts_bspline_split` — Разделить сплайн в узле `knot`.
- `math\spline\ts_bspline_to_beziers` — Разбить сплайн во внутренних узлах на последовательность кривых Безье.
- `math\spline\ts_bspline_uniform_knot_seq` — Создать последовательность из `num` равномерно распределённых узлов.


<a id="family-numeric-helper"></a>
### Числовые вспомогательные операции

- `math\spline\ts_chord_lengths_equidistant_knot_seq` — Создать последовательность из `num_knot_seq` равноотстоящих узлов.
- `math\spline\ts_chord_lengths_length_to_knot` — Найти узел `k`, для которого `ts_bspline_eval(..., k, ...)` даёт точку на расстоянии, близком к `len`, от `knots[0]`.
- `math\spline\ts_chord_lengths_t_to_knot` — Найти узел, как `ts_chord_lengths_length_to_knot`, по доле `t` полной длины `lengths[num-1]`; `t` ограничивается диапазоном `[0, 1]`.
- `math\spline\ts_knots_equal`


<a id="family-evaluation"></a>
### Результат вычисления сплайна

- `math\spline\ts_deboornet_knot`
- `math\spline\ts_deboornet_len_points`
- `math\spline\ts_deboornet_num_insertions`
- `math\spline\ts_deboornet_num_points`
- `math\spline\ts_deboornet_points`
- `math\spline\ts_deboornet_points_ptr`
- `math\spline\ts_deboornet_sof_points`


<a id="purpose-construction"></a>
## Построение и параметры сплайна


<a id="family-spline-2"></a>
### Операции над сплайном

- `math\spline\ts_bspline_interpolate_cubic_natural` — Интерполировать кубическим сплайном с естественными граничными условиями.
- `math\spline\ts_bspline_interpolate_catmull_rom` — Построить кусочно-кубический сплайн, преобразовав контрольные точки Catmull–Rom в последовательность кривых Безье.
- `math\spline\ts_bspline_elevate_degree` — Повысить степень сплайна на `amount` и сохранить результат в `elevated`.
- `math\spline\ts_bspline_align` — Привести сплайны `s1` и `s2` к одинаковой степени и числу контрольных точек и узлов, сохранив их форму.
- `math\spline\ts_bspline_chord_lengths`
- `math\spline\ts_bspline_compute_rmf` — Вычислить последовательность трёхмерных реперов `tsFrame` для сплайна `spline`.
- `math\spline\ts_bspline_copy` — Создать глубокую копию `src` в `dest`; они могут быть одним экземпляром.
- `math\spline\ts_bspline_degree`
- `math\spline\ts_bspline_dimension`
- `math\spline\ts_bspline_domain`
- `math\spline\ts_bspline_free` — Освободить данные сплайна.
- `math\spline\ts_bspline_init` — Создать новый сплайн с указателем данных `NULL`.
- `math\spline\ts_bspline_is_closed` — Проверить, что расстояние между концами сплайна не больше `epsilon` для первых `ts_bspline_degree - 1` производных, начиная с нулевой.
- `math\spline\ts_bspline_load` — Загрузить сплайн из файла JSON в ASCII.
- `math\spline\ts_bspline_morph`
- `math\spline\ts_bspline_move` — Передать владение данными из `src` в `dest`.
- `math\spline\ts_bspline_new` — Создать новый сплайн и сохранить его в `spline`.
- `math\spline\ts_bspline_order`
- `math\spline\ts_bspline_parse_json` — Разобрать JSON и сохранить результат в `spline`.
- `math\spline\ts_bspline_save` — Сохранить сплайн в файл JSON в ASCII.
- `math\spline\ts_bspline_sub_spline` — Извлечь часть сплайна на интервале `[knot0, knot1]`.
- `math\spline\ts_bspline_tension` — Выпрямить контрольные точки сплайна по `beta`: `0` даёт отрезок между первой и последней точками, `1` сохраняет исходную форму.
- `math\spline\ts_bspline_to_json` — Сериализовать сплайн в строку JSON с завершающим нулём и сохранить в `json`.

<a id="example-capi_b9568333041150bd"></a>
#### Пример: `math\spline\ts_bspline_degree`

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

[Пример на LMX](../../docs/core_catalog/bindings/base_tinyspline.help.lmx#L44) · [Тест на LMX](../../docs/core_catalog/bindings/base_tinyspline.help.lmx#L61)


<a id="family-numeric-helper-2"></a>
### Числовые вспомогательные операции

- `math\spline\ts_arr_fill` — Заполнить массив `arr` значением `val`.
- `math\spline\ts_distance`
- `math\spline\ts_vec2_init` — Инициализировать вектор `out` значениями `x` и `y`.
- `math\spline\ts_vec2_set` — Скопировать значения вектора `x` размерности `dim` в двумерный вектор `out`.
- `math\spline\ts_vec3_cross` — Вычислить векторное произведение `x` и `y`.
- `math\spline\ts_vec3_init` — Инициализировать вектор `out` значениями `x`, `y` и `z`.
- `math\spline\ts_vec3_set` — Скопировать значения вектора `x` размерности `dim` в трёхмерный вектор `out`.
- `math\spline\ts_vec4_init` — Инициализировать вектор `out` значениями `x`, `y`, `z` и `w`.
- `math\spline\ts_vec4_set` — Скопировать значения вектора `x` размерности `dim` в четырёхмерный вектор `out`.
- `math\spline\ts_vec_add` — Сложить векторы `x` и `y`, сохранив результат в `out`.
- `math\spline\ts_vec_angle` — Вычислить угол между векторами `x` и `y` в градусах.
- `math\spline\ts_vec_dot` — Вычислить скалярное произведение `x` и `y`.
- `math\spline\ts_vec_mag` — Вычислить длину вектора `x`.
- `math\spline\ts_vec_mul` — Умножить вектор `x` на скаляр `val` и сохранить в `out`.
- `math\spline\ts_vec_norm`
- `math\spline\ts_vec_sub` — Вычесть вектор `y` из `x` и сохранить в `out`.


<a id="family-evaluation-2"></a>
### Результат вычисления сплайна

- `math\spline\ts_deboornet_copy` — Создать глубокую копию `src` в `dest`; они могут быть одним экземпляром.
- `math\spline\ts_deboornet_dimension`
- `math\spline\ts_deboornet_free` — Освободить данные `net`.
- `math\spline\ts_deboornet_index`
- `math\spline\ts_deboornet_init` — Создать новую сетку с указателем данных `NULL`.
- `math\spline\ts_deboornet_len_result`
- `math\spline\ts_deboornet_move` — Передать владение данными из `src` в `dest`.
- `math\spline\ts_deboornet_multiplicity`
- `math\spline\ts_deboornet_num_result`
- `math\spline\ts_deboornet_result`
- `math\spline\ts_deboornet_result_ptr`
- `math\spline\ts_deboornet_sof_result`


[Все группы операторов](../operators.ru.md)
