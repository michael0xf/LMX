# Сплайны

Сплайны — библиотека TinySpline.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math.spline`.

Сплайн задаётся степенью, размерностью, узлами и контрольными точками. Сначала создайте или интерполируйте сплайн, затем вычисляйте значения и производные; объект результата вычисления освобождается отдельно от самого сплайна.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| TinySpline | [Справка](../../docs/core_catalog/bindings/base_tinyspline.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L38187) | Построение и вычисление B-сплайнов, операции с узлами и контрольными точками. |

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

- [`math.spline\ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L38747)

  Пытается найти точку P на `spline` такую, что:

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если размер контрольных точек `spline` <= `index.`
  TS_NO_RESULT
  Если `persnickety` включен (!= 0) и нет точки P, удовлетворяющей условию расстояния.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_bisect`](../../docs/core_catalog/bindings/math.lm2#L38747):**

  ```lm2
  math.spline\tinyspline\ts_bspline_bisect(input_spline input_value input_epsilon input_persnickety input_index input_ascending input_max_iter input_net input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ts_distance(P[index], значение, 1) <= fabs(эпсилон)

  Эта function использует method деления пополам для определения P. Соответственно, ожидается, что контрольные точки `spline` отсортированы по index компонента либо в порядке возрастания (если `ascending` != 0), либо в порядке убывания (если `ascending` == 0). , если контрольные точки `spline` не отсортированы по компоненту). `index`, поведение этой function не определено.
  В целях безопасности расстояние P[index] и `value` сравнивается с абсолютным значением `epsilon` (с использованием fabs).

  method деления пополам представляет собой итерационный подход, который минимизирует ошибку (`epsilon`) на каждом шаге итерации, пока не будет найден "optimum". Однако может не быть точки P, удовлетворяющей условию расстояния. Таким образом, количество итераций должно быть ограничено (`max_iter`).

  В зависимости от домена контрольных точек `spline` у компонентов `index` и `epsilon`,
  max_iter  варьируется от 7 до 50. Однако в большинстве случаев с `max_iter` == 30  должно быть все в порядке. parameter `persnickety` позволяет определить поведение этой function в случае, если после итераций `max_iter` не было найдено ни одной точки. Если включено (!= 0), TS_NO_RESULT , возвращается.

  Если отключено (== 0), возвращается наилучшая точка подгонки.

  </details>

  **Реализация C:** [tinyspline.c:1419](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1419)

  Источник: [tinyspline.h:1817](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1817) · [Адаптер LMX: math.lm2:38721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38721) · [tinyspline.h:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1873) · [Адаптер LMX: math.lm2:38721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38721)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_a837e2c0527b211c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L38690)

  Оценивает `spline` как `knot` и сохраняет результат (см.::tsDeBoorNet) в net.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен в `knot.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_eval`](../../docs/core_catalog/bindings/math.lm2#L38690):**

  ```lm2
  math.spline\tinyspline\ts_bspline_eval(input_spline input_knot input_net input_status)
  ```

  <a id="worked-capi_37afc99e7f92c7fc"></a>
  **Пример на LMX · `ts_bspline_eval`**

  Соберём входные данные для `ts_bspline_eval` в одном описании метода.

  ```lm2
  ReadTsBsplineEval:
      const: @math.spline\tinyspline\tsBSpline: spline
      math.spline\tinyspline\tsReal: knot
      @math.spline\tinyspline\tsDeBoorNet: net
      @math.spline\tinyspline\tsStatus: status
      return: math.spline\tinyspline\tsError
      run:
          return: math.spline\tinyspline\ts_bspline_eval(spline knot net status)
  ```

  При вызове `run` получим значение типа `tsError`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [tinyspline.c:1338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1338)

  Источник: [tinyspline.h:1721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1721) · [Адаптер LMX: math.lm2:38676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38676) · [tinyspline.h:1741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1741) · [Адаптер LMX: math.lm2:38676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38676)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_37afc99e7f92c7fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

  <a id="scenario-more_science_linear_spline_point"></a>
  **Точка на линейном сплайне**

  Создадим двумерный сплайн степени 1 с контрольными точками (0,0) и (4,8). Узлы типа CLAMPED закрепляют концы кривой в этих точках.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_tinyspline.lm2"

  LinearSplinePoint:
      return: int
      run:
          math.spline\tinyspline\tsBSpline: spline := math.spline\ts_bspline_init()
          math.spline\tinyspline\tsDeBoorNet: net := math.spline\ts_deboornet_init()
          [4]double: control := [0, 0, 4, 8]
          Standard\assert(math.spline\ts_bspline_new(2 2 1 TinySplineNative\clampedSpline() @spline 0) = TinySplineNative\success())
          Standard\assert(math.spline\ts_bspline_set_control_points(@spline @control[0] 0) = TinySplineNative\success())
          Standard\assert(math.spline\ts_bspline_eval(@spline 0.25 @net 0) = TinySplineNative\success())
          const: @double: point := math.spline\ts_deboornet_result_ptr(@net)
          Standard\assert(math.fabs(point[0] - 1) < 1e-12 && math.fabs(point[1] - 2) < 1e-12)
          math.spline\ts_deboornet_free(@net)
          math.spline\ts_bspline_free(@spline)
          Standard\puts("spline(0.25) = (1, 2)")
          return: 0
  ```

  При параметре 0.25 получаем (1,2) с допуском 10⁻¹². Результат принадлежит сети де Бура, поэтому прочитаем его до освобождения сети и самого сплайна.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_spline_point.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_linear_spline_point.lm3&lang=ru&ref=main#line-1)

- [`math.spline\ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L38344)

  Оценивает `spline` в каждом узле в `knots` и сохраняет вычисленные точки (см. ::ts_deboornet_result) в `points.`. Если `knots` содержит один или несколько узлов, в которых `spline` является разрывным, берется только первая точка соответствующего результата оценки. После вызова этой function \p Points содержит ровно \code num * ts_bspline_dimension(spline) \endcode значения.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен ни в одном из значений узла в `us.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_eval_all`](../../docs/core_catalog/bindings/math.lm2#L38344):**

  ```lm2
  math.spline\tinyspline\ts_bspline_eval_all(input_spline input_knots input_num input_points input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function особенно полезна в случаях, когда необходимо оценить множество узлов, поскольку создается и повторно используется для всех задач оценки только один instance ::tsDeBoorNet (поэтому объем memory сокращается до минимума).

  </details>

  **Реализация C:** [tinyspline.c:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1356)

  Источник: [tinyspline.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1746) · [Адаптер LMX: math.lm2:38326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38326) · [tinyspline.h:1777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1777) · [Адаптер LMX: math.lm2:38326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38326)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_a0ea985dde9d99b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L38539)

  Возвращает узел `spline` по адресу `index.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если `index` находится вне диапазона.

  **Форма вызова [`ts_bspline_knot_at`](../../docs/core_catalog/bindings/math.lm2#L38539):**

  ```lm2
  math.spline\tinyspline\ts_bspline_knot_at(input_spline input_index input_knot input_status)
  ```

  **Реализация C:** [tinyspline.c:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-294)

  Источник: [tinyspline.h:960](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-960) · [Адаптер LMX: math.lm2:38526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38526) · [tinyspline.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-977) · [Адаптер LMX: math.lm2:38526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38526)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_5170e724aa0e6df2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L38506)

  Генерирует последовательность различных узлов `num`, передает эту последовательность в ::ts_bspline_eval_all и сохраняет результирующие точки в `points.`. Последовательность узлов генерируется с использованием ::ts_bspline_uniform_knot_seq. Если \p num равен 0, в качестве резервного используется значение по умолчанию `100`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_sample`](../../docs/core_catalog/bindings/math.lm2#L38506):**

  ```lm2
  math.spline\tinyspline\ts_bspline_sample(input_spline input_num input_points input_actual_num input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  В целях стабильности будущих изменений фактическое количество сгенерированных узлов (которое отличается от `num` только в том случае, если `num` равно 0) сохраняется в actual_num. Если `num` равен 1, оценивается точка, расположенная в минимуме области `spline`.

  номер 0. Не должно быть NULL.

  </details>

  **Реализация C:** [tinyspline.c:1393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1393)

  Источник: [tinyspline.h:1783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1783) · [Адаптер LMX: math.lm2:38489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38489) · [tinyspline.h:1811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1811) · [Адаптер LMX: math.lm2:38489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_fac91a60d66a3c93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="purpose-derivatives"></a>
## Производные

| Аргументы | Назначение и использование |
| --- | --- |
| `spline`, `n` | Исходный сплайн и порядок производной. |
| `epsilon` | Допуск при проверке совпадающих точек/узлов. |
| `deriv`, `status` | Выходной сплайн производной и подробный статус. |

- [`math.spline\ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L38609)

  Возвращает производную порядка `n` от `spline` как instance ::tsBSpline. Производная spline `s` степени `d` (`d` > 0) с `m` control points и `n` knots — другой spline `s`' степени `d`-1 с `m`-1 control points и `n`-2 knots, определённый на `s` следующим образом:

  **Результат:** TS_SUCCESS Об успехе.
  TS_UNDERIVABLE Если `spline` разрывается во внутреннем узле и расстояние между соответствующими точками больше `epsilon.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_derive`](../../docs/core_catalog/bindings/math.lm2#L38609):**

  ```lm2
  math.spline\tinyspline\ts_bspline_derive(input_spline input_n input_epsilon input_deriv input_status)
  ```

  <a id="worked-capi_cc7b674cff9a5f6d"></a>
  **Пример на LMX · `ts_bspline_derive`**

  Соберём входные данные для `ts_bspline_derive` в одном описании метода.

  ```lm2
  ReadTsBsplineDerive:
      const: @math.spline\tinyspline\tsBSpline: spline
      size_t: n
      math.spline\tinyspline\tsReal: epsilon
      @math.spline\tinyspline\tsBSpline: deriv
      @math.spline\tinyspline\tsStatus: status
      return: math.spline\tinyspline\tsError
      run:
          return: math.spline\tinyspline\ts_bspline_derive(spline n epsilon deriv status)
  ```

  При вызове `run` получим значение типа `tsError`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  {eqnarray*}{ s'(u) &=& \sum_{i=0}^{n-1} N_{i+1,p-1}(u) * (P_{i+1} - P_{i}) * p / (u_{i+p+1}-u_{i+1}) \\ &=& \sum_{i=1}^{n} N_{i,p-1}(u) * (P_{i} - P_{i-1}) * p / (u_{i+p}-u_{i}) }

  Если `s` имеет вектор зажатого узла, можно показать, что:

  {eqnarray*}{ s'(u) &=& \sum_{i=0}^{n-1} N_{i,p-1}(u) * (P_{i+1} - P_{i}) * p / (u_{i+p+1}-u_{i+1}) }

  где кратность первого и последнего значения узла `u` равна `p`, а не `p`+1. . Производная точки (степень 0) представляет собой другую точку с координатой 0. Более подробную информацию см.:

  http://www.cs.mtu.edu/~shene/COURSES/cs3621/NOTES/spline/B-spline/bspline-derv.html

  Если `spline` != `deriv`, внутреннее состояние `spline` не изменяется, то есть `deriv` является новым, независимым instance ::tsBSpline.

  </details>

  **Реализация C:** [tinyspline.c:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1988)

  Источник: [tinyspline.h:2175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2175) · [Адаптер LMX: math.lm2:38590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38590) · [tinyspline.h:2228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2228) · [Адаптер LMX: math.lm2:38590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_cc7b674cff9a5f6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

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

- [`math.spline\ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L39140)

  Устанавливает узел `spline` на `index.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если `index` находится вне диапазона.
  TS_KNOTS_DECR Если установка узла `index` приводит к уменьшению вектора узла.
  TS_MULTIPLICITY Если установка узла по адресу `index` приводит к получению вектора узла, содержащего

  **Форма вызова [`ts_bspline_set_knot_at`](../../docs/core_catalog/bindings/math.lm2#L39140):**

  ```lm2
  math.spline\tinyspline\ts_bspline_set_knot_at(input_spline input_index input_knot input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  узел кратностью больше порядка `spline.`

  </details>

  **Реализация C:** [tinyspline.c:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-368)

  Источник: [tinyspline.h:1039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1039) · [Адаптер LMX: math.lm2:39125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39125) · [tinyspline.h:1061](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1061) · [Адаптер LMX: math.lm2:39125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39125)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_af9820033ee8c061).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L39120)

  Устанавливает контрольную точку `spline` на `index.`. Создает глубокую копию ctrlp.

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если `index` находится вне диапазона.

  **Форма вызова [`ts_bspline_set_control_point_at`](../../docs/core_catalog/bindings/math.lm2#L39120):**

  ```lm2
  math.spline\tinyspline\ts_bspline_set_control_point_at(input_spline input_index input_ctrlp input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ctrlp имеет длину ::ts_bspline_dimension.

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-247)

  Источник: [tinyspline.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-874) · [Адаптер LMX: math.lm2:39107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39107) · [tinyspline.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-894) · [Адаптер LMX: math.lm2:39107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_82a94117953eb0b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L38484)

  Возвращает pointer на контрольную точку `spline` по адресу `index.`. Обратите внимание, что type выходного parameter `ctrlp` не зря равен `const`. Клиенты должны только читать возвращенный array. При подавлении константности \p ctrlp и записи в array для получения более подробной информации клиент остается сам по себе в отношении согласованности внутреннего состояния \p сплайна. Если одну из контрольных точек сплайна необходимо изменить, используйте ::ts_bspline_set_control_points, чтобы скопировать новую контрольную точку в сплайн.

  **Результат:** TS_SUCCESS Об успехе.
  TS_INDEX_ERROR Если `index` находится вне диапазона.

  **Форма вызова [`ts_bspline_control_point_at_ptr`](../../docs/core_catalog/bindings/math.lm2#L38484):**

  ```lm2
  math.spline\tinyspline\ts_bspline_control_point_at_ptr(input_spline input_index input_ctrlp input_status)
  ```

  **Реализация C:** [tinyspline.c:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-220)

  Источник: [tinyspline.h:827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-827) · [Адаптер LMX: math.lm2:38469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38469) · [tinyspline.h:850](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-850) · [Адаптер LMX: math.lm2:38469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38469)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_e19fa71767afcd8f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L38402)

  Возвращает глубокую копию контрольных точек `spline.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_control_points`](../../docs/core_catalog/bindings/math.lm2#L38402):**

  ```lm2
  math.spline\tinyspline\ts_bspline_control_points(input_spline input_ctrlp input_status)
  ```

  **Реализация C:** [tinyspline.c:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-208)

  Источник: [tinyspline.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-807) · [Адаптер LMX: math.lm2:38390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38390) · [tinyspline.h:823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-823) · [Адаптер LMX: math.lm2:38390](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38390)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_6f87a8888e8bc9cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L39290)

  Возвращает pointer на array контрольных точек `spline.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно обеспечивает согласованность внутреннего состояния `spline.`. Если необходимо изменить контрольные точки сплайна, используйте ::ts_bspline_control_points для получения копии array контрольных точек и ::ts_bspline_set_control_points для копирования измененных значений обратно в сплайн.

  **Результат:** pointer на array контрольных точек `spline.`.

  **Форма вызова [`ts_bspline_control_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L39290):**

  ```lm2
  math.spline\tinyspline\ts_bspline_control_points_ptr(input_spline)
  ```

  **Реализация C:** [tinyspline.c:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-202)

  Источник: [tinyspline.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-789) · [Адаптер LMX: math.lm2:39280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39280) · [tinyspline.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-805) · [Адаптер LMX: math.lm2:39280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_84de9b6415bcccab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38561)

  function быстрого доступа для ::ts_chord_lengths_equidistant_knot_seq. Порядок parameter (в частности, `num_samples` после `knots`) приведен в соответствие с ::ts_bspline_uniform_knot_seq, чтобы пользователям было проще заменить один вызов другим.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38561):**

  ```lm2
  math.spline\tinyspline\ts_bspline_equidistant_knot_seq(input_spline input_num input_knots input_num_samples input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  200 дает довольно точное отображение (с точностью до субпикселя). Для очень и очень высоких требований точности `500` должно быть достаточно. Если `0`, в качестве резервного используется значение по умолчанию `200`.

  </details>

  **Реализация C:** [tinyspline.c:1896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1896)

  Источник: [tinyspline.h:2094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2094) · [Адаптер LMX: math.lm2:38544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38544) · [tinyspline.h:2119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2119) · [Адаптер LMX: math.lm2:38544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38544)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_3187c083f3c9565d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L38716)

  Вставляет `knot` `num` times в вектор узла `spline.`. Операция завершится неудачно, если `result` будет иметь недопустимый вектор узла (т. е. кратность(узел) > порядок(результат)). Если `spline` != `result`, внутреннее состояние `spline` не изменяется, то есть `result` является новым, независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `knot` не находится в домене `spline.`
  TS_MULTIPLICITY
  Если кратность `knot` в `spline` плюс `num` больше порядка `spline.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_insert_knot`](../../docs/core_catalog/bindings/math.lm2#L38716):**

  ```lm2
  math.spline\tinyspline\ts_bspline_insert_knot(input_spline input_knot input_num input_result input_k input_status)
  ```

  **Реализация C:** [tinyspline.c:2211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2211)

  Источник: [tinyspline.h:2234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2234) · [Адаптер LMX: math.lm2:38695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38695) · [tinyspline.h:2264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2264) · [Адаптер LMX: math.lm2:38695](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38695)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0e97972d6b897f17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L38418)

  Возвращает глубокую копию узлов `spline.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_knots`](../../docs/core_catalog/bindings/math.lm2#L38418):**

  ```lm2
  math.spline\tinyspline\ts_bspline_knots(input_spline input_knots input_status)
  ```

  **Реализация C:** [tinyspline.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-282)

  Источник: [tinyspline.h:940](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-940) · [Адаптер LMX: math.lm2:38406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38406) · [tinyspline.h:956](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-956) · [Адаптер LMX: math.lm2:38406](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38406)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_522631c370b9ea3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L39299)

  Возвращает pointer на вектор узла `spline.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более полной информации клиент сам обеспечивает согласованность внутреннего состояния `spline.`. Если необходимо изменить вектор узла сплайна, используйте ::ts_bspline_knots для получения копии вектора узла и ::ts_bspline_set_knots для копирования измененных значений обратно в сплайн.

  **Результат:** pointer на вектор узла `spline.`

  **Форма вызова [`ts_bspline_knots_ptr`](../../docs/core_catalog/bindings/math.lm2#L39299):**

  ```lm2
  math.spline\tinyspline\ts_bspline_knots_ptr(input_spline)
  ```

  **Реализация C:** [tinyspline.c:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-276)

  Источник: [tinyspline.h:922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-922) · [Адаптер LMX: math.lm2:39280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39280) · [tinyspline.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-938) · [Адаптер LMX: math.lm2:39280](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39280)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_d4dc7982c5ac9af7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L39325)

  Возвращает длину array контрольных точек `spline.`.

  **Результат:** Длина array контрольных точек `spline.`.

  **Форма вызова [`ts_bspline_len_control_points`](../../docs/core_catalog/bindings/math.lm2#L39325):**

  ```lm2
  math.spline\tinyspline\ts_bspline_len_control_points(input_spline)
  ```

  **Реализация C:** [tinyspline.c:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-183)

  Источник: [tinyspline.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-755) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303) · [tinyspline.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-764) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_e52f4f9af1a708ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_new_with_control_points`](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_24c2519de7526684)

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

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [in] ...
  Остальные components (control points).

  </details>

  **Реализация C:** [tinyspline.c:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-511)

  Источник: [tinyspline.h:1133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1133) · [Описание LMX: base_tinyspline.lmx:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_tinyspline.lmx&lang=ru#line-95) · [tinyspline.h:1170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1170) · [Описание LMX: base_tinyspline.lmx:95](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_tinyspline.lmx&lang=ru#line-95)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_24c2519de7526684).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L39332)

  Возвращает количество контрольных точек `spline.`.

  **Результат:** Количество точек управления `spline.`

  **Форма вызова [`ts_bspline_num_control_points`](../../docs/core_catalog/bindings/math.lm2#L39332):**

  ```lm2
  math.spline\tinyspline\ts_bspline_num_control_points(input_spline)
  ```

  **Реализация C:** [tinyspline.c:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-190)

  Источник: [tinyspline.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-766) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303) · [tinyspline.h:775](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-775) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7b197ea5261c1951).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L39339)

  Возвращает количество узлов `spline.`.

  **Результат:** Количество узлов `spline.`

  **Форма вызова [`ts_bspline_num_knots`](../../docs/core_catalog/bindings/math.lm2#L39339):**

  ```lm2
  math.spline\tinyspline\ts_bspline_num_knots(input_spline)
  ```

  <a id="worked-capi_0e7bd610b395c7f5"></a>
  **Пример на LMX · `ts_bspline_num_knots`**

  Сравним результат `ts_bspline_num_knots` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := math.spline\tinyspline\ts_bspline_num_knots(spline)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [tinyspline.c:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-264)

  Источник: [tinyspline.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-899) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303) · [tinyspline.h:908](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-908) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0e7bd610b395c7f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L39086)

  Устанавливает контрольные точки `spline.`. Создает глубокую копию `ctrlp.`.

  **Результат:** TS_SUCCESS Об успехе.

  **Форма вызова [`ts_bspline_set_control_points`](../../docs/core_catalog/bindings/math.lm2#L39086):**

  ```lm2
  math.spline\tinyspline\ts_bspline_set_control_points(input_spline input_ctrlp input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ctrlp имеет длину ::ts_bspline_len_control_points.

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-237)

  Источник: [tinyspline.h:855](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-855) · [Адаптер LMX: math.lm2:39075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39075) · [tinyspline.h:870](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-870) · [Адаптер LMX: math.lm2:39075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39075)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_6940683127885d1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L39102)

  Устанавливает узлы `spline.`. Создает глубокую копию `knots.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_KNOTS_DECR Если вектор узла уменьшается.
  TS_MULTIPLICITY Если есть узел с кратностью > заказывайте

  **Форма вызова [`ts_bspline_set_knots`](../../docs/core_catalog/bindings/math.lm2#L39102):**

  ```lm2
  math.spline\tinyspline\ts_bspline_set_knots(input_spline input_knots input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  узлы имеют длину ::ts_bspline_num_knots.

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-303)

  Источник: [tinyspline.h:982](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-982) · [Адаптер LMX: math.lm2:39090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39090) · [tinyspline.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1001) · [Адаптер LMX: math.lm2:39090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39090)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8c03d25cc10c2567).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_set_knots_varargs`](../../docs/core_catalog/bindings/help/base_tinyspline.md#method-capi_d76819be90614b1f)

  Устанавливает узлы `spline`, поставляемые как переменные аргументы. Поскольку все сплайны имеют как минимум два узла, первые два узла имеют именованный parameter. Обратите внимание, что по замыслу varargs в C последний именованный parameter не должен быть float. Таким образом, knot1 имеет type double вместо ::tsReal.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.
  TS_KNOTS_DECR Если вектор узла уменьшается.
  TS_MULTIPLICITY Если есть узел с кратностью > заказывайте

  **Форма вызова `ts_bspline_set_knots_varargs`:** Для вариативных argument требуется типизированная специализация с конечным числом argument.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  [in] ...
  Оставшиеся knots.

  предварительно:
  ::Узлы ts_bspline_num_knots поставляются как varargs.

  </details>

  **Реализация C:** [tinyspline.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-338)

  Источник: [tinyspline.h:1005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1005) · [Описание LMX: base_tinyspline.lmx:106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_tinyspline.lmx&lang=ru#line-106) · [tinyspline.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1033) · [Описание LMX: base_tinyspline.lmx:106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fsource%2Fcatalog%2Fbase_tinyspline.lmx&lang=ru#line-106)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_d76819be90614b1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L39354)

  Возвращает размер array контрольных точек `spline.`. Эта function может быть полезна при копировании контрольных точек с помощью `memcpy` или `memmove.`.

  **Результат:** Размер array контрольных точек `spline.`.

  **Форма вызова [`ts_bspline_sof_control_points`](../../docs/core_catalog/bindings/math.lm2#L39354):**

  ```lm2
  math.spline\tinyspline\ts_bspline_sof_control_points(input_spline)
  ```

  **Реализация C:** [tinyspline.c:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-196)

  Источник: [tinyspline.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-777) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303) · [tinyspline.h:787](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-787) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7a6f044689f7e607).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L39362)

  Возвращает размер array узлов `spline.`. Эта function может быть полезна при копировании узлов с использованием `memcpy` или `memmove.`.

  **Результат:** TS_SUCCESS Размер узла array `spline.`

  **Форма вызова [`ts_bspline_sof_knots`](../../docs/core_catalog/bindings/math.lm2#L39362):**

  ```lm2
  math.spline\tinyspline\ts_bspline_sof_knots(input_spline)
  ```

  **Реализация C:** [tinyspline.c:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-270)

  Источник: [tinyspline.h:910](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-910) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303) · [tinyspline.h:920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-920) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0c096a11049bf1f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L38651)

  Разбивает `spline` на `knot.`. То есть `knot` вставляется в `spline` \c n раз так, что кратность `knot` равна порядку сплайна. Если `spline` != `split`, внутреннее состояние `spline` не изменяется, то есть `split` является новым, независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен в `knot.`
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_split`](../../docs/core_catalog/bindings/math.lm2#L38651):**

  ```lm2
  math.spline\tinyspline\ts_bspline_split(input_spline input_knot input_split input_k input_status)
  ```

  **Реализация C:** [tinyspline.c:2239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2239)

  Источник: [tinyspline.h:2270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2270) · [Адаптер LMX: math.lm2:38633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38633) · [tinyspline.h:2294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2294) · [Адаптер LMX: math.lm2:38633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38633)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_01f096ef287d5061).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L38436)

  Разлагает `spline` на последовательность кривых Безье, разделяя ее на каждом внутреннем узле. Если `spline` != `beziers`, внутреннее состояние сплайна \p не изменяется, то есть `beziers` является новым, независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_to_beziers`](../../docs/core_catalog/bindings/math.lm2#L38436):**

  ```lm2
  math.spline\tinyspline\ts_bspline_to_beziers(input_spline input_beziers input_status)
  ```

  **Реализация C:** [tinyspline.c:2306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2306)

  Источник: [tinyspline.h:2368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2368) · [Адаптер LMX: math.lm2:38423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38423) · [tinyspline.h:2386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2386) · [Адаптер LMX: math.lm2:38423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38423)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_916c92613fb4dca3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38521)

  Генерирует последовательность узлов `num` с равномерным распределением. `Uniform` означает, что последовательные узлы в `knots` имеют одинаковое расстояние.

  **Форма вызова [`ts_bspline_uniform_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38521):**

  ```lm2
  math.spline\tinyspline\ts_bspline_uniform_knot_seq(input_spline input_num input_knots)
  ```

  **Реализация C:** [tinyspline.c:1876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1876)

  Источник: [tinyspline.h:2078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2078) · [Адаптер LMX: math.lm2:38511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38511) · [tinyspline.h:2090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2090) · [Адаптер LMX: math.lm2:38511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7da49a458f204949).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="family-numeric-helper"></a>
### Числовые вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `knots`, `lengths`, `num` | Параметры сплайна, соответствующие накопленные длины и число записей таблицы. |
| `knot`, `len`, `t`, `knot_seq`, `num_knot_seq` | Искомый параметр/длина или нормированная доля длины; массив выходных параметров и его размер. |
| `x`, `y`, `status` | Входные значения сравнения и место для подробного статуса. |

- [`math.spline\ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38923)

  Генерирует последовательность узлов `num_knot_seq` с равноотстоящим распределением. Эквидистантность означает, что точки, рассчитанные по последовательным узлам в \p knot_seq, имеют одинаковое расстояние вдоль сплайна. Это также известно как «репараметризация по длине дуги».

  **Результат:** TS_SUCCESS Об успехе.
  TS_NO_RESULT Если `num` — `0.`

  **Форма вызова [`ts_chord_lengths_equidistant_knot_seq`](../../docs/core_catalog/bindings/math.lm2#L38923):**

  ```lm2
  math.spline\tinyspline\ts_chord_lengths_equidistant_knot_seq(input_knots input_lengths input_num input_num_knot_seq input_knot_seq input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  длины монотонно возрастает и содержит только неотрицательные значения (расстояния не могут быть отрицательными).

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3418)

  Источник: [tinyspline.h:3016](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3016) · [Адаптер LMX: math.lm2:38906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38906) · [tinyspline.h:3043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3043) · [Адаптер LMX: math.lm2:38906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38906)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_ff2f536d6bf71f54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L38947)

  Сопоставляет `len` с узлом `k` так, что <tt>ts_bspline_eval(..., k ...)</tt> дает точку, длина которой по отношению к <tt>knots[0]</tt>,  близка к len. Обратите внимание, что `len` привязан к домену `lengths.`. Домен результата `knot` — <tt>[knots[0], nodes[num-1]]</tt>.

  **Результат:** :TS_NO_RESULT, если `num` равен `0.`

  TS_SUCCESS
  При успехе.
  TS_NO_RESULT Если `num` — `0.`

  **Форма вызова [`ts_chord_lengths_length_to_knot`](../../docs/core_catalog/bindings/math.lm2#L38947):**

  ```lm2
  math.spline\tinyspline\ts_chord_lengths_length_to_knot(input_knots input_lengths input_num input_len input_knot input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Точность отображения зависит от разрешения длин `knots` и \p. То есть, чем больше длин хорд было вычислено, тем точнее становится сопоставление длины с узлом. Как правило, длины хорд `200` дают довольно точное отображение (с точностью до субпикселя). Для очень и очень высоких требований точности длины хорды `500` должно быть достаточно.

  длины монотонно возрастает и содержит только неотрицательные значения (расстояния не могут быть отрицательными).

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3336)

  Источник: [tinyspline.h:2935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2935) · [Адаптер LMX: math.lm2:38928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38928) · [tinyspline.h:2972](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2972) · [Адаптер LMX: math.lm2:38928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38928)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_41cfd8d301e8c6d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L38971)

  То же, что ::ts_chord_lengths_length_to_knot, за исключением того, что эта function принимает parameter длины хорды `t` с доменом [0, 1] (clamped), который указывает подлежащую оценке относительную долю общей длины (<tt>lengths[num-1]</tt>).

  **Результат:** TS_SUCCESS Об успехе.
  TS_NO_RESULT Если `num` — `0.`

  **Форма вызова [`ts_chord_lengths_t_to_knot`](../../docs/core_catalog/bindings/math.lm2#L38971):**

  ```lm2
  math.spline\tinyspline\ts_chord_lengths_t_to_knot(input_knots input_lengths input_num input_t input_knot input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  длины монотонно возрастает и содержит только неотрицательные значения (расстояния не могут быть отрицательными).

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3399)

  Источник: [tinyspline.h:2979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2979) · [Адаптер LMX: math.lm2:38951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38951) · [tinyspline.h:3009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3009) · [Адаптер LMX: math.lm2:38951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38951)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_afc6e9ad862f41c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L39605)

  Возвращает информацию о том, равны ли узлы `x` и `y` относительно эпсилон-среды ::TS_KNOT_EPSILON (т. е. их расстояние равно <u>less</u>, чем ::TS_KNOT_EPSILON).

  **Результат:** 1 Если `x` и `y` равны.
  0 Если `x` и `y` не равны.

  **Форма вызова [`ts_knots_equal`](../../docs/core_catalog/bindings/math.lm2#L39605):**

  ```lm2
  math.spline\tinyspline\ts_knots_equal(input_x input_y)
  ```

  <a id="worked-capi_469ec2746db6e862"></a>
  **Пример на LMX · `ts_knots_equal`**

  Сверим ответ `ts_knots_equal` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := math.spline\tinyspline\ts_knots_equal(x y)
      matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tinyspline.c:3451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3451)

  Источник: [tinyspline.h:3057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3057) · [Адаптер LMX: math.lm2:39596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39596) · [tinyspline.h:3072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3072) · [Адаптер LMX: math.lm2:39596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39596)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_469ec2746db6e862).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="family-evaluation"></a>
### Результат вычисления сплайна

| Аргументы | Назначение и использование |
| --- | --- |
| `net` | Результат De Boor, из которого читают размерность, узел, точки и вычисленное значение. |
| `points` | Назначение копирования или массив результата. Формы `_ptr` возвращают внутренний массив; копирующие getters выделяют отдельный массив. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math.spline\ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L39475)

  Возвращает узел (иногда также называемый `u` или `t`) `net.`.

  **Результат:** Узел `net.`

  **Форма вызова [`ts_deboornet_knot`](../../docs/core_catalog/bindings/math.lm2#L39475):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_knot(input_net)
  ```

  **Реализация C:** [tinyspline.c:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-582)

  Источник: [tinyspline.h:1310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1310) · [Адаптер LMX: math.lm2:39468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39468) · [tinyspline.h:1319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1319) · [Адаптер LMX: math.lm2:39468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_c8ff36c353804dc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L39413)

  Возвращает длину array точек `net.`.

  **Результат:** Длина array точек `net.`

  **Форма вызова [`ts_deboornet_len_points`](../../docs/core_catalog/bindings/math.lm2#L39413):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_len_points(input_net)
  ```

  <a id="worked-capi_bd316808e8f29b56"></a>
  **Пример на LMX · `ts_deboornet_len_points`**

  Сравним результат `ts_deboornet_len_points` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := math.spline\tinyspline\ts_deboornet_len_points(net)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [tinyspline.c:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-612)

  Источник: [tinyspline.h:1370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1370) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1379) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_bd316808e8f29b56).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L39434)

  Возвращает количество вставок, необходимых для оценки узла сети.

  **Результат:** Число вставок, необходимых для оценки узла сети \p.

  **Форма вызова [`ts_deboornet_num_insertions`](../../docs/core_catalog/bindings/math.lm2#L39434):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_num_insertions(input_net)
  ```

  **Реализация C:** [tinyspline.c:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-600)

  Источник: [tinyspline.h:1343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1343) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1354) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_9dea3e64d3857fc3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L39441)

  Возвращает количество баллов `net.`.

  **Результат:** Количество баллов `net.`

  **Форма вызова [`ts_deboornet_num_points`](../../docs/core_catalog/bindings/math.lm2#L39441):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_num_points(input_net)
  ```

  **Реализация C:** [tinyspline.c:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-619)

  Источник: [tinyspline.h:1381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1381) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1390) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_af70ee10e6bb6d9a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L38788)

  Возвращает глубокую копию точек `net.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_deboornet_points`](../../docs/core_catalog/bindings/math.lm2#L38788):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_points(input_net input_points input_status)
  ```

  **Реализация C:** [tinyspline.c:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-637)

  Источник: [tinyspline.h:1420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1420) · [Адаптер LMX: math.lm2:38776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38776) · [tinyspline.h:1436](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1436) · [Адаптер LMX: math.lm2:38776](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38776)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_21321713ff2d87ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L39377)

  Возвращает pointer на array точек `net.`. Обратите внимание, что type возвращаемого значения этой function — `const` не просто так. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно следит за согласованностью внутреннего состояния `net.`. Чтобы получить копию точек `net`, используйте ::ts_deboornet_points.

  **Результат:** pointer на array точек `net.`

  **Форма вызова [`ts_deboornet_points_ptr`](../../docs/core_catalog/bindings/math.lm2#L39377):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_points_ptr(input_net)
  ```

  **Реализация C:** [tinyspline.c:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-631)

  Источник: [tinyspline.h:1404](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1404) · [Адаптер LMX: math.lm2:39367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39367) · [tinyspline.h:1418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1418) · [Адаптер LMX: math.lm2:39367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_4ca3b621019c8fb2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L39456)

  Возвращает размер array точек `net.`. Эта function может быть полезна при копировании точек с использованием `memcpy` или `memmove.`.

  **Результат:** Размер array точек `net.`

  **Форма вызова [`ts_deboornet_sof_points`](../../docs/core_catalog/bindings/math.lm2#L39456):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_sof_points(input_net)
  ```

  **Реализация C:** [tinyspline.c:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-625)

  Источник: [tinyspline.h:1392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1392) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1402) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_1fd79a9387494c7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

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

- [`math.spline\ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L39019)

  Интерполирует кубический сплайн с естественными конечными условиями. Более подробную информацию см.:

  **Результат:** TS_SUCCESS Об успехе.
  TS_DIM_ZERO Если `dimension` — 0.
  TS_NUM_POINTS
  Если `num_points` — 0.
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_interpolate_cubic_natural`](../../docs/core_catalog/bindings/math.lm2#L39019):**

  ```lm2
  math.spline\tinyspline\ts_bspline_interpolate_cubic_natural(input_points input_num_points input_dimension input_spline input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  https://en.wikipedia.org/wiki/Tridiagonal_matrix_algorithm
  http://www.math.ucla.edu/~baker/149.1.02w/handouts/dd_splines.pdf
  http://www.bakoma-tex.com/doc/generic/pst-bspline/pst-bspline-doc.pdf

  Интерполированный сплайн представляет собой последовательность кривых Безье, соединяющих каждую точку в `points.`. Каждая кривая Безье имеет степень `3` с размерностью \p. Общее количество контрольных точек составляет:

  min(1, `num_points` - 1) * 4

  Примечание: `num_points` — это количество точек в `points`, а не длина `points.`. Например, следующий вектор точек имеет num_points = 4  и `dimension` = 2:

  [x0, y0, x1, y1, x2, y2, x3, y3]

  </details>

  **Реализация C:** [tinyspline.c:946](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-946)

  Источник: [tinyspline.h:1604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1604) · [Адаптер LMX: math.lm2:39003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39003) · [tinyspline.h:1645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1645) · [Адаптер LMX: math.lm2:39003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_22bf8697fa005b0a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L39054)

  Интерполирует кусочно-кубический сплайн путем перевода заданных контрольных точек катмулл-рома в последовательность кривых Безье. Чтобы избежать деления на ноль, отфильтровываются последовательные контрольные точки с расстоянием, меньшим или равным \p эпсилон. Если результирующая последовательность содержит только одну точку, создается кубическая точка (т. е. сплайн с четырьмя одинаковыми контрольными точками). При желании можно указать первую и последнюю контрольную точку (см. `first` и `last`).

  **Результат:** TS_SUCCESS Об успехе.
  TS_DIM_ZERO Если `dimension` — 0.
  TS_NUM_POINTS
  Если `num_points` — 0.
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_interpolate_catmull_rom`](../../docs/core_catalog/bindings/math.lm2#L39054):**

  ```lm2
  math.spline\tinyspline\ts_bspline_interpolate_catmull_rom(input_points input_num_points input_dimension input_alpha input_first input_last input_epsilon input_spline input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  точки. Если расстояние между `first` и первой контрольной точкой в ​​`points` меньше или равно `epsilon`, `first` , оно рассматривается как NULL. Это необходимо, чтобы избежать деления на ноль.
  точки. Если расстояние между `last` и последней контрольной точкой в ​​`points` меньше или равно `epsilon`, `last` , оно рассматривается как NULL. Это необходимо, чтобы избежать деления на ноль.
  эпсилон, они считаются равными. В целях надежности табличка с фабов убрана. Желательно передать значение больше нуля, однако это не обязательно.

  </details>

  **Реализация C:** [tinyspline.c:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1036)

  Источник: [tinyspline.h:1651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1651) · [Адаптер LMX: math.lm2:39024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39024) · [tinyspline.h:1702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1702) · [Адаптер LMX: math.lm2:39024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39024)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_894237e6d03e2d01).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L38586)

  Повышает степень `spline` на `amount` и сохраняет результат в повышенном. Если `spline` != `elevated`, внутреннее состояние `spline` не изменяется, то есть `elevated` является новым, независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_elevate_degree`](../../docs/core_catalog/bindings/math.lm2#L38586):**

  ```lm2
  math.spline\tinyspline\ts_bspline_elevate_degree(input_spline input_amount input_epsilon input_elevated input_status)
  ```

  **Реализация C:** [tinyspline.c:2377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2377)

  Источник: [tinyspline.h:2390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2390) · [Адаптер LMX: math.lm2:38566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38566) · [tinyspline.h:2418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2418) · [Адаптер LMX: math.lm2:38566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38566)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_d523bff22a06794d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L38269)

  Изменяет сплайны `s1` и `s2` так, чтобы они имели одинаковую степень и количество контрольных точек/узлов (без изменения формы `s1` и s2). Полученные сплайны сохраняются в `s1_out` и `s2_out.`. Если s1 != `s1_out`, внутреннее состояние `s1` не изменяется, то есть s1_out является новым независимым instance ::tsBSpline. То же самое справедливо для s2 и `s2_out.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_align`](../../docs/core_catalog/bindings/math.lm2#L38269):**

  ```lm2
  math.spline\tinyspline\ts_bspline_align(input_s1 input_s2 input_epsilon input_s1_out input_s2_out input_status)
  ```

  **Реализация C:** [tinyspline.c:2630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2630)

  Источник: [tinyspline.h:2424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2424) · [Адаптер LMX: math.lm2:38248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38248) · [tinyspline.h:2454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2454) · [Адаптер LMX: math.lm2:38248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38248)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7b6db2ab32a288d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L38369)

  Вычисляет совокупные длины хорд точек заданных узлов. Обратите внимание, что первая длина (т. е. <tt>lengths[0]</tt>) ) всегда равна `0`, даже если минимум домена `spline` меньше первого узла (т. е. <tt>knots[0]</tt>). ). Кроме того, возвращаемые длины могут быть неточно, если `spline` является разрывным (т. е. кратность одного из внутренних узлов равна порядку сплайна) с неравными точками оценки - в таком случае в расчет включается только первый результат оценки.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен ни в одном из узлов в `knots.`
  TS_KNOTS_DECR
  , Если `knots` не монотонно возрастает.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_chord_lengths`](../../docs/core_catalog/bindings/math.lm2#L38369):**

  ```lm2
  math.spline\tinyspline\ts_bspline_chord_lengths(input_spline input_knots input_num input_lengths input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  pre: `knots` и `lengths` имеют длину `num.`.

  </details>

  **Реализация C:** [tinyspline.c:1691](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1691)

  Источник: [tinyspline.h:2005](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2005) · [Адаптер LMX: math.lm2:38349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38349) · [tinyspline.h:2037](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2037) · [Адаптер LMX: math.lm2:38349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38349)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_c5e2a8abe1aefce7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L38321)

  Вычисляет последовательность трехмерных frame (см. ::tsFrame) для сплайна `spline.`. Положение frame соответствует узлам в \p узлах. Реализация основана на:

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_compute_rmf`](../../docs/core_catalog/bindings/math.lm2#L38321):**

  ```lm2
  math.spline\tinyspline\ts_bspline_compute_rmf(input_spline input_knots input_num input_has_first_normal input_frames input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  {10.1145/1330511.1330513,
  author = {Ван, Вэньпин и J\"{u}ttler, Берт и Чжэн, Дайю и Лю, Ян}, title = {Вычисление фреймов, минимизирующих вращение}, год = {2008}, issue_date = {Март 2008}, издатель = {Association for Computing Machinery}, адрес = {Нью-Йорк, NY, USA}, том = {27}, номер = {1}, issn = {0730-0301}, url = {https://doi.org/10.1145/1330511.1330513}, doi = {10.1145/1330511.1330513}, абстракт = {Из-за минимального поворота, вращение минимизирующий frame (RMF) широко используется в компьютерной графике, включая моделирование поверхности с разверткой или смешиванием, проектирование и управление движением в компьютерной анимации и робототехнике, оптимизацию визуализации и планирование траектории инструмента в CAD/CAM. .

  Мы представляем новый простой и эффективный method для точного и стабильного расчета RMF кривой в 3D.

  Этот method, называемый method отражения double, использует. два отражения для вычисления каждого frame из предыдущего, чтобы получить последовательность frame для аппроксимации точного RMF. method отражения double имеет глобальную ошибку аппроксимации четвертого порядка, поэтому он намного точнее, чем два преобладающих в настоящее время method с ошибкой аппроксимации второго порядка - method проекции Клока и method вращения Блументаля, хотя все эти method имеют почти одинаковую вычислительную стоимость каждого frame. method отражения double намного проще и быстрее, чем использование стандартного method Рунге-Кутты четвертого порядка для интеграции определяющих ODE из RMF, хотя они имеют одинаковую точность.

  Мы также исследуем дополнительные свойства и расширения method отражения double и обсуждаем вариационные принципы проектирования движущихся frame с граничными условиями на основе. RMF.}, журнал = {ACM График.}, месяц = март,
  номер статьи = {2}, numpages = {18}, ключевые слова = {дизайн движения, поверхность развертки, движение, дифференциальная геометрия, кривая, рама, минимизирующая вращение} }

  pre: `knots` и `frames` имеют записи `num`.

  </details>

  **Реализация C:** [tinyspline.c:1537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1537)

  Источник: [tinyspline.h:1922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1922) · [Адаптер LMX: math.lm2:38300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38300) · [tinyspline.h:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1998) · [Адаптер LMX: math.lm2:38300](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38300)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b32bba86cf117101).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L38451)

  Создает глубокую копию `src` и сохраняет скопированные данные в `dest.` `src` , причем `dest` может быть одним и тем же instance.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_copy`](../../docs/core_catalog/bindings/math.lm2#L38451):**

  ```lm2
  math.spline\tinyspline\ts_bspline_copy(input_src input_dest input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. В отличие от `memcpy` и `memmove`, первый parameter является источником, а второй parameter — местом назначения.

  </details>

  **Реализация C:** [tinyspline.c:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-544)

  Источник: [tinyspline.h:1179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1179) · [Адаптер LMX: math.lm2:38440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38440) · [tinyspline.h:1198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1198) · [Адаптер LMX: math.lm2:38440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38440)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0eae1124a01e6d90).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L39310)

  Возвращает степень `spline.`.

  **Результат:** Степень `spline.`

  **Форма вызова [`ts_bspline_degree`](../../docs/core_catalog/bindings/math.lm2#L39310):**

  ```lm2
  math.spline\tinyspline\ts_bspline_degree(input_spline)
  ```

  **Реализация C:** [tinyspline.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-165)

  Источник: [tinyspline.h:720](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-720) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303) · [tinyspline.h:729](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-729) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b9568333041150bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L39318)

  Возвращает размерность `spline`, то есть количество компонентов его контрольных точек (::ts_bspline_control_points). Одномерные сплайны возможны, хотя их польза может быть сомнительной.

  **Результат:** Размер `spline` (>= 1).

  **Форма вызова [`ts_bspline_dimension`](../../docs/core_catalog/bindings/math.lm2#L39318):**

  ```lm2
  math.spline\tinyspline\ts_bspline_dimension(input_spline)
  ```

  **Реализация C:** [tinyspline.c:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-177)

  Источник: [tinyspline.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-742) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303) · [tinyspline.h:753](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-753) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8404a984ba4244d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L38464)

  Возвращает домен `spline.`.

  **Форма вызова [`ts_bspline_domain`](../../docs/core_catalog/bindings/math.lm2#L38464):**

  ```lm2
  math.spline\tinyspline\ts_bspline_domain(input_spline input_min input_max)
  ```

  **Реализация C:** [tinyspline.c:1482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1482)

  Источник: [tinyspline.h:1883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1883) · [Адаптер LMX: math.lm2:38456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38456) · [tinyspline.h:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1894) · [Адаптер LMX: math.lm2:38456](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_72e6f7af0c67fd49).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L39485)

  Освобождает данные `spline.`. После вызова этой function данные сплайна \p указывают на NULL.

  **Форма вызова [`ts_bspline_free`](../../docs/core_catalog/bindings/math.lm2#L39485):**

  ```lm2
  math.spline\tinyspline\ts_bspline_free(input_spline)
  ```

  **Реализация C:** [tinyspline.c:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-568)

  Источник: [tinyspline.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1217) · [Адаптер LMX: math.lm2:39480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39480) · [tinyspline.h:1225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1225) · [Адаптер LMX: math.lm2:39480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39480)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8657027055ba7ff5).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L39265)

  Создает новый сплайн, данные которого указывают на NULL.

  **Результат:** Новый сплайн, данные которого указывают на NULL.

  **Форма вызова [`ts_bspline_init`](../../docs/core_catalog/bindings/math.lm2#L39265):**

  ```lm2
  math.spline\tinyspline\ts_bspline_init()
  ```

  **Реализация C:** [tinyspline.c:401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-401)

  Источник: [tinyspline.h:1089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1089) · [Адаптер LMX: math.lm2:39258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39258) · [tinyspline.h:1096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1096) · [Адаптер LMX: math.lm2:39258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39258)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_f4652f5971a4ed11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L38628)

  Проверяет, меньше ли расстояние между конечными точками `spline` или равно `epsilon` для первых производных 'ts_bspline_degree - 1' (начиная с нулевой производной).

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_is_closed`](../../docs/core_catalog/bindings/math.lm2#L38628):**

  ```lm2
  math.spline\tinyspline\ts_bspline_is_closed(input_spline input_epsilon input_closed input_status)
  ```

  **Реализация C:** [tinyspline.c:1493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1493)

  Источник: [tinyspline.h:1898](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1898) · [Адаптер LMX: math.lm2:38614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38614) · [tinyspline.h:1917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1917) · [Адаптер LMX: math.lm2:38614](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_a4d026b7b3872551).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L38226)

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

  **Форма вызова [`ts_bspline_load`](../../docs/core_catalog/bindings/math.lm2#L38226):**

  ```lm2
  math.spline\tinyspline\ts_bspline_load(input_path input_spline input_status)
  ```

  **Реализация C:** [tinyspline.c:3112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3112)

  Источник: [tinyspline.h:2597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2597) · [Адаптер LMX: math.lm2:38210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38210) · [tinyspline.h:2629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2629) · [Адаптер LMX: math.lm2:38210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38210)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_d30a210085c3ff5b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L38295)

  Интерполирует между `origin` и `target` относительно parameter времени `t` (домен: [0, 1]; , при необходимости фиксируется).

  **Результат:** [out] TS_SUCCESS
  Об успехе.
  TS_MALLOC Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_morph`](../../docs/core_catalog/bindings/math.lm2#L38295):**

  ```lm2
  math.spline\tinyspline\ts_bspline_morph(input_origin input_target input_t input_epsilon input_out input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Интерполирует между `origin` и `target` относительно parameter времени `t` (домен: [0, 1]; , при необходимости фиксируется). Результирующий сплайн сохраняется в `out.`. Поскольку следует ожидать, что эта function будет вызываться несколько раз подряд (например, для плавного перехода от одного сплайна к другому), memory для `out` выделяется только в том случае, если она указывает на NULL или если ее необходимо увеличить для хранения результата интерполяции (что может произойти только в случае, если `origin` или `target` — или оба — были изменены с момента последнего вызова). Таким образом, эту function можно использовать следующим образом:

  tsReal т; tsBSpline происхождение = ...
  tsBSpline цель = ...
  tsBSpline морф = ts_bspline_init(); for (t = (tsReal) 0.0; t <= (tsReal) 1.0; t += (tsReal) 0.001)
  ts_bspline_morph(&origin, &target, t, ..., &morph, ...); ts_bspline_free(&morph);

  Следует отметить, что эта function при необходимости выравнивает `origin` и цель \p с помощью ::ts_bspline_align. Чтобы избежать дополнительных затрат на alignment шлицев, `origin` и `target` следует выровнять заранее.

  цель. Обратите внимание, что передаваемое значение привязано к домену [0, 1].

  </details>

  **Реализация C:** [tinyspline.c:2730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2730)

  Источник: [tinyspline.h:2461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2461) · [Адаптер LMX: math.lm2:38274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38274) · [tinyspline.h:2504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2504) · [Адаптер LMX: math.lm2:38274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38274)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_1c956098b7f6f2cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L39497)

  Переносит право собственности на данные `src` на `dest.`. После вызова этой function данные `src` указывают на NULL. Не освобождает данные \p dest. `src` и `dest` могут быть одним и тем же instance (в этом случае данные src остаются).

  **Форма вызова [`ts_bspline_move`](../../docs/core_catalog/bindings/math.lm2#L39497):**

  ```lm2
  math.spline\tinyspline\ts_bspline_move(input_src input_dest)
  ```

  **Реализация C:** [tinyspline.c:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-559)

  Источник: [tinyspline.h:1202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1202) · [Адаптер LMX: math.lm2:39489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39489) · [tinyspline.h:1214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1214) · [Адаптер LMX: math.lm2:39489](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39489)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_503dc6452e631239).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L39254)

  Создает новый сплайн и сохраняет результат в `spline.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_DIM_ZERO Если `dimension` — это `0.`
  TS_DEG_GE_NCTRLP
  If `degree` >= `num_control_points.`
  TS_NUM_KNOTS
  Если `type` — ::TS_BEZIERS и (`num_control_points` % `degree` + 1) != 0.
  TS_MALLOC
  Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_new`](../../docs/core_catalog/bindings/math.lm2#L39254):**

  ```lm2
  math.spline\tinyspline\ts_bspline_new(input_num_control_points input_dimension input_degree input_type input_spline input_status)
  ```

  **Реализация C:** [tinyspline.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-459)

  Источник: [tinyspline.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1098) · [Адаптер LMX: math.lm2:39237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39237) · [tinyspline.h:1126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1126) · [Адаптер LMX: math.lm2:39237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39237)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_9764fc9f72f28155).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L39346)

  Возвращает порядок (градус + 1) `spline.`.

  **Результат:** Заказ `spline.`

  **Форма вызова [`ts_bspline_order`](../../docs/core_catalog/bindings/math.lm2#L39346):**

  ```lm2
  math.spline\tinyspline\ts_bspline_order(input_spline)
  ```

  <a id="worked-capi_69578d70d1f9f4d1"></a>
  **Пример на LMX · `ts_bspline_order`**

  Сверим ответ `ts_bspline_order` с контрольным значением `expected` того же типа.

  ```lm2
  size_t: observed := math.spline\tinyspline\ts_bspline_order(spline)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [tinyspline.c:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-171)

  Источник: [tinyspline.h:731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-731) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303) · [tinyspline.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-740) · [Адаптер LMX: math.lm2:39303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39303)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_69578d70d1f9f4d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L38206)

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

  **Форма вызова [`ts_bspline_parse_json`](../../docs/core_catalog/bindings/math.lm2#L38206):**

  ```lm2
  math.spline\tinyspline\ts_bspline_parse_json(input_json input_spline input_status)
  ```

  **Реализация C:** [tinyspline.c:3074](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3074)

  Источник: [tinyspline.h:2542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2542) · [Адаптер LMX: math.lm2:38190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38190) · [tinyspline.h:2572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2572) · [Адаптер LMX: math.lm2:38190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38190)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_c87a34de1164300d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L38243)

  Сохраняет `spline` как файл JSON ASCII .

  **Результат:** TS_SUCCESS Об успехе.
  TS_IO_ERROR Если при сохранении произошла ошибка `spline.`
  TS_MALLOC
  Если не удалось выделить memory.

  **Форма вызова [`ts_bspline_save`](../../docs/core_catalog/bindings/math.lm2#L38243):**

  ```lm2
  math.spline\tinyspline\ts_bspline_save(input_spline input_path input_status)
  ```

  **Реализация C:** [tinyspline.c:3096](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3096)

  Источник: [tinyspline.h:2576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2576) · [Адаптер LMX: math.lm2:38231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38231) · [tinyspline.h:2593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2593) · [Адаптер LMX: math.lm2:38231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_204054b3e0e0b02f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L38771)

  Извлекает подсплайн из `spline` относительно заданного домена <tt>[knot0, knot1]</tt>. Узлы `knot0` и `knot1` должны находиться в пределах домена `spline` и не должны быть равными согласно ::ts_knots_equal. Однако `knot0` может быть больше, чем `knot1.`. В этом случае контрольные точки субсплайна меняются местами.

  **Результат:** TS_SUCCESS Об успехе.
  TS_U_UNDEFINED Если `spline` не определен в `knot0` или `knot1.`
  TS_NO_RESULT
  Если `knot0` и `knot1` равны в соответствии с ::ts_knots_equal.
  TS_MALLOC
  Если memory allocation не удалось.

  **Форма вызова [`ts_bspline_sub_spline`](../../docs/core_catalog/bindings/math.lm2#L38771):**

  ```lm2
  math.spline\tinyspline\ts_bspline_sub_spline(input_spline input_knot0 input_knot1 input_sub input_status)
  ```

  **Реализация C:** [tinyspline.c:1743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-1743)

  Источник: [tinyspline.h:2043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2043) · [Адаптер LMX: math.lm2:38752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38752) · [tinyspline.h:2072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2072) · [Адаптер LMX: math.lm2:38752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38752)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_cba29c1ba89ed05a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L38671)

  Выпрямляет контрольные точки `spline` в соответствии с `beta` (0 . Получает линию, соединяющую первую и последнюю контрольные точки; 1 сохраняет первоначальную форму). Значение `beta` фиксируется как [0, 1]. . Если `spline` != `out`, внутреннее состояние `spline` не изменяется, то есть `out` является новым независимым instance ::tsBSpline.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_tension`](../../docs/core_catalog/bindings/math.lm2#L38671):**

  ```lm2
  math.spline\tinyspline\ts_bspline_tension(input_spline input_beta input_out input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Эта function основана на:

  {10.1109/TVCG.2006.147,
  author = {Холтен, Дэнни}, журнал = {IEEE Транзакции по визуализации и компьютерной графике}, title = {Hierarchical Edge Bundles: визуализация отношений смежности в иерархических данных}, год = {2006}, том = {12}, номер = {5}, страницы = {741-748}, абстракт = {Составной график — это часто встречающийся type dataset. Между элементами задаются отношения, а также для элементов определяется иерархия. Мы представляем новый method визуализации таких составных графов.

  Наш подход основан на визуальном объединении ребер смежности, то есть неиерархических ребер, вместе. Мы понимаем это следующим образом. Мы предполагаем, что иерархия отображается с помощью стандартного method визуализации дерева.

  Затем мы сгибаем каждое ребро смежности, смоделированное как кривая B-сплайна, к полилинии, определяемой путем через ребра включения от одного узла к другому. Такое иерархическое объединение уменьшает визуальный беспорядок, а также визуализирует неявные ребра смежности между родительскими узлами, которые являются результатом явных ребер смежности между соответствующими дочерними узлами. Более того, иерархическое объединение ребер — это универсальный method, который можно использовать в сочетании с существующими method визуализации дерева.

  Мы иллюстрируем нашу технику, предоставляя примеры визуализаций, и обсуждаем результаты на основе неформальной оценки, предоставленной потенциальными пользователями таких визуализаций.}, ключевые слова = {}, doi = {10.1109/TVCG.2006.147}, ISSN = {1941-0506}, месяц = {Сентябрь}, }

  Холтен называет его "straightening" (страница 744, уравнение 1).

  </details>

  **Реализация C:** [tinyspline.c:2273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-2273)

  Источник: [tinyspline.h:2300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2300) · [Адаптер LMX: math.lm2:38656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38656) · [tinyspline.h:2363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2363) · [Адаптер LMX: math.lm2:38656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_7f3c3fef0d0b83dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L38385)

  Сериализует `spline` в string JSON с нулевым завершением и сохраняет результат в `json.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_bspline_to_json`](../../docs/core_catalog/bindings/math.lm2#L38385):**

  ```lm2
  math.spline\tinyspline\ts_bspline_to_json(input_spline input_json input_status)
  ```

  **Реализация C:** [tinyspline.c:3058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3058)

  Источник: [tinyspline.h:2522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2522) · [Адаптер LMX: math.lm2:38374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38374) · [tinyspline.h:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2538) · [Адаптер LMX: math.lm2:38374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38374)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b989097404b3469d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="example-capi_b9568333041150bd"></a>
#### Пример на LMX · `ts_bspline_degree`

Некоторые формулы для кривых требуют порядок сплайна. В TinySpline можно узнать степень многочленов, из которых построена кривая.

```lm2
SplineOrder:
    const: @math.spline\tinyspline\tsBSpline: spline
    return: size_t
    run:
        size_t: degree := math.spline\tinyspline\ts_bspline_degree(spline)
        return: degree + 1
```

У кубического сплайна степень 3. Порядок на единицу больше и равен 4.

[`ts_bspline_degree`](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b9568333041150bd) · [Исходные данные](../../docs/core_catalog/bindings/base_tinyspline.help.lm2#L53) · [Проверка вызова](../../docs/core_catalog/bindings/base_tinyspline.help.lm2#L67)

**Практические примеры**

- [Точка на линейном сплайне](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#scenario-more_science_linear_spline_point)

<a id="family-numeric-helper-2"></a>
### Числовые вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `x`, `y`, `z`, `dim` | Векторы из dim координат для расстояний, нормализации и интерполяции. |
| `out` | Массив dim координат результата. |
| `val`, `w` | Скалярный множитель или вес выбранной векторной операции. |
| `arr`, `num`, `buf` | Массив чисел, его длина и выходной буфер вспомогательной операции. |

- [`math.spline\ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L39190)

  Заполняет заданный array `arr` `val.`.

  **Форма вызова [`ts_arr_fill`](../../docs/core_catalog/bindings/math.lm2#L39190):**

  ```lm2
  math.spline\tinyspline\ts_arr_fill(input_arr input_num input_val)
  ```

  **Реализация C:** [tinyspline.c:3457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3457)

  Источник: [tinyspline.h:3075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3075) · [Адаптер LMX: math.lm2:39181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39181) · [tinyspline.h:3086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3086) · [Адаптер LMX: math.lm2:39181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39181)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_aefed93ad97c6831).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_distance`](../../docs/core_catalog/bindings/math.lm2#L38868)

  Возвращает евклидово расстояние между точками `x` и `y.`.

  **Результат:** Евклидово расстояние точек `x` и `y.`

  **Форма вызова [`ts_distance`](../../docs/core_catalog/bindings/math.lm2#L38868):**

  ```lm2
  math.spline\tinyspline\ts_distance(input_x input_y input_dim)
  ```

  **Реализация C:** [tinyspline.c:3466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3466)

  Источник: [tinyspline.h:3090](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3090) · [Адаптер LMX: math.lm2:38858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38858) · [tinyspline.h:3103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-3103) · [Адаптер LMX: math.lm2:38858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38858)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_11cf973f7a63348a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L39203)

  Инициализирует вектор `out` с помощью `x` и `y.`.

  **Форма вызова [`ts_vec2_init`](../../docs/core_catalog/bindings/math.lm2#L39203):**

  ```lm2
  math.spline\tinyspline\ts_vec2_init(input_out input_x input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  out имеет размерность `2.`

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3148)

  Источник: [tinyspline.h:2646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2646) · [Адаптер LMX: math.lm2:39195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39195) · [tinyspline.h:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2659) · [Адаптер LMX: math.lm2:39195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_923e11b4323d2be7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L39156)

  Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `2`). Если `dim` меньше \c 2, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `2`) игнорируются.

  **Форма вызова [`ts_vec2_set`](../../docs/core_catalog/bindings/math.lm2#L39156):**

  ```lm2
  math.spline\tinyspline\ts_vec2_set(input_out input_x input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  out имеет размерность `2.`

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3181)

  Источник: [tinyspline.h:2706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2706) · [Адаптер LMX: math.lm2:39145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39145) · [tinyspline.h:2722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2722) · [Адаптер LMX: math.lm2:39145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_71da2152710458bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L38833)

  Вычисляет векторное произведение (также известное как векторное произведение или произведение направленной площади) векторов `x` и `y.`.

  **Форма вызова [`ts_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L38833):**

  ```lm2
  math.spline\tinyspline\ts_vec3_cross(input_x input_y input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  до: `x` и `y` имеют размерность `3.`.

  </details>

  **Реализация C:** [tinyspline.c:3278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3278)

  Источник: [tinyspline.h:2854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2854) · [Адаптер LMX: math.lm2:38825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38825) · [tinyspline.h:2868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2868) · [Адаптер LMX: math.lm2:38825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38825)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8519118d6296158d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L39217)

  Инициализирует вектор `out` с помощью `x`, `y`,  и `z.`.

  **Форма вызова [`ts_vec3_init`](../../docs/core_catalog/bindings/math.lm2#L39217):**

  ```lm2
  math.spline\tinyspline\ts_vec3_init(input_out input_x input_y input_z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  out имеет размерность `3.`

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3157)

  Источник: [tinyspline.h:2663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2663) · [Адаптер LMX: math.lm2:39208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39208) · [tinyspline.h:2678](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2678) · [Адаптер LMX: math.lm2:39208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39208)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_f378123879926c64).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L39166)

  Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `3`). Если `dim` меньше \c 3, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `3`) игнорируются.

  **Форма вызова [`ts_vec3_set`](../../docs/core_catalog/bindings/math.lm2#L39166):**

  ```lm2
  math.spline\tinyspline\ts_vec3_set(input_out input_x input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  out имеет размерность `3.`

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3192)

  Источник: [tinyspline.h:2726](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2726) · [Адаптер LMX: math.lm2:39145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39145) · [tinyspline.h:2742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2742) · [Адаптер LMX: math.lm2:39145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_8a20ae5ad8133ebe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L39232)

  Инициализирует вектор `out` с помощью `x`, `y`, `z`,  и `w.`.

  **Форма вызова [`ts_vec4_init`](../../docs/core_catalog/bindings/math.lm2#L39232):**

  ```lm2
  math.spline\tinyspline\ts_vec4_init(input_out input_x input_y input_z input_w)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  out имеет размерность `4.`

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3168)

  Источник: [tinyspline.h:2683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2683) · [Адаптер LMX: math.lm2:39222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39222) · [tinyspline.h:2700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2700) · [Адаптер LMX: math.lm2:39222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_dbe6ab8567f68cdb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L39176)

  Копирует значения вектора `x` (вектор с размерностью `dim`) в вектор `out` (вектор с размерностью `4`). Если `dim` меньше \c 4, остальные значения `out` устанавливаются в `0.`. Лишние значения в `x` (т. е. `dim` больше, чем `4`) игнорируются.

  **Форма вызова [`ts_vec4_set`](../../docs/core_catalog/bindings/math.lm2#L39176):**

  ```lm2
  math.spline\tinyspline\ts_vec4_set(input_out input_x input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  out имеет размерность `4.`

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3203)

  Источник: [tinyspline.h:2746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2746) · [Адаптер LMX: math.lm2:39145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39145) · [tinyspline.h:2762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2762) · [Адаптер LMX: math.lm2:39145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39145)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_5b2487291c05da22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L38892)

  Добавляет вектор `y` к вектору `x` и сохраняет результат в векторе `out.`.

  **Форма вызова [`ts_vec_add`](../../docs/core_catalog/bindings/math.lm2#L38892):**

  ```lm2
  math.spline\tinyspline\ts_vec_add(input_x input_y input_dim input_out)
  ```

  **Реализация C:** [tinyspline.c:3214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3214)

  Источник: [tinyspline.h:2766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2766) · [Адаптер LMX: math.lm2:38882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38882) · [tinyspline.h:2780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2780) · [Адаптер LMX: math.lm2:38882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38882)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b3777778aa982c37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L38853)

  Вычисляет угол в градусах между векторами `x` и `y.` Угол возвращается без знака: выбирается меньший из двух возможных углов. parameter `buf`, который допускает NULL, задаёт buffer на случай, если `x`, y или оба вектора не нормализованы. Если `buf` равен `NULL`, предполагается, что x и `y` уже нормализованы. Если `buf` не равен `NULL`, он должен указывать на storage размером вдвое больше `dim`; туда записываются нормализованные векторы `x` и `y`.

  **Результат:** Угол между `x` и \y с <tt>0.0 <= angle <= 180.0</tt>.

  **Форма вызова [`ts_vec_angle`](../../docs/core_catalog/bindings/math.lm2#L38853):**

  ```lm2
  math.spline\tinyspline\ts_vec_angle(input_x input_y input_buf input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  buf имеет либо `NULL`, либо длину <tt>2 * dim</tt>.
  NULL, . Ожидается, что `x` и `y` уже нормализованы.

  предварительно:

  </details>

  **Реализация C:** [tinyspline.c:3253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3253)

  Источник: [tinyspline.h:2825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2825) · [Адаптер LMX: math.lm2:38838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38838) · [tinyspline.h:2849](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2849) · [Адаптер LMX: math.lm2:38838](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38838)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_2cf94013f85c7b9c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L38877)

  Вычисляет скалярное произведение (также известное как скалярное произведение) векторов `x` и `y.`.

  **Результат:** Скалярное произведение `x` и \y.

  **Форма вызова [`ts_vec_dot`](../../docs/core_catalog/bindings/math.lm2#L38877):**

  ```lm2
  math.spline\tinyspline\ts_vec_dot(input_x input_y input_dim)
  ```

  <a id="worked-capi_ad6807bb3254aaed"></a>
  **Пример на LMX · `ts_vec_dot`**

  Соберём входные данные для `ts_vec_dot` в одном описании метода.

  ```lm2
  ReadTsVecDot:
      const: @math.spline\tinyspline\tsReal: x
      const: @math.spline\tinyspline\tsReal: y
      size_t: dim
      return: math.spline\tinyspline\tsReal
      run:
          return: math.spline\tinyspline\ts_vec_dot(x y dim)
  ```

  При вызове `run` получим значение типа `tsReal`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  0, если `dim` равен `0.`

  сообщение:

  </details>

  **Реализация C:** [tinyspline.c:3241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3241)

  Источник: [tinyspline.h:2805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2805) · [Адаптер LMX: math.lm2:38858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38858) · [tinyspline.h:2821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2821) · [Адаптер LMX: math.lm2:38858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38858)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_ad6807bb3254aaed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L38984)

  Определяет длину вектора `x.`.

  **Форма вызова [`ts_vec_mag`](../../docs/core_catalog/bindings/math.lm2#L38984):**

  ```lm2
  math.spline\tinyspline\ts_vec_mag(input_x input_dim)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  0, если `dim` равен `0.`

  сообщение:

  </details>

  **Реализация C:** [tinyspline.c:3307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3307)

  Источник: [tinyspline.h:2891](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2891) · [Адаптер LMX: math.lm2:38976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38976) · [tinyspline.h:2902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2902) · [Адаптер LMX: math.lm2:38976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38976)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_f9d257dbf8abb87c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L39070)

  Умножает вектор `x` на скаляр `val` и сохраняет результат в векторе \p out.

  **Форма вызова [`ts_vec_mul`](../../docs/core_catalog/bindings/math.lm2#L39070):**

  ```lm2
  math.spline\tinyspline\ts_vec_mul(input_x input_dim input_val input_out)
  ```

  **Реализация C:** [tinyspline.c:3318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3318)

  Источник: [tinyspline.h:2905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2905) · [Адаптер LMX: math.lm2:39059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39059) · [tinyspline.h:2920](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2920) · [Адаптер LMX: math.lm2:39059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_4cf8935b54fa8dfb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L38998)

  Нормализует вектор `x.`

  **Форма вызова [`ts_vec_norm`](../../docs/core_catalog/bindings/math.lm2#L38998):**

  ```lm2
  math.spline\tinyspline\ts_vec_norm(input_x input_dim input_out)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  0, если длина `x` (см. ::ts_vec_mag) меньше ::TS_LENGTH_ZERO.

  сообщение:

  </details>

  **Реализация C:** [tinyspline.c:3292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3292)

  Источник: [tinyspline.h:2872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2872) · [Адаптер LMX: math.lm2:38989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38989) · [tinyspline.h:2887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2887) · [Адаптер LMX: math.lm2:38989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38989)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_36c6b931971c960a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L38901)

  Вычитает вектор `y` из вектора `x` и сохраняет результат в векторе \p out.

  **Форма вызова [`ts_vec_sub`](../../docs/core_catalog/bindings/math.lm2#L38901):**

  ```lm2
  math.spline\tinyspline\ts_vec_sub(input_x input_y input_dim input_out)
  ```

  **Реализация C:** [tinyspline.c:3225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-3225)

  Источник: [tinyspline.h:2785](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2785) · [Адаптер LMX: math.lm2:38882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38882) · [tinyspline.h:2800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-2800) · [Адаптер LMX: math.lm2:38882](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38882)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_17a52aac4cc7c273).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

<a id="family-evaluation-2"></a>
### Результат вычисления сплайна

| Аргументы | Назначение и использование |
| --- | --- |
| `net`, `src` | Результат De Boor, из которого читают размерность, узел, точки и вычисленное значение. |
| `dest`, `result` | Назначение копирования или массив результата. Формы `_ptr` возвращают внутренний массив; копирующие getters выделяют отдельный массив. |
| `status` | Место для кода и сообщения об ошибке. |

- [`math.spline\ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L38820)

  Создает глубокую копию `src` и сохраняет скопированные данные в `dest.` `src` , причем `dest` может быть одним и тем же instance.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_deboornet_copy`](../../docs/core_catalog/bindings/math.lm2#L38820):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_copy(input_src input_dest input_status)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Примечание. В отличие от `memcpy` и `memmove`, первый parameter является источником, а второй parameter — местом назначения.

  </details>

  **Реализация C:** [tinyspline.c:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-737)

  Источник: [tinyspline.h:1543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1543) · [Адаптер LMX: math.lm2:38809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38809) · [tinyspline.h:1562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1562) · [Адаптер LMX: math.lm2:38809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38809)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_0226c6eb97a130a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L39399)

  Возвращает размерность `net`, то есть количество составляющих его точек (::ts_deboornet_points) и результата (::ts_deboornet_result). Одномерные сети возможны, хотя их польза может быть сомнительной.

  **Результат:** Размерность `net` (>= 1).

  **Форма вызова [`ts_deboornet_dimension`](../../docs/core_catalog/bindings/math.lm2#L39399):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_dimension(input_net)
  ```

  **Реализация C:** [tinyspline.c:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-606)

  Источник: [tinyspline.h:1356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1356) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1368) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_4c3418ee73e68b5b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L39507)

  Освобождает данные `net.`. После вызова этой function данные `net` указывают на NULL.

  **Форма вызова [`ts_deboornet_free`](../../docs/core_catalog/bindings/math.lm2#L39507):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_free(input_net)
  ```

  **Реализация C:** [tinyspline.c:730](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-730)

  Источник: [tinyspline.h:1581](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1581) · [Адаптер LMX: math.lm2:39502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39502) · [tinyspline.h:1589](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1589) · [Адаптер LMX: math.lm2:39502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39502)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_c122e749cb3877d8).

  **По теме:** [DevDocs: free (связанная операция C)](https://devdocs.io/c/memory/free) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L39406)

  Возвращает index узла `net.`.

  **Результат:** index [u_k, u_k+1) , где `u` является узлом `net.`.

  **Форма вызова [`ts_deboornet_index`](../../docs/core_catalog/bindings/math.lm2#L39406):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_index(input_net)
  ```

  **Реализация C:** [tinyspline.c:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-588)

  Источник: [tinyspline.h:1321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1321) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1330) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_89c6be87f7acbfb0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L39275)

  Создает новую сеть, данные которой указывают на NULL.

  **Результат:** Новая сеть, данные которой указывают на NULL.

  **Форма вызова [`ts_deboornet_init`](../../docs/core_catalog/bindings/math.lm2#L39275):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_init()
  ```

  **Реализация C:** [tinyspline.c:693](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-693)

  Источник: [tinyspline.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1534) · [Адаптер LMX: math.lm2:39268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39268) · [tinyspline.h:1541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1541) · [Адаптер LMX: math.lm2:39268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39268)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b573617556259361).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L39420)

  Возвращает длину результирующего array `net.`.

  **Результат:** Длина результирующего array `net.`

  **Форма вызова [`ts_deboornet_len_result`](../../docs/core_catalog/bindings/math.lm2#L39420):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_len_result(input_net)
  ```

  <a id="worked-capi_82f91564951781e9"></a>
  **Пример на LMX · `ts_deboornet_len_result`**

  Сравним результат `ts_deboornet_len_result` с порогом 16, включая саму границу.

  ```lm2
  size_t: measured := math.spline\tinyspline\ts_deboornet_len_result(net)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [tinyspline.c:649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-649)

  Источник: [tinyspline.h:1440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1440) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1449) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_82f91564951781e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L39519)

  Переносит право собственности на данные `src` на `dest.`. После вызова этой function данные `src` указывают на NULL. Не освобождает данные \p dest. `src` и `dest` могут быть одним и тем же instance (в этом случае данные src остаются).

  **Форма вызова [`ts_deboornet_move`](../../docs/core_catalog/bindings/math.lm2#L39519):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_move(input_src input_dest)
  ```

  **Реализация C:** [tinyspline.c:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-752)

  Источник: [tinyspline.h:1566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1566) · [Адаптер LMX: math.lm2:39511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39511) · [tinyspline.h:1578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1578) · [Адаптер LMX: math.lm2:39511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_b9943cd4b522823b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L39427)

  Возвращает кратность узла `net.`.

  **Результат:** Кратность узла `net.`

  **Форма вызова [`ts_deboornet_multiplicity`](../../docs/core_catalog/bindings/math.lm2#L39427):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_multiplicity(input_net)
  ```

  **Реализация C:** [tinyspline.c:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-594)

  Источник: [tinyspline.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1332) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1341) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_327a15fa40419f0a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L39448)

  Возвращает количество точек в array результатов `net` (1 <= num_result <= 2)..

  **Результат:** Количество точек в array результатов `net.`

  **Форма вызова [`ts_deboornet_num_result`](../../docs/core_catalog/bindings/math.lm2#L39448):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_num_result(input_net)
  ```

  **Реализация C:** [tinyspline.c:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-656)

  Источник: [tinyspline.h:1451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1451) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1461) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_ae9eb1c9b5d8f34f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L38804)

  Возвращает глубокую копию результата `net.`.

  **Результат:** TS_SUCCESS Об успехе.
  TS_MALLOC Если выделение memory не удалось.

  **Форма вызова [`ts_deboornet_result`](../../docs/core_catalog/bindings/math.lm2#L38804):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_result(input_net input_result input_status)
  ```

  **Реализация C:** [tinyspline.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-674)

  Источник: [tinyspline.h:1491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1491) · [Адаптер LMX: math.lm2:38792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38792) · [tinyspline.h:1507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1507) · [Адаптер LMX: math.lm2:38792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-38792)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_12a3d0efd1a73671).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L39387)

  Возвращает pointer на array результатов `net.`. Обратите внимание, что type возвращаемого значения этой function не зря — `const`. Клиенты должны только читать возвращенный array. При подавлении константности и записи в array для получения более подробной информации клиент самостоятельно следит за согласованностью внутреннего состояния `net.`. Чтобы получить копию результата `net`, используйте ::ts_deboornet_result.

  **Результат:** pointer на array результатов `net.`

  **Форма вызова [`ts_deboornet_result_ptr`](../../docs/core_catalog/bindings/math.lm2#L39387):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_result_ptr(input_net)
  ```

  **Реализация C:** [tinyspline.c:668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-668)

  Источник: [tinyspline.h:1475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1475) · [Адаптер LMX: math.lm2:39367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39367) · [tinyspline.h:1489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1489) · [Адаптер LMX: math.lm2:39367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39367)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_ee9a252266b30df6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

- [`math.spline\ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L39464)

  Возвращает размер результирующего array `net.`. Эта function может быть полезна при копировании результатов с использованием `memcpy` или `memmove.`.

  **Результат:** TS_SUCCESS Размер результирующего array `net.`.

  **Форма вызова [`ts_deboornet_sof_result`](../../docs/core_catalog/bindings/math.lm2#L39464):**

  ```lm2
  math.spline\tinyspline\ts_deboornet_sof_result(input_net)
  ```

  **Реализация C:** [tinyspline.c:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.c&lang=ru#line-662)

  Источник: [tinyspline.h:1463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1463) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391) · [tinyspline.h:1473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Ftinyspline%2Fsrc%2Ftinyspline.h&lang=ru#line-1473) · [Адаптер LMX: math.lm2:39391](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-39391)

  [Полная справка](../../docs/core_catalog/bindings/help/base_tinyspline.ru.md#method-capi_5b523ea906c4d164).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: B-сплайн](https://ru.wikipedia.org/wiki/B-%D1%81%D0%BF%D0%BB%D0%B0%D0%B9%D0%BD) · [Репозиторий: tinyspline](https://github.com/msteinbeck/tinyspline)

[Все группы операторов](../operators.ru.md)
