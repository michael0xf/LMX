# Сплайны

Сплайны — библиотека TinySpline.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\spline`.

Сплайн задаётся степенью, размерностью, узлами и контрольными точками. Сначала создайте или интерполируйте сплайн, затем вычисляйте значения и производные; объект результата вычисления освобождается отдельно от самого сплайна.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySpline | [Справка](../../docs/core_catalog/bindings/base_tinyspline.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L35584) | Построение и вычисление B-сплайнов, операции с узлами и контрольными точками. |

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

- [`math\spline\ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L36016)

  Tries to find a point P on `spline` such that:

  **Результат:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If the dimension of the control points of `spline` <= `index.`
  TS_NO_RESULT
  If `persnickety` is enabled (!= 0) and there is no point P satisfying
  the distance condition.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_bisect(spline := input_spline; value := input_value; epsilon := input_epsilon; persnickety := input_persnickety; index := input_index; ascending := input_ascending; max_iter := input_max_iter; net := input_net; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1817) · [tinyspline.h:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_a837e2c0527b211c).

- [`math\spline\ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L36080)

  Evaluates `spline` at `knot` and stores the result (see ::tsDeBoorNet) in net.

  **Результат:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at `knot.`
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_eval(spline := input_spline; knot := input_knot; net := input_net; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1721) · [tinyspline.h:1741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1741)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_37afc99e7f92c7fc).

- [`math\spline\ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L35914)

  Evaluates `spline` at each knot in `knots` and stores the evaluated points (see ::ts_deboornet_result) in `points.` If `knots` contains one or more knots where `spline` is discontinuous at, only the first point of the corresponding evaluation result is taken. After calling this function \p points contains exactly \code num * ts_bspline_dimension(spline) \endcode values.

  **Результат:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at one of the knot values in `us.`
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_eval_all(spline := input_spline; knots := input_knots; num := input_num; points := input_points; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1746) · [tinyspline.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1777)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_a0ea985dde9d99b2).

- [`math\spline\ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L36367)

  Returns the knot of `spline` at `index.`

  **Результат:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If `index` is out of range.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_knot_at(spline := input_spline; index := input_index; knot := input_knot; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L960) · [tinyspline.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_5170e724aa0e6df2).

- [`math\spline\ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L36334)

  Generates a sequence of `num` different knots, passes this sequence to ::ts_bspline_eval_all, and stores the resultant points in `points.` The sequence of knots is generated using ::ts_bspline_uniform_knot_seq. If \p num is 0, the default value `100` is used as fallback.

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_sample(spline := input_spline; num := input_num; points := input_points; actual_num := input_actual_num; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1783) · [tinyspline.h:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1811)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_fac91a60d66a3c93).

<a id="purpose-derivatives"></a>
## Производные

| Аргументы | Назначение и использование |
| --- | --- |
| `spline`, `n` | Исходный сплайн и порядок производной. |
| `epsilon` | Допуск при проверке совпадающих точек/узлов. |
| `deriv`, `status` | Выходной сплайн производной и подробный статус. |

- [`math\spline\ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L36312)

  Returns the `n`'th derivative of `spline` as ::tsBSpline instance. The derivative of a spline `s` of degree `d` (`d` > 0) with `m` control points and `n` knots is another spline `s`' of degree `d`-1 with `m`-1 control points and `n`-2 knots, defined over `s` as:

  **Результат:** TS_SUCCESS
  On success.
  TS_UNDERIVABLE
  If `spline` is discontinuous at an internal knot and the distance
  between the corresponding points is greater than `epsilon.`
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_derive(spline := input_spline; n := input_n; epsilon := input_epsilon; deriv := input_deriv; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2175) · [tinyspline.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2228)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_cc7b674cff9a5f6d).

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

- [`math\spline\ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L36769)

  Sets the knot of `spline` at `index.`

  **Результат:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If `index` is out of range.
  TS_KNOTS_DECR
  If setting the knot at `index` results in a decreasing knot vector.
  TS_MULTIPLICITY
  If setting the knot at `index` results in a knot vector containing

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_knot_at(spline := input_spline; index := input_index; knot := input_knot; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1039) · [tinyspline.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_af9820033ee8c061).

- [`math\spline\ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L36749)

  Sets the control point of `spline` at `index.` Creates a deep copy of ctrlp.

  **Результат:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If `index` is out of range.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_control_point_at(spline := input_spline; index := input_index; ctrlp := input_ctrlp; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L874) · [tinyspline.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L894)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_82a94117953eb0b9).

- [`math\spline\ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L36264)

  Returns the pointer to the control point of `spline` at `index.` Note that the type of the out parameter `ctrlp` is `const` for a reason. Clients should only read the returned array. When suppressing the constness of \p ctrlp and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of \p spline. If one of the control points of a spline needs to be changed, use ::ts_bspline_set_control_points to copy the new control point to the spline.

  **Результат:** TS_SUCCESS
  On success.
  TS_INDEX_ERROR
  If `index` is out of range.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_point_at_ptr(spline := input_spline; index := input_index; ctrlp := input_ctrlp; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L827) · [tinyspline.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_e19fa71767afcd8f).

- [`math\spline\ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L36212)

  Returns a deep copy of the control points of `spline.`

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_points(spline := input_spline; ctrlp := input_ctrlp; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L807) · [tinyspline.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_6f87a8888e8bc9cd).

- [`math\spline\ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L35597)

  Returns the pointer to the control point array of `spline.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `spline.` If the control points of a spline need to be changed, use ::ts_bspline_control_points to obtain a copy of the control point array and ::ts_bspline_set_control_points to copy the changed values back to the spline.

  **Результат:** Pointer to the control point array of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_points_ptr(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L789) · [tinyspline.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L805)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_84de9b6415bcccab).

- [`math\spline\ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36389)

  Short-cut function for ::ts_chord_lengths_equidistant_knot_seq. The ordering of the parameters (in particular, `num_samples` after `knots`) is aligned to ::ts_bspline_uniform_knot_seq so that it is easier for users to replace one call with the other.

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_equidistant_knot_seq(spline := input_spline; num := input_num; knots := input_knots; num_samples := input_num_samples; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2094) · [tinyspline.h:2119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_3187c083f3c9565d).

- [`math\spline\ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L36148)

  Inserts `knot` `num` times into the knot vector of `spline.` The operation fails if `result` would have an invalid knot vector (i.e., multiplicity(knot) > order(result)). If `spline` != `result`, the internal state of `spline` is not modified, that is, `result` is a new, independent ::tsBSpline instance.

  **Результат:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `knot` is not within the domain of `spline.`
  TS_MULTIPLICITY
  If the multiplicity of `knot` in `spline` plus `num` is greater than
  the order of `spline.`
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_insert_knot(spline := input_spline; knot := input_knot; num := input_num; result := input_result; k := input_k; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2234) · [tinyspline.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0e97972d6b897f17).

- [`math\spline\ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L36228)

  Returns a deep copy of the knots of `spline.`

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_knots(spline := input_spline; knots := input_knots; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L940) · [tinyspline.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L956)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_522631c370b9ea3e).

- [`math\spline\ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L35606)

  Returns the pointer to the knot vector of `spline.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `spline.` If the knot vector of a spline needs to be changed, use ::ts_bspline_knots to obtain a copy of the knot vector and ::ts_bspline_set_knots to copy the changed values back to the spline.

  **Результат:** Pointer to the knot vector of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_knots_ptr(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L922) · [tinyspline.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d4dc7982c5ac9af7).

- [`math\spline\ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L35632)

  Returns the length of the control point array of `spline.`

  **Результат:** The length of the control point array of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_len_control_points(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L755) · [tinyspline.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L764)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_e52f4f9af1a708ed).

- [`math\spline\ts_bspline_new_with_control_points`](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_24c2519de7526684)

  Creates a new spline with given control points (varargs) and stores the result in `spline.` As all splines have at least one control point (with minimum dimensionality one), the first component of the first control point has a named parameter. Note that, by design of varargs in C, the last named parameter must not be float. Thus, `first` is of type double instead of ::tsReal.

  **Результат:** TS_SUCCESS
  On success.
  TS_DIM_ZERO
  If `dimension` is `0.`
  TS_DEG_GE_NCTRLP
  If `degree` >= `num_control_points.`
  TS_NUM_KNOTS
  If `type` is ::TS_BEZIERS and
  (`num_control_points` % `degree` + 1) != 0.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [tinyspline.h:1133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1133) · [tinyspline.h:1170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1170)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_24c2519de7526684).

- [`math\spline\ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L35639)

  Returns the number of control points of `spline.`

  **Результат:** The number of control points of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_num_control_points(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L766) · [tinyspline.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7b197ea5261c1951).

- [`math\spline\ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L35646)

  Returns the number of knots of `spline.`

  **Результат:** The number of knots of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_num_knots(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L899) · [tinyspline.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L908)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0e7bd610b395c7f5).

- [`math\spline\ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L36715)

  Sets the control points of `spline.` Creates a deep copy of `ctrlp.`

  **Результат:** TS_SUCCESS
  On success.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_control_points(spline := input_spline; ctrlp := input_ctrlp; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L855) · [tinyspline.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_6940683127885d1b).

- [`math\spline\ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L36731)

  Sets the knots of `spline.` Creates a deep copy of `knots.`

  **Результат:** TS_SUCCESS
  On success.
  TS_KNOTS_DECR
  If the knot vector is decreasing.
  TS_MULTIPLICITY
  If there is a knot with multiplicity > order

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_knots(spline := input_spline; knots := input_knots; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L982) · [tinyspline.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1001)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8c03d25cc10c2567).

- [`math\spline\ts_bspline_set_knots_varargs`](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d76819be90614b1f)

  Sets the knots of `spline` supplied as varargs. As all splines have at least two knots, the first two knots have a named parameter. Note that, by design of varargs in C, the last named parameter must not be float. Thus, knot1 is of type double instead of ::tsReal.

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.
  TS_KNOTS_DECR
  If the knot vector is decreasing.
  TS_MULTIPLICITY
  If there is a knot with multiplicity > order

  **Форма вызова:** variadic arguments require a finite typed specialization

  Источник: [tinyspline.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1005) · [tinyspline.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1033)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d76819be90614b1f).

- [`math\spline\ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L35661)

  Returns the size of the control point array of `spline.` This function may be useful when copying control points using `memcpy` or `memmove.`

  **Результат:** The size of the control point array of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_sof_control_points(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L777) · [tinyspline.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7a6f044689f7e607).

- [`math\spline\ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L35669)

  Returns the size of the knot array of `spline.` This function may be useful when copying knots using `memcpy` or `memmove.`

  **Результат:** TS_SUCCESS
  The size of the knot array of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_sof_knots(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L910) · [tinyspline.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0c096a11049bf1f0).

- [`math\spline\ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L36103)

  Splits `spline` at `knot.` That is, `knot` is inserted into `spline` \c n times such that the multiplicity of `knot` is equal the spline's order. If `spline` != `split`, the internal state of `spline` is not modified, that is, `split` is a new, independent ::tsBSpline instance.

  **Результат:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at `knot.`
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_split(spline := input_spline; knot := input_knot; split := input_split; k := input_k; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2270) · [tinyspline.h:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_01f096ef287d5061).

- [`math\spline\ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L36166)

  Decomposes `spline` into a sequence of Bezier curves by splitting it at each internal knot. If `spline` != `beziers`, the internal state of \p spline is not modified, that is, `beziers` is a new, independent ::tsBSpline instance.

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_to_beziers(spline := input_spline; beziers := input_beziers; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2368) · [tinyspline.h:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_916c92613fb4dca3).

- [`math\spline\ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36349)

  Generates a sequence of `num` knots with uniform distribution. `Uniform` means that consecutive knots in `knots` have the same distance.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_uniform_knot_seq(spline := input_spline; num := input_num; knots := input_knots)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2078) · [tinyspline.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2090)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7da49a458f204949).

<a id="family-numeric-helper"></a>
### Числовые вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `knots`, `lengths`, `num` | Параметры сплайна, соответствующие накопленные длины и число записей таблицы. |
| `knot`, `len`, `t`, `knot_seq`, `num_knot_seq` | Искомый параметр/длина или нормированная доля длины; массив выходных параметров и его размер. |
| `x`, `y`, `status` | Входные значения сравнения и место для подробного статуса. |

- [`math\spline\ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36497)

  Generates a sequence of `num_knot_seq` knots with equidistant distribution. Equidistant means that the points evaluated from consecutive knots in \p knot_seq have the same distance along the spline. This is also known as 'reparametrization by arc length'.

  **Результат:** TS_SUCCESS
  On success.
  TS_NO_RESULT
  If `num` is `0.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_equidistant_knot_seq(knots := input_knots; lengths := input_lengths; num := input_num; num_knot_seq := input_num_knot_seq; knot_seq := input_knot_seq; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:3016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3016) · [tinyspline.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3043)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_ff2f536d6bf71f54).

- [`math\spline\ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L36572)

  Maps `len` to a knot, `k`, such that <tt>ts_bspline_eval(..., k ...)</tt> yields a point whose length, with respect to <tt>knots[0]</tt>, is close to len. Note that `len` is clamped to the domain of `lengths.` The domain of the result, `knot`, is <tt>[knots[0], knots[num-1]]</tt>.

  **Результат:** :TS_NO_RESULT if `num` is `0.`

  TS_SUCCESS
  On success.
  TS_NO_RESULT
  If `num` is `0.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_length_to_knot(knots := input_knots; lengths := input_lengths; num := input_num; len := input_len; knot := input_knot; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2935) · [tinyspline.h:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_41cfd8d301e8c6d3).

- [`math\spline\ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L36597)

  Same as ::ts_chord_lengths_length_to_knot, except that this function takes a chord length parameter, `t`, with domain [0, 1] (clamped), which indicates the to be evaluated relative proportion of the total length (<tt>lengths[num-1]</tt>).

  **Результат:** TS_SUCCESS
  On success.
  TS_NO_RESULT
  If `num` is `0.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_t_to_knot(knots := input_knots; lengths := input_lengths; num := input_num; t := input_t; knot := input_knot; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2979) · [tinyspline.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_afc6e9ad862f41c0).

- [`math\spline\ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L35797)

  Returns whether the knots `x` and `y` are equal with respect to the epsilon environment ::TS_KNOT_EPSILON (i.e., their distance is <u>less</u> than ::TS_KNOT_EPSILON).

  **Результат:** 1
  If `x` and `y` are equal.
  0
  If `x` and `y` are not equal.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_knots_equal(x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3057) · [tinyspline.h:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3072)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_469ec2746db6e862).

<a id="family-evaluation"></a>
### Результат вычисления сплайна

| Аргументы | Назначение и использование |
| --- | --- |
| `net` | Результат De Boor, из которого читают размерность, узел, точки и вычисленное значение. |
| `points` | Назначение копирования или массив результата. Формы `_ptr` возвращают внутренний массив; копирующие getters выделяют отдельный массив. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math\spline\ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L35705)

  Returns the knot (sometimes also referred to as `u` or `t`) of `net.`

  **Результат:** The knot of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_knot(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1310) · [tinyspline.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1319)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_c8ff36c353804dc7).

- [`math\spline\ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L35731)

  Returns the length of the point array of `net.`

  **Результат:** The length of the point array of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_len_points(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1370) · [tinyspline.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_bd316808e8f29b56).

- [`math\spline\ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L35752)

  Returns the number of insertion that were necessary to evaluate the knot of net.

  **Результат:** The number of insertions that were necessary to evaluate the knot of \p
  net.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_insertions(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1343) · [tinyspline.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_9dea3e64d3857fc3).

- [`math\spline\ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L35759)

  Returns the number of points of `net.`

  **Результат:** The number of points of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_points(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1381) · [tinyspline.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_af70ee10e6bb6d9a).

- [`math\spline\ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L36422)

  Returns a deep copy of the points of `net.`

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_points(net := input_net; points := input_points; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1420) · [tinyspline.h:1436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_21321713ff2d87ff).

- [`math\spline\ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L35684)

  Returns the pointer to the point array of `net.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `net.` To obtain a copy of the points of `net`, use ::ts_deboornet_points.

  **Результат:** Pointer to the point array of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_points_ptr(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1404) · [tinyspline.h:1418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_4ca3b621019c8fb2).

- [`math\spline\ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L35774)

  Returns the size of the point array of `net.` This function may be useful when copying points using `memcpy` or `memmove.`

  **Результат:** The size of the point array of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_sof_points(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1392) · [tinyspline.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1402)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_1fd79a9387494c7a).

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

- [`math\spline\ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L36699)

  Interpolates a cubic spline with natural end conditions. For more details see:

  **Результат:** TS_SUCCESS
  On success.
  TS_DIM_ZERO
  If `dimension` is 0.
  TS_NUM_POINTS
  If `num_points` is 0.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_interpolate_cubic_natural(points := input_points; num_points := input_num_points; dimension := input_dimension; spline := input_spline; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1604) · [tinyspline.h:1645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1645)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_22bf8697fa005b0a).

- [`math\spline\ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L36677)

  Interpolates a piecewise cubic spline by translating the given catmull-rom control points into a sequence of bezier curves. In order to avoid division by zero, successive control points with distance less than or equal to \p epsilon are filtered out. If the resultant sequence contains only a single point, a cubic point (i.e., a spline with four times the same control point) is created. Optionally, the first and last control point can be specified (see `first` and `last`).

  **Результат:** TS_SUCCESS
  On success.
  TS_DIM_ZERO
  If `dimension` is 0.
  TS_NUM_POINTS
  If `num_points` is 0.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_interpolate_catmull_rom(points := input_points; num_points := input_num_points; dimension := input_dimension; alpha := input_alpha; first := input_first; last := input_last; epsilon := input_epsilon; spline := input_spline; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1651) · [tinyspline.h:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1702)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_894237e6d03e2d01).

- [`math\spline\ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L36289)

  Elevates the degree of `spline` by `amount` and stores the result in elevated. If `spline` != `elevated`, the internal state of `spline` is not modified, that is, `elevated` is a new, independent ::tsBSpline instance.

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_elevate_degree(spline := input_spline; amount := input_amount; epsilon := input_epsilon; elevated := input_elevated; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2390) · [tinyspline.h:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d523bff22a06794d).

- [`math\spline\ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L35984)

  Modifies the splines `s1` and `s2` such that they have same degree and number of control points/knots (without modifying the shape of `s1` and s2). The resulting splines are stored in `s1_out` and `s2_out.` If s1 != `s1_out`, the internal state of `s1` is not modified, that is, s1_out is a new, independent ::tsBSpline instance. The same is true for s2 and `s2_out.`

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_align(s1 := input_s1; s2 := input_s2; epsilon := input_epsilon; s1_out := input_s1_out; s2_out := input_s2_out; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2424) · [tinyspline.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7b6db2ab32a288d0).

- [`math\spline\ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L35956)

  Computes the cumulative chord lengths of the points of the given knots. Note that the first length (i.e., <tt>lengths[0]</tt>) is always `0`, even if the minimum of the domain of `spline` is less than the first knot (i.e., <tt>knots[0]</tt>). Also, the returned lengths may be inaccurate if `spline` is discontinuous (i.e., the multiplicity of one of the interior knots is equal to the order of spline) with unequal evaluation points---in such case only the first result of the evaluation is included in the calculation.

  **Результат:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at one of the knots in `knots.`
  TS_KNOTS_DECR
  If `knots` is not monotonically increasing.
  TS_MALLOC
  If memory allocation failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_chord_lengths(spline := input_spline; knots := input_knots; num := input_num; lengths := input_lengths; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2005) · [tinyspline.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_c5e2a8abe1aefce7).

- [`math\spline\ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L35891)

  Computes a sequence of three-dimensional frames (see ::tsFrame) for the spline `spline.` The position of the frames corresponds to the knots in \p knots. The implementation is based on:

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_compute_rmf(spline := input_spline; knots := input_knots; num := input_num; has_first_normal := input_has_first_normal; frames := input_frames; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1922) · [tinyspline.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1998)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b32bba86cf117101).

- [`math\spline\ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L36181)

  Creates a deep copy of `src` and stores the copied data in `dest.` `src` and `dest` can be the same instance.

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_copy(src := input_src; dest := input_dest; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1179) · [tinyspline.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0eae1124a01e6d90).

- [`math\spline\ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L35617)

  Returns the degree of `spline.`

  **Результат:** The degree of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_degree(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L720) · [tinyspline.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b9568333041150bd).

- [`math\spline\ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L35625)

  Returns the dimensionality of `spline`, that is, the number of components of its control points (::ts_bspline_control_points). One-dimensional splines are possible, albeit their benefit might be questionable.

  **Результат:** The dimension of `spline` (>= 1).

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_dimension(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L742) · [tinyspline.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L753)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8404a984ba4244d3).

- [`math\spline\ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L36195)

  Returns the domain of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_domain(spline := input_spline; min := input_min; max := input_max)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1883) · [tinyspline.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1894)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_72e6f7af0c67fd49).

- [`math\spline\ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L36922)

  Releases the data of `spline.` After calling this function, the data of \p spline points to NULL.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_free(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1217) · [tinyspline.h:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8657027055ba7ff5).

- [`math\spline\ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L36902)

  Creates a new spline whose data points to NULL.

  **Результат:** A new spline whose data points to NULL.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [tinyspline.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1089) · [tinyspline.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_f4652f5971a4ed11).

- [`math\spline\ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L36122)

  Checks whether the distance of the endpoints of `spline` is less than or equal to `epsilon` for the first 'ts_bspline_degree - 1' derivatives (starting with the zeroth derivative).

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_is_closed(spline := input_spline; epsilon := input_epsilon; closed := input_closed; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1898) · [tinyspline.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_a4d026b7b3872551).

- [`math\spline\ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L35838)

  Loads `spline` from a JSON ASCII file.

  **Результат:** TS_SUCCESS
  On success.
  TS_IO_ERROR
  If `path` does not exist.
  TS_PARSE_ERROR
  If an error occurred while parsing the contents of `path.`
  TS_DIM_ZERO
  If the dimension is `0.`
  TS_LCTRLP_DIM_MISMATCH
  If the length of the control point array modulo dimension is not `0.`
  TS_DEG_GE_NCTRLP
  If the degree is greater or equals to the number of control points.
  TS_NUM_KNOTS
  If the number of knots does not match to the number of control points
  plus the degree of the spline.
  TS_KNOTS_DECR
  If the knot vector is decreasing.
  TS_MULTIPLICITY
  If there is a knot with multiplicity greater than order.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_load(path := input_path; spline := input_spline; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2597) · [tinyspline.h:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d30a210085c3ff5b).

- [`math\spline\ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L35865)

  Interpolates between `origin` and `target` with respect to the time parameter `t` (domain: [0, 1]; clamped if necessary). The resulting spline is stored in `out.` Because it is to be expected that this function is called several times in a row (e.g., to have a smooth transition from one spline to another), memory for `out` is allocated only if it points to NULL or if it has to be enlarged to store the result of the interpolation (which can only happen if `origin` or `target`---or both---have been changed since the last call). This way, this function can be used as follows:

  **Результат:** [out] TS_SUCCESS
  On success.
  TS_MALLOC
  If memory allocation failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_morph(origin := input_origin; target := input_target; t := input_t; epsilon := input_epsilon; out := input_out; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2461) · [tinyspline.h:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_1c956098b7f6f2cd).

- [`math\spline\ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L36935)

  Moves the ownership of the data of `src` to `dest.` After calling this function, the data of `src` points to NULL. Does not release the data of \p dest. `src` and `dest` can be the same instance (in this case, the data of src remains).

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_move(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1202) · [tinyspline.h:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1214)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_503dc6452e631239).

- [`math\spline\ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L36891)

  Creates a new spline and stores the result in `spline.`

  **Результат:** TS_SUCCESS
  On success.
  TS_DIM_ZERO
  If `dimension` is `0.`
  TS_DEG_GE_NCTRLP
  If `degree` >= `num_control_points.`
  TS_NUM_KNOTS
  If `type` is ::TS_BEZIERS and
  (`num_control_points` % `degree` + 1) != 0.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_new(num_control_points := input_num_control_points; dimension := input_dimension; degree := input_degree; type := input_type; spline := input_spline; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1098) · [tinyspline.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_9764fc9f72f28155).

- [`math\spline\ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L35653)

  Returns the order (degree + 1) of `spline.`

  **Результат:** The order of `spline.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_order(spline := input_spline)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L731) · [tinyspline.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_69578d70d1f9f4d1).

- [`math\spline\ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L35818)

  Parses `json` and stores the result in `spline.`

  **Результат:** TS_SUCCESS
  On success.
  TS_PARSE_ERROR
  If an error occurred while parsing `json.`
  TS_DIM_ZERO
  If the dimension is `0.`
  TS_LCTRLP_DIM_MISMATCH
  If the length of the control point array modulo dimension is not `0.`
  TS_DEG_GE_NCTRLP
  If the degree is greater or equals to the number of control points.
  TS_NUM_KNOTS
  If the number of knots does not match to the number of control points
  plus the degree of the spline.
  TS_KNOTS_DECR
  If the knot vector is decreasing.
  TS_MULTIPLICITY
  If there is a knot with multiplicity greater than order.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_parse_json(json := input_json; spline := input_spline; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2542) · [tinyspline.h:2572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2572)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_c87a34de1164300d).

- [`math\spline\ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L35931)

  Saves `spline` as JSON ASCII file.

  **Результат:** TS_SUCCESS
  On success.
  TS_IO_ERROR
  If an error occurred while saving `spline.`
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_save(spline := input_spline; path := input_path; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2576) · [tinyspline.h:2593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_204054b3e0e0b02f).

- [`math\spline\ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L36041)

  Extracts a sub-spline from `spline` with respect to the given domain <tt>[knot0, knot1]</tt>. The knots `knot0` and `knot1` must lie within the domain of `spline` and must not be equal according to ::ts_knots_equal. However, `knot0` can be greater than `knot1.` In this case, the control points of the sub-spline are reversed.

  **Результат:** TS_SUCCESS
  On success.
  TS_U_UNDEFINED
  If `spline` is not defined at `knot0` or `knot1.`
  TS_NO_RESULT
  If `knot0` and `knot1` are equal according to ::ts_knots_equal.
  TS_MALLOC
  If memory allocation failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_sub_spline(spline := input_spline; knot0 := input_knot0; knot1 := input_knot1; sub := input_sub; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2043) · [tinyspline.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2072)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_cba29c1ba89ed05a).

- [`math\spline\ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L36061)

  Straightens the control points of `spline` according to `beta` (0 yields a line connecting the first and the last control point; 1 keeps the original shape). The value of `beta` is clamped to [0, 1]. If `spline` != `out`, the internal state of `spline` is not modified, that is, `out` is a new, independent ::tsBSpline instance.

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_tension(spline := input_spline; beta := input_beta; out := input_out; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2300) · [tinyspline.h:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_7f3c3fef0d0b83dd).

- [`math\spline\ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L36244)

  Serializes `spline` to a null-terminated JSON string and stores the result in `json.`

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_bspline_to_json(spline := input_spline; json := input_json; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2522) · [tinyspline.h:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b989097404b3469d).

<a id="example-capi_b9568333041150bd"></a>
#### Шаблон вызова: `math\spline\ts_bspline_degree`

Чтение степени подготовленного кубического сплайна.

Для этого вызова вызывающий код подготавливает значения DATA, описанные ниже. Шаблон использует уже созданные нативные ресурсы и буферы; их время жизни охватывает вызов.

```lm2
Examples:
    usage:
        c.lmx_base_tinyspline_readonly_tsBSpline_c3bb39b578: spline
        return: size_t
        run:
            return: math\spline\ts_bspline_degree(spline := spline)
```

Нативные входы этого примера:

| Аргумент | Значение и смысл |
| --- | --- |
| `spline` | A successfully constructed tsBSpline with 4 control points, dimension 2, degree 3 and clamped knots. |

Условия этого примера:

- Construct the valid spline with ts_bspline_new and retain it through the query; free it with ts_bspline_free afterward.

Проверка ожидает нативный результат: `3`.

[Пример LMX](../../docs/core_catalog/bindings/base_tinyspline.help.lm2#L46) · [Проверка LMX](../../docs/core_catalog/bindings/base_tinyspline.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

<a id="family-numeric-helper-2"></a>
### Числовые вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `dim` | Векторы из dim координат для расстояний, нормализации и интерполяции. |
| `out` | Массив dim координат результата. |
| `val`, `w` | Скалярный множитель или вес выбранной векторной операции. |
| `arr`, `num`, `buf` | Массив чисел, его длина и выходной буфер вспомогательной операции. |

- [`math\spline\ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L36867)

  Fills the given array `arr` with `val.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_arr_fill(arr := input_arr; num := input_num; val := input_val)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3075) · [tinyspline.h:3086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_aefed93ad97c6831).

- [`math\spline\ts_distance`](../../docs/core_catalog/bindings/math.lm2#L36513)

  Returns the euclidean distance of the points `x` and `y.`

  **Результат:** The euclidean distance of the points `x` and `y.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_distance(x := input_x; y := input_y; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3090) · [tinyspline.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_11cf973f7a63348a).

- [`math\spline\ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L36819)

  Initializes vector `out` with `x` and `y.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec2_init(out := input_out; x := input_x; y := input_y)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2646) · [tinyspline.h:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2659)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_923e11b4323d2be7).

- [`math\spline\ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L36785)

  Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `2`). If `dim` is less than \c 2, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `2`) are ignored.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec2_set(out := input_out; x := input_x; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2706) · [tinyspline.h:2722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_71da2152710458bf).

- [`math\spline\ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L36452)

  Computes the cross product (also known as vector product or directed area product) of the vectors `x` and `y.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec3_cross(x := input_x; y := input_y; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2854) · [tinyspline.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2868)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8519118d6296158d).

- [`math\spline\ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L36835)

  Initializes vector `out` with `x`, `y`, and `z.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec3_init(out := input_out; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2663) · [tinyspline.h:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2678)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_f378123879926c64).

- [`math\spline\ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L36795)

  Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `3`). If `dim` is less than \c 3, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `3`) are ignored.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec3_set(out := input_out; x := input_x; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2726) · [tinyspline.h:2742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_8a20ae5ad8133ebe).

- [`math\spline\ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L36853)

  Initializes vector `out` with `x`, `y`, `z`, and `w.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec4_init(out := input_out; x := input_x; y := input_y; z := input_z; w := input_w)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2683) · [tinyspline.h:2700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2700)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_dbe6ab8567f68cdb).

- [`math\spline\ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L36805)

  Copies the values of vector `x` (a vector with dimensionality `dim`) to vector `out` (a vector with dimensionality `4`). If `dim` is less than \c 4, the remaining values of `out` are set to `0.` Excess values in `x` (i.e., `dim` is greater than `4`) are ignored.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec4_set(out := input_out; x := input_x; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2746) · [tinyspline.h:2762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2762)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_5b2487291c05da22).

- [`math\spline\ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L36538)

  Adds vector `y` to vector `x` and stores the result in vector `out.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec_add(x := input_x; y := input_y; dim := input_dim; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2766) · [tinyspline.h:2780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b3777778aa982c37).

- [`math\spline\ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L36473)

  Computes the angle in degrees between the vectors `x` and `y.` The angle returned is unsigned, that is, the smaller of the two possible angles is computed. The nullable parameter `buf` servers as a buffer in case `x` or y (or both) are not normalized. If `buf` is `NULL`, it is expected that x and `y` are already normalized. If `buf` is not `NULL`, a storage twice the size of `dim` is expected in which the normalized vectors of `x` and `y` are stored.

  **Результат:** The angle between `x` and \y with <tt>0.0 <= angle <= 180.0</tt>.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec_angle(x := input_x; y := input_y; buf := input_buf; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2825) · [tinyspline.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2849)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_2cf94013f85c7b9c).

- [`math\spline\ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L36522)

  Computes the dot product (also known as scalar product) of the vectors `x` and `y.`

  **Результат:** The dot product of `x` and \y.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec_dot(x := input_x; y := input_y; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2805) · [tinyspline.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_ad6807bb3254aaed).

- [`math\spline\ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L36610)

  Determines the length of vector `x.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec_mag(x := input_x; dim := input_dim)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2891) · [tinyspline.h:2902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_f9d257dbf8abb87c).

- [`math\spline\ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L36626)

  Multiplies vector `x` with scalar `val` and stores the result in vector \p out.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec_mul(x := input_x; dim := input_dim; val := input_val; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2905) · [tinyspline.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_4cf8935b54fa8dfb).

- [`math\spline\ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L36640)

  Normalizes vector `x.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec_norm(x := input_x; dim := input_dim; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2872) · [tinyspline.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2887)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_36c6b931971c960a).

- [`math\spline\ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L36547)

  Subtracts vector `y` from vector `x` and stores the result in vector \p out.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_vec_sub(x := input_x; y := input_y; dim := input_dim; out := input_out)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2785) · [tinyspline.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2800)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_17a52aac4cc7c273).

<a id="family-evaluation-2"></a>
### Результат вычисления сплайна

| Аргументы | Назначение и использование |
| --- | --- |
| `net`, `src` | Результат De Boor, из которого читают размерность, узел, точки и вычисленное значение. |
| `dest`, `result` | Назначение копирования или массив результата. Формы `_ptr` возвращают внутренний массив; копирующие getters выделяют отдельный массив. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math\spline\ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L36405)

  Creates a deep copy of `src` and stores the copied data in `dest.` `src` and `dest` can be the same instance.

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_copy(src := input_src; dest := input_dest; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1543) · [tinyspline.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_0226c6eb97a130a3).

- [`math\spline\ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L35717)

  Returns the dimensionality of `net`, that is, the number of components of its points (::ts_deboornet_points) and result (::ts_deboornet_result). One-dimensional nets are possible, albeit their benefit might be questionable.

  **Результат:** The dimensionality of `net` (>= 1).

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_dimension(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1356) · [tinyspline.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1368)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_4c3418ee73e68b5b).

- [`math\spline\ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L36945)

  Releases the data of `net.` After calling this function, the data of `net` points to NULL.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_free(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1581) · [tinyspline.h:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_c122e749cb3877d8).

- [`math\spline\ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L35724)

  Returns the index of the knot of `net.`

  **Результат:** The index [u_k, u_k+1) with `u` being the knot of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_index(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1321) · [tinyspline.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_89c6be87f7acbfb0).

- [`math\spline\ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L36912)

  Creates a new net whose data points to NULL.

  **Результат:** A new net whose data points to NULL.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_init()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Источник: [tinyspline.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1534) · [tinyspline.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b573617556259361).

- [`math\spline\ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L35738)

  Returns the length of the result array of `net.`

  **Результат:** The length of the result array of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_len_result(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1440) · [tinyspline.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1449)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_82f91564951781e9).

- [`math\spline\ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L36958)

  Moves the ownership of the data of `src` to `dest.` After calling this function, the data of `src` points to NULL. Does not release the data of \p dest. `src` and `dest` can be the same instance (in this case, the data of src remains).

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_move(src := input_src; dest := input_dest)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1566) · [tinyspline.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_b9943cd4b522823b).

- [`math\spline\ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L35745)

  Returns the multiplicity of the knot of `net.`

  **Результат:** The multiplicity of the knot of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_multiplicity(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1332) · [tinyspline.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1341)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_327a15fa40419f0a).

- [`math\spline\ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L35766)

  Returns the number of points in the result array of `net` (1 <= num_result <= 2).

  **Результат:** The number of points in the result array of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_result(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1451) · [tinyspline.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_ae9eb1c9b5d8f34f).

- [`math\spline\ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L36438)

  Returns a deep copy of the result of `net.`

  **Результат:** TS_SUCCESS
  On success.
  TS_MALLOC
  If allocating memory failed.

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_result(net := input_net; result := input_result; status := input_status)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1491) · [tinyspline.h:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1507)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_12a3d0efd1a73671).

- [`math\spline\ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L35694)

  Returns the pointer to the result array of `net.` Note that the return type of this function is `const` for a reason. Clients should only read the returned array. When suppressing the constness and writing to the array against better knowledge, the client is on its own with regard to the consistency of the internal state of `net.` To obtain a copy of the result of `net`, use ::ts_deboornet_result.

  **Результат:** Pointer to the result array of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_result_ptr(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1475) · [tinyspline.h:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_ee9a252266b30df6).

- [`math\spline\ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L35782)

  Returns the size of the result array of `net.` This function may be useful when copying results using `memcpy` or `memmove.`

  **Результат:** TS_SUCCESS
  The size of the result array of `net.`

  **Форма вызова:**

  ```lm2
  math\spline\tinyspline\ts_deboornet_sof_result(net := input_net)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Источник: [tinyspline.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1463) · [tinyspline.h:1473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1473)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_5b523ea906c4d164).

[Все группы операторов](../operators.ru.md)
