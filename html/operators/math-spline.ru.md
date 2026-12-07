# Сплайны

Сплайны — библиотека TinySpline.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\spline`.

Сплайн задаётся степенью, размерностью, узлами и контрольными точками. Сначала создайте или интерполируйте сплайн, затем вычисляйте значения и производные; объект результата вычисления освобождается отдельно от самого сплайна.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySpline | [Справка](../../docs/core_catalog/bindings/base_tinyspline.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L35630) | Построение и вычисление B-сплайнов, операции с узлами и контрольными точками. |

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

- [`math\spline\ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L36062)

  Пытается найти точку P на `spline` такую, что:

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если размер контрольных точек `spline` <= `index.`
  TS_NO_RESULT
  Если `persnickety` включен (!= 0) и нет точки P, удовлетворяющей условию расстояния.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L36062):**

  ```lm2
  math\spline\tinyspline\ts_bspline_bisect(input_spline input_value input_epsilon input_persnickety input_index input_ascending input_max_iter input_net input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1817](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1817) · [tinyspline.h:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_a837e2c0527b211c).

- [`math\spline\ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L36126)

  Оценивает `spline` как `knot` и сохраняет результат (см.::tsDeBoorNet) в net.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен в `knot.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L36126):**

  ```lm2
  math\spline\tinyspline\ts_bspline_eval(input_spline input_knot input_net input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1721](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1721) · [tinyspline.h:1741](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1741)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_37afc99e7f92c7fc).

- [`math\spline\ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L35960)

  Оценивает `spline` в каждом узле в `knots` и сохраняет вычисленные точки (см. ::ts_deboornet_result) в `points.`. Если `knots` содержит один или несколько узлов, в которых `spline` является разрывным, берется только первая точка соответствующего результата оценки. После вызова этой function \p Points содержит ровно \code num * ts_bspline_dimension(spline) \endcode значения.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен ни в одном из значений узла в `us.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L35960):**

  ```lm2
  math\spline\tinyspline\ts_bspline_eval_all(input_spline input_knots input_num input_points input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1746) · [tinyspline.h:1777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1777)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_a0ea985dde9d99b2).

- [`math\spline\ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L36413)

  Возвращает узел `spline` по адресу `index.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если `index` находится вне диапазона.

  **Форма вызова [`ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L36413):**

  ```lm2
  math\spline\tinyspline\ts_bspline_knot_at(input_spline input_index input_knot input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:960](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L960) · [tinyspline.h:977](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_5170e724aa0e6df2).

- [`math\spline\ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L36380)

  Генерирует последовательность различных узлов `num`, передает эту последовательность в ::ts_bspline_eval_all и сохраняет результирующие точки в `points.`. Последовательность узлов генерируется с использованием ::ts_bspline_uniform_knot_seq. Если \p num равен 0, в качестве резервного используется значение по умолчанию `100`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L36380):**

  ```lm2
  math\spline\tinyspline\ts_bspline_sample(input_spline input_num input_points input_actual_num input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1783](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1783) · [tinyspline.h:1811](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1811)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_fac91a60d66a3c93).

<a id="purpose-derivatives"></a>
## Производные

| Аргументы | Назначение и использование |
| --- | --- |
| `spline`, `n` | Исходный сплайн и порядок производной. |
| `epsilon` | Допуск при проверке совпадающих точек/узлов. |
| `deriv`, `status` | Выходной сплайн производной и подробный статус. |

- [`math\spline\ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L36358)

  Возвращает производную порядка `n` от `spline` как instance ::tsBSpline. Производная spline `s` степени `d` (`d` > 0) с `m` control points и `n` knots — другой spline `s`' степени `d`-1 с `m`-1 control points и `n`-2 knots, определённый на `s` следующим образом:

  **Результат:** TS_SUCCESS Об успехе.
  TS_UNDERIVABLE Если `spline` разрывается во внутреннем узле и расстояние между соответствующими точками больше `epsilon.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L36358):**

  ```lm2
  math\spline\tinyspline\ts_bspline_derive(input_spline input_n input_epsilon input_deriv input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2175) · [tinyspline.h:2228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2228)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_cc7b674cff9a5f6d).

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

- [`math\spline\ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L36815)

  Устанавливает узел `spline` на `index.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если `index` находится вне диапазона.
  TS_KNOTS_DECR Если установка узла `index` приводит к уменьшению вектора узла.
  TS_MULTIPLICITY Если установка узла по адресу `index` приводит к получению вектора узла, содержащего

  **Форма вызова [`ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L36815):**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_knot_at(input_spline input_index input_knot input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1039) · [tinyspline.h:1061](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1061)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_af9820033ee8c061).

- [`math\spline\ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L36795)

  Устанавливает контрольную точку `spline` на `index.`. Создает глубокую копию ctrlp.

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если `index` находится вне диапазона.

  **Форма вызова [`ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L36795):**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_control_point_at(input_spline input_index input_ctrlp input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:874](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L874) · [tinyspline.h:894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L894)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_82a94117953eb0b9).

- [`math\spline\ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L36310)

  Возвращает pointer на контрольную точку `spline` по адресу `index.`. Обратите внимание, что type выходного parameter `ctrlp` не зря равен `const`. Клиенты должны только читать возвращенный array. При подавлении константности \p ctrlp и записи в array для получения более подробной информации клиент остается сам по себе в отношении согласованности внутреннего состояния \p сплайна. Если одну из контрольных точек сплайна необходимо изменить, используйте ::ts_bspline_set_control_points, чтобы скопировать новую контрольную точку в сплайн.

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если `index` находится вне диапазона.

  **Форма вызова [`ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L36310):**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_point_at_ptr(input_spline input_index input_ctrlp input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:827](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L827) · [tinyspline.h:850](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L850)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_e19fa71767afcd8f).

- [`math\spline\ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L36258)

  Возвращает глубокую копию контрольных точек `spline.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L36258):**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_points(input_spline input_ctrlp input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:807](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L807) · [tinyspline.h:823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_6f87a8888e8bc9cd).

- [`math\spline\ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L35643)

  Возвращает pointer на array контрольных точек `spline.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно обеспечивает согласованность внутреннего состояния `spline.`. Если необходимо изменить контрольные точки сплайна, используйте ::ts_bspline_control_points для получения копии array контрольных точек и ::ts_bspline_set_control_points для копирования измененных значений обратно в сплайн.

  **Результат:** pointer на array контрольных точек `spline.`.

  **Форма вызова [`ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L35643):**

  ```lm2
  math\spline\tinyspline\ts_bspline_control_points_ptr(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:789](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L789) · [tinyspline.h:805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L805)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_84de9b6415bcccab).

- [`math\spline\ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36435)

  function быстрого доступа для ::ts_chord_lengths_equidistant_knot_seq. Порядок parameter (в частности, `num_samples` после `knots`) приведен в соответствие с ::ts_bspline_uniform_knot_seq, чтобы пользователям было проще заменить один вызов другим.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36435):**

  ```lm2
  math\spline\tinyspline\ts_bspline_equidistant_knot_seq(input_spline input_num input_knots input_num_samples input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2094](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2094) · [tinyspline.h:2119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2119)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_3187c083f3c9565d).

- [`math\spline\ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L36194)

  Вставляет `knot` `num` times в вектор узла `spline.`. Операция завершится неудачно, если `result` будет иметь недопустимый вектор узла (т. е. кратность(узел) > порядок(результат)). Если `spline` != `result`, внутреннее состояние `spline` не изменяется, то есть `result` является новым, независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `knot` не находится в домене `spline.`
  TS_MULTIPLICITY
  Если кратность `knot` в `spline` плюс `num` больше порядка `spline.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L36194):**

  ```lm2
  math\spline\tinyspline\ts_bspline_insert_knot(input_spline input_knot input_num input_result input_k input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2234) · [tinyspline.h:2264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0e97972d6b897f17).

- [`math\spline\ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L36274)

  Возвращает глубокую копию узлов `spline.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L36274):**

  ```lm2
  math\spline\tinyspline\ts_bspline_knots(input_spline input_knots input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:940](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L940) · [tinyspline.h:956](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L956)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_522631c370b9ea3e).

- [`math\spline\ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L35652)

  Возвращает pointer на вектор узла `spline.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более полной информации клиент сам обеспечивает согласованность внутреннего состояния `spline.`. Если необходимо изменить вектор узла сплайна, используйте ::ts_bspline_knots для получения копии вектора узла и ::ts_bspline_set_knots для копирования измененных значений обратно в сплайн.

  **Результат:** pointer на вектор узла `spline.`

  **Форма вызова [`ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L35652):**

  ```lm2
  math\spline\tinyspline\ts_bspline_knots_ptr(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L922) · [tinyspline.h:938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_d4dc7982c5ac9af7).

- [`math\spline\ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L35678)

  Возвращает длину array контрольных точек `spline.`.

  **Результат:** Длина array контрольных точек `spline.`.

  **Форма вызова [`ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L35678):**

  ```lm2
  math\spline\tinyspline\ts_bspline_len_control_points(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:755](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L755) · [tinyspline.h:764](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L764)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_e52f4f9af1a708ed).

- [`math\spline\ts_bspline_new_with_control_points`](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_24c2519de7526684)

  Создаёт новый сплайн с заданными контрольными точками, переданными как varargs, и сохраняет результат в `spline.` У любого сплайна есть хотя бы одна контрольная точка размерности не менее одного, поэтому первая компонента первой контрольной точки передаётся именованным parameter. Из-за устройства varargs в C последний именованный parameter не может иметь type float. Поэтому `first` имеет type double, а не ::tsReal.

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

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_24c2519de7526684).

- [`math\spline\ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L35685)

  Возвращает количество контрольных точек `spline.`.

  **Результат:** Количество точек управления `spline.`

  **Форма вызова [`ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L35685):**

  ```lm2
  math\spline\tinyspline\ts_bspline_num_control_points(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L766) · [tinyspline.h:775](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L775)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7b197ea5261c1951).

- [`math\spline\ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L35692)

  Возвращает количество узлов `spline.`.

  **Результат:** Количество узлов `spline.`

  **Форма вызова [`ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L35692):**

  ```lm2
  math\spline\tinyspline\ts_bspline_num_knots(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:899](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L899) · [tinyspline.h:908](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L908)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0e7bd610b395c7f5).

- [`math\spline\ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L36761)

  Устанавливает контрольные точки `spline.`. Создает глубокую копию `ctrlp.`.

  **Результат:** TS_SUCCESS Об успехе.

  **Форма вызова [`ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L36761):**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_control_points(input_spline input_ctrlp input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:855](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L855) · [tinyspline.h:870](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L870)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_6940683127885d1b).

- [`math\spline\ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L36777)

  Устанавливает узлы `spline.`. Создает глубокую копию `knots.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_KNOTS_DECR Если вектор узла уменьшается.
  TS_MULTIPLICITY Если есть узел с кратностью > заказывайте

  **Форма вызова [`ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L36777):**

  ```lm2
  math\spline\tinyspline\ts_bspline_set_knots(input_spline input_knots input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:982](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L982) · [tinyspline.h:1001](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1001)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8c03d25cc10c2567).

- [`math\spline\ts_bspline_set_knots_varargs`](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d76819be90614b1f)

  Устанавливает узлы `spline`, поставляемые как переменные аргументы. Поскольку все сплайны имеют как минимум два узла, первые два узла имеют именованный parameter. Обратите внимание, что по замыслу varargs в C последний именованный parameter не должен быть float. Таким образом, knot1 имеет type double вместо ::tsReal.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.
  TS_KNOTS_DECR Если вектор узла уменьшается.
  TS_MULTIPLICITY Если есть узел с кратностью > заказывайте

  **Форма вызова `ts_bspline_set_knots_varargs`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  Источник: [tinyspline.h:1005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1005) · [tinyspline.h:1033](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1033)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_d76819be90614b1f).

- [`math\spline\ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L35707)

  Возвращает размер array контрольных точек `spline.`. Эта function может быть полезна при копировании контрольных точек с помощью `memcpy` или `memmove.`.

  **Результат:** Размер array контрольных точек `spline.`.

  **Форма вызова [`ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L35707):**

  ```lm2
  math\spline\tinyspline\ts_bspline_sof_control_points(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:777](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L777) · [tinyspline.h:787](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L787)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7a6f044689f7e607).

- [`math\spline\ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L35715)

  Возвращает размер array узлов `spline.`. Эта function может быть полезна при копировании узлов с использованием `memcpy` или `memmove.`.

  **Результат:** TS_SUCCESS Размер узла array `spline.`

  **Форма вызова [`ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L35715):**

  ```lm2
  math\spline\tinyspline\ts_bspline_sof_knots(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:910](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L910) · [tinyspline.h:920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0c096a11049bf1f0).

- [`math\spline\ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L36149)

  Разбивает `spline` на `knot.`. То есть `knot` вставляется в `spline` \c n раз так, что кратность `knot` равна порядку сплайна. Если `spline` != `split`, внутреннее состояние `spline` не изменяется, то есть `split` является новым, независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен в `knot.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L36149):**

  ```lm2
  math\spline\tinyspline\ts_bspline_split(input_spline input_knot input_split input_k input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2270) · [tinyspline.h:2294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2294)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_01f096ef287d5061).

- [`math\spline\ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L36212)

  Разлагает `spline` на последовательность кривых Безье, разделяя ее на каждом внутреннем узле. Если `spline` != `beziers`, внутреннее состояние сплайна \p не изменяется, то есть `beziers` является новым, независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L36212):**

  ```lm2
  math\spline\tinyspline\ts_bspline_to_beziers(input_spline input_beziers input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2368) · [tinyspline.h:2386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_916c92613fb4dca3).

- [`math\spline\ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36395)

  Генерирует последовательность узлов `num` с равномерным распределением. `Uniform` означает, что последовательные узлы в `knots` имеют одинаковое расстояние.

  **Форма вызова [`ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36395):**

  ```lm2
  math\spline\tinyspline\ts_bspline_uniform_knot_seq(input_spline input_num input_knots)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2078) · [tinyspline.h:2090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2090)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7da49a458f204949).

<a id="family-numeric-helper"></a>
### Числовые вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `knots`, `lengths`, `num` | Параметры сплайна, соответствующие накопленные длины и число записей таблицы. |
| `knot`, `len`, `t`, `knot_seq`, `num_knot_seq` | Искомый параметр/длина или нормированная доля длины; массив выходных параметров и его размер. |
| `x`, `y`, `status` | Входные значения сравнения и место для подробного статуса. |

- [`math\spline\ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36543)

  Генерирует последовательность узлов `num_knot_seq` с равноотстоящим распределением. Эквидистантность означает, что точки, рассчитанные по последовательным узлам в \p knot_seq, имеют одинаковое расстояние вдоль сплайна. Это также известно как «репараметризация по длине дуги».

  **Результат:** TS_SUCCESS Об успехе.
  TS_NO_RESULT Если `num` — `0.`

  **Форма вызова [`ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L36543):**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_equidistant_knot_seq(input_knots input_lengths input_num input_num_knot_seq input_knot_seq input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:3016](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3016) · [tinyspline.h:3043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3043)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_ff2f536d6bf71f54).

- [`math\spline\ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L36618)

  Сопоставляет `len` с узлом `k` так, что <tt>ts_bspline_eval(..., k ...)</tt> дает точку, длина которой по отношению к <tt>knots[0]</tt>,  близка к len. Обратите внимание, что `len` привязан к домену `lengths.`. Домен результата `knot` — <tt>[knots[0], nodes[num-1]]</tt>.

  **Результат:** :TS_NO_RESULT, если `num` равен `0.`

  TS_SUCCESS
  При успехе.
  TS_NO_RESULT Если `num` — `0.`

  **Форма вызова [`ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L36618):**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_length_to_knot(input_knots input_lengths input_num input_len input_knot input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2935) · [tinyspline.h:2972](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2972)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_41cfd8d301e8c6d3).

- [`math\spline\ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L36643)

  То же, что ::ts_chord_lengths_length_to_knot, за исключением того, что эта function принимает parameter длины хорды `t` с доменом [0, 1] (clamped), который указывает подлежащую оценке относительную долю общей длины (<tt>lengths[num-1]</tt>).

  **Результат:** TS_SUCCESS Об успехе.
  TS_NO_RESULT Если `num` — `0.`

  **Форма вызова [`ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L36643):**

  ```lm2
  math\spline\tinyspline\ts_chord_lengths_t_to_knot(input_knots input_lengths input_num input_t input_knot input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2979) · [tinyspline.h:3009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_afc6e9ad862f41c0).

- [`math\spline\ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L35843)

  Возвращает информацию о том, равны ли узлы `x` и `y` относительно эпсилон-среды ::TS_KNOT_EPSILON (т. е. их расстояние равно <u>less</u>, чем ::TS_KNOT_EPSILON).

  **Результат:** 1 Если `x` и `y` равны.
  0 Если `x` и `y` не равны.

  **Форма вызова [`ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L35843):**

  ```lm2
  math\spline\tinyspline\ts_knots_equal(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:3057](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3057) · [tinyspline.h:3072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3072)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_469ec2746db6e862).

<a id="family-evaluation"></a>
### Результат вычисления сплайна

| Аргументы | Назначение и использование |
| --- | --- |
| `net` | Результат De Boor, из которого читают размерность, узел, точки и вычисленное значение. |
| `points` | Назначение копирования или массив результата. Формы `_ptr` возвращают внутренний массив; копирующие getters выделяют отдельный массив. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math\spline\ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L35751)

  Возвращает узел (иногда также называемый `u` или `t`) `net.`.

  **Результат:** Узел `net.`

  **Форма вызова [`ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L35751):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_knot(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1310) · [tinyspline.h:1319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1319)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_c8ff36c353804dc7).

- [`math\spline\ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L35777)

  Возвращает длину array точек `net.`.

  **Результат:** Длина array точек `net.`

  **Форма вызова [`ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L35777):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_len_points(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1370) · [tinyspline.h:1379](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1379)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_bd316808e8f29b56).

- [`math\spline\ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L35798)

  Возвращает количество вставок, необходимых для оценки узла сети.

  **Результат:** Число вставок, необходимых для оценки узла сети \p.

  **Форма вызова [`ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L35798):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_insertions(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1343) · [tinyspline.h:1354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_9dea3e64d3857fc3).

- [`math\spline\ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L35805)

  Возвращает количество баллов `net.`.

  **Результат:** Количество баллов `net.`

  **Форма вызова [`ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L35805):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_points(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1381) · [tinyspline.h:1390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_af70ee10e6bb6d9a).

- [`math\spline\ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L36468)

  Возвращает глубокую копию точек `net.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L36468):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_points(input_net input_points input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1420](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1420) · [tinyspline.h:1436](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1436)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_21321713ff2d87ff).

- [`math\spline\ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L35730)

  Возвращает pointer на array точек `net.`. Обратите внимание, что type возвращаемого значения этой function — `const` не просто так. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно следит за согласованностью внутреннего состояния `net.`. Чтобы получить копию точек `net`, используйте ::ts_deboornet_points.

  **Результат:** pointer на array точек `net.`

  **Форма вызова [`ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L35730):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_points_ptr(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1404](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1404) · [tinyspline.h:1418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_4ca3b621019c8fb2).

- [`math\spline\ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L35820)

  Возвращает размер array точек `net.`. Эта function может быть полезна при копировании точек с использованием `memcpy` или `memmove.`.

  **Результат:** Размер array точек `net.`

  **Форма вызова [`ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L35820):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_sof_points(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1392](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1392) · [tinyspline.h:1402](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1402)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_1fd79a9387494c7a).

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

- [`math\spline\ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L36745)

  Интерполирует кубический сплайн с естественными конечными условиями. Более подробную информацию см.:

  **Результат:** TS_SUCCESS Об успехе.
  TS_DIM_ZERO Если `dimension` — 0.
  TS_NUM_POINTS
  Если `num_points` — 0.
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L36745):**

  ```lm2
  math\spline\tinyspline\ts_bspline_interpolate_cubic_natural(input_points input_num_points input_dimension input_spline input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1604](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1604) · [tinyspline.h:1645](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1645)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_22bf8697fa005b0a).

- [`math\spline\ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L36723)

  Интерполирует кусочно-кубический сплайн путем перевода заданных контрольных точек катмулл-рома в последовательность кривых Безье. Чтобы избежать деления на ноль, отфильтровываются последовательные контрольные точки с расстоянием, меньшим или равным \p эпсилон. Если результирующая последовательность содержит только одну точку, создается кубическая точка (т. е. сплайн с четырьмя одинаковыми контрольными точками). При желании можно указать первую и последнюю контрольную точку (см. `first` и `last`).

  **Результат:** TS_SUCCESS Об успехе.
  TS_DIM_ZERO Если `dimension` — 0.
  TS_NUM_POINTS
  Если `num_points` — 0.
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L36723):**

  ```lm2
  math\spline\tinyspline\ts_bspline_interpolate_catmull_rom(input_points input_num_points input_dimension input_alpha input_first input_last input_epsilon input_spline input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1651](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1651) · [tinyspline.h:1702](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1702)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_894237e6d03e2d01).

- [`math\spline\ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L36335)

  Повышает степень `spline` на `amount` и сохраняет результат в повышенном. Если `spline` != `elevated`, внутреннее состояние `spline` не изменяется, то есть `elevated` является новым, независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L36335):**

  ```lm2
  math\spline\tinyspline\ts_bspline_elevate_degree(input_spline input_amount input_epsilon input_elevated input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2390](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2390) · [tinyspline.h:2418](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_d523bff22a06794d).

- [`math\spline\ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L36030)

  Изменяет сплайны `s1` и `s2` так, чтобы они имели одинаковую степень и количество контрольных точек/узлов (без изменения формы `s1` и s2). Полученные сплайны сохраняются в `s1_out` и `s2_out.`. Если s1 != `s1_out`, внутреннее состояние `s1` не изменяется, то есть s1_out является новым независимым instance ::tsBSpline. То же самое справедливо для s2 и `s2_out.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L36030):**

  ```lm2
  math\spline\tinyspline\ts_bspline_align(input_s1 input_s2 input_epsilon input_s1_out input_s2_out input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2424) · [tinyspline.h:2454](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2454)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7b6db2ab32a288d0).

- [`math\spline\ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L36002)

  Вычисляет совокупные длины хорд точек заданных узлов. Обратите внимание, что первая длина (т. е. <tt>lengths[0]</tt>) ) всегда равна `0`, даже если минимум домена `spline` меньше первого узла (т. е. <tt>knots[0]</tt>). ). Кроме того, возвращаемые длины могут быть неточно, если `spline` является разрывным (т. е. кратность одного из внутренних узлов равна порядку сплайна) с неравными точками оценки - в таком случае в расчет включается только первый результат оценки.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен ни в одном из узлов в `knots.`
  TS_KNOTS_DECR
  , Если `knots` не монотонно возрастает.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L36002):**

  ```lm2
  math\spline\tinyspline\ts_bspline_chord_lengths(input_spline input_knots input_num input_lengths input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2005](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2005) · [tinyspline.h:2037](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2037)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_c5e2a8abe1aefce7).

- [`math\spline\ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L35937)

  Вычисляет последовательность трехмерных frame (см. ::tsFrame) для сплайна `spline.`. Положение frame соответствует узлам в \p узлах. Реализация основана на:

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L35937):**

  ```lm2
  math\spline\tinyspline\ts_bspline_compute_rmf(input_spline input_knots input_num input_has_first_normal input_frames input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1922) · [tinyspline.h:1998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1998)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b32bba86cf117101).

- [`math\spline\ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L36227)

  Создает глубокую копию `src` и сохраняет скопированные данные в `dest.` `src` , причем `dest` может быть одним и тем же instance.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L36227):**

  ```lm2
  math\spline\tinyspline\ts_bspline_copy(input_src input_dest input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1179) · [tinyspline.h:1198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1198)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0eae1124a01e6d90).

- [`math\spline\ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L35663)

  Возвращает степень `spline.`.

  **Результат:** Степень `spline.`

  **Форма вызова [`ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L35663):**

  ```lm2
  math\spline\tinyspline\ts_bspline_degree(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:720](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L720) · [tinyspline.h:729](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b9568333041150bd).

- [`math\spline\ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L35671)

  Возвращает размерность `spline`, то есть количество компонентов его контрольных точек (::ts_bspline_control_points). Одномерные сплайны возможны, хотя их польза может быть сомнительной.

  **Результат:** Размер `spline` (>= 1).

  **Форма вызова [`ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L35671):**

  ```lm2
  math\spline\tinyspline\ts_bspline_dimension(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L742) · [tinyspline.h:753](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L753)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8404a984ba4244d3).

- [`math\spline\ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L36241)

  Возвращает домен `spline.`.

  **Форма вызова [`ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L36241):**

  ```lm2
  math\spline\tinyspline\ts_bspline_domain(input_spline input_min input_max)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1883](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1883) · [tinyspline.h:1894](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1894)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_72e6f7af0c67fd49).

- [`math\spline\ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L36968)

  Освобождает данные `spline.`. После вызова этой function данные сплайна \p указывают на NULL.

  **Форма вызова [`ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L36968):**

  ```lm2
  math\spline\tinyspline\ts_bspline_free(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1217) · [tinyspline.h:1225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1225)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8657027055ba7ff5).

- [`math\spline\ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L36948)

  Создает новый сплайн, данные которого указывают на NULL.

  **Результат:** Новый сплайн, данные которого указывают на NULL.

  **Форма вызова [`ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L36948):**

  ```lm2
  math\spline\tinyspline\ts_bspline_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tinyspline.h:1089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1089) · [tinyspline.h:1096](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1096)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_f4652f5971a4ed11).

- [`math\spline\ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L36168)

  Проверяет, меньше ли расстояние между конечными точками `spline` или равно `epsilon` для первых производных 'ts_bspline_degree - 1' (начиная с нулевой производной).

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L36168):**

  ```lm2
  math\spline\tinyspline\ts_bspline_is_closed(input_spline input_epsilon input_closed input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1898](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1898) · [tinyspline.h:1917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_a4d026b7b3872551).

- [`math\spline\ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L35884)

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

  **Форма вызова [`ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L35884):**

  ```lm2
  math\spline\tinyspline\ts_bspline_load(input_path input_spline input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2597](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2597) · [tinyspline.h:2629](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2629)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_d30a210085c3ff5b).

- [`math\spline\ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L35911)

  Интерполирует между `origin` и `target` относительно parameter времени `t` (домен: [0, 1]; , при необходимости фиксируется). Результирующий сплайн сохраняется в `out.`. Поскольку следует ожидать, что эта function будет вызываться несколько раз подряд (например, для плавного перехода от одного сплайна к другому), memory для `out` выделяется только в том случае, если она указывает на NULL или если ее необходимо увеличить для хранения результата интерполяции (что может произойти только в случае, если `origin` или `target` — или оба — были изменены с момента последнего вызова). Таким образом, эту function можно использовать следующим образом:

  **Результат:** [out] TS_SUCCESS
  Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L35911):**

  ```lm2
  math\spline\tinyspline\ts_bspline_morph(input_origin input_target input_t input_epsilon input_out input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2461) · [tinyspline.h:2504](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2504)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_1c956098b7f6f2cd).

- [`math\spline\ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L36981)

  Переносит право собственности на данные `src` на `dest.`. После вызова этой function данные `src` указывают на NULL. Не освобождает данные \p dest. `src` и `dest` могут быть одним и тем же instance (в этом случае данные src остаются).

  **Форма вызова [`ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L36981):**

  ```lm2
  math\spline\tinyspline\ts_bspline_move(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1202](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1202) · [tinyspline.h:1214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1214)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_503dc6452e631239).

- [`math\spline\ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L36937)

  Создает новый сплайн и сохраняет результат в `spline.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_DIM_ZERO Если `dimension` — это `0.`
  TS_DEG_GE_NCTRLP
  If `degree` >= `num_control_points.`
  TS_NUM_KNOTS
  Если `type` — ::TS_BEZIERS и (`num_control_points` % `degree` + 1) != 0.
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L36937):**

  ```lm2
  math\spline\tinyspline\ts_bspline_new(input_num_control_points input_dimension input_degree input_type input_spline input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1098](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1098) · [tinyspline.h:1126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1126)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_9764fc9f72f28155).

- [`math\spline\ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L35699)

  Возвращает порядок (градус + 1) `spline.`.

  **Результат:** Заказ `spline.`

  **Форма вызова [`ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L35699):**

  ```lm2
  math\spline\tinyspline\ts_bspline_order(input_spline)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L731) · [tinyspline.h:740](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_69578d70d1f9f4d1).

- [`math\spline\ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L35864)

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

  **Форма вызова [`ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L35864):**

  ```lm2
  math\spline\tinyspline\ts_bspline_parse_json(input_json input_spline input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2542](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2542) · [tinyspline.h:2572](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2572)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_c87a34de1164300d).

- [`math\spline\ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L35977)

  Сохраняет `spline` как файл JSON ASCII .

  **Результат:** TS_SUCCESS Об успехе.
  TS_IO_ERROR Если при сохранении произошла ошибка `spline.`
  TS_MALLOC
  Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L35977):**

  ```lm2
  math\spline\tinyspline\ts_bspline_save(input_spline input_path input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2576](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2576) · [tinyspline.h:2593](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2593)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_204054b3e0e0b02f).

- [`math\spline\ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L36087)

  Извлекает подсплайн из `spline` относительно заданного домена <tt>[knot0, knot1]</tt>. Узлы `knot0` и `knot1` должны находиться в пределах домена `spline` и не должны быть равными согласно ::ts_knots_equal. Однако `knot0` может быть больше, чем `knot1.`. В этом случае контрольные точки субсплайна меняются местами.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен в `knot0` или `knot1.`
  TS_NO_RESULT
  Если `knot0` и `knot1` равны в соответствии с ::ts_knots_equal.
  TS_MALLOC
  Если memory allocation не удалось.

  **Форма вызова [`ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L36087):**

  ```lm2
  math\spline\tinyspline\ts_bspline_sub_spline(input_spline input_knot0 input_knot1 input_sub input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2043](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2043) · [tinyspline.h:2072](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2072)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_cba29c1ba89ed05a).

- [`math\spline\ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L36107)

  Выпрямляет контрольные точки `spline` в соответствии с `beta` (0 . Получает линию, соединяющую первую и последнюю контрольные точки; 1 сохраняет первоначальную форму). Значение `beta` фиксируется как [0, 1]. . Если `spline` != `out`, внутреннее состояние `spline` не изменяется, то есть `out` является новым независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L36107):**

  ```lm2
  math\spline\tinyspline\ts_bspline_tension(input_spline input_beta input_out input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2300) · [tinyspline.h:2363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7f3c3fef0d0b83dd).

- [`math\spline\ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L36290)

  Сериализует `spline` в string JSON с нулевым завершением и сохраняет результат в `json.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L36290):**

  ```lm2
  math\spline\tinyspline\ts_bspline_to_json(input_spline input_json input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2522](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2522) · [tinyspline.h:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b989097404b3469d).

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
            return: math\spline\ts_bspline_degree(spline)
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

- [`math\spline\ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L36913)

  Заполняет заданный array `arr` `val.`.

  **Форма вызова [`ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L36913):**

  ```lm2
  math\spline\tinyspline\ts_arr_fill(input_arr input_num input_val)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:3075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3075) · [tinyspline.h:3086](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_aefed93ad97c6831).

- [`math\spline\ts_distance`](../../docs/core_catalog/bindings/math.lm2#L36559)

  Возвращает евклидово расстояние между точками `x` и `y.`.

  **Результат:** Евклидово расстояние точек `x` и `y.`

  **Форма вызова [`ts_distance`](../../docs/core_catalog/bindings/math.lm2#L36559):**

  ```lm2
  math\spline\tinyspline\ts_distance(input_x input_y input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:3090](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3090) · [tinyspline.h:3103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L3103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_11cf973f7a63348a).

- [`math\spline\ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L36865)

  Инициализирует вектор `out` с помощью `x` и `y.`.

  **Форма вызова [`ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L36865):**

  ```lm2
  math\spline\tinyspline\ts_vec2_init(input_out input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2646](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2646) · [tinyspline.h:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2659)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_923e11b4323d2be7).

- [`math\spline\ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L36831)

  Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `2`). Если `dim` меньше \c 2, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `2`) игнорируются.

  **Форма вызова [`ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L36831):**

  ```lm2
  math\spline\tinyspline\ts_vec2_set(input_out input_x input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2706](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2706) · [tinyspline.h:2722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_71da2152710458bf).

- [`math\spline\ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L36498)

  Вычисляет векторное произведение (также известное как векторное произведение или произведение направленной площади) векторов `x` и `y.`.

  **Форма вызова [`ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L36498):**

  ```lm2
  math\spline\tinyspline\ts_vec3_cross(input_x input_y input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2854](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2854) · [tinyspline.h:2868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2868)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8519118d6296158d).

- [`math\spline\ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L36881)

  Инициализирует вектор `out` с помощью `x`, `y`,  и `z.`.

  **Форма вызова [`ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L36881):**

  ```lm2
  math\spline\tinyspline\ts_vec3_init(input_out input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2663](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2663) · [tinyspline.h:2678](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2678)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_f378123879926c64).

- [`math\spline\ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L36841)

  Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `3`). Если `dim` меньше \c 3, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `3`) игнорируются.

  **Форма вызова [`ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L36841):**

  ```lm2
  math\spline\tinyspline\ts_vec3_set(input_out input_x input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2726](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2726) · [tinyspline.h:2742](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2742)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8a20ae5ad8133ebe).

- [`math\spline\ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L36899)

  Инициализирует вектор `out` с помощью `x`, `y`, `z`,  и `w.`.

  **Форма вызова [`ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L36899):**

  ```lm2
  math\spline\tinyspline\ts_vec4_init(input_out input_x input_y input_z input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2683](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2683) · [tinyspline.h:2700](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2700)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_dbe6ab8567f68cdb).

- [`math\spline\ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L36851)

  Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `4`). Если `dim` меньше \c 4, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `4`) игнорируются.

  **Форма вызова [`ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L36851):**

  ```lm2
  math\spline\tinyspline\ts_vec4_set(input_out input_x input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2746](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2746) · [tinyspline.h:2762](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2762)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_5b2487291c05da22).

- [`math\spline\ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L36584)

  Добавляет вектор `y` к вектору `x` и сохраняет результат в векторе `out.`.

  **Форма вызова [`ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L36584):**

  ```lm2
  math\spline\tinyspline\ts_vec_add(input_x input_y input_dim input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2766](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2766) · [tinyspline.h:2780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b3777778aa982c37).

- [`math\spline\ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L36519)

  Вычисляет угол в градусах между векторами `x` и `y.` Угол возвращается без знака: выбирается меньший из двух возможных углов. parameter `buf`, который допускает NULL, задаёт buffer на случай, если `x`, y или оба вектора не нормализованы. Если `buf` равен `NULL`, предполагается, что x и `y` уже нормализованы. Если `buf` не равен `NULL`, он должен указывать на storage размером вдвое больше `dim`; туда записываются нормализованные векторы `x` и `y`.

  **Результат:** Угол между `x` и \y с <tt>0.0 <= angle <= 180.0</tt>.

  **Форма вызова [`ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L36519):**

  ```lm2
  math\spline\tinyspline\ts_vec_angle(input_x input_y input_buf input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2825](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2825) · [tinyspline.h:2849](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2849)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_2cf94013f85c7b9c).

- [`math\spline\ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L36568)

  Вычисляет скалярное произведение (также известное как скалярное произведение) векторов `x` и `y.`.

  **Результат:** Скалярное произведение `x` и \y.

  **Форма вызова [`ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L36568):**

  ```lm2
  math\spline\tinyspline\ts_vec_dot(input_x input_y input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2805](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2805) · [tinyspline.h:2821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_ad6807bb3254aaed).

- [`math\spline\ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L36656)

  Определяет длину вектора `x.`.

  **Форма вызова [`ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L36656):**

  ```lm2
  math\spline\tinyspline\ts_vec_mag(input_x input_dim)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2891](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2891) · [tinyspline.h:2902](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2902)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_f9d257dbf8abb87c).

- [`math\spline\ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L36672)

  Умножает вектор `x` на скаляр `val` и сохраняет результат в векторе \p out.

  **Форма вызова [`ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L36672):**

  ```lm2
  math\spline\tinyspline\ts_vec_mul(input_x input_dim input_val input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2905) · [tinyspline.h:2920](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2920)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_4cf8935b54fa8dfb).

- [`math\spline\ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L36686)

  Нормализует вектор `x.`

  **Форма вызова [`ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L36686):**

  ```lm2
  math\spline\tinyspline\ts_vec_norm(input_x input_dim input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2872) · [tinyspline.h:2887](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2887)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_36c6b931971c960a).

- [`math\spline\ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L36593)

  Вычитает вектор `y` из вектора `x` и сохраняет результат в векторе \p out.

  **Форма вызова [`ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L36593):**

  ```lm2
  math\spline\tinyspline\ts_vec_sub(input_x input_y input_dim input_out)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:2785](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2785) · [tinyspline.h:2800](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L2800)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_17a52aac4cc7c273).

<a id="family-evaluation-2"></a>
### Результат вычисления сплайна

| Аргументы | Назначение и использование |
| --- | --- |
| `net`, `src` | Результат De Boor, из которого читают размерность, узел, точки и вычисленное значение. |
| `dest`, `result` | Назначение копирования или массив результата. Формы `_ptr` возвращают внутренний массив; копирующие getters выделяют отдельный массив. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math\spline\ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L36451)

  Создает глубокую копию `src` и сохраняет скопированные данные в `dest.` `src` , причем `dest` может быть одним и тем же instance.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L36451):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_copy(input_src input_dest input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1543](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1543) · [tinyspline.h:1562](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1562)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0226c6eb97a130a3).

- [`math\spline\ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L35763)

  Возвращает размерность `net`, то есть количество составляющих его точек (::ts_deboornet_points) и результата (::ts_deboornet_result). Одномерные сети возможны, хотя их польза может быть сомнительной.

  **Результат:** Размерность `net` (>= 1).

  **Форма вызова [`ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L35763):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_dimension(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1356](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1356) · [tinyspline.h:1368](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1368)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_4c3418ee73e68b5b).

- [`math\spline\ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L36991)

  Освобождает данные `net.`. После вызова этой function данные `net` указывают на NULL.

  **Форма вызова [`ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L36991):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_free(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1581](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1581) · [tinyspline.h:1589](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1589)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_c122e749cb3877d8).

- [`math\spline\ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L35770)

  Возвращает index узла `net.`.

  **Результат:** index [u_k, u_k+1) , где `u` является узлом `net.`.

  **Форма вызова [`ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L35770):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_index(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1321) · [tinyspline.h:1330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1330)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_89c6be87f7acbfb0).

- [`math\spline\ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L36958)

  Создает новую сеть, данные которой указывают на NULL.

  **Результат:** Новая сеть, данные которой указывают на NULL.

  **Форма вызова [`ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L36958):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_init()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  Источник: [tinyspline.h:1534](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1534) · [tinyspline.h:1541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b573617556259361).

- [`math\spline\ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L35784)

  Возвращает длину результирующего array `net.`.

  **Результат:** Длина результирующего array `net.`

  **Форма вызова [`ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L35784):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_len_result(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1440](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1440) · [tinyspline.h:1449](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1449)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_82f91564951781e9).

- [`math\spline\ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L37004)

  Переносит право собственности на данные `src` на `dest.`. После вызова этой function данные `src` указывают на NULL. Не освобождает данные \p dest. `src` и `dest` могут быть одним и тем же instance (в этом случае данные src остаются).

  **Форма вызова [`ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L37004):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_move(input_src input_dest)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1566](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1566) · [tinyspline.h:1578](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1578)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b9943cd4b522823b).

- [`math\spline\ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L35791)

  Возвращает кратность узла `net.`.

  **Результат:** Кратность узла `net.`

  **Форма вызова [`ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L35791):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_multiplicity(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1332) · [tinyspline.h:1341](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1341)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_327a15fa40419f0a).

- [`math\spline\ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L35812)

  Возвращает количество точек в array результатов `net` (1 <= num_result <= 2)..

  **Результат:** Количество точек в array результатов `net.`

  **Форма вызова [`ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L35812):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_num_result(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1451) · [tinyspline.h:1461](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1461)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_ae9eb1c9b5d8f34f).

- [`math\spline\ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L36484)

  Возвращает глубокую копию результата `net.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L36484):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_result(input_net input_result input_status)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1491](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1491) · [tinyspline.h:1507](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1507)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_12a3d0efd1a73671).

- [`math\spline\ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L35740)

  Возвращает pointer на array результатов `net.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно следит за согласованностью внутреннего состояния `net.`. Чтобы получить копию результата `net`, используйте ::ts_deboornet_result.

  **Результат:** pointer на array результатов `net.`

  **Форма вызова [`ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L35740):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_result_ptr(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1475) · [tinyspline.h:1489](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_ee9a252266b30df6).

- [`math\spline\ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L35828)

  Возвращает размер результирующего array `net.`. Эта function может быть полезна при копировании результатов с использованием `memcpy` или `memmove.`.

  **Результат:** TS_SUCCESS Размер результирующего array `net.`.

  **Форма вызова [`ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L35828):**

  ```lm2
  math\spline\tinyspline\ts_deboornet_sof_result(input_net)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  Источник: [tinyspline.h:1463](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1463) · [tinyspline.h:1473](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/tinyspline/src/tinyspline.h#L1473)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_5b523ea906c4d164).

[Все группы операторов](../operators.ru.md)
