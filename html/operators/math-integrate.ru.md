# Численное интегрирование

Численное интегрирование — библиотеки CQUADPACK, Sparse Grid HW и Stroud Rule.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\integrate`.

Сначала выберите область интегрирования и вес, затем правило квадратуры или адаптивный алгоритм. Узлы и веса задают взвешенную сумму значений функции; адаптивный метод дополнительно уточняет разбиение по оценке ошибки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CQUADPACK | [Справка](../../docs/core_catalog/bindings/base_cquadpack.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L2982) | Численное интегрирование с адаптивным разбиением интервала и весовыми функциями. |
| Sparse Grid HW | [Справка](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L3931) | Правила Кленшоу — Кёртиса и другие разреженные сетки для многомерного интегрирования. |
| Stroud Rule | [Справка](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L4778) | Многомерное численное интегрирование и вычисление объёмов областей. |

## Содержание

- [Области с весовыми функциями](#purpose-weighted-regions)
- [Многоугольники и многогранники](#purpose-polygons)
- [Одномерные и составные квадратуры](#purpose-quadrature)
- [Сферы, шары и эллипсоиды](#purpose-sphere-ball)
- [Симплексы, треугольники и тетраэдры](#purpose-simplex)
- [Прямоугольные области](#purpose-box)
- [Круги, кольца, конусы и торы](#purpose-round-regions)
- [Квадратурные правила, узлы и веса](#purpose-gauss)
- [Разреженные сетки](#purpose-sparse)
- [Адаптивное интегрирование](#purpose-adaptive)
- [Моменты, мономы и точные интегралы](#purpose-moments)
- [Числовые вспомогательные операции](#purpose-utilities)

<a id="purpose-weighted-regions"></a>
## Области с весовыми функциями

Вес входит в определение интеграла. Для экспоненциального или другого заданного веса используйте предназначенное для него правило и соответствующую область.

| Аргументы | Назначение и использование |
| --- | --- |
| `n`, `o` | Размерность области и число узлов квадратуры. |
| `x`, `w` | Выходные узлы (по n координат на узел) и o весов. |
| `alpha`, `beta`, `option` | Параметры весовой функции и вариант квадратурного правила. |
| `expon` | Массив показателей монома по каждой из n координат. |

- [`math\integrate\lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6962)

  **Форма вызова [`lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6962):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1(input_n input_alpha input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:3543 (cn_geg_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3543)

  Источник: [lmx_stroud.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6950) · [stroud_rule.c:3579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_e69f21b031d76d1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6511)

  **Форма вызова [`lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6511):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1_size(input_n input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:3620 (cn_geg_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3620)

  Источник: [lmx_stroud.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:6504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6504) · [stroud_rule.c:3656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_14b5bd5cc7148e3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6971)

  **Форма вызова [`lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6971):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1(input_n input_alpha input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:3680 (cn_geg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3680)

  Источник: [lmx_stroud.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6950) · [stroud_rule.c:3716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_792c48473feaf000).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6517)

  **Форма вызова [`lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6517):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1_size(input_n input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:3767 (cn_geg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3767)

  Источник: [lmx_stroud.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:6504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6504) · [stroud_rule.c:3803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3803)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f26c435625cf9050).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6980)

  **Форма вызова [`lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6980):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu(input_n input_alpha input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:3827 (cn_geg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3827)

  Источник: [lmx_stroud.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6950) · [stroud_rule.c:3872](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3872)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_71c7da98339021d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6523)

  **Форма вызова [`lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6523):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu_size(input_n input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:3948 (cn_geg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3948)

  Источник: [lmx_stroud.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:6504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6504) · [stroud_rule.c:3993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6098b458c3e91061).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6989)

  **Форма вызова [`lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6989):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu(input_n input_alpha input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:4017 (cn_geg_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4017)

  Источник: [lmx_stroud.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6950) · [stroud_rule.c:4062](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4062)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f96b3e082d5727d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6529)

  **Форма вызова [`lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6529):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu_size(input_n input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:4127 (cn_geg_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4127)

  Источник: [lmx_stroud.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:6504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6504) · [stroud_rule.c:4172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4172)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_61c8765f2641491f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6932)

  **Форма вызова [`lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6932):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_monomial_integral(input_n input_alpha input_expon)
  ```

  **Реализация C:** [stroud_rule.c:4196 (cn_geg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4196)

  Источник: [lmx_stroud.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-60) · [Адаптер LMX: math.lm2:6923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6923) · [stroud_rule.c:4231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ea9c2af2fcfcb492).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/math.lm2#L6896)

  **Форма вызова [`lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/math.lm2#L6896):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1(input_n input_alpha input_beta input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:4264 (cn_jac_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4264)

  Источник: [lmx_stroud.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:6881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6881) · [stroud_rule.c:4301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f3b9239df41014be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6778)

  **Форма вызова [`lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6778):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1_size(input_n input_alpha input_beta)
  ```

  **Реализация C:** [stroud_rule.c:4350 (cn_jac_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4350)

  Источник: [lmx_stroud.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6768) · [stroud_rule.c:4386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_058f59116bd7ae10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/math.lm2#L6907)

  **Форма вызова [`lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/math.lm2#L6907):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1(input_n input_alpha input_beta input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:4418 (cn_jac_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4418)

  Источник: [lmx_stroud.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:6881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6881) · [stroud_rule.c:4455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4455)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a1e6f8e1b55e5e1c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6786)

  **Форма вызова [`lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6786):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1_size(input_n input_alpha input_beta)
  ```

  **Реализация C:** [stroud_rule.c:4514 (cn_jac_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4514)

  Источник: [lmx_stroud.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6768) · [stroud_rule.c:4550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0440c5b309b2d4ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6918)

  **Форма вызова [`lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6918):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu(input_n input_alpha input_beta input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:4582 (cn_jac_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4582)

  Источник: [lmx_stroud.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:6881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6881) · [stroud_rule.c:4628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4628)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_e68e2b611bd16758).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6794)

  **Форма вызова [`lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6794):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu_size(input_n input_alpha input_beta)
  ```

  **Реализация C:** [stroud_rule.c:4713 (cn_jac_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4713)

  Источник: [lmx_stroud.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:6768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6768) · [stroud_rule.c:4758](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4758)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_89f2f4dee6a03815).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6876)

  **Форма вызова [`lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6876):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_monomial_integral(input_n input_alpha input_beta input_expon)
  ```

  **Реализация C:** [stroud_rule.c:4790 (cn_jac_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4790)

  Источник: [lmx_stroud.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:6865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6865) · [stroud_rule.c:4820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4820)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_49f70a3a7bfc106c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/math.lm2#L7139)

  **Форма вызова [`lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/math.lm2#L7139):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:4846 (cn_leg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4846)

  Источник: [lmx_stroud.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:4878](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b776effc8a3c2eeb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5165)

  **Форма вызова [`lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5165):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:4910 (cn_leg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4910)

  Источник: [lmx_stroud.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-73) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:4942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4942)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6bb91a01010280b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7147)

  **Форма вызова [`lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7147):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:4957 (cn_leg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4957)

  Источник: [lmx_stroud.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:4998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4998)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cbe61848e0d74b3f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5170)

  **Форма вызова [`lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5170):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:5066 (cn_leg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5066)

  Источник: [lmx_stroud.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:5107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d4362c8c29e61711).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/math.lm2#L7155)

  **Форма вызова [`lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/math.lm2#L7155):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:5122 (cn_leg_03_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5122)

  Источник: [lmx_stroud.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-76) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:5167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0d2b38adde2fa606).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

  <a id="scenario-more_science_square_energy_integral"></a>
  **Интеграл квадрата расстояния по квадрату**

  Четырёхточечное правило Страуда интегрирует полиномы до третьей степени на квадрате [−1,1]². Вычислим интеграл x²+y², сохраняя порядок координат: сначала обе координаты первого узла, затем следующего.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  SquareEnergyIntegral:
      return: int
      run:
          [8]double: nodes
          [4]double: weights
          double: integral := 0
          double: mass := 0
          Standard\assert(math\integrate\lmx_stroud_cn_leg_03_1_size(2) = 4)
          math\integrate\lmx_stroud_cn_leg_03_1(2 4 @nodes[0] @weights[0])
          int: i := 0
          while: i < 4
              double: x := nodes[2 * i]
              double: y := nodes[2 * i + 1]
              integral := integral + weights[i] * (x * x + y * y)
              mass := mass + weights[i]
              i := i + 1
          Standard\assert(math\fabs(mass - 4) < 1e-12)
          Standard\assert(math\fabs(integral - 8.0 / 3.0) < 1e-12)
          Standard\puts("square area = 4; integral (x^2+y^2) = 8/3")
          return: 0
  ```

  Сумма весов равна площади 4, а интеграл — 8/3 с допуском 10⁻¹². Проверка площади защищает от ошибочной нормировки весов.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_energy_integral.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_square_energy_integral.lm3&lang=ru&ref=main#line-1)

- [`math\integrate\lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5175)

  **Форма вызова [`lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5175):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:5227 (cn_leg_03_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5227)

  Источник: [lmx_stroud.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:5269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9ab55009c97ace03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7163)

  **Форма вызова [`lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7163):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:5284 (cn_leg_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5284)

  Источник: [lmx_stroud.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:5325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1cad0adb909f1205).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5180)

  **Форма вызова [`lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5180):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:5383 (cn_leg_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5383)

  Источник: [lmx_stroud.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-79) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:5424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5424)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f91b7a26995db3a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/math.lm2#L7456)

  **Форма вызова [`lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/math.lm2#L7456):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1(input_n input_option input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:5439 (cn_leg_05_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5439)

  Источник: [lmx_stroud.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:7443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7443) · [stroud_rule.c:5481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5481)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b9557d07e5b3d1a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5185)

  **Форма вызова [`lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5185):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:5662 (cn_leg_05_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5662)

  Источник: [lmx_stroud.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:5704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_773ea8b4868cba1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/math.lm2#L7171)

  **Форма вызова [`lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/math.lm2#L7171):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:5719 (cn_leg_05_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5719)

  Источник: [lmx_stroud.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:5761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5761)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9ef9a454ae21c815).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5190)

  **Форма вызова [`lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5190):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:5875 (cn_leg_05_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5875)

  Источник: [lmx_stroud.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:5917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4ba8b64fe66829fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7039)

  **Форма вызова [`lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7039):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_monomial_integral(input_n input_expon)
  ```

  **Реализация C:** [stroud_rule.c:5932 (cn_leg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5932)

  Источник: [lmx_stroud.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:7032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7032) · [stroud_rule.c:5964](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_47f8576b21f5750a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/math.lm2#L7179)

  **Форма вызова [`lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/math.lm2#L7179):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_01_1(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:6856 (en_r2_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6856)

  Источник: [lmx_stroud.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:6896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6896)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_17888aa5a879320f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5195)

  **Форма вызова [`lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5195):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_01_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:6925 (en_r2_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6925)

  Источник: [lmx_stroud.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:6959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_69e6e1d6ee7836de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7187)

  **Форма вызова [`lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7187):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:6974 (en_r2_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6974)

  Источник: [lmx_stroud.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-101) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:7015](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c567f3e65d243d98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5200)

  **Форма вызова [`lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5200):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:7081 (en_r2_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7081)

  Источник: [lmx_stroud.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:7114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_66643105b2f99693).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/math.lm2#L7195)

  **Форма вызова [`lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/math.lm2#L7195):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_1(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:7129 (en_r2_03_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7129)

  Источник: [lmx_stroud.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:7169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_98a32c2f5121d91a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5205)

  **Форма вызова [`lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5205):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:7212 (en_r2_03_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7212)

  Источник: [lmx_stroud.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:7246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c64c3f7c9569ad5d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/math.lm2#L7203)

  **Форма вызова [`lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/math.lm2#L7203):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_2(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:7261 (en_r2_03_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7261)

  Источник: [lmx_stroud.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:7301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_52647cba0eabab94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/math.lm2#L5210)

  **Форма вызова [`lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/math.lm2#L5210):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_2_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:7367 (en_r2_03_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7367)

  Источник: [lmx_stroud.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-104) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:7401](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3624c52ef1c6345f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7211)

  **Форма вызова [`lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7211):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:7416 (en_r2_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7416)

  Источник: [lmx_stroud.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:7457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7457)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f6f5e2bc311479f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5215)

  **Форма вызова [`lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5215):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:7507 (en_r2_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7507)

  Источник: [lmx_stroud.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:7548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_63f3037f3b547b7c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/math.lm2#L7465)

  **Форма вызова [`lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/math.lm2#L7465):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_1(input_n input_option input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:7563 (en_r2_05_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7563)

  Источник: [lmx_stroud.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:7443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7443) · [stroud_rule.c:7614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8ccec4fb63a43774).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5220)

  **Форма вызова [`lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5220):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:7842 (en_r2_05_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7842)

  Источник: [lmx_stroud.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:7876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_638308d5b8f5843a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/math.lm2#L7219)

  **Форма вызова [`lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/math.lm2#L7219):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_2(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:7891 (en_r2_05_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7891)

  Источник: [lmx_stroud.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:7931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_148bc8672ed345c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5225)

  **Форма вызова [`lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5225):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_2_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:8012 (en_r2_05_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8012)

  Источник: [lmx_stroud.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:8046](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8046)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8c8d0718769b0286).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/math.lm2#L7227)

  **Форма вызова [`lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/math.lm2#L7227):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_3(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:8061 (en_r2_05_3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8061)

  Источник: [lmx_stroud.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:8103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_24535b1adbda406e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/math.lm2#L5230)

  **Форма вызова [`lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/math.lm2#L5230):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_3_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:8194 (en_r2_05_3_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8194)

  Источник: [lmx_stroud.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:8228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8228)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7af75b64601b26aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/math.lm2#L7235)

  **Форма вызова [`lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/math.lm2#L7235):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_4(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:8243 (en_r2_05_4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8243)

  Источник: [lmx_stroud.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:8283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8afeefe2beb54ab2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/math.lm2#L5235)

  **Форма вызова [`lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/math.lm2#L5235):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_4_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:8364 (en_r2_05_4_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8364)

  Источник: [lmx_stroud.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:8398](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9c9b47f9bce50b38).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/math.lm2#L7243)

  **Форма вызова [`lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/math.lm2#L7243):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_5(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:8413 (en_r2_05_5)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8413)

  Источник: [lmx_stroud.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:8456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6d92c734d6d36a58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/math.lm2#L5240)

  **Форма вызова [`lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/math.lm2#L5240):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_5_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:8561 (en_r2_05_5_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8561)

  Источник: [lmx_stroud.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:8595](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_711539856ebe7055).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/math.lm2#L7251)

  **Форма вызова [`lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/math.lm2#L7251):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_6(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:8610 (en_r2_05_6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8610)

  Источник: [lmx_stroud.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:8652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4771dc46dacec44a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/math.lm2#L5245)

  **Форма вызова [`lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/math.lm2#L5245):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_6_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:8778 (en_r2_05_6_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8778)

  Источник: [lmx_stroud.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:8812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8812)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_5e6799fe509d509b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/math.lm2#L7474)

  **Форма вызова [`lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/math.lm2#L7474):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_1(input_n input_option input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:8827 (en_r2_07_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8827)

  Источник: [lmx_stroud.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:7443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7443) · [stroud_rule.c:8873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_906238075cd2e91c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/math.lm2#L5250)

  **Форма вызова [`lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/math.lm2#L5250):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:9044 (en_r2_07_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9044)

  Источник: [lmx_stroud.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:9078](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f44cedbb0e53b6aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/math.lm2#L7259)

  **Форма вызова [`lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/math.lm2#L7259):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_2(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:9093 (en_r2_07_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9093)

  Источник: [lmx_stroud.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:9144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cc261d05297fb562).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/math.lm2#L5255)

  **Форма вызова [`lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/math.lm2#L5255):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_2_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:9320 (en_r2_07_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9320)

  Источник: [lmx_stroud.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:9354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8ce2d02c52774653).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/math.lm2#L7483)

  **Форма вызова [`lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/math.lm2#L7483):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_3(input_n input_option input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:9369 (en_r2_07_3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9369)

  Источник: [lmx_stroud.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:7443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7443) · [stroud_rule.c:9430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c3ed75496d716a88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/math.lm2#L5260)

  **Форма вызова [`lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/math.lm2#L5260):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_3_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:9700 (en_r2_07_3_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9700)

  Источник: [lmx_stroud.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:9734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4a28ab7452a942d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/math.lm2#L7492)

  **Форма вызова [`lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/math.lm2#L7492):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_09_1(input_n input_option input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:9749 (en_r2_09_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9749)

  Источник: [lmx_stroud.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-127) · [Адаптер LMX: math.lm2:7443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7443) · [stroud_rule.c:9802](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9802)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_81b97906a7509ec2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/math.lm2#L5265)

  **Форма вызова [`lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/math.lm2#L5265):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_09_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:10290 (en_r2_09_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-10290)

  Источник: [lmx_stroud.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:10324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-10324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7af94166149cd83d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/math.lm2#L7501)

  **Форма вызова [`lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/math.lm2#L7501):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_11_1(input_n input_option input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:10343 (en_r2_11_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-10343)

  Источник: [lmx_stroud.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:7443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7443) · [stroud_rule.c:10397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-10397)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c6701baf8424a524).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/math.lm2#L5270)

  **Форма вызова [`lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/math.lm2#L5270):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_11_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:11547 (en_r2_11_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11547)

  Источник: [lmx_stroud.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:11582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_47247b31203b552f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7028)

  **Форма вызова [`lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7028):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_monomial_integral(input_n input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:11602 (en_r2_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11602)

  Источник: [lmx_stroud.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:7021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7021) · [stroud_rule.c:11647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11647)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a23250b88bb97457).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6998)

  **Форма вызова [`lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6998):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1(input_n input_alpha input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:11787 (epn_glg_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11787)

  Источник: [lmx_stroud.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-133) · [Адаптер LMX: math.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6950) · [stroud_rule.c:11822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11822)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d687654142b67731).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6535)

  **Форма вызова [`lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6535):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1_size(input_n input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:11868 (epn_glg_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11868)

  Источник: [lmx_stroud.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:6504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6504) · [stroud_rule.c:11903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11903)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_04676ed7c50d81b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/math.lm2#L7007)

  **Форма вызова [`lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/math.lm2#L7007):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1(input_n input_alpha input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:11927 (epn_glg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11927)

  Источник: [lmx_stroud.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6950) · [stroud_rule.c:11962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11962)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c2c387d25b1e8a37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6541)

  **Форма вызова [`lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6541):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1_size(input_n input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:12013 (epn_glg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12013)

  Источник: [lmx_stroud.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:6504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6504) · [stroud_rule.c:12048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12048)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d491621c48e71016).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7016)

  **Форма вызова [`lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7016):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu(input_n input_alpha input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:12072 (epn_glg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12072)

  Источник: [lmx_stroud.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:6950](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6950) · [stroud_rule.c:12116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9ac5c1040a023ff1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6547)

  **Форма вызова [`lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6547):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu_size(input_n input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:12193 (epn_glg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12193)

  Источник: [lmx_stroud.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:6504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6504) · [stroud_rule.c:12237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12237)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6179eacb9bf67af0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7091)

  **Форма вызова [`lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7091):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_monomial_integral(input_n input_expon input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:12261 (epn_glg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12261)

  Источник: [lmx_stroud.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:7082](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7082) · [stroud_rule.c:12297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12297)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4833be718d34293e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/math.lm2#L7267)

  **Форма вызова [`lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/math.lm2#L7267):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:12320 (epn_lag_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12320)

  Источник: [lmx_stroud.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:12353](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_50fda1e14f50a70f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L5275)

  **Форма вызова [`lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L5275):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:12390 (epn_lag_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12390)

  Источник: [lmx_stroud.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-141) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:12423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12423)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0ae0895581218962).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/math.lm2#L7275)

  **Форма вызова [`lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/math.lm2#L7275):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:12438 (epn_lag_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12438)

  Источник: [lmx_stroud.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:12471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c09ff87ac4bdb54f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5280)

  **Форма вызова [`lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5280):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:12513 (epn_lag_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12513)

  Источник: [lmx_stroud.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:12546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9e7c38d44f7e35a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7283)

  **Форма вызова [`lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7283):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu(input_n input_o input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:12561 (epn_lag_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12561)

  Источник: [lmx_stroud.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:7129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7129) · [stroud_rule.c:12603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12603)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6fe157419b928b12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5285)

  **Форма вызова [`lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5285):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu_size(input_n)
  ```

  **Реализация C:** [stroud_rule.c:12670 (epn_lag_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12670)

  Источник: [lmx_stroud.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:12712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12712)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_78bc9c4a16e01b94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7045)

  **Форма вызова [`lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7045):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_monomial_integral(input_n input_expon)
  ```

  **Реализация C:** [stroud_rule.c:12727 (epn_lag_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12727)

  Источник: [lmx_stroud.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:7032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7032) · [stroud_rule.c:12761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12761)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dd81d3b068254bfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7404)

  **Форма вызова [`lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7404):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_gw_02_xiu(input_n input_o input_gamma0 input_delta0 input_c1 input_volume_1d input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:12783 (gw_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12783)

  Источник: [lmx_stroud.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:7386](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7386) · [stroud_rule.c:12942](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12942)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0e8382774b43c3a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5290)

  **Форма вызова [`lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5290):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(input_n)
  ```

  <a id="worked-capi_f4de8928e99cfac6"></a>
  **Пример на LMX · `lmx_stroud_gw_02_xiu_size`**

  Сравним результат `lmx_stroud_gw_02_xiu_size` с порогом 16, включая саму границу.

  ```lm2
  int: measured := math\integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(n)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [stroud_rule.c:12999 (gw_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12999)

  Источник: [lmx_stroud.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:13032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13032)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f4de8928e99cfac6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-polygons"></a>
## Многоугольники и многогранники

| Аргументы | Назначение и использование |
| --- | --- |
| `func` | Синхронный callback подынтегральной функции, вычисляющий значение в переданной точке. |
| `n` | Размерность области интегрирования. |
| `order`, `rule` | Число узлов, номер правила или число частей составной квадратуры. |
| `x`, `y`, `center` | Координаты вершин области либо её центра. |
| `r`, `h` | Радиусы, высота либо границы области в единицах исходных координат. |
| `xtab`, `ytab`, `weight` | Массивы координат узлов и весов; setup заполняет их, sum применяет к функции. |

- [`math\integrate\lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4815)

  **Форма вызова [`lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4815):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_area_2d(input_r)
  ```

  <a id="worked-capi_c76c47c23ddadf36"></a>
  **Пример на LMX · `lmx_stroud_hexagon_area_2d`**

  Измерим отклонение результата `lmx_stroud_hexagon_area_2d` от опорного значения `reference`.

  ```lm2
  double: observed := math\integrate\stroud_rule\lmx_stroud_hexagon_area_2d(r)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [stroud_rule.c:13047 (hexagon_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13047)

  Источник: [lmx_stroud.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4800) · [stroud_rule.c:13075](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13075)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c76c47c23ddadf36).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/math.lm2#L7700)

  **Форма вызова [`lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/math.lm2#L7700):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:13090 (hexagon_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13090)

  Источник: [lmx_stroud.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:7682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7682) · [stroud_rule.c:13136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1a913caf6954ba3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8161)

  **Форма вызова [`lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8161):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_area_2d()
  ```

  **Реализация C:** [stroud_rule.c:13173 (hexagon_unit_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13173)

  Источник: [lmx_stroud.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:8151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cff0bee98231bf5e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7336)

  **Форма вызова [`lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7336):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:13220 (hexagon_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13220)

  Источник: [lmx_stroud.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:7310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7310) · [stroud_rule.c:13277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_91a9f7639092519d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5390)

  **Форма вызова [`lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5390):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_size(input_rule)
  ```

  **Реализация C:** [stroud_rule.c:13407 (hexagon_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13407)

  Источник: [lmx_stroud.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-156) · [Адаптер LMX: math.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5375) · [stroud_rule.c:13457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13457)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_efe95e54e83b627b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/math.lm2#L6632)

  **Форма вызова [`lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/math.lm2#L6632):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_1_2d(input_n input_x input_y)
  ```

  **Реализация C:** [stroud_rule.c:17491 (polygon_1_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17491)

  Источник: [lmx_stroud.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:6621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6621) · [stroud_rule.c:17535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_231bbb7d10dc87a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/math.lm2#L6641)

  **Форма вызова [`lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/math.lm2#L6641):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_x_2d(input_n input_x input_y)
  ```

  **Реализация C:** [stroud_rule.c:17577 (polygon_x_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17577)

  Источник: [lmx_stroud.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:6621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6621) · [stroud_rule.c:17617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_41634e90b2cc5f99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/math.lm2#L6650)

  **Форма вызова [`lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/math.lm2#L6650):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_xx_2d(input_n input_x input_y)
  ```

  **Реализация C:** [stroud_rule.c:17663 (polygon_xx_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17663)

  Источник: [lmx_stroud.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:6621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6621) · [stroud_rule.c:17704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a86e0cfa2f39a577).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/math.lm2#L6659)

  **Форма вызова [`lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/math.lm2#L6659):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_xy_2d(input_n input_x input_y)
  ```

  **Реализация C:** [stroud_rule.c:17753 (polygon_xy_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17753)

  Источник: [lmx_stroud.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-181) · [Адаптер LMX: math.lm2:6621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6621) · [stroud_rule.c:17795](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17795)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1b8c9cb3a4110e5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/math.lm2#L6668)

  **Форма вызова [`lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/math.lm2#L6668):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_y_2d(input_n input_x input_y)
  ```

  **Реализация C:** [stroud_rule.c:17845 (polygon_y_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17845)

  Источник: [lmx_stroud.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-182) · [Адаптер LMX: math.lm2:6621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6621) · [stroud_rule.c:17885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17885)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_28164b187a8b5a70).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/math.lm2#L6677)

  **Форма вызова [`lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/math.lm2#L6677):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_yy_2d(input_n input_x input_y)
  ```

  **Реализация C:** [stroud_rule.c:17933 (polygon_yy_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17933)

  Источник: [lmx_stroud.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:6621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6621) · [stroud_rule.c:17974](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17974)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_560f1d80c8ae6ecc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/math.lm2#L5096)

  **Форма вызова [`lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/math.lm2#L5096):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_monomial_3d(input_alpha input_beta input_gamma)
  ```

  **Реализация C:** [stroud_rule.c:19426 (pyramid_unit_monomial_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19426)

  Источник: [lmx_stroud.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:5084](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5084) · [stroud_rule.c:19467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2862f92b6a919883).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/math.lm2#L5632)

  **Форма вызова [`lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/math.lm2#L5632):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o01_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18026 (pyramid_unit_o01_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18026)

  Источник: [lmx_stroud.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:5626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5626) · [stroud_rule.c:18071](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18071)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b754b34389ee17f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/math.lm2#L5653)

  **Форма вызова [`lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/math.lm2#L5653):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o05_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18110 (pyramid_unit_o05_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18110)

  Источник: [lmx_stroud.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:5647](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5647) · [stroud_rule.c:18154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_64711bbda706d308).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/math.lm2#L5674)

  **Форма вызова [`lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/math.lm2#L5674):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o06_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18213 (pyramid_unit_o06_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18213)

  Источник: [lmx_stroud.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-186) · [Адаптер LMX: math.lm2:5668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5668) · [stroud_rule.c:18257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18257)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_daec2873563bffa7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/math.lm2#L5695)

  **Форма вызова [`lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/math.lm2#L5695):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18320 (pyramid_unit_o08_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18320)

  Источник: [lmx_stroud.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:5689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5689) · [stroud_rule.c:18364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_23726ee6f65dcb20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/math.lm2#L5716)

  **Форма вызова [`lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/math.lm2#L5716):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08b_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18435 (pyramid_unit_o08b_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18435)

  Источник: [lmx_stroud.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-188) · [Адаптер LMX: math.lm2:5710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5710) · [stroud_rule.c:18479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18479)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_311c62b98ae4404f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/math.lm2#L5737)

  **Форма вызова [`lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/math.lm2#L5737):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o09_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18550 (pyramid_unit_o09_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18550)

  Источник: [lmx_stroud.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:5731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5731) · [stroud_rule.c:18594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_df9f4d7e26f96214).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/math.lm2#L5758)

  **Форма вызова [`lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/math.lm2#L5758):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o13_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18669 (pyramid_unit_o13_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18669)

  Источник: [lmx_stroud.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:5752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5752) · [stroud_rule.c:18713](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18713)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_74de34f117fb6478).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/math.lm2#L5779)

  **Форма вызова [`lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/math.lm2#L5779):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o18_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18804 (pyramid_unit_o18_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18804)

  Источник: [lmx_stroud.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-191) · [Адаптер LMX: math.lm2:5773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5773) · [stroud_rule.c:18848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18848)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_66bd758422c2ceaf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/math.lm2#L5800)

  **Форма вызова [`lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/math.lm2#L5800):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o27_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:18959 (pyramid_unit_o27_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18959)

  Источник: [lmx_stroud.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:5794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5794) · [stroud_rule.c:19003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0a9fb039e4efcc89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/math.lm2#L5821)

  **Форма вызова [`lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/math.lm2#L5821):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o48_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:19150 (pyramid_unit_o48_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19150)

  Источник: [lmx_stroud.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-193) · [Адаптер LMX: math.lm2:5815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5815) · [stroud_rule.c:19195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_846ce70db78c96ee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8166)

  **Форма вызова [`lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8166):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_volume_3d()
  ```

  **Реализация C:** [stroud_rule.c:19500 (pyramid_unit_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19500)

  Источник: [lmx_stroud.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:8151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_825a9f718ccc554b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4980)

  **Форма вызова [`lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4980):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_volume_3d(input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:19543 (pyramid_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19543)

  Источник: [lmx_stroud.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4955) · [stroud_rule.c:19579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2ddb6f4bcca9dbfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-quadrature"></a>
## Одномерные и составные квадратуры

| Аргументы | Назначение и использование |
| --- | --- |
| `func` | Синхронный callback подынтегральной функции, вычисляющий значение в переданной точке. |
| `n` | Размерность области интегрирования. |
| `order`, `nt` | Число узлов, номер правила или число частей составной квадратуры. |
| `r`, `a`, `b` | Радиусы, высота либо границы области в единицах исходных координат. |
| `theta1`, `theta2` | Начальный и конечный углы сектора в радианах. |
| `xtab`, `weight` | Массивы координат узлов и весов; setup заполняет их, sum применяет к функции. |

- [`math\integrate\lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/math.lm2#L6689)

  **Форма вызова [`lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/math.lm2#L6689):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set(input_order input_xtab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:14031 (legendre_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-14031)

  Источник: [lmx_stroud.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6681) · [stroud_rule.c:14101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-14101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_437361ec9b788f1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/math.lm2#L6696)

  **Форма вызова [`lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/math.lm2#L6696):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set_x1(input_order input_xtab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:16416 (legendre_set_x1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16416)

  Источник: [lmx_stroud.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-166) · [Адаптер LMX: math.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6681) · [stroud_rule.c:16459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3b68b120f764242d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/math.lm2#L6703)

  **Форма вызова [`lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/math.lm2#L6703):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set_x2(input_order input_xtab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:16606 (legendre_set_x2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16606)

  Источник: [lmx_stroud.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:6681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6681) · [stroud_rule.c:16649](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16649)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6e9bb3a75ea5d683).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/math.lm2#L7737)

  **Форма вызова [`lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/math.lm2#L7737):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_1d(input_func input_a input_b)
  ```

  **Реализация C:** [stroud_rule.c:19681 (qmult_1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19681)

  Источник: [lmx_stroud.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-198) · [Адаптер LMX: math.lm2:7728](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7728) · [stroud_rule.c:19722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0d077bca53284fc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/math.lm2#L7756)

  **Форма вызова [`lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/math.lm2#L7756):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_2d(input_func input_a input_b input_fup input_flo)
  ```

  **Реализация C:** [stroud_rule.c:19761 (qmult_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19761)

  Источник: [lmx_stroud.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-199) · [Адаптер LMX: math.lm2:7742](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7742) · [stroud_rule.c:19814](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19814)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_eb2606fb3163c367).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/math.lm2#L7781)

  **Форма вызова [`lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/math.lm2#L7781):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_3d(input_func input_a input_b input_fup1 input_flo1 input_fup2 input_flo2)
  ```

  **Реализация C:** [stroud_rule.c:19866 (qmult_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19866)

  Источник: [lmx_stroud.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:7761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7761) · [stroud_rule.c:19914](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b156f6c65a98dbd2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/math.lm2#L6235)

  **Форма вызова [`lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/math.lm2#L6235):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sin_power_int(input_a input_b input_n)
  ```

  **Реализация C:** [stroud_rule.c:22800 (sin_power_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22800)

  Источник: [lmx_stroud.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:6226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6226) · [stroud_rule.c:22833](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22833)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f741d67df8d64840).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/math.lm2#L6945)

  **Форма вызова [`lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/math.lm2#L6945):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_monomial_int_nd(input_n input_r input_e)
  ```

  **Реализация C:** [stroud_rule.c:23797 (sphere_monomial_int_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23797)

  Источник: [lmx_stroud.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-249) · [Адаптер LMX: math.lm2:6936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6936) · [stroud_rule.c:23845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_92a76218d04791e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/math.lm2#L5361)

  **Форма вызова [`lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/math.lm2#L5361):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even(input_nt)
  ```

  <a id="worked-capi_53c913ac511ebbec"></a>
  **Пример на LMX · `lmx_stroud_tvec_even`**

  Сохраним адрес, возвращённый `lmx_stroud_tvec_even`, и проверим его перед обращением к данным.

  ```lm2
  @double: address := math\integrate\stroud_rule\lmx_stroud_tvec_even(nt)
  int: hasAddress := address != 0
  ```

  Ноль означает, что адреса нет. У ненулевого адреса срок действия определяется правилами библиотеки.

  **Реализация C:** [stroud_rule.c:30997 (tvec_even)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30997)

  Источник: [lmx_stroud.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-331) · [Адаптер LMX: math.lm2:5356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5356) · [stroud_rule.c:31029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31029)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_53c913ac511ebbec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/math.lm2#L5366)

  **Форма вызова [`lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/math.lm2#L5366):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even2(input_nt)
  ```

  **Реализация C:** [stroud_rule.c:31056 (tvec_even2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31056)

  Источник: [lmx_stroud.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-332) · [Адаптер LMX: math.lm2:5356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5356) · [stroud_rule.c:31089](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b961159c5b0d5022).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/math.lm2#L5371)

  **Форма вызова [`lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/math.lm2#L5371):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even3(input_nt)
  ```

  **Реализация C:** [stroud_rule.c:31116 (tvec_even3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31116)

  Источник: [lmx_stroud.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:5356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5356) · [stroud_rule.c:31148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c04d0a8f01ab0803).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/math.lm2#L6829)

  **Форма вызова [`lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/math.lm2#L6829):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket(input_nt input_theta1 input_theta2)
  ```

  **Реализация C:** [stroud_rule.c:31182 (tvec_even_bracket)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31182)

  Источник: [lmx_stroud.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:6820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6820) · [stroud_rule.c:31219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_692f4b29891587f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/math.lm2#L6836)

  **Форма вызова [`lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/math.lm2#L6836):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket2(input_nt input_theta1 input_theta2)
  ```

  **Реализация C:** [stroud_rule.c:31256 (tvec_even_bracket2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31256)

  Источник: [lmx_stroud.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-335) · [Адаптер LMX: math.lm2:6820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6820) · [stroud_rule.c:31292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0422b1d89e5a14c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/math.lm2#L6843)

  **Форма вызова [`lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/math.lm2#L6843):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket3(input_nt input_theta1 input_theta2)
  ```

  **Реализация C:** [stroud_rule.c:31322 (tvec_even_bracket3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31322)

  Источник: [lmx_stroud.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-336) · [Адаптер LMX: math.lm2:6820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6820) · [stroud_rule.c:31358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31358)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fa87ef4031b567f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-sphere-ball"></a>
## Сферы, шары и эллипсоиды

| Аргументы | Назначение и использование |
| --- | --- |
| `func` | Синхронный callback подынтегральной функции, вычисляющий значение в переданной точке. |
| `n`, `dim_num` | Размерность области интегрирования. |
| `center` | Координаты вершин области либо её центра. |
| `r`, `r1`, `r2`, `r3`, `h` | Радиусы, высота либо границы области в единицах исходных координат. |

- [`math\integrate\lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6400)

  **Форма вызова [`lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6400):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_f1_nd(input_func input_n input_center input_r)
  ```

  **Реализация C:** [stroud_rule.c:11 (ball_f1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11)

  Источник: [lmx_stroud.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-8) · [Адаптер LMX: math.lm2:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6388) · [stroud_rule.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dd7e63da60204428).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6409)

  **Форма вызова [`lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6409):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_f3_nd(input_func input_n input_center input_r)
  ```

  **Реализация C:** [stroud_rule.c:171 (ball_f3_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-171)

  Источник: [lmx_stroud.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-10) · [Адаптер LMX: math.lm2:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6388) · [stroud_rule.c:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_98a0cbc63989ff6b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L7104)

  **Форма вызова [`lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L7104):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_monomial_nd(input_n input_p input_r)
  ```

  **Реализация C:** [stroud_rule.c:316 (ball_monomial_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-316)

  Источник: [lmx_stroud.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-12) · [Адаптер LMX: math.lm2:7095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7095) · [stroud_rule.c:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-349)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0d3dd27267a1c095).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5447)

  **Форма вызова [`lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5447):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_07_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:378 (ball_unit_07_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-378)

  Источник: [lmx_stroud.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-13) · [Адаптер LMX: math.lm2:5441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5441) · [stroud_rule.c:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-416)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fa293bef8e8da13c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5468)

  **Форма вызова [`lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5468):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_14_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:498 (ball_unit_14_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-498)

  Источник: [lmx_stroud.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:5462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5462) · [stroud_rule.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-536)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3b973aabd259539f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L5489)

  **Форма вызова [`lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L5489):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_15_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:638 (ball_unit_15_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-638)

  Источник: [lmx_stroud.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:5483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5483) · [stroud_rule.c:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-676)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9504484a69cb4842).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6295)

  **Форма вызова [`lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6295):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_f1_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:746 (ball_unit_f1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-746)

  Источник: [lmx_stroud.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:784](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ecd70706460ff447).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6302)

  **Форма вызова [`lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6302):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_f3_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:896 (ball_unit_f3_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-896)

  Источник: [lmx_stroud.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:934](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-934)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a6fb7da4f2653517).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8156)

  **Пример LMX:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
  ```

  Ожидаемый результат — `4.1887902047863905`.

  **Форма вызова [`lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8156):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
  ```

  **Реализация C:** [stroud_rule.c:1026 (ball_unit_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1026)

  Источник: [lmx_stroud.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:8151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2b4c9c5c84be171a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5310)

  **Форма вызова [`lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5310):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_nd(input_n)
  ```

  **Реализация C:** [stroud_rule.c:1064 (ball_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1064)

  Источник: [lmx_stroud.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-19) · [Адаптер LMX: math.lm2:5305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5305) · [stroud_rule.c:1101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_50f15f82b50d24fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4805)

  **Форма вызова [`lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4805):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_volume_3d(input_r)
  ```

  <a id="worked-capi_cf2e9df10c3e64ab"></a>
  **Пример на LMX · `lmx_stroud_ball_volume_3d`**

  Измерим отклонение результата `lmx_stroud_ball_volume_3d` от опорного значения `reference`.

  ```lm2
  double: observed := math\integrate\stroud_rule\lmx_stroud_ball_volume_3d(r)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [stroud_rule.c:1136 (ball_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1136)

  Источник: [lmx_stroud.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4800) · [stroud_rule.c:1162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cf2e9df10c3e64ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6558)

  **Форма вызова [`lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6558):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_volume_nd(input_n input_r)
  ```

  **Реализация C:** [stroud_rule.c:1178 (ball_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1178)

  Источник: [lmx_stroud.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:6551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6551) · [stroud_rule.c:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_72f369207abfc050).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/math.lm2#L6463)

  **Форма вызова [`lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/math.lm2#L6463):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_shell_nd(input_func input_n input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:6183 (cube_shell_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6183)

  Источник: [lmx_stroud.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-87) · [Адаптер LMX: math.lm2:6450](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6450) · [stroud_rule.c:6222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_db7fddc183a5a1aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6809)

  **Форма вызова [`lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6809):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_shell_volume_nd(input_n input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:6297 (cube_shell_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6297)

  Источник: [lmx_stroud.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:6798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6798) · [stroud_rule.c:6323](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6323)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3ad2d3904aa03331).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4890)

  **Форма вызова [`lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4890):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipsoid_volume_3d(input_r1 input_r2 input_r3)
  ```

  **Реализация C:** [stroud_rule.c:6807 (ellipsoid_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6807)

  Источник: [lmx_stroud.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:4881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4881) · [stroud_rule.c:6840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6840)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0f2da83b17aa628c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6417)

  **Форма вызова [`lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6417):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_05_nd(input_func input_n input_center input_r)
  ```

  **Реализация C:** [stroud_rule.c:22887 (sphere_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22887)

  Источник: [lmx_stroud.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-236) · [Адаптер LMX: math.lm2:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6388) · [stroud_rule.c:22931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f6d68dd0260c559b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6425)

  **Форма вызова [`lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6425):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_07_1_nd(input_func input_n input_center input_r)
  ```

  **Реализация C:** [stroud_rule.c:23007 (sphere_07_1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23007)

  Источник: [lmx_stroud.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:6388](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6388) · [stroud_rule.c:23051](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6258ae52432076ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4820)

  **Форма вызова [`lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4820):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_area_3d(input_r)
  ```

  **Реализация C:** [stroud_rule.c:23167 (sphere_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23167)

  Источник: [lmx_stroud.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-240) · [Адаптер LMX: math.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4800) · [stroud_rule.c:23193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_20f9091bcc02157d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6564)

  **Форма вызова [`lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6564):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_area_nd(input_n input_r)
  ```

  **Реализация C:** [stroud_rule.c:23209 (sphere_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23209)

  Источник: [lmx_stroud.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:6551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6551) · [stroud_rule.c:23246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_56ce6b37a0fcb9ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4986)

  **Форма вызова [`lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4986):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_2d(input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:23263 (sphere_cap_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23263)

  Источник: [lmx_stroud.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4955) · [stroud_rule.c:23297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23297)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dfd9ab89bdd8c37e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4992)

  **Форма вызова [`lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4992):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_3d(input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:23332 (sphere_cap_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23332)

  Источник: [lmx_stroud.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-243) · [Адаптер LMX: math.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4955) · [stroud_rule.c:23366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23366)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cdba077df56ae8f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6757)

  **Форма вызова [`lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6757):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_nd(input_dim_num input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:23393 (sphere_cap_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23393)

  Источник: [lmx_stroud.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-244) · [Адаптер LMX: math.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6748) · [stroud_rule.c:23430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0bcae6515d3cd37d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4998)

  **Форма вызова [`lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4998):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_2d(input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:23508 (sphere_cap_volume_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23508)

  Источник: [lmx_stroud.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-245) · [Адаптер LMX: math.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4955) · [stroud_rule.c:23541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d64fe6462b34a6a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L5004)

  **Форма вызова [`lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L5004):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_3d(input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:23573 (sphere_cap_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23573)

  Источник: [lmx_stroud.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4955) · [stroud_rule.c:23607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23607)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_e0310a682ecdf295).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6764)

  **Форма вызова [`lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6764):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_nd(input_dim_num input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:23633 (sphere_cap_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23633)

  Источник: [lmx_stroud.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:6748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6748) · [stroud_rule.c:23690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23690)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_46e051d0c7410440).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/math.lm2#L5336)

  **Форма вызова [`lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/math.lm2#L5336):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_k(input_n)
  ```

  **Реализация C:** [stroud_rule.c:23744 (sphere_k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23744)

  Источник: [lmx_stroud.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-248) · [Адаптер LMX: math.lm2:5305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5305) · [stroud_rule.c:23773](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23773)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe859a2408942225).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6445)

  **Форма вызова [`lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6445):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_shell_03_nd(input_func input_n input_center input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:23926 (sphere_shell_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23926)

  Источник: [lmx_stroud.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-250) · [Адаптер LMX: math.lm2:6430](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6430) · [stroud_rule.c:23970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23970)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fcda054ab246c9c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6816)

  **Форма вызова [`lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6816):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_shell_volume_nd(input_n input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:24028 (sphere_shell_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24028)

  Источник: [lmx_stroud.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-252) · [Адаптер LMX: math.lm2:6798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6798) · [stroud_rule.c:24054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24054)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3ca30e418d302981).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6338)

  **Форма вызова [`lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6338):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_03_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:24073 (sphere_unit_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24073)

  Источник: [lmx_stroud.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:24111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c50d53e96bf97df7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/math.lm2#L6344)

  **Форма вызова [`lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/math.lm2#L6344):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_04_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:24155 (sphere_unit_04_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24155)

  Источник: [lmx_stroud.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:24193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c7c6da63ea9848c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6350)

  **Форма вызова [`lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6350):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_05_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:24270 (sphere_unit_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24270)

  Источник: [lmx_stroud.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-255) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:24308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1423c40ad1d67950).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6356)

  **Форма вызова [`lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6356):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_1_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:24500 (sphere_unit_07_1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24500)

  Источник: [lmx_stroud.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-257) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:24538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a6ca06bb237fd880).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6362)

  **Форма вызова [`lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6362):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_2_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:24652 (sphere_unit_07_2_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24652)

  Источник: [lmx_stroud.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-258) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:24692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_575bbaa38ca64ab5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5952)

  **Форма вызова [`lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5952):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:24386 (sphere_unit_07_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24386)

  Источник: [lmx_stroud.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-256) · [Адаптер LMX: math.lm2:5946](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5946) · [stroud_rule.c:24424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24424)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3dac4e9fdca2523f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/math.lm2#L5973)

  **Форма вызова [`lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/math.lm2#L5973):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:24784 (sphere_unit_11_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24784)

  Источник: [lmx_stroud.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-259) · [Адаптер LMX: math.lm2:5967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5967) · [stroud_rule.c:24826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24826)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0c8ec1c4811ba231).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/math.lm2#L6368)

  **Форма вызова [`lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/math.lm2#L6368):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:24934 (sphere_unit_11_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24934)

  Источник: [lmx_stroud.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:24990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7f99ba9f88c2a9e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5994)

  **Форма вызова [`lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5994):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_14_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:25321 (sphere_unit_14_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25321)

  Источник: [lmx_stroud.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:5988](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5988) · [stroud_rule.c:25363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_26d176bf0a272d2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L6015)

  **Форма вызова [`lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L6015):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_15_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:25445 (sphere_unit_15_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25445)

  Источник: [lmx_stroud.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:6009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6009) · [stroud_rule.c:25483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cece0dc1fde58636).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/math.lm2#L8171)

  **Форма вызова [`lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/math.lm2#L8171):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_3d()
  ```

  **Реализация C:** [stroud_rule.c:25540 (sphere_unit_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25540)

  Источник: [lmx_stroud.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:8151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d931db6581491aa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/math.lm2#L5341)

  **Форма вызова [`lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/math.lm2#L5341):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_nd(input_n)
  ```

  **Реализация C:** [stroud_rule.c:25578 (sphere_unit_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25578)

  Источник: [lmx_stroud.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-264) · [Адаптер LMX: math.lm2:5305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5305) · [stroud_rule.c:25615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_54f14aebc41f176f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/math.lm2#L8134)

  **Форма вызова [`lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/math.lm2#L8134):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_values(input_n_data input_n input_area)
  ```

  **Реализация C:** [stroud_rule.c:25650 (sphere_unit_area_values)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25650)

  Источник: [lmx_stroud.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:8125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8125) · [stroud_rule.c:25714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25714)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8bb4df016378959e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L7077)

  **Форма вызова [`lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L7077):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_monomial_nd(input_n input_p)
  ```

  **Реализация C:** [stroud_rule.c:25788 (sphere_unit_monomial_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25788)

  Источник: [lmx_stroud.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:7070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7070) · [stroud_rule.c:25821](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_5068d79d710a9bac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5105)

  **Форма вызова [`lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5105):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_nd(input_dim_num)
  ```

  **Реализация C:** [stroud_rule.c:25864 (sphere_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25864)

  Источник: [lmx_stroud.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-267) · [Адаптер LMX: math.lm2:5100](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5100) · [stroud_rule.c:25909](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25909)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_686734ce6906027f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/math.lm2#L8147)

  **Форма вызова [`lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/math.lm2#L8147):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_values(input_n_data input_n input_volume)
  ```

  **Реализация C:** [stroud_rule.c:25943 (sphere_unit_volume_values)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25943)

  Источник: [lmx_stroud.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:8138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8138) · [stroud_rule.c:26009](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_63d6ed83ea9d4736).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4825)

  **Форма вызова [`lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4825):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_2d(input_r)
  ```

  **Реализация C:** [stroud_rule.c:26075 (sphere_volume_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26075)

  Источник: [lmx_stroud.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4800) · [stroud_rule.c:26103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_26031916c88d5fff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4830)

  **Форма вызова [`lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4830):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_3d(input_r)
  ```

  **Реализация C:** [stroud_rule.c:26119 (sphere_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26119)

  Источник: [lmx_stroud.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-270) · [Адаптер LMX: math.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4800) · [stroud_rule.c:26147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_519591a25f865f06).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6489)

  **Форма вызова [`lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6489):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_nd(input_dim_num input_r)
  ```

  **Реализация C:** [stroud_rule.c:26163 (sphere_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26163)

  Источник: [lmx_stroud.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-271) · [Адаптер LMX: math.lm2:6482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6482) · [stroud_rule.c:26204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6d9280d2623df6ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="example-capi_2b4c9c5c84be171a"></a>
### Пример на LMX · `lmx_stroud_ball_unit_volume_3d`

Библиотека Страуда даёт объём шара единичного радиуса. Найдём объём шара радиуса 2.

```lm2
BallOfRadiusTwo:
    return: double
    run:
        double: unitVolume := math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
        return: unitVolume * 8.0
```

Объём растёт как куб радиуса. Умножив примерно 4,189 на 8, получим около 33,51 кубической единицы.

[`lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2b4c9c5c84be171a) · [Исходные данные](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2#L41) · [Проверка вызова](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2#L53)

**Практические примеры**

- [Интеграл квадрата расстояния по квадрату](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#scenario-more_science_square_energy_integral)

<a id="purpose-simplex"></a>
## Симплексы, треугольники и тетраэдры

| Аргументы | Назначение и использование |
| --- | --- |
| `func` | Синхронный callback подынтегральной функции, вычисляющий значение в переданной точке. |
| `n` | Размерность области интегрирования. |
| `order`, `rule`, `nsub` | Число узлов, номер правила или число частей составной квадратуры. |
| `x`, `y`, `z`, `v`, `xval`, `yval` | Координаты вершин области либо её центра. |
| `r` | Радиусы, высота либо границы области в единицах исходных координат. |
| `theta1`, `theta2` | Начальный и конечный углы сектора в радианах. |
| `xtab`, `ytab`, `ztab`, `weight` | Массивы координат узлов и весов; setup заполняет их, sum применяет к функции. |

- [`math\integrate\lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4914)

  **Форма вызова [`lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4914):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_triangle_area_2d(input_r input_theta1 input_theta2)
  ```

  **Реализация C:** [stroud_rule.c:2677 (circle_triangle_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2677)

  Источник: [lmx_stroud.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:4894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4894) · [stroud_rule.c:2708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c5434ef19de85a68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/math.lm2#L6383)

  **Форма вызова [`lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/math.lm2#L6383):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_nd(input_func input_n input_v)
  ```

  **Реализация C:** [stroud_rule.c:21953 (simplex_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21953)

  Источник: [lmx_stroud.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-228) · [Адаптер LMX: math.lm2:6373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6373) · [stroud_rule.c:21990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_638bc8fd28783e1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/math.lm2#L6314)

  **Форма вызова [`lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/math.lm2#L6314):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_01_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:22057 (simplex_unit_01_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22057)

  Источник: [lmx_stroud.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:22102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9bcf273291216dd1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6320)

  **Форма вызова [`lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6320):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_03_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:22138 (simplex_unit_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22138)

  Источник: [lmx_stroud.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-230) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:22183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22183)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7c167de3555ea3ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6326)

  **Форма вызова [`lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6326):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_2_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:22534 (simplex_unit_05_2_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22534)

  Источник: [lmx_stroud.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:22569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_50f44660c03a5bbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6332)

  **Форма вызова [`lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6332):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:22240 (simplex_unit_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22240)

  Источник: [lmx_stroud.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:22283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_087efc5f0be7edfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5331)

  **Форма вызова [`lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5331):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_volume_nd(input_n)
  ```

  **Реализация C:** [stroud_rule.c:22677 (simplex_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22677)

  Источник: [lmx_stroud.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-233) · [Адаптер LMX: math.lm2:5305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5305) · [stroud_rule.c:22705](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1cade9a6934b73dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6603)

  **Форма вызова [`lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6603):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_volume_nd(input_n input_v)
  ```

  **Реализация C:** [stroud_rule.c:22721 (simplex_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22721)

  Источник: [lmx_stroud.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-234) · [Адаптер LMX: math.lm2:6590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6590) · [stroud_rule.c:22747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22747)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d86937e6bd9efc46).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/math.lm2#L7876)

  **Форма вызова [`lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/math.lm2#L7876):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_07(input_func input_x input_y input_z)
  ```

  **Реализация C:** [stroud_rule.c:26844 (tetra_07)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26844)

  Источник: [lmx_stroud.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:7864](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7864) · [stroud_rule.c:26889](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_34093cdb29fe3e68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/math.lm2#L7903)

  **Форма вызова [`lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/math.lm2#L7903):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_sum(input_func input_x input_y input_z input_order input_xtab input_ytab input_ztab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:26979 (tetra_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26979)

  Источник: [lmx_stroud.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:7881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7881) · [stroud_rule.c:27007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d7f8213cbca89d4b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/math.lm2#L7922)

  **Форма вызова [`lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/math.lm2#L7922):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_tproduct(input_func input_order input_x input_y input_z)
  ```

  **Реализация C:** [stroud_rule.c:27059 (tetra_tproduct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27059)

  Источник: [lmx_stroud.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:7908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7908) · [stroud_rule.c:27104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fff4421576ecd1d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7305)

  **Форма вызова [`lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7305):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_set(input_rule input_order input_xtab input_ytab input_ztab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:27232 (tetra_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27232)

  Источник: [lmx_stroud.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-288) · [Адаптер LMX: math.lm2:7288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7288) · [stroud_rule.c:27295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_228cc93902b1a2d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5405)

  **Форма вызова [`lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5405):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_size(input_rule)
  ```

  <a id="worked-capi_17bdfe1fcdbaefee"></a>
  **Пример на LMX · `lmx_stroud_tetra_unit_size`**

  Сравним результат `lmx_stroud_tetra_unit_size` с порогом 16, включая саму границу.

  ```lm2
  int: measured := math\integrate\stroud_rule\lmx_stroud_tetra_unit_size(rule)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [stroud_rule.c:27752 (tetra_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27752)

  Источник: [lmx_stroud.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5375) · [stroud_rule.c:27804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27804)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_17bdfe1fcdbaefee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7943)

  **Форма вызова [`lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7943):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_sum(input_func input_order input_xtab input_ytab input_ztab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:27889 (tetra_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27889)

  Источник: [lmx_stroud.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-290) · [Адаптер LMX: math.lm2:7927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7927) · [stroud_rule.c:27922](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27922)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d6594da25572b01a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8176)

  **Форма вызова [`lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8176):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_volume()
  ```

  **Реализация C:** [stroud_rule.c:27956 (tetra_unit_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27956)

  Источник: [lmx_stroud.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:8151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9fcfb641ec13ff33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/math.lm2#L5069)

  **Форма вызова [`lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/math.lm2#L5069):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_volume(input_x input_y input_z)
  ```

  **Реализация C:** [stroud_rule.c:27998 (tetra_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27998)

  Источник: [lmx_stroud.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:5050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5050) · [stroud_rule.c:28024](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28024)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0a6bdeb3a26cdad1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6200)

  **Форма вызова [`lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6200):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_rule_adjust(input_xval input_yval input_order input_xtab input_ytab input_weight input_xtab2 input_ytab2 input_weight2)
  ```

  **Реализация C:** [stroud_rule.c:28859 (triangle_rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28859)

  Источник: [lmx_stroud.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:6180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6180) · [stroud_rule.c:28904](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28904)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b6d422f34e77a568).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/math.lm2#L8062)

  **Форма вызова [`lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/math.lm2#L8062):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sub(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:28941 (triangle_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28941)

  Источник: [lmx_stroud.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-313) · [Адаптер LMX: math.lm2:8039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8039) · [stroud_rule.c:28975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_34b7a4f599c158a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/math.lm2#L8102)

  **Форма вызова [`lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/math.lm2#L8102):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sum(input_func input_xval input_yval input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:29089 (triangle_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29089)

  Источник: [lmx_stroud.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:8085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8085) · [stroud_rule.c:29123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ec049ef3a0729dca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/math.lm2#L8080)

  **Форма вызова [`lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/math.lm2#L8080):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sum_adjusted(input_func input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:29168 (triangle_sum_adjusted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29168)

  Источник: [lmx_stroud.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:8067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8067) · [stroud_rule.c:29207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8b1f78284e0ef887).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/math.lm2#L7356)

  **Форма вызова [`lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/math.lm2#L7356):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:29235 (triangle_unit_product_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29235)

  Источник: [lmx_stroud.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-321) · [Адаптер LMX: math.lm2:7310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7310) · [stroud_rule.c:29285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_bfdfcb41539082bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/math.lm2#L5410)

  **Форма вызова [`lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/math.lm2#L5410):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_size(input_rule)
  ```

  **Реализация C:** [stroud_rule.c:29347 (triangle_unit_product_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29347)

  Источник: [lmx_stroud.h:323](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-323) · [Адаптер LMX: math.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5375) · [stroud_rule.c:29387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_815d8b0d1fb82cd7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7365)

  **Форма вызова [`lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7365):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:29402 (triangle_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29402)

  Источник: [lmx_stroud.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:7310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7310) · [stroud_rule.c:29537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1220b55eedb438ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5426)

  **Форма вызова [`lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5426):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_size(input_rule)
  ```

  **Реализация C:** [stroud_rule.c:30660 (triangle_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30660)

  Источник: [lmx_stroud.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-326) · [Адаптер LMX: math.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5375) · [stroud_rule.c:30731](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30731)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_aa91749e92415a8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L8120)

  **Форма вызова [`lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L8120):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_sum(input_func input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:30850 (triangle_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30850)

  Источник: [lmx_stroud.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-327) · [Адаптер LMX: math.lm2:8107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8107) · [stroud_rule.c:30879](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30879)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_76ff4808627daff9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8181)

  **Форма вызова [`lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8181):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_volume()
  ```

  **Реализация C:** [stroud_rule.c:30911 (triangle_unit_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30911)

  Источник: [lmx_stroud.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-329) · [Адаптер LMX: math.lm2:8151](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8151)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_df9cad8b7a94296e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/math.lm2#L5045)

  **Форма вызова [`lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/math.lm2#L5045):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_volume(input_x input_y)
  ```

  **Реализация C:** [stroud_rule.c:30957 (triangle_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30957)

  Источник: [lmx_stroud.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-330) · [Адаптер LMX: math.lm2:5038](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5038) · [stroud_rule.c:30979](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30979)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ba67fe1070d93816).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-box"></a>
## Прямоугольные области

| Аргументы | Назначение и использование |
| --- | --- |
| `func` | Синхронный callback подынтегральной функции, вычисляющий значение в переданной точке. |
| `n` | Размерность области интегрирования. |
| `order`, `rule`, `nsub` | Число узлов, номер правила или число частей составной квадратуры. |
| `xval`, `yval`, `center` | Координаты вершин области либо её центра. |
| `r`, `r1`, `r2`, `a`, `b` | Радиусы, высота либо границы области в единицах исходных координат. |
| `xtab`, `ytab`, `weight` | Массивы координат узлов и весов; setup заполняет их, sum применяет к функции. |

- [`math\integrate\lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5591)

  **Форма вызова [`lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5591):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:6344 (cube_unit_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6344)

  Источник: [lmx_stroud.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:5585](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5585) · [stroud_rule.c:6386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c8c34e0e241c1059).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6282)

  **Форма вызова [`lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6282):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_nd(input_func input_qa input_qb input_n input_k)
  ```

  **Реализация C:** [stroud_rule.c:6423 (cube_unit_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6423)

  Источник: [lmx_stroud.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:6265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6265) · [stroud_rule.c:6468](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_908f661e789c0d11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5315)

  **Форма вызова [`lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5315):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_volume_nd(input_n)
  ```

  **Реализация C:** [stroud_rule.c:6573 (cube_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6573)

  Источник: [lmx_stroud.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:5305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5305) · [stroud_rule.c:6599](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a050f42cffbcd016).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/math.lm2#L7795)

  **Форма вызова [`lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/math.lm2#L7795):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rectangle_3d(input_func input_a input_b)
  ```

  **Реализация C:** [stroud_rule.c:21607 (rectangle_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21607)

  Источник: [lmx_stroud.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:7786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7786) · [stroud_rule.c:21653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21653)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cc8e623267a53e7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/math.lm2#L7819)

  **Форма вызова [`lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/math.lm2#L7819):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rectangle_sub_2d(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:21704 (rectangle_sub_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21704)

  Источник: [lmx_stroud.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-222) · [Адаптер LMX: math.lm2:7800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7800) · [stroud_rule.c:21734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7886309de41437ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_square_sum`](../../docs/core_catalog/bindings/math.lm2#L7841)

  **Форма вызова [`lmx_stroud_square_sum`](../../docs/core_catalog/bindings/math.lm2#L7841):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:26221 (square_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26221)

  Источник: [lmx_stroud.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:7824](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7824) · [stroud_rule.c:26253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_513cecbaf69d35f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7347)

  **Форма вызова [`lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7347):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:26291 (square_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26291)

  Источник: [lmx_stroud.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-274) · [Адаптер LMX: math.lm2:7310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7310) · [stroud_rule.c:26347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c36fd3100a8ccda2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5397)

  **Форма вызова [`lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5397):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_size(input_rule)
  ```

  <a id="worked-capi_4cdb1c8af4b16393"></a>
  **Пример на LMX · `lmx_stroud_square_unit_size`**

  Сравним результат `lmx_stroud_square_unit_size` с порогом 16, включая саму границу.

  ```lm2
  int: measured := math\integrate\stroud_rule\lmx_stroud_square_unit_size(rule)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [stroud_rule.c:26573 (square_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26573)

  Источник: [lmx_stroud.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5375) · [stroud_rule.c:26615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4cdb1c8af4b16393).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7859)

  **Форма вызова [`lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7859):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_sum(input_func input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:26663 (square_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26663)

  Источник: [lmx_stroud.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:7846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7846) · [stroud_rule.c:26692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fd3bffe810130ae9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/math.lm2#L8019)

  **Форма вызова [`lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/math.lm2#L8019):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_14c(input_func input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28509 (torus_square_14c)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28509)

  Источник: [lmx_stroud.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-303) · [Адаптер LMX: math.lm2:8009](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8009) · [stroud_rule.c:28550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b5a1f00e7c2d3b84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/math.lm2#L8034)

  **Форма вызова [`lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/math.lm2#L8034):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_5c2(input_func input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28617 (torus_square_5c2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28617)

  Источник: [lmx_stroud.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:8024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8024) · [stroud_rule.c:28658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_898ca0376dff73c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4865)

  **Форма вызова [`lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4865):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_area_3d(input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28729 (torus_square_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28729)

  Источник: [lmx_stroud.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4834) · [stroud_rule.c:28757](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_053e897b2ea2ce93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4871)

  **Форма вызова [`lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4871):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_volume_3d(input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28773 (torus_square_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28773)

  Источник: [lmx_stroud.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-308) · [Адаптер LMX: math.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4834) · [stroud_rule.c:28801](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28801)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_51aeec639df46f93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-round-regions"></a>
## Круги, кольца, конусы и торы

| Аргументы | Назначение и использование |
| --- | --- |
| `func` | Синхронный callback подынтегральной функции, вычисляющий значение в переданной точке. |
| `n` | Размерность области интегрирования. |
| `order`, `rule`, `nt`, `nr` | Число узлов, номер правила или число частей составной квадратуры. |
| `center` | Координаты вершин области либо её центра. |
| `r`, `r1`, `r2`, `radius`, `radius1`, `radius2`, `h` | Радиусы, высота либо границы области в единицах исходных координат. |
| `theta1`, `theta2` | Начальный и конечный углы сектора в радианах. |
| `xtab`, `ytab`, `weight`, `ra`, `rw`, `ta`, `tw` | Массивы координат узлов и весов; setup заполняет их, sum применяет к функции. |

- [`math\integrate\lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/math.lm2#L7561)

  **Форма вызова [`lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/math.lm2#L7561):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus(input_func input_center input_radius1 input_radius2 input_nr)
  ```

  **Реализация C:** [stroud_rule.c:1455 (circle_annulus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1455)

  Источник: [lmx_stroud.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:7546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7546) · [stroud_rule.c:1492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2d12d70a31307ab8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4934)

  **Форма вызова [`lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4934):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_area_2d(input_radius1 input_radius2)
  ```

  **Реализация C:** [stroud_rule.c:1575 (circle_annulus_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1575)

  Источник: [lmx_stroud.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:4927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4927) · [stroud_rule.c:1601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c2f66fb8690d7d00).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/math.lm2#L7586)

  **Форма вызова [`lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/math.lm2#L7586):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector(input_func input_center input_radius1 input_radius2 input_theta1 input_theta2 input_nr)
  ```

  **Реализация C:** [stroud_rule.c:1617 (circle_annulus_sector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1617)

  Источник: [lmx_stroud.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-28) · [Адаптер LMX: math.lm2:7566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7566) · [stroud_rule.c:1656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f97c252d46251905).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4951)

  **Форма вызова [`lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4951):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector_area_2d(input_radius1 input_radius2 input_theta1 input_theta2)
  ```

  **Реализация C:** [stroud_rule.c:1750 (circle_annulus_sector_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1750)

  Источник: [lmx_stroud.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:4938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4938) · [stroud_rule.c:1778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1778)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_38cf4392d684cba6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4810)

  **Форма вызова [`lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4810):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_area_2d(input_r)
  ```

  <a id="worked-capi_a3dc068ea23ecc18"></a>
  **Пример на LMX · `lmx_stroud_circle_area_2d`**

  Найдём площадь круглого стола диаметром 1,2 м. Функция принимает радиус.

  ```lm2
  double: diameter := 1.2
  double: area := math\integrate\stroud_rule\lmx_stroud_circle_area_2d(diameter / 2.0)
  ```

  Столешница занимает около 1,131 м².

  **Реализация C:** [stroud_rule.c:1798 (circle_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1798)

  Источник: [lmx_stroud.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:4800](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4800) · [stroud_rule.c:1824](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a3dc068ea23ecc18).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4962)

  **Форма вызова [`lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4962):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_cap_area_2d(input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:1840 (circle_cap_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1840)

  Источник: [lmx_stroud.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4955) · [stroud_rule.c:1873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_44d81b678a05c09b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/math.lm2#L7602)

  **Форма вызова [`lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/math.lm2#L7602):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_cum(input_func input_center input_radius input_order)
  ```

  **Реализация C:** [stroud_rule.c:1907 (circle_cum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1907)

  Источник: [lmx_stroud.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:7591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7591) · [stroud_rule.c:1950](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1950)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_22716804c9d869b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/math.lm2#L7526)

  **Форма вызова [`lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/math.lm2#L7526):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_set(input_rule input_nr input_nt input_nc input_ra input_rw input_ta input_tw input_cw)
  ```

  **Реализация C:** [stroud_rule.c:1990 (circle_rt_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1990)

  Источник: [lmx_stroud.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:7506](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7506) · [stroud_rule.c:2066](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2066)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f2a82be6f69e6472).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/math.lm2#L7541)

  **Форма вызова [`lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/math.lm2#L7541):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_size(input_rule input_nr input_nt input_nc)
  ```

  **Реализация C:** [stroud_rule.c:2265 (circle_rt_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2265)

  Источник: [lmx_stroud.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:7531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7531) · [stroud_rule.c:2342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2f7d3d83a39965f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/math.lm2#L7630)

  **Форма вызова [`lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/math.lm2#L7630):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_sum(input_func input_center input_radius input_nr input_ra input_rw input_nt input_ta input_tw input_zw)
  ```

  **Реализация C:** [stroud_rule.c:2411 (circle_rt_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2411)

  Источник: [lmx_stroud.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:7607](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7607) · [stroud_rule.c:2451](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2451)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe4463ccaba2852f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/math.lm2#L7653)

  **Форма вызова [`lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/math.lm2#L7653):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_sector(input_func input_center input_radius input_theta1 input_theta2 input_nr)
  ```

  **Реализация C:** [stroud_rule.c:2507 (circle_sector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2507)

  Источник: [lmx_stroud.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:7635](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7635) · [stroud_rule.c:2538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_23aced4951d3a3e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4905)

  **Форма вызова [`lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4905):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_sector_area_2d(input_r input_theta1 input_theta2)
  ```

  **Реализация C:** [stroud_rule.c:2632 (circle_sector_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2632)

  Источник: [lmx_stroud.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:4894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4894) · [stroud_rule.c:2659](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2659)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dc2bf4584b255c2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/math.lm2#L7326)

  **Форма вызова [`lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/math.lm2#L7326):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:2727 (circle_xy_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2727)

  Источник: [lmx_stroud.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:7310](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7310) · [stroud_rule.c:2788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2788)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_609bf4e9a98107e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/math.lm2#L5384)

  **Форма вызова [`lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/math.lm2#L5384):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_size(input_rule)
  ```

  **Реализация C:** [stroud_rule.c:3341 (circle_xy_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3341)

  Источник: [lmx_stroud.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:5375](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5375) · [stroud_rule.c:3386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b2cf54c765dbd05c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/math.lm2#L7677)

  **Форма вызова [`lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/math.lm2#L7677):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  **Реализация C:** [stroud_rule.c:3473 (circle_xy_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3473)

  Источник: [lmx_stroud.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:7658](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7658) · [stroud_rule.c:3503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1b6cf91ad3eba4fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5570)

  **Форма вызова [`lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5570):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cone_unit_3d(input_func)
  ```

  **Реализация C:** [stroud_rule.c:5986 (cone_unit_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5986)

  Источник: [lmx_stroud.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-85) · [Адаптер LMX: math.lm2:5564](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5564) · [stroud_rule.c:6030](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fb8d50ab928dedf6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4968)

  **Форма вызова [`lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4968):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cone_volume_3d(input_r input_h)
  ```

  **Реализация C:** [stroud_rule.c:6143 (cone_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6143)

  Источник: [lmx_stroud.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4955) · [stroud_rule.c:6167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_572cf84ee3cf5792).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_1`](../../docs/core_catalog/bindings/math.lm2#L7975)

  **Форма вызова [`lmx_stroud_torus_1`](../../docs/core_catalog/bindings/math.lm2#L7975):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_1(input_func input_r1 input_r2 input_n)
  ```

  **Реализация C:** [stroud_rule.c:28041 (torus_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28041)

  Источник: [lmx_stroud.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:7963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7963) · [stroud_rule.c:28080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28080)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c913fc611506bfef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/math.lm2#L7958)

  **Форма вызова [`lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/math.lm2#L7958):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_14s(input_func input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28135 (torus_14s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28135)

  Источник: [lmx_stroud.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-296) · [Адаптер LMX: math.lm2:7948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7948) · [stroud_rule.c:28174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0574f5136588a64a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/math.lm2#L7990)

  **Форма вызова [`lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/math.lm2#L7990):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_5s2(input_func input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28238 (torus_5s2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28238)

  Источник: [lmx_stroud.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:7980](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7980) · [stroud_rule.c:28277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fca3c2110183fe58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/math.lm2#L8004)

  **Форма вызова [`lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/math.lm2#L8004):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_6s2(input_func input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28345 (torus_6s2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28345)

  Источник: [lmx_stroud.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:7995](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7995) · [stroud_rule.c:28384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe5bd0d78b5a7ca5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4859)

  **Форма вызова [`lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4859):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_area_3d(input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28467 (torus_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28467)

  Источник: [lmx_stroud.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-302) · [Адаптер LMX: math.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4834) · [stroud_rule.c:28493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_edbef63f63cdb301).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4877)

  **Форма вызова [`lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4877):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_volume_3d(input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:28817 (torus_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28817)

  Источник: [lmx_stroud.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4834) · [stroud_rule.c:28843](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28843)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7285e9a2c0927a6b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-gauss"></a>
## Квадратурные правила, узлы и веса

Правила Gauss–Kronrod вычисляют интеграл и оценку ошибки на участке. Другие методы этого раздела формируют или упорядочивают узлы и веса для последующего суммирования.

| Аргументы | Назначение и использование |
| --- | --- |
| `f`, `user_data` | Подынтегральная функция и её пользовательские данные. |
| `a`, `b` | Границы интервала интегрирования. |
| `abserr`, `resabs`, `resasc` | Выходные оценка ошибки, интеграл абсолютного значения и оценка отклонения от среднего. |
| `x`, `w`, `n`, `l` | Для генераторов правил — узлы, веса, их число и уровень правила. |
| `boun`, `inf` | Конечная граница и выбор направления бесконечного интервала. |

- [`math\integrate\lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/math.lm2#L3686)

  Гаусса-Кронрода для интегрирования в конечном диапазоне.

  **Форма вызова [`lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/math.lm2#L3686):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **Реализация C:** [dqk15.c:3 (G_K15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-11) · [Адаптер LMX: math.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668) · [lmx_quadpack.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-12) · [Адаптер LMX: math.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_503910d32201e417).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/math.lm2#L3794)

  Гаусса-Кронрода для интегрирования в бесконечном диапазоне.

  **Форма вызова [`lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/math.lm2#L3794):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15I(input_f input_boun input_inf input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **Реализация C:** [dqk15i.c:3 (G_K15I)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15i.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:3772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3772) · [lmx_quadpack.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:3772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3772)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_4ad1d122c9cf0e29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/math.lm2#L3830)

  Гаусса-Кронрода для интегрирования весовой function.

  **Форма вызова [`lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/math.lm2#L3830):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15W(input_f input_w input_p1 input_p2 input_p3 input_p4 input_kp input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **Реализация C:** [dqk15w.c:3 (G_K15W)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15w.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3799) · [lmx_quadpack.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:3799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3799)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_e8c5411c6cf317f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/math.lm2#L3697)

  **Форма вызова [`lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/math.lm2#L3697):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K21(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **Реализация C:** [dqk21.c:3 (G_K21)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk21.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_2e6d36976c9173b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/math.lm2#L3708)

  **Форма вызова [`lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/math.lm2#L3708):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K31(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **Реализация C:** [dqk31.c:3 (G_K31)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk31.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_eec263c026e1be57).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/math.lm2#L3719)

  **Форма вызова [`lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/math.lm2#L3719):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K41(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **Реализация C:** [dqk41.c:5 (G_K41)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk41.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_64922beb7488b62e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/math.lm2#L3730)

  **Форма вызова [`lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/math.lm2#L3730):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K51(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **Реализация C:** [dqk51.c:5 (G_K51)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk51.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_dba2592ecfa43e3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/math.lm2#L3741)

  **Форма вызова [`lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/math.lm2#L3741):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K61(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  **Реализация C:** [dqk61.c:5 (G_K61)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk61.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:3668](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3668)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_eb980b36bb702032).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_sparse_cc`](../../docs/core_catalog/bindings/math.lm2#L4158)

  **Форма вызова [`lmx_sparse_cc`](../../docs/core_catalog/bindings/math.lm2#L4158):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_cc(input_n input_x input_w)
  ```

  **Реализация C:** [sparse_grid_hw.c:202 (cc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-202)

  Источник: [lmx_sparse_grid_hw.h:11](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-11) · [Адаптер LMX: math.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4150) · [sparse_grid_hw.c:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-238)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_fa156a7169e8f8e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_cce_order`](../../docs/core_catalog/bindings/math.lm2#L4003)

  **Пример LMX:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_cce_order(3)
  ```

  Ожидаемый результат — `5`.

  **Форма вызова [`lmx_sparse_cce_order`](../../docs/core_catalog/bindings/math.lm2#L4003):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_cce_order(input_l)
  ```

  **Реализация C:** [sparse_grid_hw.c:10 (cce_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-10)

  Источник: [lmx_sparse_grid_hw.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-8) · [Адаптер LMX: math.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3998) · [sparse_grid_hw.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_3f328afa80aba66f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/math.lm2#L4008)

  **Форма вызова [`lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/math.lm2#L4008):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(input_l)
  ```

  <a id="worked-capi_0bb0caf1568caef1"></a>
  **Пример на LMX · `lmx_sparse_ccl_order`**

  Сверим ответ `lmx_sparse_ccl_order` с контрольным значением `expected` того же типа.

  ```lm2
  int: observed := math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(l)
  int: matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация C:** [sparse_grid_hw.c:63 (ccl_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-63)

  Источник: [lmx_sparse_grid_hw.h:9](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-9) · [Адаптер LMX: math.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3998) · [sparse_grid_hw.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_0bb0caf1568caef1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/math.lm2#L4013)

  **Форма вызова [`lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/math.lm2#L4013):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(input_l)
  ```

  **Реализация C:** [sparse_grid_hw.c:110 (ccs_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-110)

  Источник: [lmx_sparse_grid_hw.h:10](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-10) · [Адаптер LMX: math.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3998) · [sparse_grid_hw.c:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_a03526b6db4d8f63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqn`](../../docs/core_catalog/bindings/math.lm2#L4165)

  **Форма вызова [`lmx_sparse_gqn`](../../docs/core_catalog/bindings/math.lm2#L4165):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn(input_n input_x input_w)
  ```

  **Реализация C:** [sparse_grid_hw.c:639 (gqn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-639)

  Источник: [lmx_sparse_grid_hw.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4150) · [sparse_grid_hw.c:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-674)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_054f664d7cc7334b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/math.lm2#L4018)

  **Форма вызова [`lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/math.lm2#L4018):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(input_l)
  ```

  **Реализация C:** [sparse_grid_hw.c:1163 (gqn2_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1163)

  Источник: [lmx_sparse_grid_hw.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-19) · [Адаптер LMX: math.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3998) · [sparse_grid_hw.c:1191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_ae2124eb7d074bc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/math.lm2#L4023)

  **Форма вызова [`lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/math.lm2#L4023):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(input_l)
  ```

  **Реализация C:** [sparse_grid_hw.c:1106 (gqn_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1106)

  Источник: [lmx_sparse_grid_hw.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3998) · [sparse_grid_hw.c:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f71b55cd3e6f56bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqu`](../../docs/core_catalog/bindings/math.lm2#L4172)

  **Форма вызова [`lmx_sparse_gqu`](../../docs/core_catalog/bindings/math.lm2#L4172):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqu(input_n input_x input_w)
  ```

  **Реализация C:** [sparse_grid_hw.c:1226 (gqu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1226)

  Источник: [lmx_sparse_grid_hw.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4150) · [sparse_grid_hw.c:1260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_71a0683b022c6735).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

  <a id="scenario-more_science_gaussian_quadrature"></a>
  **Интеграл по равномерному распределению**

  Трёхточечное правило Гаусса на [0,1] даёт узлы и веса для интегрирования полинома x⁴. Суммируем значения функции с этими весами.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  GaussianQuadrature:
      return: int
      run:
          [3]double: x
          [3]double: w
          double: value := 0
          double: mass := 0
          math\integrate\lmx_sparse_gqu(3 @x[0] @w[0])
          int: i := 0
          while: i < 3
              value := value + w[i] * x[i] * x[i] * x[i] * x[i]
              mass := mass + w[i]
              i := i + 1
          Standard\assert(math\fabs(mass - 1.0) < 1e-14)
          Standard\assert(math\fabs(value - 0.2) < 1e-14)
          Standard\puts("integral x^4 on [0,1] = 0.2; weight sum = 1")
          return: 0
  ```

  Сумма весов равна 1, интеграл равен 1/5 с абсолютной погрешностью меньше 10⁻¹⁴. На этом интервале интеграл также является средним значением функции.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_gaussian_quadrature.lm3&lang=ru&ref=main#line-1)

- [`math\integrate\lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/math.lm2#L4028)

  **Форма вызова [`lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/math.lm2#L4028):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(input_l)
  ```

  **Реализация C:** [sparse_grid_hw.c:1692 (gqu_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1692)

  Источник: [lmx_sparse_grid_hw.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3998) · [sparse_grid_hw.c:1714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1714)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_bdbbee1ccb7cb112).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_kpn`](../../docs/core_catalog/bindings/math.lm2#L4179)

  **Форма вызова [`lmx_sparse_kpn`](../../docs/core_catalog/bindings/math.lm2#L4179):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpn(input_n input_x input_w)
  ```

  **Реализация C:** [sparse_grid_hw.c:2546 (kpn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2546)

  Источник: [lmx_sparse_grid_hw.h:36](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-36) · [Адаптер LMX: math.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4150) · [sparse_grid_hw.c:2592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_a1aab498d4e8cea6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/math.lm2#L4033)

  **Форма вызова [`lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/math.lm2#L4033):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(input_l)
  ```

  **Реализация C:** [sparse_grid_hw.c:2786 (kpn_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2786)

  Источник: [lmx_sparse_grid_hw.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3998) · [sparse_grid_hw.c:2808](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2808)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f756b6934fee4c63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_kpu`](../../docs/core_catalog/bindings/math.lm2#L4186)

  **Форма вызова [`lmx_sparse_kpu`](../../docs/core_catalog/bindings/math.lm2#L4186):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpu(input_n input_x input_w)
  ```

  **Реализация C:** [sparse_grid_hw.c:2874 (kpu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2874)

  Источник: [lmx_sparse_grid_hw.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:4150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4150) · [sparse_grid_hw.c:2923](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2923)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_de3c2cb2f132d4a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/math.lm2#L4038)

  **Форма вызова [`lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/math.lm2#L4038):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(input_l)
  ```

  **Реализация C:** [sparse_grid_hw.c:3233 (kpu_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3233)

  Источник: [lmx_sparse_grid_hw.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:3998](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3998) · [sparse_grid_hw.c:3255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3255)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_36c3d264245cd136).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/math.lm2#L4437)

  **Форма вызова [`lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/math.lm2#L4437):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(input_m input_n input_x input_w input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:3823 (quad_rule_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3823)

  Источник: [lmx_sparse_grid_hw.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:4425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4425) · [sparse_grid_hw.c:3845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_4d71ee1acfcfe636).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L4108)

  **Форма вызова [`lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L4108):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(input_a input_b input_c input_d input_n input_x input_w)
  ```

  **Реализация C:** [sparse_grid_hw.c:5413 (rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5413)

  Источник: [lmx_sparse_grid_hw.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:4090](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4090) · [sparse_grid_hw.c:5441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b9402640310133f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/math.lm2#L4420)

  **Форма вызова [`lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/math.lm2#L4420):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(input_m input_n input_x input_w)
  ```

  **Реализация C:** [sparse_grid_hw.c:5482 (rule_sort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5482)

  Источник: [lmx_sparse_grid_hw.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:4410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4410) · [sparse_grid_hw.c:5509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f9361a2476db9801).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6221)

  **Форма вызова [`lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6221):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rule_adjust(input_a input_b input_c input_d input_order input_x input_w)
  ```

  **Реализация C:** [stroud_rule.c:21835 (rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21835)

  Источник: [lmx_stroud.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-225) · [Адаптер LMX: math.lm2:6205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6205) · [stroud_rule.c:21868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21868)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6b1e9ebcdcbfdfc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="example-capi_3f328afa80aba66f"></a>
### Пример на LMX · `lmx_sparse_cce_order`

Для численного интегрирования по двум осям выберем правило Кленшоу — Кёртиса третьего уровня. Узнаем число узлов вдоль одной оси.

```lm2
GridPoints:
    return: int
    run:
        int: level := 3
        int: nodes := math\integrate\sparse_grid_hw\lmx_sparse_cce_order(level)
        return: nodes * nodes
```

Получаем 5 узлов. Если взять все пары точек на двух осях, полная сетка содержит 25 узлов.

[`lmx_sparse_cce_order`](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_3f328afa80aba66f) · [Исходные данные](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2#L42) · [Проверка вызова](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2#L54)

**Практические примеры**

- [Интеграл по равномерному распределению](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#scenario-more_science_gaussian_quadrature)

<a id="purpose-sparse"></a>
## Разреженные сетки

Размерность и уровень задают разреженную сетку. Сначала определите размер результата, затем получите точки и веса в подготовленные массивы.

| Аргументы | Назначение и использование |
| --- | --- |
| `dim`, `d`, `m` | Размерность сетки/матрицы согласно функции. |
| `k`, `n`, `nr`, `mn` | Уровень разреженной сетки и числа точек/элементов. |
| `x`, `a` | Координаты узлов или обрабатываемый числовой массив. |
| `seed` | Изменяемое состояние генератора случайных чисел во вспомогательных операциях. |
| `roff`, `i`, `j`, `i1`, `i2`, `ilo`, `jlo`, `ihi`, `jhi` | Смещение/индексы и границы выбранного фрагмента массива. |

- [`math\integrate\lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/math.lm2#L3952)

  **Форма вызова [`lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/math.lm2#L3952):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(input_d)
  ```

  **Реализация C:** [sparse_grid_hw.c:321 (fn_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-321)

  Источник: [lmx_sparse_grid_hw.h:12](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-12) · [Адаптер LMX: math.lm2:3947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3947) · [sparse_grid_hw.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-343)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_d9a08dbbd164a0cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_fn_value`](../../docs/core_catalog/bindings/math.lm2#L4382)

  **Форма вызова [`lmx_sparse_fn_value`](../../docs/core_catalog/bindings/math.lm2#L4382):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fn_value(input_d input_n input_x)
  ```

  **Реализация C:** [sparse_grid_hw.c:359 (fn_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-359)

  Источник: [lmx_sparse_grid_hw.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-13) · [Адаптер LMX: math.lm2:4373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4373) · [sparse_grid_hw.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_243072d639cc1dc5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/math.lm2#L3957)

  **Форма вызова [`lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/math.lm2#L3957):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(input_d)
  ```

  **Реализация C:** [sparse_grid_hw.c:407 (fu_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-407)

  Источник: [lmx_sparse_grid_hw.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-14) · [Адаптер LMX: math.lm2:3947](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3947) · [sparse_grid_hw.c:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-434)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f5494d257c69f42e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_fu_value`](../../docs/core_catalog/bindings/math.lm2#L4389)

  **Форма вызова [`lmx_sparse_fu_value`](../../docs/core_catalog/bindings/math.lm2#L4389):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fu_value(input_d input_n input_x)
  ```

  **Реализация C:** [sparse_grid_hw.c:449 (fu_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-449)

  Источник: [lmx_sparse_grid_hw.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-15) · [Адаптер LMX: math.lm2:4373](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4373) · [sparse_grid_hw.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f034acd3ce33d027).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_get_seq`](../../docs/core_catalog/bindings/math.lm2#L3943)

  **Форма вызова [`lmx_sparse_get_seq`](../../docs/core_catalog/bindings/math.lm2#L3943):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_get_seq(input_d input_norm input_seq_num)
  ```

  **Реализация C:** [sparse_grid_hw.c:503 (get_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-503)

  Источник: [lmx_sparse_grid_hw.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:3934](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3934) · [sparse_grid_hw.c:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_825e28996303e99b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/math.lm2#L4059)

  **Форма вызова [`lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/math.lm2#L4059):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(input_n input_k)
  ```

  **Реализация C:** [sparse_grid_hw.c:1749 (i4_choose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1749)

  Источник: [lmx_sparse_grid_hw.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:4052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4052) · [sparse_grid_hw.c:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1788)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_32d2ef686613e5ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L4048)

  **Форма вызова [`lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L4048):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(input_n)
  ```

  **Реализация C:** [sparse_grid_hw.c:1826 (i4_factorial2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1826)

  Источник: [lmx_sparse_grid_hw.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:4042](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4042) · [sparse_grid_hw.c:1853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1853)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_6a4ebd4d5476d844).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_max`](../../docs/core_catalog/bindings/math.lm2#L3977)

  **Форма вызова [`lmx_sparse_i4_max`](../../docs/core_catalog/bindings/math.lm2#L3977):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_max(input_i1 input_i2)
  ```

  **Реализация C:** [sparse_grid_hw.c:1883 (i4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1883)

  Источник: [lmx_sparse_grid_hw.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:3970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3970) · [sparse_grid_hw.c:1905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f1098ad99975f5bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_min`](../../docs/core_catalog/bindings/math.lm2#L3983)

  **Форма вызова [`lmx_sparse_i4_min`](../../docs/core_catalog/bindings/math.lm2#L3983):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_min(input_i1 input_i2)
  ```

  **Реализация C:** [sparse_grid_hw.c:1926 (i4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1926)

  Источник: [lmx_sparse_grid_hw.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:3970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3970) · [sparse_grid_hw.c:1948](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1948)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_35f0ec3f3cabee4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/math.lm2#L3966)

  **Форма вызова [`lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/math.lm2#L3966):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(input_i)
  ```

  **Реализация C:** [sparse_grid_hw.c:1969 (i4_mop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1969)

  Источник: [lmx_sparse_grid_hw.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:3961](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3961) · [sparse_grid_hw.c:1995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_af88064caed3e68e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_power`](../../docs/core_catalog/bindings/math.lm2#L3994)

  **Форма вызова [`lmx_sparse_i4_power`](../../docs/core_catalog/bindings/math.lm2#L3994):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_power(input_i input_j)
  ```

  **Реализация C:** [sparse_grid_hw.c:2017 (i4_power)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2017)

  Источник: [lmx_sparse_grid_hw.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:3987](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3987) · [sparse_grid_hw.c:2039](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2039)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f2d8ab7c06fde24b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/math.lm2#L4554)

  **Форма вызова [`lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/math.lm2#L4554):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(input_m input_n input_a input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:2097 (i4mat_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2097)

  Источник: [lmx_sparse_grid_hw.h:28](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-28) · [Адаптер LMX: math.lm2:4544](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4544) · [sparse_grid_hw.c:2127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b748b42163c8afa5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/math.lm2#L4539)

  **Форма вызова [`lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/math.lm2#L4539):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:2138 (i4mat_print_some)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2138)

  Источник: [lmx_sparse_grid_hw.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:4517](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4517) · [sparse_grid_hw.c:2171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b34539324294eec9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/math.lm2#L4325)

  **Форма вызова [`lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/math.lm2#L4325):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(input_n input_a)
  ```

  **Реализация C:** [sparse_grid_hw.c:2245 (i4vec_cum0_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2245)

  Источник: [lmx_sparse_grid_hw.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:4318](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4318) · [sparse_grid_hw.c:2286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2286)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_1d0abb9cdf9922b3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/math.lm2#L4361)

  **Форма вызова [`lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/math.lm2#L4361):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(input_n input_a input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:2309 (i4vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2309)

  Источник: [lmx_sparse_grid_hw.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:4353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4353) · [sparse_grid_hw.c:2337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_23a5d0bfa4e94e7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/math.lm2#L4308)

  **Форма вызова [`lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/math.lm2#L4308):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(input_n input_a)
  ```

  **Реализация C:** [sparse_grid_hw.c:2356 (i4vec_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2356)

  Источник: [lmx_sparse_grid_hw.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4301) · [sparse_grid_hw.c:2394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2394)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_c206b04bde242206).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4314)

  **Форма вызова [`lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4314):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(input_n input_a)
  ```

  **Реализация C:** [sparse_grid_hw.c:2414 (i4vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2414)

  Источник: [lmx_sparse_grid_hw.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:4301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4301) · [sparse_grid_hw.c:2452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_dc74f509b3ff66a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4368)

  **Форма вызова [`lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4368):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(input_n input_a input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:2472 (i4vec_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2472)

  Источник: [lmx_sparse_grid_hw.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:4353](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4353) · [sparse_grid_hw.c:2509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_39df382874b79cad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_num_seq`](../../docs/core_catalog/bindings/math.lm2#L4065)

  **Форма вызова [`lmx_sparse_num_seq`](../../docs/core_catalog/bindings/math.lm2#L4065):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_num_seq(input_n input_k)
  ```

  **Реализация C:** [sparse_grid_hw.c:3310 (num_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3310)

  Источник: [lmx_sparse_grid_hw.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-40) · [Адаптер LMX: math.lm2:4052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4052) · [sparse_grid_hw.c:3370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_131b799265049547).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/math.lm2#L4657)

  **Форма вызова [`lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/math.lm2#L4657):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(input_rule input_rule_order input_dim input_k input_r_size input_s_size input_nodes input_weights)
  ```

  **Реализация C:** [sparse_grid_hw.c:3386 (nwspgr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3386)

  Источник: [lmx_sparse_grid_hw.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:4637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4637) · [sparse_grid_hw.c:3425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_8ef60fba332a9c76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/math.lm2#L4632)

  **Форма вызова [`lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/math.lm2#L4632):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(input_rule_order input_dim input_k)
  ```

  <a id="worked-capi_40334215c1498655"></a>
  **Пример на LMX · `lmx_sparse_nwspgr_size`**

  Сравним результат `lmx_sparse_nwspgr_size` с порогом 16, включая саму границу.

  ```lm2
  int: measured := math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(rule_order dim k)
  int: atLeast16 := measured >= 16
  ```

  При значении 15 условие ложно, а при 16 уже истинно. Само значение доступно и после сравнения.

  **Реализация C:** [sparse_grid_hw.c:3705 (nwspgr_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3705)

  Источник: [lmx_sparse_grid_hw.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:4620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4620) · [sparse_grid_hw.c:3743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_40334215c1498655).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L4667)

  **Форма вызова [`lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L4667):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(input_seed)
  ```

  **Реализация C:** [sparse_grid_hw.c:3884 (r8_uniform_01)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3884)

  Источник: [lmx_sparse_grid_hw.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:4662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4662)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_dfc10c309502fbe4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/math.lm2#L4297)

  **Форма вызова [`lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/math.lm2#L4297):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(input_m input_nr)
  ```

  **Реализация C:** [sparse_grid_hw.c:3977 (r8cvv_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3977)

  Источник: [lmx_sparse_grid_hw.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:4290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4290) · [sparse_grid_hw.c:4003](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_dded2b400a27c4fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/math.lm2#L4265)

  **Форма вызова [`lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/math.lm2#L4265):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(input_mn input_a input_m input_roff input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:4027 (r8cvv_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4027)

  Источник: [lmx_sparse_grid_hw.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:4253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4253) · [sparse_grid_hw.c:4055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4055)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b7e47b9e7be4a1b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/math.lm2#L4229)

  **Форма вызова [`lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/math.lm2#L4229):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(input_mn input_a input_m input_roff input_i)
  ```

  **Реализация C:** [sparse_grid_hw.c:4103 (r8cvv_rget_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4103)

  Источник: [lmx_sparse_grid_hw.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:4216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4216) · [sparse_grid_hw.c:4131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_8d6e703a8830ddf7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/math.lm2#L4248)

  **Форма вызова [`lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/math.lm2#L4248):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(input_mn input_a input_m input_roff input_i input_ai)
  ```

  **Реализация C:** [sparse_grid_hw.c:4164 (r8cvv_rset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4164)

  Источник: [lmx_sparse_grid_hw.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:4234](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4234) · [sparse_grid_hw.c:4192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_87e59a5c74bba415).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4568)

  **Форма вызова [`lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4568):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(input_m input_n input_seed)
  ```

  **Реализация C:** [sparse_grid_hw.c:4225 (r8mat_normal_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4225)

  Источник: [lmx_sparse_grid_hw.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:4559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4559) · [sparse_grid_hw.c:4265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4265)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_d69cc6c96f475a19).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4512)

  **Форма вызова [`lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4512):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(input_m input_n input_a input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:4284 (r8mat_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4284)

  Источник: [lmx_sparse_grid_hw.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:4502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4502) · [sparse_grid_hw.c:4313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_4a168f806e29c712).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/math.lm2#L4497)

  **Форма вызова [`lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/math.lm2#L4497):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:4324 (r8mat_transpose_print_some)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4324)

  Источник: [lmx_sparse_grid_hw.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:4479](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4479) · [sparse_grid_hw.c:4354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_26cf9f010176a88f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4575)

  **Форма вызова [`lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4575):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(input_m input_n input_seed)
  ```

  **Реализация C:** [sparse_grid_hw.c:4422 (r8mat_uniform_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4422)

  Источник: [lmx_sparse_grid_hw.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:4559](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4559) · [sparse_grid_hw.c:4475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_79507666fe5f37b4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/math.lm2#L4146)

  **Форма вызова [`lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/math.lm2#L4146):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(input_n input_a1 input_a2)
  ```

  **Реализация C:** [sparse_grid_hw.c:4513 (r8vec_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4513)

  Источник: [lmx_sparse_grid_hw.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:4138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4138) · [sparse_grid_hw.c:4541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_2d856230c5e48b71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/math.lm2#L4474)

  **Форма вызова [`lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/math.lm2#L4474):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_x)
  ```

  **Реализация C:** [sparse_grid_hw.c:4556 (r8vec_direct_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4556)

  Источник: [lmx_sparse_grid_hw.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:4460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4460) · [sparse_grid_hw.c:4653](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4653)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_70a197e5934a0973).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/math.lm2#L4456)

  **Форма вызова [`lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/math.lm2#L4456):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_w)
  ```

  **Реализация C:** [sparse_grid_hw.c:4729 (r8vec_direct_product2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4729)

  Источник: [lmx_sparse_grid_hw.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:4442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4442) · [sparse_grid_hw.c:4826](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4826)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_c51bfc183c00966c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L4134)

  **Форма вызова [`lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L4134):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(input_n input_a1 input_a2)
  ```

  **Реализация C:** [sparse_grid_hw.c:4900 (r8vec_dot_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4900)

  Источник: [lmx_sparse_grid_hw.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:4125](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4125) · [sparse_grid_hw.c:4924](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4924)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_9ac12f74d9bc8647).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4589)

  **Форма вызова [`lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4589):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(input_n input_seed)
  ```

  **Реализация C:** [sparse_grid_hw.c:4943 (r8vec_normal_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4943)

  Источник: [lmx_sparse_grid_hw.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:4580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4580) · [sparse_grid_hw.c:4983](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4983)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_df9e8b5ad8dfe5d4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L4278)

  **Форма вызова [`lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L4278):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(input_n input_a input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:5141 (r8vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5141)

  Источник: [lmx_sparse_grid_hw.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4270) · [sparse_grid_hw.c:5169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_59e36911b4825f45).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4120)

  **Форма вызова [`lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4120):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(input_n input_a)
  ```

  **Реализация C:** [sparse_grid_hw.c:5188 (r8vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5188)

  Источник: [lmx_sparse_grid_hw.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:4113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4113) · [sparse_grid_hw.c:5216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5216)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_1e1fc2a0f21cba3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4285)

  **Форма вызова [`lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4285):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(input_n input_a input_title)
  ```

  **Реализация C:** [sparse_grid_hw.c:5236 (r8vec_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5236)

  Источник: [lmx_sparse_grid_hw.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-65) · [Адаптер LMX: math.lm2:4270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4270) · [sparse_grid_hw.c:5275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5275)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_c275a9d34f8ccf4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4595)

  **Форма вызова [`lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4595):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(input_n input_seed)
  ```

  **Реализация C:** [sparse_grid_hw.c:5308 (r8vec_uniform_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5308)

  Источник: [lmx_sparse_grid_hw.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:4580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4580) · [sparse_grid_hw.c:5369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b451e74d53563739).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/math.lm2#L4615)

  **Форма вызова [`lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/math.lm2#L4615):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(input_n input_indx input_i input_j input_isgn)
  ```

  **Реализация C:** [sparse_grid_hw.c:5597 (sort_heap_external)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5597)

  Источник: [lmx_sparse_grid_hw.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:4600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4600) · [sparse_grid_hw.c:5657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5657)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_2e76b0db8c0f4d12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/math.lm2#L4405)

  **Форма вызова [`lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/math.lm2#L4405):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(input_nr input_dim input_nodes input_x0)
  ```

  **Реализация C:** [sparse_grid_hw.c:5791 (symmetric_sparse_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5791)

  Источник: [lmx_sparse_grid_hw.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:4394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4394) · [sparse_grid_hw.c:5820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5820)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_aef59598771a4dfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/math.lm2#L4348)

  **Форма вызова [`lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/math.lm2#L4348):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(input_d input_order1d input_n1d input_x1d input_w1d input_n input_xnd input_wnd)
  ```

  **Реализация C:** [sparse_grid_hw.c:5862 (tensor_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5862)

  Источник: [lmx_sparse_grid_hw.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:4330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4330) · [sparse_grid_hw.c:5903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5903)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_2e10068388e92b71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/math.lm2#L4211)

  **Форма вызова [`lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/math.lm2#L4211):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(input_nc input_xc input_wc input_dim input_nr input_roff input_np input_xp input_wp)
  ```

  **Реализация C:** [sparse_grid_hw.c:5950 (tensor_product_cell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5950)

  Источник: [lmx_sparse_grid_hw.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_sparse_grid_hw.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:4191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4191) · [sparse_grid_hw.c:5993](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_05de92f1b3ab9f8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

<a id="purpose-adaptive"></a>
## Адаптивное интегрирование

Метод подынтегральной функции синхронно возвращает значение в заданной точке. Границы, абсолютный и относительный допуски задают задачу; возвращаемая оценка ошибки помогает оценить результат.

| Аргументы | Назначение и использование |
| --- | --- |
| `f`, `func`, `user_data` | Синхронная подынтегральная функция и её данные. |
| `a`, `b` | Границы интегрирования. |
| `epsabs`, `epsrel` | Требуемые абсолютная и относительная погрешности. |
| `abserr`, `neval`, `ier` | Полученная оценка ошибки, число вычислений функции и код завершения. |
| `omega`, `integr`, `alfa`, `beta`, `c` | Параметры веса/особенности: частота осцилляций, вид веса, степени на концах либо положение Cauchy-особенности. |
| `chebmo`, `maxp1` | Рабочая таблица моментов Chebyshev и её размер. |

- [`math\integrate\c99_quad_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3092)

  inf=1: [связанный,+бесконечность); inf=-1: (-бесконечность,связка]; inf=2: вся реальная строка.

  **Форма вызова [`c99_quad_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3092):**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqagi(input_func input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier)
  ```

  **Реализация C:** [quadrature_api.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-35)

  Источник: [c99_quad.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:3072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3072) · [c99_quad.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:3072](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3072)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_7b935e9c40a7af12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\c99_quad_dqags`](../../docs/core_catalog/bindings/math.lm2#L3046)

  Простые callback, соответствующие предлагаемому интерфейсу; используйте lmx_quadpack_*, когда callback требуются пользовательские данные. Недопустимые argument возвращают NAN и ier=6 при предоставлении.

  **Форма вызова [`c99_quad_dqags`](../../docs/core_catalog/bindings/math.lm2#L3046):**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqags(input_func input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier)
  ```

  **Реализация C:** [quadrature_api.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-24)

  Источник: [c99_quad.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-17) · [Адаптер LMX: math.lm2:3025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3025) · [c99_quad.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-20) · [Адаптер LMX: math.lm2:3025](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3025)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_38c8a21c4af2c115).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\c99_quad_dqk21`](../../docs/core_catalog/bindings/math.lm2#L3067)

  Собственная подпрограмма точки CQUADPACK 21 называется G_K21, а не dqk21.

  **Форма вызова [`c99_quad_dqk21`](../../docs/core_catalog/bindings/math.lm2#L3067):**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqk21(input_func input_a input_b input_abserr input_resabs input_resasc)
  ```

  **Реализация C:** [quadrature_api.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-46)

  Источник: [c99_quad.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:3051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3051) · [c99_quad.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:3051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_54d41e5bca757aee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/math.lm2#L3111)

  Детерминированная квадратура Соболя на [0,1]^dim; нет вероятностной оценки ошибки. Эта удобная оболочка намеренно ограничивает яркость до 40; родной Соболь поддерживает до 1111. Недопустимые argument/результаты с неконечным подынтегральным выражением возвращают NAN. Первая выборка представляет собой полностью нулевую точку, поэтому особенности конечной точки требуют внимания.

  **Форма вызова [`c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/math.lm2#L3111):**

  ```lm2
  math\integrate\cquadpack\c99_quad_qmc_sobol(input_func input_dim input_num_samples input_userdata)
  ```

  <a id="worked-capi_bfe184924f58ef50"></a>
  **Пример на LMX · `c99_quad_qmc_sobol`**

  Измерим отклонение результата `c99_quad_qmc_sobol` от опорного значения `reference`.

  ```lm2
  double: observed := math\integrate\cquadpack\c99_quad_qmc_sobol(func dim num_samples userdata)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [quadrature_api.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-59)

  Источник: [c99_quad.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:3097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3097) · [c99_quad.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Fc99_quad.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:3097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3097)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_bfe184924f58ef50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqag`](../../docs/core_catalog/bindings/math.lm2#L3321)

  **Форма вызова [`lmx_quadpack_dqag`](../../docs/core_catalog/bindings/math.lm2#L3321):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqag(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqag.c:37 (dqag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqag.c&lang=ru#line-37)

  Источник: [lmx_quadpack.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:3298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3298)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_a382b3fa4037ba3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqage`](../../docs/core_catalog/bindings/math.lm2#L3351)

  **Форма вызова [`lmx_quadpack_dqage`](../../docs/core_catalog/bindings/math.lm2#L3351):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqage(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_last input_user_data)
  ```

  **Реализация C:** [dqage.c:29 (dqage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqage.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:3326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3326)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_219e355f12062827).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3767)

  **Форма вызова [`lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3767):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqagi(input_f input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqagi.c:38 (dqagi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagi.c&lang=ru#line-38)

  Источник: [lmx_quadpack.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:3746](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3746)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_9389898cca6fcde1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

  <a id="scenario-more_science_infinite_decay_integral"></a>
  **Интеграл на бесконечном интервале**

  Интегрируем exp(−x) от 0 до +∞. Параметр inf=1 выбирает правый бесконечный интервал, абсолютный и относительный допуски равны 10⁻¹⁰.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/extensions/base_cquadpack.lm2"

  InfiniteDecayIntegral:
      return: int
      run:
          double: error
          int: evaluations
          int: status
          double: integral := math\integrate\lmx_quadpack_dqagi(QuadpackNative\exponentialIntegrand() 0 1 1e-10 1e-10 @error @evaluations @status 0)
          Standard\assert(status = 0 && evaluations > 0)
          Standard\assert(math\fabs(integral - 1) < 1e-9 && error < 1e-9)
          Standard\puts("integral exp(-x) on [0,+infinity) = 1 within 1e-9")
          return: 0
  ```

  Точное значение равно 1. Проверим ошибку результата меньше 10⁻⁹, оценку ошибки меньше 10⁻⁹ и успешный статус адаптивного интегратора.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_infinite_decay_integral.lm3&lang=ru&ref=main#line-1)

- [`math\integrate\lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/math.lm2#L3663)

  **Форма вызова [`lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/math.lm2#L3663):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqagp(input_f input_a input_b input_npts2 input_points input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqagp.c:35 (dqagp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagp.c&lang=ru#line-35)

  Источник: [lmx_quadpack.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:3638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3638)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_72153020ea6b03ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqags`](../../docs/core_catalog/bindings/math.lm2#L3425)

  **Форма вызова [`lmx_quadpack_dqags`](../../docs/core_catalog/bindings/math.lm2#L3425):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqags(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqags.c:29 (dqags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqags.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:3404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3404)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_81215fa712490452).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/math.lm2#L3239)

  **Форма вызова [`lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/math.lm2#L3239):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawc(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqawc.c:25 (dqawc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawc.c&lang=ru#line-25)

  Источник: [lmx_quadpack.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:3216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3216)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_440b608fb8f9d7e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/math.lm2#L3253)

  **Форма вызова [`lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/math.lm2#L3253):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawce(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqawce.c:25 (dqawce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawce.c&lang=ru#line-25)

  Источник: [lmx_quadpack.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:3216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3216)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_0f4ff5e7194ca835).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/math.lm2#L3633)

  **Форма вызова [`lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/math.lm2#L3633):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawf(input_f input_a input_omega input_integr input_epsabs input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqawf.c:26 (dqawf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawf.c&lang=ru#line-26)

  Источник: [lmx_quadpack.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:3612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3612)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_1fbd99f93a607102).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/math.lm2#L3607)

  **Форма вызова [`lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/math.lm2#L3607):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawfe(input_f input_a input_omega input_integr input_epsabs input_limlst input_maxp1 input_abserr input_neval input_ier input_rslst input_erlist input_ierlst input_chebmo input_user_data)
  ```

  **Реализация C:** [dqawfe.c:29 (dqawfe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawfe.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:3574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3574)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_aafa8fef1ef45378).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/math.lm2#L3506)

  **Форма вызова [`lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/math.lm2#L3506):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawo(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqawo.c:6 (dqawo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawo.c&lang=ru#line-6)

  Источник: [lmx_quadpack.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:3481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3481)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_e6e672d3c4396ba9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/math.lm2#L3383)

  **Форма вызова [`lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/math.lm2#L3383):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqaws(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqaws.c:29 (dqaws)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqaws.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:3356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_a4952e18580db977).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/math.lm2#L3399)

  **Форма вызова [`lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/math.lm2#L3399):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawse(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqawse.c:29 (dqawse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawse.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:3356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3356)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_b02dabc0d587e44b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/math.lm2#L3569)

  **Форма вызова [`lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/math.lm2#L3569):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25c(input_f input_a input_b input_c input_abserr input_krul input_neval input_user_data)
  ```

  **Реализация C:** [dqc25c.c:23 (dqc25c)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25c.c&lang=ru#line-23)

  Источник: [lmx_quadpack.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:3549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3549)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_cd789348e974e9da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/math.lm2#L3544)

  **Форма вызова [`lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/math.lm2#L3544):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25o(input_f input_a input_b input_omega input_integr input_nrmom input_maxp1 input_ksave input_abserr input_neval input_resabs input_resasc input_momcom input_chebmo input_user_data)
  ```

  **Реализация C:** [dqc25o.c:5 (dqc25o)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25o.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:3511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3511)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_7aa5e37a0eea92f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/math.lm2#L3293)

  **Форма вызова [`lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/math.lm2#L3293):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25s(input_f input_a input_b input_bl input_br input_alfa input_beta input_ri input_rj input_rg input_rh input_abserr input_resasc input_wgtfunc input_nev input_user_data)
  ```

  **Реализация C:** [dqc25s.c:3 (dqc25s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25s.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:3258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3258)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_ac5d8c554e2f2dc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/math.lm2#L3864)

  **Форма вызова [`lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/math.lm2#L3864):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqcheb(input_x input_fval input_cheb12 input_cheb24)
  ```

  **Реализация C:** [dqcheb.c:3 (dqcheb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqcheb.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:3853](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3853)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_cc67f6ee532b4a27).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqext`](../../docs/core_catalog/bindings/math.lm2#L3848)

  **Форма вызова [`lmx_quadpack_dqext`](../../docs/core_catalog/bindings/math.lm2#L3848):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqext(input_n input_epstab input_abserr input_res3la input_nres)
  ```

  **Реализация C:** [dqext.c:4 (dqext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqext.c&lang=ru#line-4)

  Источник: [lmx_quadpack.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:3835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3835) · [dqext.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqext.c&lang=ru#line-4)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_77bfb95c3e90f9c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/math.lm2#L3476)

  **Форма вызова [`lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/math.lm2#L3476):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqfour(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_icall input_maxp1 input_abserr input_neval input_ier input_momcom input_chebmo input_user_data)
  ```

  **Реализация C:** [dqfour.c:33 (dqfour)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqfour.c&lang=ru#line-33)

  Источник: [lmx_quadpack.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:3443](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3443)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_09e8995e5e6c6360).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/math.lm2#L3132)

  **Форма вызова [`lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/math.lm2#L3132):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqmomo(input_alfa input_beta input_ri input_rj input_rg input_rh input_wgtfunc)
  ```

  **Реализация C:** [dqmomo.c:5 (dqmomo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqmomo.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:3116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_02c064fd694cb0a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqng`](../../docs/core_catalog/bindings/math.lm2#L3438)

  **Форма вызова [`lmx_quadpack_dqng`](../../docs/core_catalog/bindings/math.lm2#L3438):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqng(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  **Реализация C:** [dqng.c:5 (dqng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqng.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:3404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3404)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_aae7fd6985114d60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/math.lm2#L3211)

  **Форма вызова [`lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/math.lm2#L3211):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqsort(input_limit input_last input_maxerr input_ermax input_elist input_iord input_nrmax)
  ```

  **Реализация C:** [dqsort.c:5 (dqsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqsort.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:3195](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_60c93f9fa0e1d57b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/math.lm2#L3171)

  **Пример LMX:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgtc(3.0 1.0 0.0 0.0 0.0 0)
  ```

  Ожидаемый результат — `0.5`.

  **Форма вызова [`lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/math.lm2#L3171):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgtc(input_x input_c input_p2 input_p3 input_p4 input_kp)
  ```

  **Реализация C:** [dqwgt.c:5 (dqwgtc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:3156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3156)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_1ac1cfcc2ebda39f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/math.lm2#L3190)

  **Форма вызова [`lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/math.lm2#L3190):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgto(input_x input_omega input_p2 input_p3 input_p4 input_integr)
  ```

  **Реализация C:** [dqwgt.c:10 (dqwgto)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-10)

  Источник: [lmx_quadpack.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:3175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3175)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_fd00fcd6e99cabca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/math.lm2#L3152)

  **Форма вызова [`lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/math.lm2#L3152):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgts(input_x input_a input_b input_alpha input_beta input_integr)
  ```

  **Реализация C:** [dqwgt.c:21 (dqwgts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-21)

  Источник: [lmx_quadpack.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_quadpack.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:3137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-3137)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_33fa07ad58d3ad1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

<a id="example-capi_1ac1cfcc2ebda39f"></a>
### Пример на LMX · `lmx_quadpack_dqwgtc`

Нужен вес Коши в точке 3 при центре 1. Он равен единице, делённой на разность между точкой и центром. Остальные поля общей формы вызова здесь не используются.

```lm2
WeightedValue:
    return: double
    run:
        double: point := 3.0
        double: centre := 1.0
        double: unused2 := 0.0
        double: unused3 := 0.0
        double: unused4 := 0.0
        int: rule := 0
        double: weight := math\integrate\cquadpack\lmx_quadpack_dqwgtc(point centre unused2 unused3 unused4 rule)
        return: weight * 8.0
```

Вес равен 0,5. Поэтому вклад значения 8 в этой точке равен 4.

[`lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_1ac1cfcc2ebda39f) · [Исходные данные](../../docs/core_catalog/bindings/base_cquadpack.help.lm2#L47) · [Проверка вызова](../../docs/core_catalog/bindings/base_cquadpack.help.lm2#L59)

**Практические примеры**

- [Интеграл на бесконечном интервале](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#scenario-more_science_infinite_decay_integral)

<a id="purpose-moments"></a>
## Моменты, мономы и точные интегралы

Точные интегралы мономов и объёмы областей позволяют проверять численное правило на функциях с известным ответом.

| Аргументы | Назначение и использование |
| --- | --- |
| `expon`, `dim_num`, `n` | Показатели монома по координатам и размерность области. |
| `x`, `y`, `z`, `v`, `point_num` | Точки вычисления и их число либо вершины области. |
| `alpha`, `beta`, `r`, `r1`, `r2`, `theta1`, `theta2`, `h` | Параметры веса и геометрии; углы секторов — в радианах. |

- [`math\integrate\lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6260)

  **Форма вызова [`lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6260):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_geg_monomial_integral(input_alpha input_expon)
  ```

  **Реализация C:** [stroud_rule.c:1232 (c1_geg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1232)

  Источник: [lmx_stroud.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:6253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6253) · [stroud_rule.c:1264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d30265383ff5ca27).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6248)

  **Форма вызова [`lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6248):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_jac_monomial_integral(input_alpha input_beta input_expon)
  ```

  **Реализация C:** [stroud_rule.c:1313 (c1_jac_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1313)

  Источник: [lmx_stroud.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:6239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6239) · [stroud_rule.c:1339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1bdab8dbd676df1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5114)

  **Форма вызова [`lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5114):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_leg_monomial_integral(input_expon)
  ```

  **Реализация C:** [stroud_rule.c:1395 (c1_leg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1395)

  Источник: [lmx_stroud.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-24) · [Адаптер LMX: math.lm2:5109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5109) · [stroud_rule.c:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cf09a54c2f25b567).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4841)

  **Форма вызова [`lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4841):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_area_2d(input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:6615 (ellipse_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6615)

  Источник: [lmx_stroud.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4834) · [stroud_rule.c:6641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6641)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b6d5faaaa754c9b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6500)

  **Форма вызова [`lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6500):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ep1_glg_monomial_integral(input_expon input_alpha)
  ```

  **Реализация C:** [stroud_rule.c:11689 (ep1_glg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11689)

  Источник: [lmx_stroud.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:6493](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6493) · [stroud_rule.c:11722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_832770604fa2bd8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5119)

  **Форма вызова [`lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5119):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ep1_lag_monomial_integral(input_expon)
  ```

  **Реализация C:** [stroud_rule.c:11741 (ep1_lag_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11741)

  Источник: [lmx_stroud.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:5109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5109) · [stroud_rule.c:11771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_46d810aa43eb3a4b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4923)

  **Форма вызова [`lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4923):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_area_2d(input_r input_theta1 input_theta2)
  ```

  **Реализация C:** [stroud_rule.c:16977 (lens_half_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16977)

  Источник: [lmx_stroud.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:4894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4894) · [stroud_rule.c:17004](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17004)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_135a24308bbb4716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4974)

  **Форма вызова [`lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4974):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(input_r input_h)
  ```

  <a id="worked-capi_354fd849422721c6"></a>
  **Пример на LMX · `lmx_stroud_lens_half_h_area_2d`**

  Измерим отклонение результата `lmx_stroud_lens_half_h_area_2d` от опорного значения `reference`.

  ```lm2
  double: observed := math\integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(r h)
  double: difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация C:** [stroud_rule.c:17026 (lens_half_h_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17026)

  Источник: [lmx_stroud.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-171) · [Адаптер LMX: math.lm2:4955](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4955) · [stroud_rule.c:17059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_354fd849422721c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/math.lm2#L5015)

  **Форма вызова [`lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/math.lm2#L5015):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_w_area_2d(input_r input_w)
  ```

  **Реализация C:** [stroud_rule.c:17093 (lens_half_w_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17093)

  Источник: [lmx_stroud.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-172) · [Адаптер LMX: math.lm2:5008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5008) · [stroud_rule.c:17124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_176d780814271bbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/math.lm2#L7381)

  **Форма вызова [`lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/math.lm2#L7381):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_monomial_value(input_dim_num input_point_num input_x input_expon)
  ```

  **Реализация C:** [stroud_rule.c:17162 (monomial_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17162)

  Источник: [lmx_stroud.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-173) · [Адаптер LMX: math.lm2:7370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7370) · [stroud_rule.c:17194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17194)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9a3a7e6df36aa051).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5320)

  **Форма вызова [`lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5320):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_octahedron_unit_volume_nd(input_n)
  ```

  **Реализация C:** [stroud_rule.c:17324 (octahedron_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17324)

  Источник: [lmx_stroud.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:5305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5305) · [stroud_rule.c:17350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17350)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8c758c9e35d8c67a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L5062)

  **Форма вызова [`lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L5062):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_3d(input_x input_y input_z)
  ```

  **Реализация C:** [stroud_rule.c:17371 (parallelipiped_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17371)

  Источник: [lmx_stroud.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:5050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5050) · [stroud_rule.c:17393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17393)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3dffc84cf54a6eda).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6597)

  **Форма вызова [`lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6597):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_nd(input_n input_v)
  ```

  **Реализация C:** [stroud_rule.c:17416 (parallelipiped_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17416)

  Источник: [lmx_stroud.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:6590](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6590) · [stroud_rule.c:17438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_e1fc1a8b15d4f862).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="purpose-utilities"></a>
## Числовые вспомогательные операции

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `x`, `y`, `n` | Числовые массивы/векторы и их размер. |
| `i`, `j`, `i1`, `i2`, `k`, `in`, `iout` | Индексы, границы или номера переставляемых элементов. |
| `pivot`, `more` | Перестановка pivot и состояние продолжения перебора. |
| `func`, `center`, `r`, `theta1` | Callback функции и геометрические параметры её вычисления. |

- [`math\integrate\lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/math.lm2#L4847)

  **Форма вызова [`lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/math.lm2#L4847):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_circumference_2d(input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:6657 (ellipse_circumference_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6657)

  Источник: [lmx_stroud.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-95) · [Адаптер LMX: math.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4834) · [stroud_rule.c:6707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6707)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1d7a5a3499cf6da3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/math.lm2#L4853)

  **Форма вызова [`lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/math.lm2#L4853):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_eccentricity_2d(input_r1 input_r2)
  ```

  **Реализация C:** [stroud_rule.c:6754 (ellipse_eccentricity_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6754)

  Источник: [lmx_stroud.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-96) · [Адаптер LMX: math.lm2:4834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4834) · [stroud_rule.c:6780](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_98e3616312addd46).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/math.lm2#L5295)

  **Форма вызова [`lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/math.lm2#L5295):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_factorial(input_n)
  ```

  **Реализация C:** [stroud_rule.c:13505 (i4_factorial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13505)

  Источник: [lmx_stroud.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-157) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:13531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_55c7d37256505edc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L5301)

  **Форма вызова [`lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L5301):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_factorial2(input_n)
  ```

  **Реализация C:** [stroud_rule.c:13563 (i4_factorial2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13563)

  Источник: [lmx_stroud.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:5160](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5160) · [stroud_rule.c:13590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_686766daeca40dcd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_max`](../../docs/core_catalog/bindings/math.lm2#L5130)

  **Форма вызова [`lmx_stroud_i4_max`](../../docs/core_catalog/bindings/math.lm2#L5130):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_max(input_i1 input_i2)
  ```

  **Реализация C:** [stroud_rule.c:13619 (i4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13619)

  Источник: [lmx_stroud.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-159) · [Адаптер LMX: math.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5123) · [stroud_rule.c:13641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13641)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ec4b8edab8b710f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_min`](../../docs/core_catalog/bindings/math.lm2#L5136)

  **Форма вызова [`lmx_stroud_i4_min`](../../docs/core_catalog/bindings/math.lm2#L5136):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_min(input_i1 input_i2)
  ```

  **Реализация C:** [stroud_rule.c:13662 (i4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13662)

  Источник: [lmx_stroud.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-160) · [Адаптер LMX: math.lm2:5123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5123) · [stroud_rule.c:13684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6da25bda5604ac78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_power`](../../docs/core_catalog/bindings/math.lm2#L5156)

  **Форма вызова [`lmx_stroud_i4_power`](../../docs/core_catalog/bindings/math.lm2#L5156):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_power(input_i input_j)
  ```

  **Реализация C:** [stroud_rule.c:13705 (i4_power)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13705)

  Источник: [lmx_stroud.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:5149](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5149) · [stroud_rule.c:13727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_79b18c5f020905a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L7056)

  **Форма вызова [`lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L7056):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4vec_sum(input_n input_a)
  ```

  **Реализация C:** [stroud_rule.c:13785 (i4vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13785)

  Источник: [lmx_stroud.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:7049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7049) · [stroud_rule.c:13823](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_70de51bb5a33c4ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/math.lm2#L7066)

  **Форма вызова [`lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/math.lm2#L7066):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4vec_zero(input_n input_a)
  ```

  **Реализация C:** [stroud_rule.c:13843 (i4vec_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13843)

  Источник: [lmx_stroud.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:7060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7060) · [stroud_rule.c:13873](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dbf365fb3b64ed62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/math.lm2#L7438)

  **Форма вызова [`lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/math.lm2#L7438):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ksub_next2(input_n input_k input_a input_in input_iout)
  ```

  **Реализация C:** [stroud_rule.c:13886 (ksub_next2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13886)

  Источник: [lmx_stroud.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-164) · [Адаптер LMX: math.lm2:7425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7425) · [stroud_rule.c:13938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_98eb53ce6a889d55).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/math.lm2#L7723)

  **Форма вызова [`lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/math.lm2#L7723):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_2d(input_func input_center input_r input_theta1 input_theta2 input_order)
  ```

  **Реализация C:** [stroud_rule.c:16796 (lens_half_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16796)

  Источник: [lmx_stroud.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-168) · [Адаптер LMX: math.lm2:7705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7705) · [stroud_rule.c:16848](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16848)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_688a31987eff7ef5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6308)

  **Форма вызова [`lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6308):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_octahedron_unit_nd(input_func input_n)
  ```

  **Реализация C:** [stroud_rule.c:17234 (octahedron_unit_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17234)

  Источник: [lmx_stroud.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:6287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6287) · [stroud_rule.c:17272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2fac9c4d461dade6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/math.lm2#L6477)

  **Форма вызова [`lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/math.lm2#L6477):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmdpt(input_func input_n input_nsub)
  ```

  **Реализация C:** [stroud_rule.c:19594 (qmdpt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19594)

  Источник: [lmx_stroud.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:6468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6468) · [stroud_rule.c:19628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19628)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_91fbaec1439513f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/math.lm2#L5024)

  **Форма вызова [`lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/math.lm2#L5024):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_asin(input_s)
  ```

  **Реализация C:** [stroud_rule.c:19991 (r8_asin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19991)

  Источник: [lmx_stroud.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-204) · [Адаптер LMX: math.lm2:5019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5019) · [stroud_rule.c:20022](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_06d730f60840ade4).

  **По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/math.lm2#L5352)

  **Форма вызова [`lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/math.lm2#L5352):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_choose(input_n input_k)
  ```

  **Реализация C:** [stroud_rule.c:20040 (r8_choose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20040)

  Источник: [lmx_stroud.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:5345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5345) · [stroud_rule.c:20079](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dafb17e3da67d36c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/math.lm2#L5326)

  **Форма вызова [`lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/math.lm2#L5326):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_factorial(input_n)
  ```

  **Реализация C:** [stroud_rule.c:20117 (r8_factorial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20117)

  Источник: [lmx_stroud.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:5305](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5305) · [stroud_rule.c:20143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_878fdb997abdcda7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/math.lm2#L4796)

  **Форма вызова [`lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/math.lm2#L4796):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_hyper_2f1(input_a input_b input_c input_x)
  ```

  **Реализация C:** [stroud_rule.c:20165 (r8_hyper_2f1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20165)

  Источник: [lmx_stroud.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-207) · [Адаптер LMX: math.lm2:4781](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-4781) · [stroud_rule.c:20213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_df817a91b497b93a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/math.lm2#L5145)

  **Форма вызова [`lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/math.lm2#L5145):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_mop(input_i)
  ```

  **Реализация C:** [stroud_rule.c:20622 (r8_mop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20622)

  Источник: [lmx_stroud.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:5140](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5140) · [stroud_rule.c:20648](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a8f58ed01db375c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/math.lm2#L5033)

  **Форма вызова [`lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/math.lm2#L5033):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_psi(input_xx)
  ```

  <a id="worked-capi_594e080715f4c13e"></a>
  **Пример на LMX · `lmx_stroud_r8_psi`**

  Вычислим постоянную Эйлера с помощью дигамма-функции. В точке 1 её значение равно этой постоянной с обратным знаком.

  ```lm2
  double: x := 1.0
  double: gamma := 0.0 - math\integrate\stroud_rule\lmx_stroud_r8_psi(x)
  ```

  Получим приблизительно 0,577216.

  **Реализация C:** [stroud_rule.c:20670 (r8_psi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20670)

  Источник: [lmx_stroud.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-209) · [Адаптер LMX: math.lm2:5028](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-5028) · [stroud_rule.c:20716](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_594e080715f4c13e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/math.lm2#L8202)

  **Форма вызова [`lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/math.lm2#L8202):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_swap(input_x input_y)
  ```

  **Реализация C:** [stroud_rule.c:20913 (r8_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20913)

  Источник: [lmx_stroud.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:8196](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8196) · [stroud_rule.c:20935](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20935)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe1904e4d45e6e4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/math.lm2#L8214)

  **Форма вызова [`lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/math.lm2#L8214):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_swap3(input_x input_y input_z)
  ```

  **Реализация C:** [stroud_rule.c:20952 (r8_swap3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20952)

  Источник: [lmx_stroud.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-211) · [Адаптер LMX: math.lm2:8206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8206) · [stroud_rule.c:20984](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20984)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b372d6b809fb2caf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L8224)

  **Форма вызова [`lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L8224):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_uniform_01(input_seed)
  ```

  **Реализация C:** [stroud_rule.c:21002 (r8_uniform_01)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21002)

  Источник: [lmx_stroud.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:8219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8219) · [stroud_rule.c:21047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_113be0e0bd81cd96).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/math.lm2#L6717)

  **Форма вызова [`lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/math.lm2#L6717):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8ge_det(input_n input_a_lu input_pivot)
  ```

  **Реализация C:** [stroud_rule.c:21075 (r8ge_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21075)

  Источник: [lmx_stroud.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-213) · [Адаптер LMX: math.lm2:6708](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6708) · [stroud_rule.c:21113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_78311f7283ee1eaa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/math.lm2#L6730)

  **Форма вызова [`lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/math.lm2#L6730):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8ge_fa(input_n input_a input_pivot)
  ```

  **Реализация C:** [stroud_rule.c:21140 (r8ge_fa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21140)

  Источник: [lmx_stroud.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:6721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6721) · [stroud_rule.c:21183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21183)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3654498da42fab71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L6617)

  **Форма вызова [`lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L6617):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_dot_product(input_n input_a1 input_a2)
  ```

  **Реализация C:** [stroud_rule.c:21282 (r8vec_dot_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21282)

  Источник: [lmx_stroud.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:6608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6608) · [stroud_rule.c:21310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_291939d55f6b2d0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/math.lm2#L6860)

  **Форма вызова [`lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/math.lm2#L6860):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_even_select(input_n input_xlo input_xhi input_ival)
  ```

  **Реализация C:** [stroud_rule.c:21329 (r8vec_even_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21329)

  Источник: [lmx_stroud.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-216) · [Адаптер LMX: math.lm2:6848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6848) · [stroud_rule.c:21359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21359)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a83af54682d689ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/math.lm2#L6576)

  **Форма вызова [`lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/math.lm2#L6576):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_mirror_next(input_n input_a)
  ```

  **Реализация C:** [stroud_rule.c:21387 (r8vec_mirror_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21387)

  Источник: [lmx_stroud.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:6569](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6569) · [stroud_rule.c:21465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7385b5e6bc48357d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L6743)

  **Форма вызова [`lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L6743):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_print(input_n input_a input_title)
  ```

  **Реализация C:** [stroud_rule.c:21517 (r8vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21517)

  Источник: [lmx_stroud.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:6735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6735) · [stroud_rule.c:21545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21545)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_03e5a330d4dbcb28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6586)

  **Форма вызова [`lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6586):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_zero(input_n input_a)
  ```

  **Реализация C:** [stroud_rule.c:21564 (r8vec_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21564)

  Источник: [lmx_stroud.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:6580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-6580) · [stroud_rule.c:21594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe3874572f45b73b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/math.lm2#L8191)

  **Форма вызова [`lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/math.lm2#L8191):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_s_len_trim(input_s)
  ```

  **Реализация C:** [stroud_rule.c:21899 (s_len_trim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21899)

  Источник: [lmx_stroud.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:8186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8186) · [stroud_rule.c:21925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21925)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2db24fdd5bc2ff0a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/math.lm2#L7124)

  **Форма вызова [`lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/math.lm2#L7124):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_subset_gray_next(input_n input_a input_more input_ncard input_iadd)
  ```

  **Реализация C:** [stroud_rule.c:26724 (subset_gray_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26724)

  Источник: [lmx_stroud.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-279) · [Адаптер LMX: math.lm2:7109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7109) · [stroud_rule.c:26791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26791)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_db077263fe2bcc74).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/math.lm2#L7420)

  **Форма вызова [`lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/math.lm2#L7420):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_vec_lex_next(input_dim_num input_base input_a input_more)
  ```

  **Реализация C:** [stroud_rule.c:31383 (vec_lex_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31383)

  Источник: [lmx_stroud.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Finclude%2Flmx_stroud.h&lang=ru#line-337) · [Адаптер LMX: math.lm2:7409](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-7409) · [stroud_rule.c:31438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c132bc5496d5f0bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

[Все группы операторов](../operators.ru.md)
