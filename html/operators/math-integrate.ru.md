# Численное интегрирование

Численное интегрирование — библиотеки CQUADPACK, Sparse Grid HW и Stroud Rule.

[Все группы операторов](../operators.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\integrate`.

Сначала выберите область интегрирования и вес, затем правило квадратуры или адаптивный алгоритм. Узлы и веса задают взвешенную сумму значений функции; адаптивный метод дополнительно уточняет разбиение по оценке ошибки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| CQUADPACK | [Справка](../../docs/core_catalog/bindings/base_cquadpack.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L2974) | Численное интегрирование с адаптивным разбиением интервала и весовыми функциями. |
| Sparse Grid HW | [Справка](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L3920) | Правила Кленшоу — Кёртиса и другие разреженные сетки для многомерного интегрирования. |
| Stroud Rule | [Справка](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L4765) | Многомерное численное интегрирование и вычисление объёмов областей. |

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

- [`math\integrate\lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6948)

  **Форма вызова [`lmx_stroud_cn_geg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6948):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1(input_n input_alpha input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:3543 (cn_geg_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3543)

  Источник: [lmx_stroud.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L52) · [stroud_rule.c:3579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3579)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_e69f21b031d76d1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6497)

  **Форма вызова [`lmx_stroud_cn_geg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6497):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_00_1_size(input_n input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:3620 (cn_geg_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3620)

  Источник: [lmx_stroud.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L53) · [stroud_rule.c:3656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_14b5bd5cc7148e3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6957)

  **Форма вызова [`lmx_stroud_cn_geg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6957):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1(input_n input_alpha input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:3680 (cn_geg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3680)

  Источник: [lmx_stroud.h:54](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L54) · [stroud_rule.c:3716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_792c48473feaf000).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6503)

  **Форма вызова [`lmx_stroud_cn_geg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6503):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_01_1_size(input_n input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:3767 (cn_geg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3767)

  Источник: [lmx_stroud.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L55) · [stroud_rule.c:3803](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3803)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f26c435625cf9050).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6966)

  **Форма вызова [`lmx_stroud_cn_geg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6966):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu(input_n input_alpha input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:3827 (cn_geg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3827)

  Источник: [lmx_stroud.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L56) · [stroud_rule.c:3872](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3872)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_71c7da98339021d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6509)

  **Форма вызова [`lmx_stroud_cn_geg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6509):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_02_xiu_size(input_n input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:3948 (cn_geg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3948)

  Источник: [lmx_stroud.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L57) · [stroud_rule.c:3993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6098b458c3e91061).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6975)

  **Форма вызова [`lmx_stroud_cn_geg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L6975):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu(input_n input_alpha input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4017 (cn_geg_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4017)

  Источник: [lmx_stroud.h:58](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L58) · [stroud_rule.c:4062](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4062)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f96b3e082d5727d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6515)

  **Форма вызова [`lmx_stroud_cn_geg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6515):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_03_xiu_size(input_n input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4127 (cn_geg_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4127)

  Источник: [lmx_stroud.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L59) · [stroud_rule.c:4172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4172)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_61c8765f2641491f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6918)

  **Форма вызова [`lmx_stroud_cn_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6918):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_geg_monomial_integral(input_n input_alpha input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4196 (cn_geg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4196)

  Источник: [lmx_stroud.h:60](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L60) · [stroud_rule.c:4231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4231)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ea9c2af2fcfcb492).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/math.lm2#L6882)

  **Форма вызова [`lmx_stroud_cn_jac_00_1`](../../docs/core_catalog/bindings/math.lm2#L6882):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1(input_n input_alpha input_beta input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4264 (cn_jac_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4264)

  Источник: [lmx_stroud.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L61) · [stroud_rule.c:4301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f3b9239df41014be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6764)

  **Форма вызова [`lmx_stroud_cn_jac_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6764):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_00_1_size(input_n input_alpha input_beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4350 (cn_jac_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4350)

  Источник: [lmx_stroud.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L63) · [stroud_rule.c:4386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_058f59116bd7ae10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/math.lm2#L6893)

  **Форма вызова [`lmx_stroud_cn_jac_01_1`](../../docs/core_catalog/bindings/math.lm2#L6893):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1(input_n input_alpha input_beta input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4418 (cn_jac_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4418)

  Источник: [lmx_stroud.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L64) · [stroud_rule.c:4455](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4455)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a1e6f8e1b55e5e1c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6772)

  **Форма вызова [`lmx_stroud_cn_jac_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6772):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_01_1_size(input_n input_alpha input_beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4514 (cn_jac_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4514)

  Источник: [lmx_stroud.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L66) · [stroud_rule.c:4550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0440c5b309b2d4ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6904)

  **Форма вызова [`lmx_stroud_cn_jac_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L6904):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu(input_n input_alpha input_beta input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4582 (cn_jac_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4582)

  Источник: [lmx_stroud.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L69) · [stroud_rule.c:4628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4628)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_e68e2b611bd16758).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6780)

  **Форма вызова [`lmx_stroud_cn_jac_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6780):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_02_xiu_size(input_n input_alpha input_beta)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4713 (cn_jac_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4713)

  Источник: [lmx_stroud.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L71) · [stroud_rule.c:4758](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4758)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_89f2f4dee6a03815).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6862)

  **Форма вызова [`lmx_stroud_cn_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6862):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_jac_monomial_integral(input_n input_alpha input_beta input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4790 (cn_jac_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4790)

  Источник: [lmx_stroud.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L67) · [stroud_rule.c:4820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4820)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_49f70a3a7bfc106c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/math.lm2#L7123)

  **Форма вызова [`lmx_stroud_cn_leg_01_1`](../../docs/core_catalog/bindings/math.lm2#L7123):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4846 (cn_leg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4846)

  Источник: [lmx_stroud.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L72) · [stroud_rule.c:4878](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4878)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b776effc8a3c2eeb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5152)

  **Форма вызова [`lmx_stroud_cn_leg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5152):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_01_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4910 (cn_leg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4910)

  Источник: [lmx_stroud.h:73](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L73) · [stroud_rule.c:4942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4942)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6bb91a01010280b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7131)

  **Форма вызова [`lmx_stroud_cn_leg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7131):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:4957 (cn_leg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-4957)

  Источник: [lmx_stroud.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L74) · [stroud_rule.c:4998](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L4998)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cbe61848e0d74b3f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5157)

  **Форма вызова [`lmx_stroud_cn_leg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5157):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_02_xiu_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5066 (cn_leg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5066)

  Источник: [lmx_stroud.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L75) · [stroud_rule.c:5107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d4362c8c29e61711).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/math.lm2#L7139)

  **Форма вызова [`lmx_stroud_cn_leg_03_1`](../../docs/core_catalog/bindings/math.lm2#L7139):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5122 (cn_leg_03_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5122)

  Источник: [lmx_stroud.h:76](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L76) · [stroud_rule.c:5167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0d2b38adde2fa606).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5162)

  **Форма вызова [`lmx_stroud_cn_leg_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5162):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5227 (cn_leg_03_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5227)

  Источник: [lmx_stroud.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L77) · [stroud_rule.c:5269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9ab55009c97ace03).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7147)

  **Форма вызова [`lmx_stroud_cn_leg_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7147):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5284 (cn_leg_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5284)

  Источник: [lmx_stroud.h:78](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L78) · [stroud_rule.c:5325](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5325)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1cad0adb909f1205).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5167)

  **Форма вызова [`lmx_stroud_cn_leg_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5167):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_03_xiu_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5383 (cn_leg_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5383)

  Источник: [lmx_stroud.h:79](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L79) · [stroud_rule.c:5424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5424)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f91b7a26995db3a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/math.lm2#L7439)

  **Форма вызова [`lmx_stroud_cn_leg_05_1`](../../docs/core_catalog/bindings/math.lm2#L7439):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1(input_n input_option input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5439 (cn_leg_05_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5439)

  Источник: [lmx_stroud.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L80) · [stroud_rule.c:5481](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5481)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b9557d07e5b3d1a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5172)

  **Форма вызова [`lmx_stroud_cn_leg_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5172):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5662 (cn_leg_05_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5662)

  Источник: [lmx_stroud.h:81](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L81) · [stroud_rule.c:5704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_773ea8b4868cba1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/math.lm2#L7155)

  **Форма вызова [`lmx_stroud_cn_leg_05_2`](../../docs/core_catalog/bindings/math.lm2#L7155):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5719 (cn_leg_05_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5719)

  Источник: [lmx_stroud.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L82) · [stroud_rule.c:5761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5761)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9ef9a454ae21c815).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5177)

  **Форма вызова [`lmx_stroud_cn_leg_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5177):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_05_2_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5875 (cn_leg_05_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5875)

  Источник: [lmx_stroud.h:83](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L83) · [stroud_rule.c:5917](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5917)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4ba8b64fe66829fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7025)

  **Форма вызова [`lmx_stroud_cn_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7025):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cn_leg_monomial_integral(input_n input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5932 (cn_leg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5932)

  Источник: [lmx_stroud.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L84) · [stroud_rule.c:5964](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L5964)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_47f8576b21f5750a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/math.lm2#L7163)

  **Форма вызова [`lmx_stroud_en_r2_01_1`](../../docs/core_catalog/bindings/math.lm2#L7163):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_01_1(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6856 (en_r2_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6856)

  Источник: [lmx_stroud.h:99](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L99) · [stroud_rule.c:6896](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6896)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_17888aa5a879320f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5182)

  **Форма вызова [`lmx_stroud_en_r2_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5182):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_01_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6925 (en_r2_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6925)

  Источник: [lmx_stroud.h:98](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L98) · [stroud_rule.c:6959](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6959)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_69e6e1d6ee7836de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7171)

  **Форма вызова [`lmx_stroud_en_r2_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7171):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6974 (en_r2_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6974)

  Источник: [lmx_stroud.h:101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L101) · [stroud_rule.c:7015](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7015)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c567f3e65d243d98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5187)

  **Форма вызова [`lmx_stroud_en_r2_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5187):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_02_xiu_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7081 (en_r2_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7081)

  Источник: [lmx_stroud.h:100](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L100) · [stroud_rule.c:7114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7114)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_66643105b2f99693).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/math.lm2#L7179)

  **Форма вызова [`lmx_stroud_en_r2_03_1`](../../docs/core_catalog/bindings/math.lm2#L7179):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_1(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7129 (en_r2_03_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7129)

  Источник: [lmx_stroud.h:103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L103) · [stroud_rule.c:7169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_98a32c2f5121d91a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5192)

  **Форма вызова [`lmx_stroud_en_r2_03_1_size`](../../docs/core_catalog/bindings/math.lm2#L5192):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7212 (en_r2_03_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7212)

  Источник: [lmx_stroud.h:102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L102) · [stroud_rule.c:7246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c64c3f7c9569ad5d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/math.lm2#L7187)

  **Форма вызова [`lmx_stroud_en_r2_03_2`](../../docs/core_catalog/bindings/math.lm2#L7187):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_2(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7261 (en_r2_03_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7261)

  Источник: [lmx_stroud.h:105](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L105) · [stroud_rule.c:7301](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7301)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_52647cba0eabab94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/math.lm2#L5197)

  **Форма вызова [`lmx_stroud_en_r2_03_2_size`](../../docs/core_catalog/bindings/math.lm2#L5197):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_2_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7367 (en_r2_03_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7367)

  Источник: [lmx_stroud.h:104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L104) · [stroud_rule.c:7401](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3624c52ef1c6345f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7195)

  **Форма вызова [`lmx_stroud_en_r2_03_xiu`](../../docs/core_catalog/bindings/math.lm2#L7195):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7416 (en_r2_03_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7416)

  Источник: [lmx_stroud.h:106](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L106) · [stroud_rule.c:7457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7457)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f6f5e2bc311479f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5202)

  **Форма вызова [`lmx_stroud_en_r2_03_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5202):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_03_xiu_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7507 (en_r2_03_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7507)

  Источник: [lmx_stroud.h:107](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L107) · [stroud_rule.c:7548](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7548)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_63f3037f3b547b7c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/math.lm2#L7448)

  **Форма вызова [`lmx_stroud_en_r2_05_1`](../../docs/core_catalog/bindings/math.lm2#L7448):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_1(input_n input_option input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7563 (en_r2_05_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7563)

  Источник: [lmx_stroud.h:109](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L109) · [stroud_rule.c:7614](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7614)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8ccec4fb63a43774).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5207)

  **Форма вызова [`lmx_stroud_en_r2_05_1_size`](../../docs/core_catalog/bindings/math.lm2#L5207):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7842 (en_r2_05_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7842)

  Источник: [lmx_stroud.h:108](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L108) · [stroud_rule.c:7876](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7876)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_638308d5b8f5843a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/math.lm2#L7203)

  **Форма вызова [`lmx_stroud_en_r2_05_2`](../../docs/core_catalog/bindings/math.lm2#L7203):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_2(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:7891 (en_r2_05_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-7891)

  Источник: [lmx_stroud.h:111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L111) · [stroud_rule.c:7931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L7931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_148bc8672ed345c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5212)

  **Форма вызова [`lmx_stroud_en_r2_05_2_size`](../../docs/core_catalog/bindings/math.lm2#L5212):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_2_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8012 (en_r2_05_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8012)

  Источник: [lmx_stroud.h:110](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L110) · [stroud_rule.c:8046](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8046)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8c8d0718769b0286).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/math.lm2#L7211)

  **Форма вызова [`lmx_stroud_en_r2_05_3`](../../docs/core_catalog/bindings/math.lm2#L7211):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_3(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8061 (en_r2_05_3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8061)

  Источник: [lmx_stroud.h:113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L113) · [stroud_rule.c:8103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_24535b1adbda406e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/math.lm2#L5217)

  **Форма вызова [`lmx_stroud_en_r2_05_3_size`](../../docs/core_catalog/bindings/math.lm2#L5217):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_3_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8194 (en_r2_05_3_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8194)

  Источник: [lmx_stroud.h:112](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L112) · [stroud_rule.c:8228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8228)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7af75b64601b26aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/math.lm2#L7219)

  **Форма вызова [`lmx_stroud_en_r2_05_4`](../../docs/core_catalog/bindings/math.lm2#L7219):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_4(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8243 (en_r2_05_4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8243)

  Источник: [lmx_stroud.h:115](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L115) · [stroud_rule.c:8283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8afeefe2beb54ab2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/math.lm2#L5222)

  **Форма вызова [`lmx_stroud_en_r2_05_4_size`](../../docs/core_catalog/bindings/math.lm2#L5222):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_4_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8364 (en_r2_05_4_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8364)

  Источник: [lmx_stroud.h:114](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L114) · [stroud_rule.c:8398](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8398)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9c9b47f9bce50b38).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/math.lm2#L7227)

  **Форма вызова [`lmx_stroud_en_r2_05_5`](../../docs/core_catalog/bindings/math.lm2#L7227):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_5(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8413 (en_r2_05_5)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8413)

  Источник: [lmx_stroud.h:117](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L117) · [stroud_rule.c:8456](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8456)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6d92c734d6d36a58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/math.lm2#L5227)

  **Форма вызова [`lmx_stroud_en_r2_05_5_size`](../../docs/core_catalog/bindings/math.lm2#L5227):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_5_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8561 (en_r2_05_5_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8561)

  Источник: [lmx_stroud.h:116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L116) · [stroud_rule.c:8595](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8595)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_711539856ebe7055).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/math.lm2#L7235)

  **Форма вызова [`lmx_stroud_en_r2_05_6`](../../docs/core_catalog/bindings/math.lm2#L7235):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_6(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8610 (en_r2_05_6)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8610)

  Источник: [lmx_stroud.h:119](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L119) · [stroud_rule.c:8652](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8652)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4771dc46dacec44a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/math.lm2#L5232)

  **Форма вызова [`lmx_stroud_en_r2_05_6_size`](../../docs/core_catalog/bindings/math.lm2#L5232):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_05_6_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8778 (en_r2_05_6_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8778)

  Источник: [lmx_stroud.h:118](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L118) · [stroud_rule.c:8812](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8812)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_5e6799fe509d509b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/math.lm2#L7457)

  **Форма вызова [`lmx_stroud_en_r2_07_1`](../../docs/core_catalog/bindings/math.lm2#L7457):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_1(input_n input_option input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:8827 (en_r2_07_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-8827)

  Источник: [lmx_stroud.h:121](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L121) · [stroud_rule.c:8873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L8873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_906238075cd2e91c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/math.lm2#L5237)

  **Форма вызова [`lmx_stroud_en_r2_07_1_size`](../../docs/core_catalog/bindings/math.lm2#L5237):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:9044 (en_r2_07_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9044)

  Источник: [lmx_stroud.h:120](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L120) · [stroud_rule.c:9078](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9078)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f44cedbb0e53b6aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/math.lm2#L7243)

  **Форма вызова [`lmx_stroud_en_r2_07_2`](../../docs/core_catalog/bindings/math.lm2#L7243):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_2(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:9093 (en_r2_07_2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9093)

  Источник: [lmx_stroud.h:123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L123) · [stroud_rule.c:9144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9144)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cc261d05297fb562).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/math.lm2#L5242)

  **Форма вызова [`lmx_stroud_en_r2_07_2_size`](../../docs/core_catalog/bindings/math.lm2#L5242):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_2_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:9320 (en_r2_07_2_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9320)

  Источник: [lmx_stroud.h:122](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L122) · [stroud_rule.c:9354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8ce2d02c52774653).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/math.lm2#L7466)

  **Форма вызова [`lmx_stroud_en_r2_07_3`](../../docs/core_catalog/bindings/math.lm2#L7466):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_3(input_n input_option input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:9369 (en_r2_07_3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9369)

  Источник: [lmx_stroud.h:125](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L125) · [stroud_rule.c:9430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c3ed75496d716a88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/math.lm2#L5247)

  **Форма вызова [`lmx_stroud_en_r2_07_3_size`](../../docs/core_catalog/bindings/math.lm2#L5247):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_07_3_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:9700 (en_r2_07_3_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9700)

  Источник: [lmx_stroud.h:124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L124) · [stroud_rule.c:9734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4a28ab7452a942d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/math.lm2#L7475)

  **Форма вызова [`lmx_stroud_en_r2_09_1`](../../docs/core_catalog/bindings/math.lm2#L7475):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_09_1(input_n input_option input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:9749 (en_r2_09_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-9749)

  Источник: [lmx_stroud.h:127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L127) · [stroud_rule.c:9802](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L9802)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_81b97906a7509ec2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/math.lm2#L5252)

  **Форма вызова [`lmx_stroud_en_r2_09_1_size`](../../docs/core_catalog/bindings/math.lm2#L5252):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_09_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:10290 (en_r2_09_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-10290)

  Источник: [lmx_stroud.h:126](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L126) · [stroud_rule.c:10324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10324)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7af94166149cd83d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/math.lm2#L7484)

  **Форма вызова [`lmx_stroud_en_r2_11_1`](../../docs/core_catalog/bindings/math.lm2#L7484):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_11_1(input_n input_option input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:10343 (en_r2_11_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-10343)

  Источник: [lmx_stroud.h:129](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L129) · [stroud_rule.c:10397](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L10397)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c6701baf8424a524).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/math.lm2#L5257)

  **Форма вызова [`lmx_stroud_en_r2_11_1_size`](../../docs/core_catalog/bindings/math.lm2#L5257):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_11_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:11547 (en_r2_11_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11547)

  Источник: [lmx_stroud.h:128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L128) · [stroud_rule.c:11582](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11582)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_47247b31203b552f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7014)

  **Форма вызова [`lmx_stroud_en_r2_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7014):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_en_r2_monomial_integral(input_n input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:11602 (en_r2_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11602)

  Источник: [lmx_stroud.h:130](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L130) · [stroud_rule.c:11647](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11647)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a23250b88bb97457).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6984)

  **Форма вызова [`lmx_stroud_epn_glg_00_1`](../../docs/core_catalog/bindings/math.lm2#L6984):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1(input_n input_alpha input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:11787 (epn_glg_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11787)

  Источник: [lmx_stroud.h:133](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L133) · [stroud_rule.c:11822](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11822)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d687654142b67731).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6521)

  **Форма вызова [`lmx_stroud_epn_glg_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L6521):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_00_1_size(input_n input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:11868 (epn_glg_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11868)

  Источник: [lmx_stroud.h:134](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L134) · [stroud_rule.c:11903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11903)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_04676ed7c50d81b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6993)

  **Форма вызова [`lmx_stroud_epn_glg_01_1`](../../docs/core_catalog/bindings/math.lm2#L6993):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1(input_n input_alpha input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:11927 (epn_glg_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11927)

  Источник: [lmx_stroud.h:135](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L135) · [stroud_rule.c:11962](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11962)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c2c387d25b1e8a37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6527)

  **Форма вызова [`lmx_stroud_epn_glg_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L6527):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_01_1_size(input_n input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12013 (epn_glg_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12013)

  Источник: [lmx_stroud.h:136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L136) · [stroud_rule.c:12048](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12048)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d491621c48e71016).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7002)

  **Форма вызова [`lmx_stroud_epn_glg_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7002):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu(input_n input_alpha input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12072 (epn_glg_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12072)

  Источник: [lmx_stroud.h:137](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L137) · [stroud_rule.c:12116](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12116)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9ac5c1040a023ff1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6533)

  **Форма вызова [`lmx_stroud_epn_glg_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L6533):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_02_xiu_size(input_n input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12193 (epn_glg_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12193)

  Источник: [lmx_stroud.h:138](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L138) · [stroud_rule.c:12237](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12237)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6179eacb9bf67af0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7077)

  **Форма вызова [`lmx_stroud_epn_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7077):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_glg_monomial_integral(input_n input_expon input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12261 (epn_glg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12261)

  Источник: [lmx_stroud.h:139](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L139) · [stroud_rule.c:12297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12297)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4833be718d34293e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/math.lm2#L7251)

  **Форма вызова [`lmx_stroud_epn_lag_00_1`](../../docs/core_catalog/bindings/math.lm2#L7251):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12320 (epn_lag_00_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12320)

  Источник: [lmx_stroud.h:140](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L140) · [stroud_rule.c:12353](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12353)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_50fda1e14f50a70f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L5262)

  **Форма вызова [`lmx_stroud_epn_lag_00_1_size`](../../docs/core_catalog/bindings/math.lm2#L5262):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_00_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12390 (epn_lag_00_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12390)

  Источник: [lmx_stroud.h:141](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L141) · [stroud_rule.c:12423](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12423)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0ae0895581218962).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/math.lm2#L7259)

  **Форма вызова [`lmx_stroud_epn_lag_01_1`](../../docs/core_catalog/bindings/math.lm2#L7259):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12438 (epn_lag_01_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12438)

  Источник: [lmx_stroud.h:142](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L142) · [stroud_rule.c:12471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c09ff87ac4bdb54f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5267)

  **Форма вызова [`lmx_stroud_epn_lag_01_1_size`](../../docs/core_catalog/bindings/math.lm2#L5267):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_01_1_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12513 (epn_lag_01_1_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12513)

  Источник: [lmx_stroud.h:143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L143) · [stroud_rule.c:12546](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12546)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9e7c38d44f7e35a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7267)

  **Форма вызова [`lmx_stroud_epn_lag_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7267):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu(input_n input_o input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12561 (epn_lag_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12561)

  Источник: [lmx_stroud.h:144](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L144) · [stroud_rule.c:12603](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12603)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6fe157419b928b12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5272)

  **Форма вызова [`lmx_stroud_epn_lag_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5272):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_02_xiu_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12670 (epn_lag_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12670)

  Источник: [lmx_stroud.h:145](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L145) · [stroud_rule.c:12712](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12712)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_78bc9c4a16e01b94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7031)

  **Форма вызова [`lmx_stroud_epn_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L7031):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_epn_lag_monomial_integral(input_n input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12727 (epn_lag_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12727)

  Источник: [lmx_stroud.h:146](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L146) · [stroud_rule.c:12761](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12761)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dd81d3b068254bfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7388)

  **Форма вызова [`lmx_stroud_gw_02_xiu`](../../docs/core_catalog/bindings/math.lm2#L7388):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_gw_02_xiu(input_n input_o input_gamma0 input_delta0 input_c1 input_volume_1d input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12783 (gw_02_xiu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12783)

  Источник: [lmx_stroud.h:147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L147) · [stroud_rule.c:12942](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L12942)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0e8382774b43c3a0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5277)

  **Форма вызова [`lmx_stroud_gw_02_xiu_size`](../../docs/core_catalog/bindings/math.lm2#L5277):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_gw_02_xiu_size(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:12999 (gw_02_xiu_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-12999)

  Источник: [lmx_stroud.h:149](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L149) · [stroud_rule.c:13032](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13032)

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

- [`math\integrate\lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4802)

  **Форма вызова [`lmx_stroud_hexagon_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4802):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_area_2d(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13047 (hexagon_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13047)

  Источник: [lmx_stroud.h:150](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L150) · [stroud_rule.c:13075](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13075)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c76c47c23ddadf36).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/math.lm2#L7683)

  **Форма вызова [`lmx_stroud_hexagon_sum`](../../docs/core_catalog/bindings/math.lm2#L7683):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13090 (hexagon_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13090)

  Источник: [lmx_stroud.h:151](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L151) · [stroud_rule.c:13136](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13136)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1a913caf6954ba3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8142)

  **Форма вызова [`lmx_stroud_hexagon_unit_area_2d`](../../docs/core_catalog/bindings/math.lm2#L8142):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_area_2d()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [stroud_rule.c:13173 (hexagon_unit_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13173)

  Источник: [lmx_stroud.h:153](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L153)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cff0bee98231bf5e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7320)

  **Форма вызова [`lmx_stroud_hexagon_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7320):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13220 (hexagon_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13220)

  Источник: [lmx_stroud.h:154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L154) · [stroud_rule.c:13277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_91a9f7639092519d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5377)

  **Форма вызова [`lmx_stroud_hexagon_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5377):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_hexagon_unit_size(input_rule)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13407 (hexagon_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13407)

  Источник: [lmx_stroud.h:156](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L156) · [stroud_rule.c:13457](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13457)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_efe95e54e83b627b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/math.lm2#L6618)

  **Форма вызова [`lmx_stroud_polygon_1_2d`](../../docs/core_catalog/bindings/math.lm2#L6618):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_1_2d(input_n input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17491 (polygon_1_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17491)

  Источник: [lmx_stroud.h:178](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L178) · [stroud_rule.c:17535](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17535)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_231bbb7d10dc87a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/math.lm2#L6627)

  **Форма вызова [`lmx_stroud_polygon_x_2d`](../../docs/core_catalog/bindings/math.lm2#L6627):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_x_2d(input_n input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17577 (polygon_x_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17577)

  Источник: [lmx_stroud.h:179](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L179) · [stroud_rule.c:17617](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17617)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_41634e90b2cc5f99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/math.lm2#L6636)

  **Форма вызова [`lmx_stroud_polygon_xx_2d`](../../docs/core_catalog/bindings/math.lm2#L6636):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_xx_2d(input_n input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17663 (polygon_xx_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17663)

  Источник: [lmx_stroud.h:180](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L180) · [stroud_rule.c:17704](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17704)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a86e0cfa2f39a577).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/math.lm2#L6645)

  **Форма вызова [`lmx_stroud_polygon_xy_2d`](../../docs/core_catalog/bindings/math.lm2#L6645):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_xy_2d(input_n input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17753 (polygon_xy_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17753)

  Источник: [lmx_stroud.h:181](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L181) · [stroud_rule.c:17795](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17795)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1b8c9cb3a4110e5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/math.lm2#L6654)

  **Форма вызова [`lmx_stroud_polygon_y_2d`](../../docs/core_catalog/bindings/math.lm2#L6654):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_y_2d(input_n input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17845 (polygon_y_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17845)

  Источник: [lmx_stroud.h:182](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L182) · [stroud_rule.c:17885](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17885)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_28164b187a8b5a70).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/math.lm2#L6663)

  **Форма вызова [`lmx_stroud_polygon_yy_2d`](../../docs/core_catalog/bindings/math.lm2#L6663):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_polygon_yy_2d(input_n input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17933 (polygon_yy_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17933)

  Источник: [lmx_stroud.h:183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L183) · [stroud_rule.c:17974](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17974)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_560f1d80c8ae6ecc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/math.lm2#L5083)

  **Форма вызова [`lmx_stroud_pyramid_unit_monomial_3d`](../../docs/core_catalog/bindings/math.lm2#L5083):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_monomial_3d(input_alpha input_beta input_gamma)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:19426 (pyramid_unit_monomial_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19426)

  Источник: [lmx_stroud.h:194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L194) · [stroud_rule.c:19467](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19467)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2862f92b6a919883).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/math.lm2#L5619)

  **Форма вызова [`lmx_stroud_pyramid_unit_o01_3d`](../../docs/core_catalog/bindings/math.lm2#L5619):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o01_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18026 (pyramid_unit_o01_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18026)

  Источник: [lmx_stroud.h:184](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L184) · [stroud_rule.c:18071](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18071)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b754b34389ee17f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/math.lm2#L5640)

  **Форма вызова [`lmx_stroud_pyramid_unit_o05_3d`](../../docs/core_catalog/bindings/math.lm2#L5640):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o05_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18110 (pyramid_unit_o05_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18110)

  Источник: [lmx_stroud.h:185](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L185) · [stroud_rule.c:18154](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18154)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_64711bbda706d308).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/math.lm2#L5661)

  **Форма вызова [`lmx_stroud_pyramid_unit_o06_3d`](../../docs/core_catalog/bindings/math.lm2#L5661):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o06_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18213 (pyramid_unit_o06_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18213)

  Источник: [lmx_stroud.h:186](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L186) · [stroud_rule.c:18257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18257)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_daec2873563bffa7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/math.lm2#L5682)

  **Форма вызова [`lmx_stroud_pyramid_unit_o08_3d`](../../docs/core_catalog/bindings/math.lm2#L5682):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18320 (pyramid_unit_o08_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18320)

  Источник: [lmx_stroud.h:187](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L187) · [stroud_rule.c:18364](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18364)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_23726ee6f65dcb20).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/math.lm2#L5703)

  **Форма вызова [`lmx_stroud_pyramid_unit_o08b_3d`](../../docs/core_catalog/bindings/math.lm2#L5703):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o08b_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18435 (pyramid_unit_o08b_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18435)

  Источник: [lmx_stroud.h:188](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L188) · [stroud_rule.c:18479](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18479)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_311c62b98ae4404f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/math.lm2#L5724)

  **Форма вызова [`lmx_stroud_pyramid_unit_o09_3d`](../../docs/core_catalog/bindings/math.lm2#L5724):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o09_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18550 (pyramid_unit_o09_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18550)

  Источник: [lmx_stroud.h:189](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L189) · [stroud_rule.c:18594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_df9f4d7e26f96214).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/math.lm2#L5745)

  **Форма вызова [`lmx_stroud_pyramid_unit_o13_3d`](../../docs/core_catalog/bindings/math.lm2#L5745):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o13_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18669 (pyramid_unit_o13_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18669)

  Источник: [lmx_stroud.h:190](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L190) · [stroud_rule.c:18713](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18713)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_74de34f117fb6478).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/math.lm2#L5766)

  **Форма вызова [`lmx_stroud_pyramid_unit_o18_3d`](../../docs/core_catalog/bindings/math.lm2#L5766):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o18_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18804 (pyramid_unit_o18_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18804)

  Источник: [lmx_stroud.h:191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L191) · [stroud_rule.c:18848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L18848)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_66bd758422c2ceaf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/math.lm2#L5787)

  **Форма вызова [`lmx_stroud_pyramid_unit_o27_3d`](../../docs/core_catalog/bindings/math.lm2#L5787):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o27_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:18959 (pyramid_unit_o27_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-18959)

  Источник: [lmx_stroud.h:192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L192) · [stroud_rule.c:19003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0a9fb039e4efcc89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/math.lm2#L5808)

  **Форма вызова [`lmx_stroud_pyramid_unit_o48_3d`](../../docs/core_catalog/bindings/math.lm2#L5808):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_o48_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:19150 (pyramid_unit_o48_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19150)

  Источник: [lmx_stroud.h:193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L193) · [stroud_rule.c:19195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_846ce70db78c96ee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8147)

  **Форма вызова [`lmx_stroud_pyramid_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8147):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_unit_volume_3d()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [stroud_rule.c:19500 (pyramid_unit_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19500)

  Источник: [lmx_stroud.h:195](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L195)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_825a9f718ccc554b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4967)

  **Форма вызова [`lmx_stroud_pyramid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4967):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_pyramid_volume_3d(input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:19543 (pyramid_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19543)

  Источник: [lmx_stroud.h:196](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L196) · [stroud_rule.c:19579](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19579)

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

- [`math\integrate\lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/math.lm2#L6675)

  **Форма вызова [`lmx_stroud_legendre_set`](../../docs/core_catalog/bindings/math.lm2#L6675):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set(input_order input_xtab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:14031 (legendre_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-14031)

  Источник: [lmx_stroud.h:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L165) · [stroud_rule.c:14101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L14101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_437361ec9b788f1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/math.lm2#L6682)

  **Форма вызова [`lmx_stroud_legendre_set_x1`](../../docs/core_catalog/bindings/math.lm2#L6682):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set_x1(input_order input_xtab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:16416 (legendre_set_x1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16416)

  Источник: [lmx_stroud.h:166](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L166) · [stroud_rule.c:16459](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16459)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3b68b120f764242d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/math.lm2#L6689)

  **Форма вызова [`lmx_stroud_legendre_set_x2`](../../docs/core_catalog/bindings/math.lm2#L6689):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_legendre_set_x2(input_order input_xtab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:16606 (legendre_set_x2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16606)

  Источник: [lmx_stroud.h:167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L167) · [stroud_rule.c:16649](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16649)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6e9bb3a75ea5d683).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/math.lm2#L7720)

  **Форма вызова [`lmx_stroud_qmult_1d`](../../docs/core_catalog/bindings/math.lm2#L7720):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_1d(input_func input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:19681 (qmult_1d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19681)

  Источник: [lmx_stroud.h:198](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L198) · [stroud_rule.c:19722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0d077bca53284fc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/math.lm2#L7739)

  **Форма вызова [`lmx_stroud_qmult_2d`](../../docs/core_catalog/bindings/math.lm2#L7739):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_2d(input_func input_a input_b input_fup input_flo)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:19761 (qmult_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19761)

  Источник: [lmx_stroud.h:199](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L199) · [stroud_rule.c:19814](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19814)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_eb2606fb3163c367).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/math.lm2#L7764)

  **Форма вызова [`lmx_stroud_qmult_3d`](../../docs/core_catalog/bindings/math.lm2#L7764):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmult_3d(input_func input_a input_b input_fup1 input_flo1 input_fup2 input_flo2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:19866 (qmult_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19866)

  Источник: [lmx_stroud.h:201](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L201) · [stroud_rule.c:19914](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19914)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b156f6c65a98dbd2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/math.lm2#L6222)

  **Форма вызова [`lmx_stroud_sin_power_int`](../../docs/core_catalog/bindings/math.lm2#L6222):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sin_power_int(input_a input_b input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:22800 (sin_power_int)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22800)

  Источник: [lmx_stroud.h:235](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L235) · [stroud_rule.c:22833](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22833)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f741d67df8d64840).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/math.lm2#L6931)

  **Форма вызова [`lmx_stroud_sphere_monomial_int_nd`](../../docs/core_catalog/bindings/math.lm2#L6931):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_monomial_int_nd(input_n input_r input_e)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23797 (sphere_monomial_int_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23797)

  Источник: [lmx_stroud.h:249](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L249) · [stroud_rule.c:23845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_92a76218d04791e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/math.lm2#L5348)

  **Форма вызова [`lmx_stroud_tvec_even`](../../docs/core_catalog/bindings/math.lm2#L5348):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even(input_nt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:30997 (tvec_even)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30997)

  Источник: [lmx_stroud.h:331](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L331) · [stroud_rule.c:31029](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31029)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_53c913ac511ebbec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/math.lm2#L5353)

  **Форма вызова [`lmx_stroud_tvec_even2`](../../docs/core_catalog/bindings/math.lm2#L5353):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even2(input_nt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:31056 (tvec_even2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31056)

  Источник: [lmx_stroud.h:332](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L332) · [stroud_rule.c:31089](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b961159c5b0d5022).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/math.lm2#L5358)

  **Форма вызова [`lmx_stroud_tvec_even3`](../../docs/core_catalog/bindings/math.lm2#L5358):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even3(input_nt)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:31116 (tvec_even3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31116)

  Источник: [lmx_stroud.h:333](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L333) · [stroud_rule.c:31148](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31148)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c04d0a8f01ab0803).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/math.lm2#L6815)

  **Форма вызова [`lmx_stroud_tvec_even_bracket`](../../docs/core_catalog/bindings/math.lm2#L6815):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket(input_nt input_theta1 input_theta2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:31182 (tvec_even_bracket)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31182)

  Источник: [lmx_stroud.h:334](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L334) · [stroud_rule.c:31219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31219)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_692f4b29891587f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/math.lm2#L6822)

  **Форма вызова [`lmx_stroud_tvec_even_bracket2`](../../docs/core_catalog/bindings/math.lm2#L6822):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket2(input_nt input_theta1 input_theta2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:31256 (tvec_even_bracket2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31256)

  Источник: [lmx_stroud.h:335](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L335) · [stroud_rule.c:31292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0422b1d89e5a14c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/math.lm2#L6829)

  **Форма вызова [`lmx_stroud_tvec_even_bracket3`](../../docs/core_catalog/bindings/math.lm2#L6829):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tvec_even_bracket3(input_nt input_theta1 input_theta2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:31322 (tvec_even_bracket3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31322)

  Источник: [lmx_stroud.h:336](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L336) · [stroud_rule.c:31358](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31358)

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

- [`math\integrate\lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6386)

  **Форма вызова [`lmx_stroud_ball_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6386):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_f1_nd(input_func input_n input_center input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:11 (ball_f1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11)

  Источник: [lmx_stroud.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L8) · [stroud_rule.c:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dd7e63da60204428).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6395)

  **Форма вызова [`lmx_stroud_ball_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6395):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_f3_nd(input_func input_n input_center input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:171 (ball_f3_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-171)

  Источник: [lmx_stroud.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L10) · [stroud_rule.c:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_98a0cbc63989ff6b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L7090)

  **Форма вызова [`lmx_stroud_ball_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L7090):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_monomial_nd(input_n input_p input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:316 (ball_monomial_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-316)

  Источник: [lmx_stroud.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L12) · [stroud_rule.c:349](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L349)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0d3dd27267a1c095).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5434)

  **Форма вызова [`lmx_stroud_ball_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5434):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_07_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:378 (ball_unit_07_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-378)

  Источник: [lmx_stroud.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L13) · [stroud_rule.c:416](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L416)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fa293bef8e8da13c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5455)

  **Форма вызова [`lmx_stroud_ball_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5455):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_14_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:498 (ball_unit_14_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-498)

  Источник: [lmx_stroud.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L14) · [stroud_rule.c:536](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L536)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3b973aabd259539f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L5476)

  **Форма вызова [`lmx_stroud_ball_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L5476):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_15_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:638 (ball_unit_15_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-638)

  Источник: [lmx_stroud.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L15) · [stroud_rule.c:676](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L676)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9504484a69cb4842).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6282)

  **Форма вызова [`lmx_stroud_ball_unit_f1_nd`](../../docs/core_catalog/bindings/math.lm2#L6282):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_f1_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:746 (ball_unit_f1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-746)

  Источник: [lmx_stroud.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L16) · [stroud_rule.c:784](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L784)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ecd70706460ff447).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6289)

  **Форма вызова [`lmx_stroud_ball_unit_f3_nd`](../../docs/core_catalog/bindings/math.lm2#L6289):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_f3_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:896 (ball_unit_f3_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-896)

  Источник: [lmx_stroud.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L17) · [stroud_rule.c:934](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L934)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a6fb7da4f2653517).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8137)

  **Пример LMX:**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 4.1887902047863905. Пример не запускался (NOT_RUN).

  **Форма вызова [`lmx_stroud_ball_unit_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L8137):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_3d()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [stroud_rule.c:1026 (ball_unit_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1026)

  Источник: [lmx_stroud.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2b4c9c5c84be171a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5297)

  **Форма вызова [`lmx_stroud_ball_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5297):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_unit_volume_nd(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1064 (ball_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1064)

  Источник: [lmx_stroud.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L19) · [stroud_rule.c:1101](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1101)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_50f15f82b50d24fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4792)

  **Форма вызова [`lmx_stroud_ball_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4792):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_volume_3d(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1136 (ball_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1136)

  Источник: [lmx_stroud.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L20) · [stroud_rule.c:1162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cf2e9df10c3e64ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6544)

  **Форма вызова [`lmx_stroud_ball_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6544):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ball_volume_nd(input_n input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1178 (ball_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1178)

  Источник: [lmx_stroud.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L21) · [stroud_rule.c:1215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1215)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_72f369207abfc050).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/math.lm2#L6449)

  **Форма вызова [`lmx_stroud_cube_shell_nd`](../../docs/core_catalog/bindings/math.lm2#L6449):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_shell_nd(input_func input_n input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6183 (cube_shell_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6183)

  Источник: [lmx_stroud.h:87](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L87) · [stroud_rule.c:6222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6222)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_db7fddc183a5a1aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6795)

  **Форма вызова [`lmx_stroud_cube_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6795):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_shell_volume_nd(input_n input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6297 (cube_shell_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6297)

  Источник: [lmx_stroud.h:89](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L89) · [stroud_rule.c:6323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6323)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3ad2d3904aa03331).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4877)

  **Форма вызова [`lmx_stroud_ellipsoid_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4877):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipsoid_volume_3d(input_r1 input_r2 input_r3)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6807 (ellipsoid_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6807)

  Источник: [lmx_stroud.h:97](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L97) · [stroud_rule.c:6840](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6840)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0f2da83b17aa628c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6403)

  **Форма вызова [`lmx_stroud_sphere_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6403):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_05_nd(input_func input_n input_center input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:22887 (sphere_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22887)

  Источник: [lmx_stroud.h:236](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L236) · [stroud_rule.c:22931](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22931)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f6d68dd0260c559b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6411)

  **Форма вызова [`lmx_stroud_sphere_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6411):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_07_1_nd(input_func input_n input_center input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23007 (sphere_07_1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23007)

  Источник: [lmx_stroud.h:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L238) · [stroud_rule.c:23051](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23051)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6258ae52432076ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4807)

  **Форма вызова [`lmx_stroud_sphere_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4807):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_area_3d(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23167 (sphere_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23167)

  Источник: [lmx_stroud.h:240](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L240) · [stroud_rule.c:23193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_20f9091bcc02157d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6550)

  **Форма вызова [`lmx_stroud_sphere_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6550):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_area_nd(input_n input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23209 (sphere_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23209)

  Источник: [lmx_stroud.h:241](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L241) · [stroud_rule.c:23246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23246)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_56ce6b37a0fcb9ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4973)

  **Форма вызова [`lmx_stroud_sphere_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4973):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_2d(input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23263 (sphere_cap_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23263)

  Источник: [lmx_stroud.h:242](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L242) · [stroud_rule.c:23297](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23297)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dfd9ab89bdd8c37e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4979)

  **Форма вызова [`lmx_stroud_sphere_cap_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4979):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_3d(input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23332 (sphere_cap_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23332)

  Источник: [lmx_stroud.h:243](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L243) · [stroud_rule.c:23366](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23366)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cdba077df56ae8f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6743)

  **Форма вызова [`lmx_stroud_sphere_cap_area_nd`](../../docs/core_catalog/bindings/math.lm2#L6743):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_area_nd(input_dim_num input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23393 (sphere_cap_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23393)

  Источник: [lmx_stroud.h:244](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L244) · [stroud_rule.c:23430](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23430)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0bcae6515d3cd37d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4985)

  **Форма вызова [`lmx_stroud_sphere_cap_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4985):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_2d(input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23508 (sphere_cap_volume_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23508)

  Источник: [lmx_stroud.h:245](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L245) · [stroud_rule.c:23541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d64fe6462b34a6a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4991)

  **Форма вызова [`lmx_stroud_sphere_cap_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4991):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_3d(input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23573 (sphere_cap_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23573)

  Источник: [lmx_stroud.h:246](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L246) · [stroud_rule.c:23607](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23607)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_e0310a682ecdf295).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6750)

  **Форма вызова [`lmx_stroud_sphere_cap_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6750):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_cap_volume_nd(input_dim_num input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23633 (sphere_cap_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23633)

  Источник: [lmx_stroud.h:247](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L247) · [stroud_rule.c:23690](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23690)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_46e051d0c7410440).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/math.lm2#L5323)

  **Форма вызова [`lmx_stroud_sphere_k`](../../docs/core_catalog/bindings/math.lm2#L5323):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_k(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23744 (sphere_k)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23744)

  Источник: [lmx_stroud.h:248](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L248) · [stroud_rule.c:23773](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23773)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe859a2408942225).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6431)

  **Форма вызова [`lmx_stroud_sphere_shell_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6431):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_shell_03_nd(input_func input_n input_center input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:23926 (sphere_shell_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-23926)

  Источник: [lmx_stroud.h:250](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L250) · [stroud_rule.c:23970](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L23970)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fcda054ab246c9c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6802)

  **Форма вызова [`lmx_stroud_sphere_shell_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6802):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_shell_volume_nd(input_n input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24028 (sphere_shell_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24028)

  Источник: [lmx_stroud.h:252](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L252) · [stroud_rule.c:24054](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24054)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3ca30e418d302981).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6325)

  **Форма вызова [`lmx_stroud_sphere_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6325):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_03_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24073 (sphere_unit_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24073)

  Источник: [lmx_stroud.h:253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L253) · [stroud_rule.c:24111](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24111)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c50d53e96bf97df7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/math.lm2#L6331)

  **Форма вызова [`lmx_stroud_sphere_unit_04_nd`](../../docs/core_catalog/bindings/math.lm2#L6331):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_04_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24155 (sphere_unit_04_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24155)

  Источник: [lmx_stroud.h:254](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L254) · [stroud_rule.c:24193](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24193)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c7c6da63ea9848c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6337)

  **Форма вызова [`lmx_stroud_sphere_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6337):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_05_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24270 (sphere_unit_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24270)

  Источник: [lmx_stroud.h:255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L255) · [stroud_rule.c:24308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1423c40ad1d67950).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6343)

  **Форма вызова [`lmx_stroud_sphere_unit_07_1_nd`](../../docs/core_catalog/bindings/math.lm2#L6343):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_1_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24500 (sphere_unit_07_1_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24500)

  Источник: [lmx_stroud.h:257](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L257) · [stroud_rule.c:24538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a6ca06bb237fd880).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6349)

  **Форма вызова [`lmx_stroud_sphere_unit_07_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6349):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_2_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24652 (sphere_unit_07_2_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24652)

  Источник: [lmx_stroud.h:258](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L258) · [stroud_rule.c:24692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_575bbaa38ca64ab5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5939)

  **Форма вызова [`lmx_stroud_sphere_unit_07_3d`](../../docs/core_catalog/bindings/math.lm2#L5939):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_07_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24386 (sphere_unit_07_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24386)

  Источник: [lmx_stroud.h:256](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L256) · [stroud_rule.c:24424](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24424)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3dac4e9fdca2523f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/math.lm2#L5960)

  **Форма вызова [`lmx_stroud_sphere_unit_11_3d`](../../docs/core_catalog/bindings/math.lm2#L5960):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24784 (sphere_unit_11_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24784)

  Источник: [lmx_stroud.h:259](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L259) · [stroud_rule.c:24826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24826)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0c8ec1c4811ba231).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/math.lm2#L6355)

  **Форма вызова [`lmx_stroud_sphere_unit_11_nd`](../../docs/core_catalog/bindings/math.lm2#L6355):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_11_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:24934 (sphere_unit_11_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-24934)

  Источник: [lmx_stroud.h:260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L260) · [stroud_rule.c:24990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L24990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7f99ba9f88c2a9e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5981)

  **Форма вызова [`lmx_stroud_sphere_unit_14_3d`](../../docs/core_catalog/bindings/math.lm2#L5981):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_14_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:25321 (sphere_unit_14_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25321)

  Источник: [lmx_stroud.h:261](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L261) · [stroud_rule.c:25363](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25363)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_26d176bf0a272d2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L6002)

  **Форма вызова [`lmx_stroud_sphere_unit_15_3d`](../../docs/core_catalog/bindings/math.lm2#L6002):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_15_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:25445 (sphere_unit_15_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25445)

  Источник: [lmx_stroud.h:262](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L262) · [stroud_rule.c:25483](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25483)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cece0dc1fde58636).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/math.lm2#L8152)

  **Форма вызова [`lmx_stroud_sphere_unit_area_3d`](../../docs/core_catalog/bindings/math.lm2#L8152):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_3d()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [stroud_rule.c:25540 (sphere_unit_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25540)

  Источник: [lmx_stroud.h:263](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L263)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d931db6581491aa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/math.lm2#L5328)

  **Форма вызова [`lmx_stroud_sphere_unit_area_nd`](../../docs/core_catalog/bindings/math.lm2#L5328):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_nd(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:25578 (sphere_unit_area_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25578)

  Источник: [lmx_stroud.h:264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L264) · [stroud_rule.c:25615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_54f14aebc41f176f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/math.lm2#L8116)

  **Форма вызова [`lmx_stroud_sphere_unit_area_values`](../../docs/core_catalog/bindings/math.lm2#L8116):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_area_values(input_n_data input_n input_area)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:25650 (sphere_unit_area_values)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25650)

  Источник: [lmx_stroud.h:265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L265) · [stroud_rule.c:25714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25714)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8bb4df016378959e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L7063)

  **Форма вызова [`lmx_stroud_sphere_unit_monomial_nd`](../../docs/core_catalog/bindings/math.lm2#L7063):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_monomial_nd(input_n input_p)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:25788 (sphere_unit_monomial_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25788)

  Источник: [lmx_stroud.h:266](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L266) · [stroud_rule.c:25821](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25821)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_5068d79d710a9bac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5092)

  **Форма вызова [`lmx_stroud_sphere_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5092):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_nd(input_dim_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:25864 (sphere_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25864)

  Источник: [lmx_stroud.h:267](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L267) · [stroud_rule.c:25909](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L25909)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_686734ce6906027f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/math.lm2#L8128)

  **Форма вызова [`lmx_stroud_sphere_unit_volume_values`](../../docs/core_catalog/bindings/math.lm2#L8128):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_unit_volume_values(input_n_data input_n input_volume)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:25943 (sphere_unit_volume_values)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-25943)

  Источник: [lmx_stroud.h:268](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L268) · [stroud_rule.c:26009](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26009)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_63d6ed83ea9d4736).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4812)

  **Форма вызова [`lmx_stroud_sphere_volume_2d`](../../docs/core_catalog/bindings/math.lm2#L4812):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_2d(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26075 (sphere_volume_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26075)

  Источник: [lmx_stroud.h:269](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L269) · [stroud_rule.c:26103](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26103)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_26031916c88d5fff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4817)

  **Форма вызова [`lmx_stroud_sphere_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4817):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_3d(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26119 (sphere_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26119)

  Источник: [lmx_stroud.h:270](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L270) · [stroud_rule.c:26147](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26147)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_519591a25f865f06).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6475)

  **Форма вызова [`lmx_stroud_sphere_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6475):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_sphere_volume_nd(input_dim_num input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26163 (sphere_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26163)

  Источник: [lmx_stroud.h:271](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L271) · [stroud_rule.c:26204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26204)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6d9280d2623df6ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="example-capi_2b4c9c5c84be171a"></a>
### Пример: `math\integrate\lmx_stroud_ball_unit_volume_3d`

Вычисление объёма трёхмерного единичного шара.

```lm2
Examples:
    usage:
        return: double
        run:
            return: math\integrate\lmx_stroud_ball_unit_volume_3d()
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_stroud_rule\Examples\usage\run()
```

Проверка ожидает нативный результат: `4.1887902047863905 ± 0.000000000001`.

[Пример LMX](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2#L41) · [Проверка LMX](../../docs/core_catalog/bindings/base_stroud_rule.help.lm2#L53)

Статус исполнения проверок: `NOT_RUN`.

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

- [`math\integrate\lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4901)

  **Форма вызова [`lmx_stroud_circle_triangle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4901):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_triangle_area_2d(input_r input_theta1 input_theta2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:2677 (circle_triangle_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2677)

  Источник: [lmx_stroud.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L46) · [stroud_rule.c:2708](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2708)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c5434ef19de85a68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/math.lm2#L6369)

  **Форма вызова [`lmx_stroud_simplex_nd`](../../docs/core_catalog/bindings/math.lm2#L6369):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_nd(input_func input_n input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21953 (simplex_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21953)

  Источник: [lmx_stroud.h:228](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L228) · [stroud_rule.c:21990](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21990)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_638bc8fd28783e1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/math.lm2#L6301)

  **Форма вызова [`lmx_stroud_simplex_unit_01_nd`](../../docs/core_catalog/bindings/math.lm2#L6301):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_01_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:22057 (simplex_unit_01_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22057)

  Источник: [lmx_stroud.h:229](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L229) · [stroud_rule.c:22102](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22102)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9bcf273291216dd1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6307)

  **Форма вызова [`lmx_stroud_simplex_unit_03_nd`](../../docs/core_catalog/bindings/math.lm2#L6307):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_03_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:22138 (simplex_unit_03_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22138)

  Источник: [lmx_stroud.h:230](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L230) · [stroud_rule.c:22183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22183)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7c167de3555ea3ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6313)

  **Форма вызова [`lmx_stroud_simplex_unit_05_2_nd`](../../docs/core_catalog/bindings/math.lm2#L6313):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_2_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:22534 (simplex_unit_05_2_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22534)

  Источник: [lmx_stroud.h:232](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L232) · [stroud_rule.c:22569](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22569)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_50f44660c03a5bbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6319)

  **Форма вызова [`lmx_stroud_simplex_unit_05_nd`](../../docs/core_catalog/bindings/math.lm2#L6319):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_05_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:22240 (simplex_unit_05_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22240)

  Источник: [lmx_stroud.h:231](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L231) · [stroud_rule.c:22283](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22283)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_087efc5f0be7edfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5318)

  **Форма вызова [`lmx_stroud_simplex_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5318):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_unit_volume_nd(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:22677 (simplex_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22677)

  Источник: [lmx_stroud.h:233](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L233) · [stroud_rule.c:22705](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22705)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1cade9a6934b73dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6589)

  **Форма вызова [`lmx_stroud_simplex_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6589):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_simplex_volume_nd(input_n input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:22721 (simplex_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-22721)

  Источник: [lmx_stroud.h:234](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L234) · [stroud_rule.c:22747](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L22747)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d86937e6bd9efc46).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/math.lm2#L7859)

  **Форма вызова [`lmx_stroud_tetra_07`](../../docs/core_catalog/bindings/math.lm2#L7859):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_07(input_func input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26844 (tetra_07)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26844)

  Источник: [lmx_stroud.h:280](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L280) · [stroud_rule.c:26889](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_34093cdb29fe3e68).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/math.lm2#L7886)

  **Форма вызова [`lmx_stroud_tetra_sum`](../../docs/core_catalog/bindings/math.lm2#L7886):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_sum(input_func input_x input_y input_z input_order input_xtab input_ytab input_ztab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26979 (tetra_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26979)

  Источник: [lmx_stroud.h:282](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L282) · [stroud_rule.c:27007](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27007)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d7f8213cbca89d4b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/math.lm2#L7905)

  **Форма вызова [`lmx_stroud_tetra_tproduct`](../../docs/core_catalog/bindings/math.lm2#L7905):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_tproduct(input_func input_order input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:27059 (tetra_tproduct)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27059)

  Источник: [lmx_stroud.h:285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L285) · [stroud_rule.c:27104](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27104)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fff4421576ecd1d0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7289)

  **Форма вызова [`lmx_stroud_tetra_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7289):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_set(input_rule input_order input_xtab input_ytab input_ztab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:27232 (tetra_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27232)

  Источник: [lmx_stroud.h:288](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L288) · [stroud_rule.c:27295](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27295)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_228cc93902b1a2d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5392)

  **Форма вызова [`lmx_stroud_tetra_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5392):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_size(input_rule)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:27752 (tetra_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27752)

  Источник: [lmx_stroud.h:287](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L287) · [stroud_rule.c:27804](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27804)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_17bdfe1fcdbaefee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7926)

  **Форма вызова [`lmx_stroud_tetra_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7926):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_sum(input_func input_order input_xtab input_ytab input_ztab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:27889 (tetra_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27889)

  Источник: [lmx_stroud.h:290](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L290) · [stroud_rule.c:27922](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L27922)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d6594da25572b01a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8157)

  **Форма вызова [`lmx_stroud_tetra_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8157):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_unit_volume()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [stroud_rule.c:27956 (tetra_unit_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27956)

  Источник: [lmx_stroud.h:292](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L292)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9fcfb641ec13ff33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/math.lm2#L5056)

  **Форма вызова [`lmx_stroud_tetra_volume`](../../docs/core_catalog/bindings/math.lm2#L5056):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_tetra_volume(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:27998 (tetra_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-27998)

  Источник: [lmx_stroud.h:293](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L293) · [stroud_rule.c:28024](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28024)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0a6bdeb3a26cdad1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6187)

  **Форма вызова [`lmx_stroud_triangle_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6187):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_rule_adjust(input_xval input_yval input_order input_xtab input_ytab input_weight input_xtab2 input_ytab2 input_weight2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28859 (triangle_rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28859)

  Источник: [lmx_stroud.h:310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L310) · [stroud_rule.c:28904](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28904)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b6d422f34e77a568).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/math.lm2#L8045)

  **Форма вызова [`lmx_stroud_triangle_sub`](../../docs/core_catalog/bindings/math.lm2#L8045):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sub(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28941 (triangle_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28941)

  Источник: [lmx_stroud.h:313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L313) · [stroud_rule.c:28975](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28975)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_34b7a4f599c158a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/math.lm2#L8085)

  **Форма вызова [`lmx_stroud_triangle_sum`](../../docs/core_catalog/bindings/math.lm2#L8085):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sum(input_func input_xval input_yval input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:29089 (triangle_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29089)

  Источник: [lmx_stroud.h:316](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L316) · [stroud_rule.c:29123](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29123)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ec049ef3a0729dca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/math.lm2#L8063)

  **Форма вызова [`lmx_stroud_triangle_sum_adjusted`](../../docs/core_catalog/bindings/math.lm2#L8063):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_sum_adjusted(input_func input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:29168 (triangle_sum_adjusted)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29168)

  Источник: [lmx_stroud.h:319](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L319) · [stroud_rule.c:29207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29207)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8b1f78284e0ef887).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/math.lm2#L7340)

  **Форма вызова [`lmx_stroud_triangle_unit_product_set`](../../docs/core_catalog/bindings/math.lm2#L7340):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:29235 (triangle_unit_product_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29235)

  Источник: [lmx_stroud.h:321](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L321) · [stroud_rule.c:29285](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29285)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_bfdfcb41539082bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/math.lm2#L5397)

  **Форма вызова [`lmx_stroud_triangle_unit_product_size`](../../docs/core_catalog/bindings/math.lm2#L5397):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_product_size(input_rule)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:29347 (triangle_unit_product_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29347)

  Источник: [lmx_stroud.h:323](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L323) · [stroud_rule.c:29387](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29387)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_815d8b0d1fb82cd7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7349)

  **Форма вызова [`lmx_stroud_triangle_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7349):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:29402 (triangle_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-29402)

  Источник: [lmx_stroud.h:324](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L324) · [stroud_rule.c:29537](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L29537)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1220b55eedb438ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5413)

  **Форма вызова [`lmx_stroud_triangle_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5413):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_size(input_rule)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:30660 (triangle_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30660)

  Источник: [lmx_stroud.h:326](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L326) · [stroud_rule.c:30731](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30731)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_aa91749e92415a8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L8103)

  **Форма вызова [`lmx_stroud_triangle_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L8103):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_sum(input_func input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:30850 (triangle_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30850)

  Источник: [lmx_stroud.h:327](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L327) · [stroud_rule.c:30879](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30879)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_76ff4808627daff9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8162)

  **Форма вызова [`lmx_stroud_triangle_unit_volume`](../../docs/core_catalog/bindings/math.lm2#L8162):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_unit_volume()
  ```

  У операции нет argument. При этом продолжают действовать требования её профиля native сборки и условия, указанные в документации.

  **Реализация C:** [stroud_rule.c:30911 (triangle_unit_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30911)

  Источник: [lmx_stroud.h:329](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L329)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_df9cad8b7a94296e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/math.lm2#L5032)

  **Форма вызова [`lmx_stroud_triangle_volume`](../../docs/core_catalog/bindings/math.lm2#L5032):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_triangle_volume(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:30957 (triangle_volume)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-30957)

  Источник: [lmx_stroud.h:330](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L330) · [stroud_rule.c:30979](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L30979)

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

- [`math\integrate\lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5578)

  **Форма вызова [`lmx_stroud_cube_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5578):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6344 (cube_unit_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6344)

  Источник: [lmx_stroud.h:90](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L90) · [stroud_rule.c:6386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c8c34e0e241c1059).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6269)

  **Форма вызова [`lmx_stroud_cube_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6269):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_nd(input_func input_qa input_qb input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6423 (cube_unit_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6423)

  Источник: [lmx_stroud.h:91](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L91) · [stroud_rule.c:6468](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6468)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_908f661e789c0d11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5302)

  **Форма вызова [`lmx_stroud_cube_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5302):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cube_unit_volume_nd(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6573 (cube_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6573)

  Источник: [lmx_stroud.h:93](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L93) · [stroud_rule.c:6599](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6599)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a050f42cffbcd016).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/math.lm2#L7778)

  **Форма вызова [`lmx_stroud_rectangle_3d`](../../docs/core_catalog/bindings/math.lm2#L7778):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rectangle_3d(input_func input_a input_b)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21607 (rectangle_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21607)

  Источник: [lmx_stroud.h:220](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L220) · [stroud_rule.c:21653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21653)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cc8e623267a53e7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/math.lm2#L7802)

  **Форма вызова [`lmx_stroud_rectangle_sub_2d`](../../docs/core_catalog/bindings/math.lm2#L7802):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rectangle_sub_2d(input_func input_xval input_yval input_nsub input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21704 (rectangle_sub_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21704)

  Источник: [lmx_stroud.h:222](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L222) · [stroud_rule.c:21734](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21734)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7886309de41437ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_square_sum`](../../docs/core_catalog/bindings/math.lm2#L7824)

  **Форма вызова [`lmx_stroud_square_sum`](../../docs/core_catalog/bindings/math.lm2#L7824):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26221 (square_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26221)

  Источник: [lmx_stroud.h:272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L272) · [stroud_rule.c:26253](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_513cecbaf69d35f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7331)

  **Форма вызова [`lmx_stroud_square_unit_set`](../../docs/core_catalog/bindings/math.lm2#L7331):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26291 (square_unit_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26291)

  Источник: [lmx_stroud.h:274](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L274) · [stroud_rule.c:26347](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c36fd3100a8ccda2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5384)

  **Форма вызова [`lmx_stroud_square_unit_size`](../../docs/core_catalog/bindings/math.lm2#L5384):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_size(input_rule)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26573 (square_unit_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26573)

  Источник: [lmx_stroud.h:276](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L276) · [stroud_rule.c:26615](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_4cdb1c8af4b16393).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7842)

  **Форма вызова [`lmx_stroud_square_unit_sum`](../../docs/core_catalog/bindings/math.lm2#L7842):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_square_unit_sum(input_func input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26663 (square_unit_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26663)

  Источник: [lmx_stroud.h:277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L277) · [stroud_rule.c:26692](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26692)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fd3bffe810130ae9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/math.lm2#L8002)

  **Форма вызова [`lmx_stroud_torus_square_14c`](../../docs/core_catalog/bindings/math.lm2#L8002):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_14c(input_func input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28509 (torus_square_14c)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28509)

  Источник: [lmx_stroud.h:303](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L303) · [stroud_rule.c:28550](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28550)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b5a1f00e7c2d3b84).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/math.lm2#L8017)

  **Форма вызова [`lmx_stroud_torus_square_5c2`](../../docs/core_catalog/bindings/math.lm2#L8017):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_5c2(input_func input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28617 (torus_square_5c2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28617)

  Источник: [lmx_stroud.h:305](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L305) · [stroud_rule.c:28658](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28658)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_898ca0376dff73c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4852)

  **Форма вызова [`lmx_stroud_torus_square_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4852):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_area_3d(input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28729 (torus_square_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28729)

  Источник: [lmx_stroud.h:307](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L307) · [stroud_rule.c:28757](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28757)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_053e897b2ea2ce93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4858)

  **Форма вызова [`lmx_stroud_torus_square_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4858):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_square_volume_3d(input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28773 (torus_square_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28773)

  Источник: [lmx_stroud.h:308](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L308) · [stroud_rule.c:28801](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28801)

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

- [`math\integrate\lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/math.lm2#L7544)

  **Форма вызова [`lmx_stroud_circle_annulus`](../../docs/core_catalog/bindings/math.lm2#L7544):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus(input_func input_center input_radius1 input_radius2 input_nr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1455 (circle_annulus)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1455)

  Источник: [lmx_stroud.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L25) · [stroud_rule.c:1492](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1492)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2d12d70a31307ab8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4921)

  **Форма вызова [`lmx_stroud_circle_annulus_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4921):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_area_2d(input_radius1 input_radius2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1575 (circle_annulus_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1575)

  Источник: [lmx_stroud.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L27) · [stroud_rule.c:1601](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1601)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c2f66fb8690d7d00).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/math.lm2#L7569)

  **Форма вызова [`lmx_stroud_circle_annulus_sector`](../../docs/core_catalog/bindings/math.lm2#L7569):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector(input_func input_center input_radius1 input_radius2 input_theta1 input_theta2 input_nr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1617 (circle_annulus_sector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1617)

  Источник: [lmx_stroud.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L28) · [stroud_rule.c:1656](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1656)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f97c252d46251905).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4938)

  **Форма вызова [`lmx_stroud_circle_annulus_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4938):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_annulus_sector_area_2d(input_radius1 input_radius2 input_theta1 input_theta2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1750 (circle_annulus_sector_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1750)

  Источник: [lmx_stroud.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L31) · [stroud_rule.c:1778](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1778)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_38cf4392d684cba6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4797)

  **Форма вызова [`lmx_stroud_circle_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4797):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_area_2d(input_r)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1798 (circle_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1798)

  Источник: [lmx_stroud.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L33) · [stroud_rule.c:1824](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1824)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a3dc068ea23ecc18).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4949)

  **Форма вызова [`lmx_stroud_circle_cap_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4949):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_cap_area_2d(input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1840 (circle_cap_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1840)

  Источник: [lmx_stroud.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L34) · [stroud_rule.c:1873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_44d81b678a05c09b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/math.lm2#L7585)

  **Форма вызова [`lmx_stroud_circle_cum`](../../docs/core_catalog/bindings/math.lm2#L7585):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_cum(input_func input_center input_radius input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1907 (circle_cum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1907)

  Источник: [lmx_stroud.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L35) · [stroud_rule.c:1950](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1950)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_22716804c9d869b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/math.lm2#L7509)

  **Форма вызова [`lmx_stroud_circle_rt_set`](../../docs/core_catalog/bindings/math.lm2#L7509):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_set(input_rule input_nr input_nt input_nc input_ra input_rw input_ta input_tw input_cw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1990 (circle_rt_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1990)

  Источник: [lmx_stroud.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L37) · [stroud_rule.c:2066](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2066)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_f2a82be6f69e6472).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/math.lm2#L7524)

  **Форма вызова [`lmx_stroud_circle_rt_size`](../../docs/core_catalog/bindings/math.lm2#L7524):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_size(input_rule input_nr input_nt input_nc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:2265 (circle_rt_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2265)

  Источник: [lmx_stroud.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L39) · [stroud_rule.c:2342](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2342)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2f7d3d83a39965f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/math.lm2#L7613)

  **Форма вызова [`lmx_stroud_circle_rt_sum`](../../docs/core_catalog/bindings/math.lm2#L7613):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_rt_sum(input_func input_center input_radius input_nr input_ra input_rw input_nt input_ta input_tw input_zw)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:2411 (circle_rt_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2411)

  Источник: [lmx_stroud.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L40) · [stroud_rule.c:2451](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2451)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe4463ccaba2852f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/math.lm2#L7636)

  **Форма вызова [`lmx_stroud_circle_sector`](../../docs/core_catalog/bindings/math.lm2#L7636):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_sector(input_func input_center input_radius input_theta1 input_theta2 input_nr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:2507 (circle_sector)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2507)

  Источник: [lmx_stroud.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L43) · [stroud_rule.c:2538](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2538)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_23aced4951d3a3e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4892)

  **Форма вызова [`lmx_stroud_circle_sector_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4892):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_sector_area_2d(input_r input_theta1 input_theta2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:2632 (circle_sector_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2632)

  Источник: [lmx_stroud.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L45) · [stroud_rule.c:2659](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2659)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dc2bf4584b255c2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/math.lm2#L7310)

  **Форма вызова [`lmx_stroud_circle_xy_set`](../../docs/core_catalog/bindings/math.lm2#L7310):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_set(input_rule input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:2727 (circle_xy_set)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-2727)

  Источник: [lmx_stroud.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L47) · [stroud_rule.c:2788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L2788)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_609bf4e9a98107e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/math.lm2#L5371)

  **Форма вызова [`lmx_stroud_circle_xy_size`](../../docs/core_catalog/bindings/math.lm2#L5371):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_size(input_rule)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:3341 (circle_xy_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3341)

  Источник: [lmx_stroud.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L49) · [stroud_rule.c:3386](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3386)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b2cf54c765dbd05c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/math.lm2#L7660)

  **Форма вызова [`lmx_stroud_circle_xy_sum`](../../docs/core_catalog/bindings/math.lm2#L7660):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_circle_xy_sum(input_func input_center input_r input_order input_xtab input_ytab input_weight)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:3473 (circle_xy_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-3473)

  Источник: [lmx_stroud.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L50) · [stroud_rule.c:3503](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L3503)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1b6cf91ad3eba4fc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5557)

  **Форма вызова [`lmx_stroud_cone_unit_3d`](../../docs/core_catalog/bindings/math.lm2#L5557):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cone_unit_3d(input_func)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:5986 (cone_unit_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-5986)

  Источник: [lmx_stroud.h:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L85) · [stroud_rule.c:6030](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6030)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fb8d50ab928dedf6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4955)

  **Форма вызова [`lmx_stroud_cone_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4955):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_cone_volume_3d(input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6143 (cone_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6143)

  Источник: [lmx_stroud.h:86](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L86) · [stroud_rule.c:6167](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6167)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_572cf84ee3cf5792).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_1`](../../docs/core_catalog/bindings/math.lm2#L7958)

  **Форма вызова [`lmx_stroud_torus_1`](../../docs/core_catalog/bindings/math.lm2#L7958):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_1(input_func input_r1 input_r2 input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28041 (torus_1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28041)

  Источник: [lmx_stroud.h:294](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L294) · [stroud_rule.c:28080](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28080)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c913fc611506bfef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/math.lm2#L7941)

  **Форма вызова [`lmx_stroud_torus_14s`](../../docs/core_catalog/bindings/math.lm2#L7941):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_14s(input_func input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28135 (torus_14s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28135)

  Источник: [lmx_stroud.h:296](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L296) · [stroud_rule.c:28174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28174)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_0574f5136588a64a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/math.lm2#L7973)

  **Форма вызова [`lmx_stroud_torus_5s2`](../../docs/core_catalog/bindings/math.lm2#L7973):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_5s2(input_func input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28238 (torus_5s2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28238)

  Источник: [lmx_stroud.h:298](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L298) · [stroud_rule.c:28277](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28277)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fca3c2110183fe58).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/math.lm2#L7987)

  **Форма вызова [`lmx_stroud_torus_6s2`](../../docs/core_catalog/bindings/math.lm2#L7987):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_6s2(input_func input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28345 (torus_6s2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28345)

  Источник: [lmx_stroud.h:300](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L300) · [stroud_rule.c:28384](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28384)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe5bd0d78b5a7ca5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4846)

  **Форма вызова [`lmx_stroud_torus_area_3d`](../../docs/core_catalog/bindings/math.lm2#L4846):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_area_3d(input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28467 (torus_area_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28467)

  Источник: [lmx_stroud.h:302](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L302) · [stroud_rule.c:28493](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28493)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_edbef63f63cdb301).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4864)

  **Форма вызова [`lmx_stroud_torus_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L4864):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_torus_volume_3d(input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:28817 (torus_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-28817)

  Источник: [lmx_stroud.h:309](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L309) · [stroud_rule.c:28843](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L28843)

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

- [`math\integrate\lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/math.lm2#L3677)

  Гаусса-Кронрода для интегрирования в конечном диапазоне.

  **Форма вызова [`lmx_quadpack_G_K15`](../../docs/core_catalog/bindings/math.lm2#L3677):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqk15.c:3 (G_K15)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L11) · [lmx_quadpack.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L12)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_503910d32201e417).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/math.lm2#L3785)

  Гаусса-Кронрода для интегрирования в бесконечном диапазоне.

  **Форма вызова [`lmx_quadpack_G_K15I`](../../docs/core_catalog/bindings/math.lm2#L3785):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15I(input_f input_boun input_inf input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqk15i.c:3 (G_K15I)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15i.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L25) · [lmx_quadpack.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_4ad1d122c9cf0e29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/math.lm2#L3820)

  Гаусса-Кронрода для интегрирования весовой function.

  **Форма вызова [`lmx_quadpack_G_K15W`](../../docs/core_catalog/bindings/math.lm2#L3820):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K15W(input_f input_w input_p1 input_p2 input_p3 input_p4 input_kp input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqk15w.c:3 (G_K15W)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk15w.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L29) · [lmx_quadpack.h:30](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L30)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_e8c5411c6cf317f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/math.lm2#L3688)

  **Форма вызова [`lmx_quadpack_G_K21`](../../docs/core_catalog/bindings/math.lm2#L3688):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K21(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqk21.c:3 (G_K21)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk21.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L14)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_2e6d36976c9173b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/math.lm2#L3699)

  **Форма вызова [`lmx_quadpack_G_K31`](../../docs/core_catalog/bindings/math.lm2#L3699):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K31(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqk31.c:3 (G_K31)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk31.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L16)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_eec263c026e1be57).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/math.lm2#L3710)

  **Форма вызова [`lmx_quadpack_G_K41`](../../docs/core_catalog/bindings/math.lm2#L3710):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K41(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqk41.c:5 (G_K41)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk41.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L18)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_64922beb7488b62e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/math.lm2#L3721)

  **Форма вызова [`lmx_quadpack_G_K51`](../../docs/core_catalog/bindings/math.lm2#L3721):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K51(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqk51.c:5 (G_K51)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk51.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_dba2592ecfa43e3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/math.lm2#L3732)

  **Форма вызова [`lmx_quadpack_G_K61`](../../docs/core_catalog/bindings/math.lm2#L3732):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_G_K61(input_f input_a input_b input_abserr input_resabs input_resasc input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqk61.c:5 (G_K61)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqk61.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L22)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_eb980b36bb702032).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_sparse_cc`](../../docs/core_catalog/bindings/math.lm2#L4147)

  **Форма вызова [`lmx_sparse_cc`](../../docs/core_catalog/bindings/math.lm2#L4147):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_cc(input_n input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:202 (cc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-202)

  Источник: [lmx_sparse_grid_hw.h:11](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L11) · [sparse_grid_hw.c:238](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L238)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_fa156a7169e8f8e5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_cce_order`](../../docs/core_catalog/bindings/math.lm2#L3992)

  **Пример LMX:**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_cce_order(3)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 5. Пример не запускался (NOT_RUN).

  **Форма вызова [`lmx_sparse_cce_order`](../../docs/core_catalog/bindings/math.lm2#L3992):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_cce_order(input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:10 (cce_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-10)

  Источник: [lmx_sparse_grid_hw.h:8](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L8) · [sparse_grid_hw.c:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L32)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_3f328afa80aba66f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/math.lm2#L3997)

  **Форма вызова [`lmx_sparse_ccl_order`](../../docs/core_catalog/bindings/math.lm2#L3997):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_ccl_order(input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:63 (ccl_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-63)

  Источник: [lmx_sparse_grid_hw.h:9](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L9) · [sparse_grid_hw.c:85](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L85)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_0bb0caf1568caef1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/math.lm2#L4002)

  **Форма вызова [`lmx_sparse_ccs_order`](../../docs/core_catalog/bindings/math.lm2#L4002):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_ccs_order(input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:110 (ccs_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-110)

  Источник: [lmx_sparse_grid_hw.h:10](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L10) · [sparse_grid_hw.c:165](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L165)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_a03526b6db4d8f63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqn`](../../docs/core_catalog/bindings/math.lm2#L4154)

  **Форма вызова [`lmx_sparse_gqn`](../../docs/core_catalog/bindings/math.lm2#L4154):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn(input_n input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:639 (gqn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-639)

  Источник: [lmx_sparse_grid_hw.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L17) · [sparse_grid_hw.c:674](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L674)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_054f664d7cc7334b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/math.lm2#L4007)

  **Форма вызова [`lmx_sparse_gqn2_order`](../../docs/core_catalog/bindings/math.lm2#L4007):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn2_order(input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1163 (gqn2_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1163)

  Источник: [lmx_sparse_grid_hw.h:19](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L19) · [sparse_grid_hw.c:1191](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1191)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_ae2124eb7d074bc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/math.lm2#L4012)

  **Форма вызова [`lmx_sparse_gqn_order`](../../docs/core_catalog/bindings/math.lm2#L4012):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqn_order(input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1106 (gqn_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1106)

  Источник: [lmx_sparse_grid_hw.h:18](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L18) · [sparse_grid_hw.c:1128](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1128)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f71b55cd3e6f56bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqu`](../../docs/core_catalog/bindings/math.lm2#L4161)

  **Форма вызова [`lmx_sparse_gqu`](../../docs/core_catalog/bindings/math.lm2#L4161):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqu(input_n input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1226 (gqu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1226)

  Источник: [lmx_sparse_grid_hw.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L20) · [sparse_grid_hw.c:1260](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1260)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_71a0683b022c6735).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/math.lm2#L4017)

  **Форма вызова [`lmx_sparse_gqu_order`](../../docs/core_catalog/bindings/math.lm2#L4017):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_gqu_order(input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1692 (gqu_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1692)

  Источник: [lmx_sparse_grid_hw.h:21](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L21) · [sparse_grid_hw.c:1714](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1714)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_bdbbee1ccb7cb112).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_kpn`](../../docs/core_catalog/bindings/math.lm2#L4168)

  **Форма вызова [`lmx_sparse_kpn`](../../docs/core_catalog/bindings/math.lm2#L4168):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpn(input_n input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2546 (kpn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2546)

  Источник: [lmx_sparse_grid_hw.h:36](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L36) · [sparse_grid_hw.c:2592](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_a1aab498d4e8cea6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/math.lm2#L4022)

  **Форма вызова [`lmx_sparse_kpn_order`](../../docs/core_catalog/bindings/math.lm2#L4022):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpn_order(input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2786 (kpn_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2786)

  Источник: [lmx_sparse_grid_hw.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L37) · [sparse_grid_hw.c:2808](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2808)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f756b6934fee4c63).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_kpu`](../../docs/core_catalog/bindings/math.lm2#L4175)

  **Форма вызова [`lmx_sparse_kpu`](../../docs/core_catalog/bindings/math.lm2#L4175):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpu(input_n input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2874 (kpu)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2874)

  Источник: [lmx_sparse_grid_hw.h:38](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L38) · [sparse_grid_hw.c:2923](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2923)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_de3c2cb2f132d4a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/math.lm2#L4027)

  **Форма вызова [`lmx_sparse_kpu_order`](../../docs/core_catalog/bindings/math.lm2#L4027):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_kpu_order(input_l)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:3233 (kpu_order)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3233)

  Источник: [lmx_sparse_grid_hw.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L39) · [sparse_grid_hw.c:3255](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3255)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_36c3d264245cd136).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/math.lm2#L4426)

  **Форма вызова [`lmx_sparse_quad_rule_print`](../../docs/core_catalog/bindings/math.lm2#L4426):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_quad_rule_print(input_m input_n input_x input_w input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:3823 (quad_rule_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3823)

  Источник: [lmx_sparse_grid_hw.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L45) · [sparse_grid_hw.c:3845](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3845)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_4d71ee1acfcfe636).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L4097)

  **Форма вызова [`lmx_sparse_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L4097):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_rule_adjust(input_a input_b input_c input_d input_n input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5413 (rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5413)

  Источник: [lmx_sparse_grid_hw.h:67](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L67) · [sparse_grid_hw.c:5441](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b9402640310133f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/math.lm2#L4409)

  **Форма вызова [`lmx_sparse_rule_sort`](../../docs/core_catalog/bindings/math.lm2#L4409):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_rule_sort(input_m input_n input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5482 (rule_sort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5482)

  Источник: [lmx_sparse_grid_hw.h:69](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L69) · [sparse_grid_hw.c:5509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f9361a2476db9801).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6208)

  **Форма вызова [`lmx_stroud_rule_adjust`](../../docs/core_catalog/bindings/math.lm2#L6208):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_rule_adjust(input_a input_b input_c input_d input_order input_x input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21835 (rule_adjust)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21835)

  Источник: [lmx_stroud.h:225](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L225) · [stroud_rule.c:21868](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21868)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6b1e9ebcdcbfdfc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

<a id="example-capi_3f328afa80aba66f"></a>
### Пример: `math\integrate\lmx_sparse_cce_order`

Вычисление порядка экспоненциального правила Кленшоу — Кёртиса для уровня 3.

```lm2
Examples:
    usage:
        int: l 3
        return: int
        run:
            return: math\integrate\lmx_sparse_cce_order(l)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_sparse_grid_hw\Examples\usage\run()
```

Проверка ожидает нативный результат: `5`.

[Пример LMX](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2#L42) · [Проверка LMX](../../docs/core_catalog/bindings/base_sparse_grid_hw.help.lm2#L54)

Статус исполнения проверок: `NOT_RUN`.

В исходниках проверок заданы следующие варианты:

| Аргументы | Результат |
| --- | --- |
| `3` | `5` |
| `1` | `1` |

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

- [`math\integrate\lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/math.lm2#L3941)

  **Форма вызова [`lmx_sparse_fn_integral`](../../docs/core_catalog/bindings/math.lm2#L3941):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fn_integral(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:321 (fn_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-321)

  Источник: [lmx_sparse_grid_hw.h:12](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L12) · [sparse_grid_hw.c:343](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L343)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_d9a08dbbd164a0cd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_fn_value`](../../docs/core_catalog/bindings/math.lm2#L4371)

  **Форма вызова [`lmx_sparse_fn_value`](../../docs/core_catalog/bindings/math.lm2#L4371):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fn_value(input_d input_n input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:359 (fn_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-359)

  Источник: [lmx_sparse_grid_hw.h:13](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L13) · [sparse_grid_hw.c:381](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L381)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_243072d639cc1dc5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/math.lm2#L3946)

  **Форма вызова [`lmx_sparse_fu_integral`](../../docs/core_catalog/bindings/math.lm2#L3946):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fu_integral(input_d)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:407 (fu_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-407)

  Источник: [lmx_sparse_grid_hw.h:14](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L14) · [sparse_grid_hw.c:434](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L434)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f5494d257c69f42e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_fu_value`](../../docs/core_catalog/bindings/math.lm2#L4378)

  **Форма вызова [`lmx_sparse_fu_value`](../../docs/core_catalog/bindings/math.lm2#L4378):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_fu_value(input_d input_n input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:449 (fu_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-449)

  Источник: [lmx_sparse_grid_hw.h:15](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L15) · [sparse_grid_hw.c:471](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L471)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f034acd3ce33d027).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_get_seq`](../../docs/core_catalog/bindings/math.lm2#L3932)

  **Форма вызова [`lmx_sparse_get_seq`](../../docs/core_catalog/bindings/math.lm2#L3932):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_get_seq(input_d input_norm input_seq_num)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:503 (get_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-503)

  Источник: [lmx_sparse_grid_hw.h:16](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L16) · [sparse_grid_hw.c:547](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L547)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_825e28996303e99b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/math.lm2#L4048)

  **Форма вызова [`lmx_sparse_i4_choose`](../../docs/core_catalog/bindings/math.lm2#L4048):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_choose(input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1749 (i4_choose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1749)

  Источник: [lmx_sparse_grid_hw.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L22) · [sparse_grid_hw.c:1788](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1788)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_32d2ef686613e5ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L4037)

  **Форма вызова [`lmx_sparse_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L4037):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_factorial2(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1826 (i4_factorial2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1826)

  Источник: [lmx_sparse_grid_hw.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L23) · [sparse_grid_hw.c:1853](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1853)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_6a4ebd4d5476d844).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_max`](../../docs/core_catalog/bindings/math.lm2#L3966)

  **Форма вызова [`lmx_sparse_i4_max`](../../docs/core_catalog/bindings/math.lm2#L3966):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_max(input_i1 input_i2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1883 (i4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1883)

  Источник: [lmx_sparse_grid_hw.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L24) · [sparse_grid_hw.c:1905](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1905)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f1098ad99975f5bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_min`](../../docs/core_catalog/bindings/math.lm2#L3972)

  **Форма вызова [`lmx_sparse_i4_min`](../../docs/core_catalog/bindings/math.lm2#L3972):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_min(input_i1 input_i2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1926 (i4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1926)

  Источник: [lmx_sparse_grid_hw.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L25) · [sparse_grid_hw.c:1948](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1948)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_35f0ec3f3cabee4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/math.lm2#L3955)

  **Форма вызова [`lmx_sparse_i4_mop`](../../docs/core_catalog/bindings/math.lm2#L3955):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_mop(input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:1969 (i4_mop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-1969)

  Источник: [lmx_sparse_grid_hw.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L26) · [sparse_grid_hw.c:1995](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L1995)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_af88064caed3e68e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4_power`](../../docs/core_catalog/bindings/math.lm2#L3983)

  **Форма вызова [`lmx_sparse_i4_power`](../../docs/core_catalog/bindings/math.lm2#L3983):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4_power(input_i input_j)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2017 (i4_power)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2017)

  Источник: [lmx_sparse_grid_hw.h:27](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L27) · [sparse_grid_hw.c:2039](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2039)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_f2d8ab7c06fde24b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/math.lm2#L4543)

  **Форма вызова [`lmx_sparse_i4mat_print`](../../docs/core_catalog/bindings/math.lm2#L4543):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print(input_m input_n input_a input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2097 (i4mat_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2097)

  Источник: [lmx_sparse_grid_hw.h:28](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L28) · [sparse_grid_hw.c:2127](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2127)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b748b42163c8afa5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/math.lm2#L4528)

  **Форма вызова [`lmx_sparse_i4mat_print_some`](../../docs/core_catalog/bindings/math.lm2#L4528):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4mat_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2138 (i4mat_print_some)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2138)

  Источник: [lmx_sparse_grid_hw.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L29) · [sparse_grid_hw.c:2171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2171)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b34539324294eec9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/math.lm2#L4314)

  **Форма вызова [`lmx_sparse_i4vec_cum0_new`](../../docs/core_catalog/bindings/math.lm2#L4314):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_cum0_new(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2245 (i4vec_cum0_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2245)

  Источник: [lmx_sparse_grid_hw.h:31](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L31) · [sparse_grid_hw.c:2286](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2286)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_1d0abb9cdf9922b3).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/math.lm2#L4350)

  **Форма вызова [`lmx_sparse_i4vec_print`](../../docs/core_catalog/bindings/math.lm2#L4350):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_print(input_n input_a input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2309 (i4vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2309)

  Источник: [lmx_sparse_grid_hw.h:32](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L32) · [sparse_grid_hw.c:2337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2337)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_23a5d0bfa4e94e7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/math.lm2#L4297)

  **Форма вызова [`lmx_sparse_i4vec_product`](../../docs/core_catalog/bindings/math.lm2#L4297):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_product(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2356 (i4vec_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2356)

  Источник: [lmx_sparse_grid_hw.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L33) · [sparse_grid_hw.c:2394](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2394)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_c206b04bde242206).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4303)

  **Форма вызова [`lmx_sparse_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4303):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_sum(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2414 (i4vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2414)

  Источник: [lmx_sparse_grid_hw.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L34) · [sparse_grid_hw.c:2452](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2452)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_dc74f509b3ff66a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4357)

  **Форма вызова [`lmx_sparse_i4vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4357):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_i4vec_transpose_print(input_n input_a input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:2472 (i4vec_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-2472)

  Источник: [lmx_sparse_grid_hw.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L35) · [sparse_grid_hw.c:2509](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L2509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_39df382874b79cad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_num_seq`](../../docs/core_catalog/bindings/math.lm2#L4054)

  **Форма вызова [`lmx_sparse_num_seq`](../../docs/core_catalog/bindings/math.lm2#L4054):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_num_seq(input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:3310 (num_seq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3310)

  Источник: [lmx_sparse_grid_hw.h:40](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L40) · [sparse_grid_hw.c:3370](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3370)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_131b799265049547).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/math.lm2#L4644)

  **Форма вызова [`lmx_sparse_nwspgr`](../../docs/core_catalog/bindings/math.lm2#L4644):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_nwspgr(input_rule input_rule_order input_dim input_k input_r_size input_s_size input_nodes input_weights)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:3386 (nwspgr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3386)

  Источник: [lmx_sparse_grid_hw.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L41) · [sparse_grid_hw.c:3425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_8ef60fba332a9c76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/math.lm2#L4619)

  **Форма вызова [`lmx_sparse_nwspgr_size`](../../docs/core_catalog/bindings/math.lm2#L4619):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_nwspgr_size(input_rule_order input_dim input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:3705 (nwspgr_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3705)

  Источник: [lmx_sparse_grid_hw.h:44](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L44) · [sparse_grid_hw.c:3743](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L3743)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_40334215c1498655).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L4654)

  **Форма вызова [`lmx_sparse_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L4654):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8_uniform_01(input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:3884 (r8_uniform_01)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3884)

  Источник: [lmx_sparse_grid_hw.h:46](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L46)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_dfc10c309502fbe4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/math.lm2#L4286)

  **Форма вызова [`lmx_sparse_r8cvv_offset`](../../docs/core_catalog/bindings/math.lm2#L4286):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_offset(input_m input_nr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:3977 (r8cvv_offset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-3977)

  Источник: [lmx_sparse_grid_hw.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L47) · [sparse_grid_hw.c:4003](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_dded2b400a27c4fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/math.lm2#L4254)

  **Форма вызова [`lmx_sparse_r8cvv_print`](../../docs/core_catalog/bindings/math.lm2#L4254):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_print(input_mn input_a input_m input_roff input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4027 (r8cvv_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4027)

  Источник: [lmx_sparse_grid_hw.h:48](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L48) · [sparse_grid_hw.c:4055](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4055)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b7e47b9e7be4a1b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/math.lm2#L4218)

  **Форма вызова [`lmx_sparse_r8cvv_rget_new`](../../docs/core_catalog/bindings/math.lm2#L4218):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rget_new(input_mn input_a input_m input_roff input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4103 (r8cvv_rget_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4103)

  Источник: [lmx_sparse_grid_hw.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L49) · [sparse_grid_hw.c:4131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4131)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_8d6e703a8830ddf7).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/math.lm2#L4237)

  **Форма вызова [`lmx_sparse_r8cvv_rset`](../../docs/core_catalog/bindings/math.lm2#L4237):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8cvv_rset(input_mn input_a input_m input_roff input_i input_ai)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4164 (r8cvv_rset)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4164)

  Источник: [lmx_sparse_grid_hw.h:50](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L50) · [sparse_grid_hw.c:4192](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4192)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_87e59a5c74bba415).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4557)

  **Форма вызова [`lmx_sparse_r8mat_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4557):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_normal_01_new(input_m input_n input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4225 (r8mat_normal_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4225)

  Источник: [lmx_sparse_grid_hw.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L51) · [sparse_grid_hw.c:4265](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4265)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_d69cc6c96f475a19).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4501)

  **Форма вызова [`lmx_sparse_r8mat_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4501):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print(input_m input_n input_a input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4284 (r8mat_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4284)

  Источник: [lmx_sparse_grid_hw.h:52](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L52) · [sparse_grid_hw.c:4313](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4313)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_4a168f806e29c712).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/math.lm2#L4486)

  **Форма вызова [`lmx_sparse_r8mat_transpose_print_some`](../../docs/core_catalog/bindings/math.lm2#L4486):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_transpose_print_some(input_m input_n input_a input_ilo input_jlo input_ihi input_jhi input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4324 (r8mat_transpose_print_some)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4324)

  Источник: [lmx_sparse_grid_hw.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L53) · [sparse_grid_hw.c:4354](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4354)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_26cf9f010176a88f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4564)

  **Форма вызова [`lmx_sparse_r8mat_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4564):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8mat_uniform_01_new(input_m input_n input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4422 (r8mat_uniform_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4422)

  Источник: [lmx_sparse_grid_hw.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L55) · [sparse_grid_hw.c:4475](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4475)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_79507666fe5f37b4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/math.lm2#L4135)

  **Форма вызова [`lmx_sparse_r8vec_copy`](../../docs/core_catalog/bindings/math.lm2#L4135):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_copy(input_n input_a1 input_a2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4513 (r8vec_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4513)

  Источник: [lmx_sparse_grid_hw.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L56) · [sparse_grid_hw.c:4541](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4541)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_2d856230c5e48b71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/math.lm2#L4463)

  **Форма вызова [`lmx_sparse_r8vec_direct_product`](../../docs/core_catalog/bindings/math.lm2#L4463):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4556 (r8vec_direct_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4556)

  Источник: [lmx_sparse_grid_hw.h:57](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L57) · [sparse_grid_hw.c:4653](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4653)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_70a197e5934a0973).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/math.lm2#L4445)

  **Форма вызова [`lmx_sparse_r8vec_direct_product2`](../../docs/core_catalog/bindings/math.lm2#L4445):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_direct_product2(input_factor_index input_factor_order input_factor_value input_factor_num input_point_num input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4729 (r8vec_direct_product2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4729)

  Источник: [lmx_sparse_grid_hw.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L59) · [sparse_grid_hw.c:4826](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4826)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_c51bfc183c00966c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L4123)

  **Форма вызова [`lmx_sparse_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L4123):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_dot_product(input_n input_a1 input_a2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4900 (r8vec_dot_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4900)

  Источник: [lmx_sparse_grid_hw.h:61](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L61) · [sparse_grid_hw.c:4924](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4924)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_9ac12f74d9bc8647).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4578)

  **Форма вызова [`lmx_sparse_r8vec_normal_01_new`](../../docs/core_catalog/bindings/math.lm2#L4578):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_normal_01_new(input_n input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:4943 (r8vec_normal_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-4943)

  Источник: [lmx_sparse_grid_hw.h:62](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L62) · [sparse_grid_hw.c:4983](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L4983)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_df9e8b5ad8dfe5d4).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L4267)

  **Форма вызова [`lmx_sparse_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L4267):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_print(input_n input_a input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5141 (r8vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5141)

  Источник: [lmx_sparse_grid_hw.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L63) · [sparse_grid_hw.c:5169](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5169)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_59e36911b4825f45).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4109)

  **Форма вызова [`lmx_sparse_r8vec_sum`](../../docs/core_catalog/bindings/math.lm2#L4109):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_sum(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5188 (r8vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5188)

  Источник: [lmx_sparse_grid_hw.h:64](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L64) · [sparse_grid_hw.c:5216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5216)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_1e1fc2a0f21cba3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4274)

  **Форма вызова [`lmx_sparse_r8vec_transpose_print`](../../docs/core_catalog/bindings/math.lm2#L4274):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_transpose_print(input_n input_a input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5236 (r8vec_transpose_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5236)

  Источник: [lmx_sparse_grid_hw.h:65](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L65) · [sparse_grid_hw.c:5275](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5275)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_c275a9d34f8ccf4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4584)

  **Форма вызова [`lmx_sparse_r8vec_uniform_01_new`](../../docs/core_catalog/bindings/math.lm2#L4584):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_r8vec_uniform_01_new(input_n input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5308 (r8vec_uniform_01_new)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5308)

  Источник: [lmx_sparse_grid_hw.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L66) · [sparse_grid_hw.c:5369](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5369)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_b451e74d53563739).

  **По теме:** [DevDocs: Управление памятью в C: по теме](https://devdocs.io/c/memory) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/math.lm2#L4602)

  **Форма вызова [`lmx_sparse_sort_heap_external`](../../docs/core_catalog/bindings/math.lm2#L4602):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_sort_heap_external(input_n input_indx input_i input_j input_isgn)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5597 (sort_heap_external)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5597)

  Источник: [lmx_sparse_grid_hw.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L70) · [sparse_grid_hw.c:5657](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5657)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_2e76b0db8c0f4d12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/math.lm2#L4394)

  **Форма вызова [`lmx_sparse_symmetric_sparse_size`](../../docs/core_catalog/bindings/math.lm2#L4394):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_symmetric_sparse_size(input_nr input_dim input_nodes input_x0)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5791 (symmetric_sparse_size)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5791)

  Источник: [lmx_sparse_grid_hw.h:71](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L71) · [sparse_grid_hw.c:5820](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5820)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_aef59598771a4dfc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/math.lm2#L4337)

  **Форма вызова [`lmx_sparse_tensor_product`](../../docs/core_catalog/bindings/math.lm2#L4337):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_tensor_product(input_d input_order1d input_n1d input_x1d input_w1d input_n input_xnd input_wnd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5862 (tensor_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5862)

  Источник: [lmx_sparse_grid_hw.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L72) · [sparse_grid_hw.c:5903](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5903)

  [Полная справка](../../docs/core_catalog/bindings/help/base_sparse_grid_hw.ru.md#method-capi_2e10068388e92b71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Sparse grid (англ.)](https://en.wikipedia.org/wiki/Sparse_grid) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: sparse_grid_hw](https://people.sc.fsu.edu/~jburkardt/c_src/sparse_grid_hw/sparse_grid_hw.html)

- [`math\integrate\lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/math.lm2#L4200)

  **Форма вызова [`lmx_sparse_tensor_product_cell`](../../docs/core_catalog/bindings/math.lm2#L4200):**

  ```lm2
  math\integrate\sparse_grid_hw\lmx_sparse_tensor_product_cell(input_nc input_xc input_wc input_dim input_nr input_roff input_np input_xp input_wp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [sparse_grid_hw.c:5950 (tensor_product_cell)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsparse_grid_hw%2Fsparse_grid_hw.c&lang=ru#line-5950)

  Источник: [lmx_sparse_grid_hw.h:74](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_sparse_grid_hw.h#L74) · [sparse_grid_hw.c:5993](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/sparse_grid_hw/sparse_grid_hw.c#L5993)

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

- [`math\integrate\c99_quad_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3084)

  inf=1: [связанный,+бесконечность); inf=-1: (-бесконечность,связка]; inf=2: вся реальная строка.

  **Форма вызова [`c99_quad_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3084):**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqagi(input_func input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [quadrature_api.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-35)

  Источник: [c99_quad.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L22) · [c99_quad.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L23)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_7b935e9c40a7af12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\c99_quad_dqags`](../../docs/core_catalog/bindings/math.lm2#L3038)

  Простые callback, соответствующие предлагаемому интерфейсу; используйте lmx_quadpack_*, когда callback требуются пользовательские данные. Недопустимые argument возвращают NAN и ier=6 при предоставлении.

  **Форма вызова [`c99_quad_dqags`](../../docs/core_catalog/bindings/math.lm2#L3038):**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqags(input_func input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [quadrature_api.c:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-24)

  Источник: [c99_quad.h:17](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L17) · [c99_quad.h:20](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L20)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_38c8a21c4af2c115).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\c99_quad_dqk21`](../../docs/core_catalog/bindings/math.lm2#L3059)

  Собственная подпрограмма точки CQUADPACK 21 называется G_K21, а не dqk21.

  **Форма вызова [`c99_quad_dqk21`](../../docs/core_catalog/bindings/math.lm2#L3059):**

  ```lm2
  math\integrate\cquadpack\c99_quad_dqk21(input_func input_a input_b input_abserr input_resabs input_resasc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [quadrature_api.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-46)

  Источник: [c99_quad.h:25](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L25) · [c99_quad.h:26](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L26)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_54d41e5bca757aee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/math.lm2#L3103)

  Детерминированная квадратура Соболя на [0,1]^dim; нет вероятностной оценки ошибки. Эта удобная оболочка намеренно ограничивает яркость до 40; родной Соболь поддерживает до 1111. Недопустимые argument/результаты с неконечным подынтегральным выражением возвращают NAN. Первая выборка представляет собой полностью нулевую точку, поэтому особенности конечной точки требуют внимания.

  **Форма вызова [`c99_quad_qmc_sobol`](../../docs/core_catalog/bindings/math.lm2#L3103):**

  ```lm2
  math\integrate\cquadpack\c99_quad_qmc_sobol(input_func input_dim input_num_samples input_userdata)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [quadrature_api.c:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fsrc%2Fquadrature%2Fquadrature_api.c&lang=ru#line-59)

  Источник: [c99_quad.h:29](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L29) · [c99_quad.h:34](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/c99_quad.h#L34)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_bfe184924f58ef50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqag`](../../docs/core_catalog/bindings/math.lm2#L3313)

  **Форма вызова [`lmx_quadpack_dqag`](../../docs/core_catalog/bindings/math.lm2#L3313):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqag(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqag.c:37 (dqag)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqag.c&lang=ru#line-37)

  Источник: [lmx_quadpack.h:45](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L45)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_a382b3fa4037ba3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqage`](../../docs/core_catalog/bindings/math.lm2#L3343)

  **Форма вызова [`lmx_quadpack_dqage`](../../docs/core_catalog/bindings/math.lm2#L3343):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqage(input_f input_a input_b input_epsabs input_epsrel input_irule input_abserr input_neval input_ier input_last input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqage.c:29 (dqage)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqage.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:47](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L47)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_219e355f12062827).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3758)

  **Форма вызова [`lmx_quadpack_dqagi`](../../docs/core_catalog/bindings/math.lm2#L3758):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqagi(input_f input_bound input_inf input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqagi.c:38 (dqagi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagi.c&lang=ru#line-38)

  Источник: [lmx_quadpack.h:37](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L37)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_9389898cca6fcde1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/math.lm2#L3654)

  **Форма вызова [`lmx_quadpack_dqagp`](../../docs/core_catalog/bindings/math.lm2#L3654):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqagp(input_f input_a input_b input_npts2 input_points input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqagp.c:35 (dqagp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqagp.c&lang=ru#line-35)

  Источник: [lmx_quadpack.h:41](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L41)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_72153020ea6b03ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqags`](../../docs/core_catalog/bindings/math.lm2#L3417)

  **Форма вызова [`lmx_quadpack_dqags`](../../docs/core_catalog/bindings/math.lm2#L3417):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqags(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqags.c:29 (dqags)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqags.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:39](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L39)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_81215fa712490452).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/math.lm2#L3231)

  **Форма вызова [`lmx_quadpack_dqawc`](../../docs/core_catalog/bindings/math.lm2#L3231):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawc(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqawc.c:25 (dqawc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawc.c&lang=ru#line-25)

  Источник: [lmx_quadpack.h:82](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L82)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_440b608fb8f9d7e0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/math.lm2#L3245)

  **Форма вызова [`lmx_quadpack_dqawce`](../../docs/core_catalog/bindings/math.lm2#L3245):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawce(input_f input_a input_b input_c input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqawce.c:25 (dqawce)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawce.c&lang=ru#line-25)

  Источник: [lmx_quadpack.h:84](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L84)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_0f4ff5e7194ca835).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/math.lm2#L3624)

  **Форма вызова [`lmx_quadpack_dqawf`](../../docs/core_catalog/bindings/math.lm2#L3624):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawf(input_f input_a input_omega input_integr input_epsabs input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqawf.c:26 (dqawf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawf.c&lang=ru#line-26)

  Источник: [lmx_quadpack.h:66](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L66)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_1fbd99f93a607102).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/math.lm2#L3598)

  **Форма вызова [`lmx_quadpack_dqawfe`](../../docs/core_catalog/bindings/math.lm2#L3598):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawfe(input_f input_a input_omega input_integr input_epsabs input_limlst input_maxp1 input_abserr input_neval input_ier input_rslst input_erlist input_ierlst input_chebmo input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqawfe.c:29 (dqawfe)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawfe.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:63](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L63)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_aafa8fef1ef45378).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/math.lm2#L3498)

  **Форма вызова [`lmx_quadpack_dqawo`](../../docs/core_catalog/bindings/math.lm2#L3498):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawo(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqawo.c:6 (dqawo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawo.c&lang=ru#line-6)

  Источник: [lmx_quadpack.h:68](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L68)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_e6e672d3c4396ba9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/math.lm2#L3375)

  **Форма вызова [`lmx_quadpack_dqaws`](../../docs/core_catalog/bindings/math.lm2#L3375):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqaws(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqaws.c:29 (dqaws)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqaws.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:70](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L70)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_a4952e18580db977).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/math.lm2#L3391)

  **Форма вызова [`lmx_quadpack_dqawse`](../../docs/core_catalog/bindings/math.lm2#L3391):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqawse(input_f input_a input_b input_alfa input_beta input_wgtfunc input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqawse.c:29 (dqawse)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqawse.c&lang=ru#line-29)

  Источник: [lmx_quadpack.h:72](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L72)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_b02dabc0d587e44b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/math.lm2#L3560)

  **Форма вызова [`lmx_quadpack_dqc25c`](../../docs/core_catalog/bindings/math.lm2#L3560):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25c(input_f input_a input_b input_c input_abserr input_krul input_neval input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqc25c.c:23 (dqc25c)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25c.c&lang=ru#line-23)

  Источник: [lmx_quadpack.h:80](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L80)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_cd789348e974e9da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/math.lm2#L3536)

  **Форма вызова [`lmx_quadpack_dqc25o`](../../docs/core_catalog/bindings/math.lm2#L3536):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25o(input_f input_a input_b input_omega input_integr input_nrmom input_maxp1 input_ksave input_abserr input_neval input_resabs input_resasc input_momcom input_chebmo input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqc25o.c:5 (dqc25o)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25o.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:56](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L56)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_7aa5e37a0eea92f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/math.lm2#L3285)

  **Форма вызова [`lmx_quadpack_dqc25s`](../../docs/core_catalog/bindings/math.lm2#L3285):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqc25s(input_f input_a input_b input_bl input_br input_alfa input_beta input_ri input_rj input_rg input_rh input_abserr input_resasc input_wgtfunc input_nev input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqc25s.c:3 (dqc25s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqc25s.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:77](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L77)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_ac5d8c554e2f2dc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/math.lm2#L3853)

  **Форма вызова [`lmx_quadpack_dqcheb`](../../docs/core_catalog/bindings/math.lm2#L3853):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqcheb(input_x input_fval input_cheb12 input_cheb24)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqcheb.c:3 (dqcheb)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqcheb.c&lang=ru#line-3)

  Источник: [lmx_quadpack.h:55](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L55)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_cc67f6ee532b4a27).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqext`](../../docs/core_catalog/bindings/math.lm2#L3838)

  **Форма вызова [`lmx_quadpack_dqext`](../../docs/core_catalog/bindings/math.lm2#L3838):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqext(input_n input_epstab input_abserr input_res3la input_nres)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqext.c:4 (dqext)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqext.c&lang=ru#line-4)

  Источник: [lmx_quadpack.h:33](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L33) · [dqext.c:4](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/cquadpack/src/dqext.c#L4)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_77bfb95c3e90f9c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/math.lm2#L3468)

  **Форма вызова [`lmx_quadpack_dqfour`](../../docs/core_catalog/bindings/math.lm2#L3468):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqfour(input_f input_a input_b input_omega input_integr input_epsabs input_epsrel input_icall input_maxp1 input_abserr input_neval input_ier input_momcom input_chebmo input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqfour.c:33 (dqfour)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqfour.c&lang=ru#line-33)

  Источник: [lmx_quadpack.h:59](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L59)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_09e8995e5e6c6360).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/math.lm2#L3124)

  **Форма вызова [`lmx_quadpack_dqmomo`](../../docs/core_catalog/bindings/math.lm2#L3124):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqmomo(input_alfa input_beta input_ri input_rj input_rg input_rh input_wgtfunc)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqmomo.c:5 (dqmomo)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqmomo.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:75](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L75)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_02c064fd694cb0a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqng`](../../docs/core_catalog/bindings/math.lm2#L3430)

  **Форма вызова [`lmx_quadpack_dqng`](../../docs/core_catalog/bindings/math.lm2#L3430):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqng(input_f input_a input_b input_epsabs input_epsrel input_abserr input_neval input_ier input_user_data)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqng.c:5 (dqng)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqng.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:43](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L43)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_aae7fd6985114d60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/math.lm2#L3203)

  **Форма вызова [`lmx_quadpack_dqsort`](../../docs/core_catalog/bindings/math.lm2#L3203):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqsort(input_limit input_last input_maxerr input_ermax input_elist input_iord input_nrmax)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqsort.c:5 (dqsort)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqsort.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:35](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L35)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_60c93f9fa0e1d57b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/math.lm2#L3163)

  **Пример LMX:**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgtc(3.0 1.0 0.0 0.0 0.0 0)
  ```

  Пример из справки компонента, составленный по исходникам. Ожидаемый результат: 0.5. Пример не запускался (NOT_RUN).

  **Форма вызова [`lmx_quadpack_dqwgtc`](../../docs/core_catalog/bindings/math.lm2#L3163):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgtc(input_x input_c input_p2 input_p3 input_p4 input_kp)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqwgt.c:5 (dqwgtc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-5)

  Источник: [lmx_quadpack.h:49](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L49)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_1ac1cfcc2ebda39f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/math.lm2#L3182)

  **Форма вызова [`lmx_quadpack_dqwgto`](../../docs/core_catalog/bindings/math.lm2#L3182):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgto(input_x input_omega input_p2 input_p3 input_p4 input_integr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqwgt.c:10 (dqwgto)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-10)

  Источник: [lmx_quadpack.h:51](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L51)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_fd00fcd6e99cabca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

- [`math\integrate\lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/math.lm2#L3144)

  **Форма вызова [`lmx_quadpack_dqwgts`](../../docs/core_catalog/bindings/math.lm2#L3144):**

  ```lm2
  math\integrate\cquadpack\lmx_quadpack_dqwgts(input_x input_a input_b input_alpha input_beta input_integr)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [dqwgt.c:21 (dqwgts)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcquadpack%2Fsrc%2Fdqwgt.c&lang=ru#line-21)

  Источник: [lmx_quadpack.h:53](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_quadpack.h#L53)

  [Полная справка](../../docs/core_catalog/bindings/help/base_cquadpack.ru.md#method-capi_33fa07ad58d3ad1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: QUADPACK (англ.)](https://en.wikipedia.org/wiki/QUADPACK) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Репозиторий: cquadpack](https://github.com/ESSS/cquadpack)

<a id="example-capi_1ac1cfcc2ebda39f"></a>
### Пример: `math\integrate\lmx_quadpack_dqwgtc`

Вычисление веса Коши 1/(x-c) при x=3 и c=1.

```lm2
Examples:
    usage:
        double: x 3.0
        double: c 1.0
        double: p2 0.0
        double: p3 0.0
        double: p4 0.0
        int: kp 0
        return: double
        run:
            return: math\integrate\lmx_quadpack_dqwgtc(x c p2 p3 p4 kp)
```

С этими начальными значениями вызов в CODE:

```lm2
C99Help_base_cquadpack\Examples\usage\run()
```

Проверка ожидает нативный результат: `0.5`.

[Пример LMX](../../docs/core_catalog/bindings/base_cquadpack.help.lm2#L47) · [Проверка LMX](../../docs/core_catalog/bindings/base_cquadpack.help.lm2#L59)

Статус исполнения проверок: `NOT_RUN`.

<a id="purpose-moments"></a>
## Моменты, мономы и точные интегралы

Точные интегралы мономов и объёмы областей позволяют проверять численное правило на функциях с известным ответом.

| Аргументы | Назначение и использование |
| --- | --- |
| `expon`, `dim_num`, `n` | Показатели монома по координатам и размерность области. |
| `x`, `y`, `z`, `v`, `point_num` | Точки вычисления и их число либо вершины области. |
| `alpha`, `beta`, `r`, `r1`, `r2`, `theta1`, `theta2`, `h` | Параметры веса и геометрии; углы секторов — в радианах. |

- [`math\integrate\lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6247)

  **Форма вызова [`lmx_stroud_c1_geg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6247):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_geg_monomial_integral(input_alpha input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1232 (c1_geg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1232)

  Источник: [lmx_stroud.h:22](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L22) · [stroud_rule.c:1264](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1264)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_d30265383ff5ca27).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6235)

  **Форма вызова [`lmx_stroud_c1_jac_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6235):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_jac_monomial_integral(input_alpha input_beta input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1313 (c1_jac_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1313)

  Источник: [lmx_stroud.h:23](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L23) · [stroud_rule.c:1339](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1339)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1bdab8dbd676df1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5101)

  **Форма вызова [`lmx_stroud_c1_leg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5101):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_c1_leg_monomial_integral(input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:1395 (c1_leg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-1395)

  Источник: [lmx_stroud.h:24](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L24) · [stroud_rule.c:1425](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L1425)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_cf09a54c2f25b567).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4828)

  **Форма вызова [`lmx_stroud_ellipse_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4828):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_area_2d(input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6615 (ellipse_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6615)

  Источник: [lmx_stroud.h:94](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L94) · [stroud_rule.c:6641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6641)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b6d5faaaa754c9b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6486)

  **Форма вызова [`lmx_stroud_ep1_glg_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L6486):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ep1_glg_monomial_integral(input_expon input_alpha)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:11689 (ep1_glg_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11689)

  Источник: [lmx_stroud.h:131](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L131) · [stroud_rule.c:11722](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11722)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_832770604fa2bd8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5106)

  **Форма вызова [`lmx_stroud_ep1_lag_monomial_integral`](../../docs/core_catalog/bindings/math.lm2#L5106):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ep1_lag_monomial_integral(input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:11741 (ep1_lag_monomial_integral)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-11741)

  Источник: [lmx_stroud.h:132](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L132) · [stroud_rule.c:11771](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L11771)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_46d810aa43eb3a4b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4910)

  **Форма вызова [`lmx_stroud_lens_half_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4910):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_area_2d(input_r input_theta1 input_theta2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:16977 (lens_half_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16977)

  Источник: [lmx_stroud.h:170](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L170) · [stroud_rule.c:17004](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17004)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_135a24308bbb4716).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4961)

  **Форма вызова [`lmx_stroud_lens_half_h_area_2d`](../../docs/core_catalog/bindings/math.lm2#L4961):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_h_area_2d(input_r input_h)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17026 (lens_half_h_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17026)

  Источник: [lmx_stroud.h:171](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L171) · [stroud_rule.c:17059](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17059)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_354fd849422721c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/math.lm2#L5002)

  **Форма вызова [`lmx_stroud_lens_half_w_area_2d`](../../docs/core_catalog/bindings/math.lm2#L5002):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_w_area_2d(input_r input_w)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17093 (lens_half_w_area_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17093)

  Источник: [lmx_stroud.h:172](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L172) · [stroud_rule.c:17124](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17124)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_176d780814271bbe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/math.lm2#L7365)

  **Форма вызова [`lmx_stroud_monomial_value`](../../docs/core_catalog/bindings/math.lm2#L7365):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_monomial_value(input_dim_num input_point_num input_x input_expon)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17162 (monomial_value)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17162)

  Источник: [lmx_stroud.h:173](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L173) · [stroud_rule.c:17194](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17194)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_9a3a7e6df36aa051).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5307)

  **Форма вызова [`lmx_stroud_octahedron_unit_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L5307):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_octahedron_unit_volume_nd(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17324 (octahedron_unit_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17324)

  Источник: [lmx_stroud.h:175](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L175) · [stroud_rule.c:17350](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17350)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_8c758c9e35d8c67a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L5049)

  **Форма вызова [`lmx_stroud_parallelipiped_volume_3d`](../../docs/core_catalog/bindings/math.lm2#L5049):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_3d(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17371 (parallelipiped_volume_3d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17371)

  Источник: [lmx_stroud.h:176](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L176) · [stroud_rule.c:17393](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17393)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3dffc84cf54a6eda).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6583)

  **Форма вызова [`lmx_stroud_parallelipiped_volume_nd`](../../docs/core_catalog/bindings/math.lm2#L6583):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_parallelipiped_volume_nd(input_n input_v)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17416 (parallelipiped_volume_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17416)

  Источник: [lmx_stroud.h:177](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L177) · [stroud_rule.c:17438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17438)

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

- [`math\integrate\lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/math.lm2#L4834)

  **Форма вызова [`lmx_stroud_ellipse_circumference_2d`](../../docs/core_catalog/bindings/math.lm2#L4834):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_circumference_2d(input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6657 (ellipse_circumference_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6657)

  Источник: [lmx_stroud.h:95](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L95) · [stroud_rule.c:6707](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6707)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_1d7a5a3499cf6da3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/math.lm2#L4840)

  **Форма вызова [`lmx_stroud_ellipse_eccentricity_2d`](../../docs/core_catalog/bindings/math.lm2#L4840):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ellipse_eccentricity_2d(input_r1 input_r2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:6754 (ellipse_eccentricity_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-6754)

  Источник: [lmx_stroud.h:96](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L96) · [stroud_rule.c:6780](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L6780)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_98e3616312addd46).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/math.lm2#L5282)

  **Форма вызова [`lmx_stroud_i4_factorial`](../../docs/core_catalog/bindings/math.lm2#L5282):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_factorial(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13505 (i4_factorial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13505)

  Источник: [lmx_stroud.h:157](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L157) · [stroud_rule.c:13531](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13531)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_55c7d37256505edc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L5288)

  **Форма вызова [`lmx_stroud_i4_factorial2`](../../docs/core_catalog/bindings/math.lm2#L5288):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_factorial2(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13563 (i4_factorial2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13563)

  Источник: [lmx_stroud.h:158](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L158) · [stroud_rule.c:13590](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13590)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_686766daeca40dcd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_max`](../../docs/core_catalog/bindings/math.lm2#L5117)

  **Форма вызова [`lmx_stroud_i4_max`](../../docs/core_catalog/bindings/math.lm2#L5117):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_max(input_i1 input_i2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13619 (i4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13619)

  Источник: [lmx_stroud.h:159](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L159) · [stroud_rule.c:13641](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13641)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_ec4b8edab8b710f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_min`](../../docs/core_catalog/bindings/math.lm2#L5123)

  **Форма вызова [`lmx_stroud_i4_min`](../../docs/core_catalog/bindings/math.lm2#L5123):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_min(input_i1 input_i2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13662 (i4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13662)

  Источник: [lmx_stroud.h:160](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L160) · [stroud_rule.c:13684](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13684)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_6da25bda5604ac78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4_power`](../../docs/core_catalog/bindings/math.lm2#L5143)

  **Форма вызова [`lmx_stroud_i4_power`](../../docs/core_catalog/bindings/math.lm2#L5143):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4_power(input_i input_j)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13705 (i4_power)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13705)

  Источник: [lmx_stroud.h:161](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L161) · [stroud_rule.c:13727](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13727)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_79b18c5f020905a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L7042)

  **Форма вызова [`lmx_stroud_i4vec_sum`](../../docs/core_catalog/bindings/math.lm2#L7042):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4vec_sum(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13785 (i4vec_sum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13785)

  Источник: [lmx_stroud.h:162](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L162) · [stroud_rule.c:13823](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13823)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_70de51bb5a33c4ea).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/math.lm2#L7052)

  **Форма вызова [`lmx_stroud_i4vec_zero`](../../docs/core_catalog/bindings/math.lm2#L7052):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_i4vec_zero(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13843 (i4vec_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13843)

  Источник: [lmx_stroud.h:163](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L163) · [stroud_rule.c:13873](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13873)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dbf365fb3b64ed62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/math.lm2#L7421)

  **Форма вызова [`lmx_stroud_ksub_next2`](../../docs/core_catalog/bindings/math.lm2#L7421):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_ksub_next2(input_n input_k input_a input_in input_iout)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:13886 (ksub_next2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-13886)

  Источник: [lmx_stroud.h:164](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L164) · [stroud_rule.c:13938](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L13938)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_98eb53ce6a889d55).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/math.lm2#L7706)

  **Форма вызова [`lmx_stroud_lens_half_2d`](../../docs/core_catalog/bindings/math.lm2#L7706):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_lens_half_2d(input_func input_center input_r input_theta1 input_theta2 input_order)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:16796 (lens_half_2d)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-16796)

  Источник: [lmx_stroud.h:168](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L168) · [stroud_rule.c:16848](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L16848)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_688a31987eff7ef5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6295)

  **Форма вызова [`lmx_stroud_octahedron_unit_nd`](../../docs/core_catalog/bindings/math.lm2#L6295):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_octahedron_unit_nd(input_func input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:17234 (octahedron_unit_nd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-17234)

  Источник: [lmx_stroud.h:174](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L174) · [stroud_rule.c:17272](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L17272)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2fac9c4d461dade6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/math.lm2#L6463)

  **Форма вызова [`lmx_stroud_qmdpt`](../../docs/core_catalog/bindings/math.lm2#L6463):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_qmdpt(input_func input_n input_nsub)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:19594 (qmdpt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19594)

  Источник: [lmx_stroud.h:197](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L197) · [stroud_rule.c:19628](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L19628)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_91fbaec1439513f6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/math.lm2#L5011)

  **Форма вызова [`lmx_stroud_r8_asin`](../../docs/core_catalog/bindings/math.lm2#L5011):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_asin(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:19991 (r8_asin)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-19991)

  Источник: [lmx_stroud.h:204](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L204) · [stroud_rule.c:20022](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20022)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_06d730f60840ade4).

  **По теме:** [DevDocs: asin (связанная операция C)](https://devdocs.io/c/numeric/math/asin) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/math.lm2#L5339)

  **Форма вызова [`lmx_stroud_r8_choose`](../../docs/core_catalog/bindings/math.lm2#L5339):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_choose(input_n input_k)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:20040 (r8_choose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20040)

  Источник: [lmx_stroud.h:205](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L205) · [stroud_rule.c:20079](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20079)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_dafb17e3da67d36c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/math.lm2#L5313)

  **Форма вызова [`lmx_stroud_r8_factorial`](../../docs/core_catalog/bindings/math.lm2#L5313):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_factorial(input_n)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:20117 (r8_factorial)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20117)

  Источник: [lmx_stroud.h:206](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L206) · [stroud_rule.c:20143](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20143)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_878fdb997abdcda7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/math.lm2#L4783)

  **Форма вызова [`lmx_stroud_r8_hyper_2f1`](../../docs/core_catalog/bindings/math.lm2#L4783):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_hyper_2f1(input_a input_b input_c input_x)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:20165 (r8_hyper_2f1)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20165)

  Источник: [lmx_stroud.h:207](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L207) · [stroud_rule.c:20213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20213)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_df817a91b497b93a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/math.lm2#L5132)

  **Форма вызова [`lmx_stroud_r8_mop`](../../docs/core_catalog/bindings/math.lm2#L5132):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_mop(input_i)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:20622 (r8_mop)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20622)

  Источник: [lmx_stroud.h:208](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L208) · [stroud_rule.c:20648](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20648)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a8f58ed01db375c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/math.lm2#L5020)

  **Форма вызова [`lmx_stroud_r8_psi`](../../docs/core_catalog/bindings/math.lm2#L5020):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_psi(input_xx)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:20670 (r8_psi)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20670)

  Источник: [lmx_stroud.h:209](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L209) · [stroud_rule.c:20716](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20716)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_594e080715f4c13e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/math.lm2#L8183)

  **Форма вызова [`lmx_stroud_r8_swap`](../../docs/core_catalog/bindings/math.lm2#L8183):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_swap(input_x input_y)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:20913 (r8_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20913)

  Источник: [lmx_stroud.h:210](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L210) · [stroud_rule.c:20935](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20935)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe1904e4d45e6e4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/math.lm2#L8195)

  **Форма вызова [`lmx_stroud_r8_swap3`](../../docs/core_catalog/bindings/math.lm2#L8195):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_swap3(input_x input_y input_z)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:20952 (r8_swap3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-20952)

  Источник: [lmx_stroud.h:211](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L211) · [stroud_rule.c:20984](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L20984)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_b372d6b809fb2caf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L8205)

  **Форма вызова [`lmx_stroud_r8_uniform_01`](../../docs/core_catalog/bindings/math.lm2#L8205):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8_uniform_01(input_seed)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21002 (r8_uniform_01)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21002)

  Источник: [lmx_stroud.h:212](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L212) · [stroud_rule.c:21047](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21047)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_113be0e0bd81cd96).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/math.lm2#L6703)

  **Форма вызова [`lmx_stroud_r8ge_det`](../../docs/core_catalog/bindings/math.lm2#L6703):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8ge_det(input_n input_a_lu input_pivot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21075 (r8ge_det)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21075)

  Источник: [lmx_stroud.h:213](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L213) · [stroud_rule.c:21113](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21113)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_78311f7283ee1eaa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/math.lm2#L6716)

  **Форма вызова [`lmx_stroud_r8ge_fa`](../../docs/core_catalog/bindings/math.lm2#L6716):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8ge_fa(input_n input_a input_pivot)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21140 (r8ge_fa)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21140)

  Источник: [lmx_stroud.h:214](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L214) · [stroud_rule.c:21183](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21183)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_3654498da42fab71).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L6603)

  **Форма вызова [`lmx_stroud_r8vec_dot_product`](../../docs/core_catalog/bindings/math.lm2#L6603):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_dot_product(input_n input_a1 input_a2)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21282 (r8vec_dot_product)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21282)

  Источник: [lmx_stroud.h:215](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L215) · [stroud_rule.c:21310](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21310)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_291939d55f6b2d0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/math.lm2#L6846)

  **Форма вызова [`lmx_stroud_r8vec_even_select`](../../docs/core_catalog/bindings/math.lm2#L6846):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_even_select(input_n input_xlo input_xhi input_ival)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21329 (r8vec_even_select)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21329)

  Источник: [lmx_stroud.h:216](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L216) · [stroud_rule.c:21359](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21359)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_a83af54682d689ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/math.lm2#L6562)

  **Форма вызова [`lmx_stroud_r8vec_mirror_next`](../../docs/core_catalog/bindings/math.lm2#L6562):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_mirror_next(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21387 (r8vec_mirror_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21387)

  Источник: [lmx_stroud.h:217](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L217) · [stroud_rule.c:21465](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21465)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_7385b5e6bc48357d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L6729)

  **Форма вызова [`lmx_stroud_r8vec_print`](../../docs/core_catalog/bindings/math.lm2#L6729):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_print(input_n input_a input_title)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21517 (r8vec_print)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21517)

  Источник: [lmx_stroud.h:218](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L218) · [stroud_rule.c:21545](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21545)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_03e5a330d4dbcb28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6572)

  **Форма вызова [`lmx_stroud_r8vec_zero`](../../docs/core_catalog/bindings/math.lm2#L6572):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_r8vec_zero(input_n input_a)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21564 (r8vec_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21564)

  Источник: [lmx_stroud.h:219](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L219) · [stroud_rule.c:21594](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21594)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_fe3874572f45b73b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/math.lm2#L8172)

  **Форма вызова [`lmx_stroud_s_len_trim`](../../docs/core_catalog/bindings/math.lm2#L8172):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_s_len_trim(input_s)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:21899 (s_len_trim)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-21899)

  Источник: [lmx_stroud.h:227](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L227) · [stroud_rule.c:21925](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L21925)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_2db24fdd5bc2ff0a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/math.lm2#L7108)

  **Форма вызова [`lmx_stroud_subset_gray_next`](../../docs/core_catalog/bindings/math.lm2#L7108):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_subset_gray_next(input_n input_a input_more input_ncard input_iadd)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:26724 (subset_gray_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-26724)

  Источник: [lmx_stroud.h:279](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L279) · [stroud_rule.c:26791](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L26791)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_db077263fe2bcc74).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

- [`math\integrate\lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/math.lm2#L7403)

  **Форма вызова [`lmx_stroud_vec_lex_next`](../../docs/core_catalog/bindings/math.lm2#L7403):**

  ```lm2
  math\integrate\stroud_rule\lmx_stroud_vec_lex_next(input_dim_num input_base input_a input_more)
  ```

  Форма вызова передаёт уже инициализированные native значения в DATA адаптера. Имена с префиксом input_ обозначают значения именно тех type, которые перечислены выше; сами эти имена не выделяют ресурсы и не определяют lifetime pointer.

  **Реализация C:** [stroud_rule.c:31383 (vec_lex_next)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fstroud_rule%2Fstroud_rule.c&lang=ru#line-31383)

  Источник: [lmx_stroud.h:337](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/include/lmx_stroud.h#L337) · [stroud_rule.c:31438](https://github.com/michael0xf/LMX/blob/43981fc237f54a0f3aba678fe2af357a6956b472/third_party/lmx_c99_compact/vendor/stroud_rule/stroud_rule.c#L31438)

  [Полная справка](../../docs/core_catalog/bindings/help/base_stroud_rule.ru.md#method-capi_c132bc5496d5f0bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Численное интегрирование](https://ru.wikipedia.org/wiki/%D0%A7%D0%B8%D1%81%D0%BB%D0%B5%D0%BD%D0%BD%D0%BE%D0%B5_%D0%B8%D0%BD%D1%82%D0%B5%D0%B3%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%B8%D0%B5) · [Исходники автора: stroud_rule](https://people.sc.fsu.edu/~jburkardt/c_src/stroud_rule/stroud_rule.html)

[Все группы операторов](../operators.ru.md)
