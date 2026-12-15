# Векторы — 2

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8587) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-vectors"></a>
## Векторы

Компоненты векторов, арифметика, нормы, направления и произведения.


<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27454)

  проверить, равен ли вектор другому (без эпсилона)

  **Форма вызова [`glm_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27454):**

  ```lm2
  math\linear\cglm\vec4_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27447)

  Источник: [vec4-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27447) · [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e85e45c274ddafde).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27461)

  проверьте, равен ли вектор другому (с эпсилоном)

  **Форма вызова [`glm_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27461):**

  ```lm2
  math\linear\cglm\vec4_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27447)

  Источник: [vec4-ext.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27447) · [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:27447](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_121239f273ddf13f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22613)

  заполнить вектор указанным значением

  **Форма вызова [`glm_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22613):**

  ```lm2
  math\linear\cglm\vec4_fill(input_v input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22600)

  Источник: [vec4-ext.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22600) · [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22600)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_454b935604582d28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27758)

  пол каждого векторного элемента

  **Форма вызова [`glm_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27758):**

  ```lm2
  math\linear\cglm\vec4_floor(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  Источник: [vec4-ext.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9401df4e2d3f8f9d).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27765)

  дробная часть каждого элемента вектора

  **Форма вызова [`glm_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27765):**

  ```lm2
  math\linear\cglm\vec4_fract(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-290) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  Источник: [vec4-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-282) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-290) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd718f10daa520ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27892)

  векторное сокращение путем суммирования

  **Результат:** сумма всех элементов вектора

  **Форма вызова [`glm_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27892):**

  ```lm2
  math\linear\cglm\vec4_hadd(input_v)
  ```

  <a id="worked-capi_af6d08ea0335af7a"></a>
  **Пример на LMX · `glm_vec4_hadd`**

  Вектор readings хранит четыре температуры — 18, 20, 21 и 21 градус. Вычислим среднее.

  ```lm2
  float: total := math\linear\cglm\vec4_hadd(readings), mean := total / 4.0
  ```

  Сумма равна 80, средняя температура равна 20 градусам.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: может переполниться

  </details>

  **Реализация в заголовке:** [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  Источник: [vec4-ext.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-362) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-371) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6d08ea0335af7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27834)

  проверьте, является ли один из элементов INFINITY, вы должны использовать его только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glm_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27834):**

  ```lm2
  math\linear\cglm\vec4_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-209) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822)

  Источник: [vec4-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822) · [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-209) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_129e41b448fcdd17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27840)

  проверьте, является ли один из элементов NaN (а не числом), вы должны использовать это только в режиме DEBUG или в очень критических утверждениях

  **Форма вызова [`glm_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27840):**

  ```lm2
  math\linear\cglm\vec4_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822)

  Источник: [vec4-ext.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822) · [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1045af68755fee5f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27846)

  проверьте, все ли элементы действительны. Номер следует использовать только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glm_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27846):**

  ```lm2
  math\linear\cglm\vec4_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822)

  Источник: [vec4-ext.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822) · [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:27822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27822)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e7d18025546e4c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22974)

  линейная интерполяция между двумя векторами

  **Форма вызова [`glm_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22974):**

  ```lm2
  math\linear\cglm\vec4_lerp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1093) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  Источник: [vec4.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1081) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1093) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42e50574366d6300).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22983)

  линейная интерполяция между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22983):**

  ```lm2
  math\linear\cglm\vec4_lerpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1115) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  Источник: [vec4.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1103) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1115) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04cd58b65b677ab1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13016)

  Создать четырехмерный вектор из pointer

  **Форма вызова [`glm_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13016):**

  ```lm2
  math\linear\cglm\vec4_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1288) · [Адаптер LMX: math.lm2:13003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13003)

  Источник: [vec4.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1280) · [Адаптер LMX: math.lm2:13003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13003) · [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1288) · [Адаптер LMX: math.lm2:13003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13003)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d1dd70b8116d0e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27898)

  максимальное значение вектора

  **Форма вызова [`glm_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27898):**

  ```lm2
  math\linear\cglm\vec4_max(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-157) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  Источник: [vec4-ext.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-157) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09c883d26b87b80d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27355)

  добавить максимум два вектора в результат/назначение

  **Форма вызова [`glm_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27355):**

  ```lm2
  math\linear\cglm\vec4_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-656) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-645) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-656) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad1a2edbcbc59935).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27363)

  субмакс из двух векторов в dest

  **Форма вызова [`glm_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27363):**

  ```lm2
  math\linear\cglm\vec4_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-822) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-811) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-822) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a9b674a2bb8d415).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27371)

  максимальные значения векторов

  **Форма вызова [`glm_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27371):**

  ```lm2
  math\linear\cglm\vec4_maxv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1023) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1014) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1023) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6675bbd332a6ff9b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27904)

  минимальное значение вектора

  **Форма вызова [`glm_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27904):**

  ```lm2
  math\linear\cglm\vec4_min(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  Источник: [vec4-ext.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c0652f940cf62854).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27379)

  добавить минимум двух векторов в результат/назначение

  **Форма вызова [`glm_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27379):**

  ```lm2
  math\linear\cglm\vec4_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-685) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-674) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-685) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_453253034fb39a2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27387)

  субмин двух векторов до dest

  **Форма вызова [`glm_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27387):**

  ```lm2
  math\linear\cglm\vec4_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-851) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-840) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-851) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95f2dc3a1bd9b3d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27395)

  минимальные значения векторов

  **Форма вызова [`glm_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27395):**

  ```lm2
  math\linear\cglm\vec4_minv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1043) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1034) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1043) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f642ebf71d0f25fd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22992)

  линейная интерполяция между двумя векторами

  **Форма вызова [`glm_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22992):**

  ```lm2
  math\linear\cglm\vec4_mix(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1131) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  Источник: [vec4.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1119) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1131) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7d4c6adeb60bfc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23001)

  линейная интерполяция между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23001):**

  ```lm2
  math\linear\cglm\vec4_mixc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1147) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  Источник: [vec4.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1135) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1147) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa5a62de4fe61e7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22760)

  mod каждого элемента вектора, результат записывается в dest (dest = v % s)

  **Форма вызова [`glm_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22760):**

  ```lm2
  math\linear\cglm\vec4_mods(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-321) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693)

  Источник: [vec4-ext.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-321) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3697d63819b2b8e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27403)

  умножить два вектора (покомпонентное умножение)

  **Форма вызова [`glm_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27403):**

  ```lm2
  math\linear\cglm\vec4_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-440) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-431) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-440) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25ea1786e5a06c0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27411)

  mul двух векторов и добавить результат в dest

  **Форма вызова [`glm_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27411):**

  ```lm2
  math\linear\cglm\vec4_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-612) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-601) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-612) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d67f07ba41c9215c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22661)

  вектор mul со скаляром и добавить результат к сумме

  **Форма вызова [`glm_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22661):**

  ```lm2
  math\linear\cglm\vec4_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-634) · [Адаптер LMX: math.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22638)

  Источник: [vec4.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-623) · [Адаптер LMX: math.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22638) · [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-634) · [Адаптер LMX: math.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22638)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_158cbbff180ecd8a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27419)

  mul двух векторов и дополнительный результат в dest

  **Форма вызова [`glm_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27419):**

  ```lm2
  math\linear\cglm\vec4_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-778) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-767) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-778) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0829eb392e0886b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22669)

  вектор mul со скаляром и дополнительным результатом для dest

  **Форма вызова [`glm_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22669):**

  ```lm2
  math\linear\cglm\vec4_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-800) · [Адаптер LMX: math.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22638)

  Источник: [vec4.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-789) · [Адаптер LMX: math.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22638) · [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-800) · [Адаптер LMX: math.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22638)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_92503056ae32de16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27999)

  перевернутый знак всех member vec4

  **Форма вызова [`glm_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27999):**

  ```lm2
  math\linear\cglm\vec4_negate(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-899) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974)

  Источник: [vec4.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-892) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974) · [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-899) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_27bc2b7b1104c6f1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27772)

  инвертировать компоненты вектора и сохранить результат в dest

  **Форма вызова [`glm_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27772):**

  ```lm2
  math\linear\cglm\vec4_negate_to(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-877) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  Источник: [vec4.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-869) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-877) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6589afde10d421a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27911)

  евклидова норма (величина), также называемая нормой L2, это даст величину вектора в евклидовом пространстве.

  **Результат:** норма

  **Форма вызова [`glm_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27911):**

  ```lm2
  math\linear\cglm\vec4_norm(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  Источник: [vec4.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c7547c4682374f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27918)

  норма * норма (величина) vec

  **Результат:** норма * норма

  **Форма вызова [`glm_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27918):**

  ```lm2
  math\linear\cglm\vec4_norm2(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  мы можем использовать эту function вместо вызова норма * норма, потому что она вызовет function sqrtf дважды, но с помощью этой function мы можем избежать вызова function, возможно, это не хорошее имя для этой function

  </details>

  **Реализация в заголовке:** [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  Источник: [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-249) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_556d5c255978f221).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27926)

  норма бесконечности vec4 Также известна как максимальная норма. Норма бесконечности — это наибольшая величина среди каждого элемента вектора. Он рассчитывается как максимальное из абсолютных значений компонент вектора.

  **Результат:** норма бесконечности

  **Форма вызова [`glm_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27926):**

  ```lm2
  math\linear\cglm\vec4_norm_inf(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вычисляет:
  inf норма = max(|v[0]|, |v[1]|, |v[2]|, |v[3]|)

  </details>

  **Реализация в заголовке:** [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  Источник: [vec4.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cec5369ab4aa4c69).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27935)

  L1 норма vec4 Также известна как норма Манхэттенского расстояния или норма такси. L1 Норма — это сумма величин векторов в пространстве. Он рассчитывается как сумма абсолютных значений компонент вектора. В этой норме все компоненты вектора имеют одинаковый вес.

  **Результат:** L1 норма

  **Форма вызова [`glm_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27935):**

  ```lm2
  math\linear\cglm\vec4_norm_one(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вычисляет:
  L1 норма = |v[0]| + |v[1]| + |v[2]| + |v[3]|

  </details>

  **Реализация в заголовке:** [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  Источник: [vec4.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-284) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_507db8d61e288fb0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28005)

  нормализовать vec4 и сохранить результат в том же vec

  **Форма вызова [`glm_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28005):**

  ```lm2
  math\linear\cglm\vec4_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-962) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974)

  Источник: [vec4.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-955) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974) · [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-962) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b3c6c186ef6e5cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27779)

  нормализовать vec4 до dest

  **Форма вызова [`glm_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27779):**

  ```lm2
  math\linear\cglm\vec4_normalize_to(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-911) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  Источник: [vec4.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-903) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-911) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f689255c8e66827).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28011)

  сделать вектор одним

  **Форма вызова [`glm_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28011):**

  ```lm2
  math\linear\cglm\vec4_one(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-216) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974)

  Источник: [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-209) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974) · [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-216) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3526bb425a89146b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22559)

  **Форма вызова [`glm_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22559):**

  ```lm2
  math\linear\cglm\vec4_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:22547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22547)

  Источник: [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:22547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22547) · [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:22547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22547)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_213d7970c35d4abd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27818)

  вектор отражения с использованием падающего луча и нормали к поверхности

  **Форма вызова [`glm_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27818):**

  ```lm2
  math\linear\cglm\vec4_reflect(input_v input_n input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1302) · [Адаптер LMX: math.lm2:27804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27804)

  Источник: [vec4.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1293) · [Адаптер LMX: math.lm2:27804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27804) · [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1302) · [Адаптер LMX: math.lm2:27804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27804)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_03cbc4b6fb0cb31e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23035)

  вычисляет вектор преломления для вектора падения и нормали к поверхности.

  **Результат:** true, если происходит рефракция; false, если происходит полное внутреннее отражение.

  **Форма вызова [`glm_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23035):**

  ```lm2
  math\linear\cglm\vec4_refract(input_v input_n input_eta input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет вектор преломления на основе закона Снеллиуса. Если происходит полное внутреннее отражение (угол слишком велик для данной эта), dest устанавливается в ноль и возвращает false.
  В противном случае вычисляет вектор преломления, сохраняет его в dest и возвращает true.

  эта реализация не сохраняет явно компонент 'w' вектора инцидентов 'I' в выходных данных 'dest', пользователи, которым требуется сохранение компонента 'w', должны вручную настроить 'dest' после вызова этой function.

  </details>

  **Реализация в заголовке:** [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1332) · [Адаптер LMX: math.lm2:23023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23023)

  Источник: [vec4.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1312) · [Адаптер LMX: math.lm2:23023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23023) · [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1332) · [Адаптер LMX: math.lm2:23023](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23023)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15432721a9c0564f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22768)

  умножить/масштабировать вектор vec4 со скаляром: результат = v * s

  **Форма вызова [`glm_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22768):**

  ```lm2
  math\linear\cglm\vec4_scale(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-464) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693)

  Источник: [vec4.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-455) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-464) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acad670a8e7e44eb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22776)

  сделайте векторный масштаб vec4, как указано: результат = единица (v) * s

  **Форма вызова [`glm_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22776):**

  ```lm2
  math\linear\cglm\vec4_scale_as(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-488) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693)

  Источник: [vec4.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-479) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-488) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2815f1e7de448575).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27786)

  получить знак bit 32 float как +1, -1, 0

  **Форма вызова [`glm_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27786):**

  ```lm2
  math\linear\cglm\vec4_sign(input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Важно: он возвращает 0 для ввода нуля/NaN.

  </details>

  **Реализация в заголовке:** [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  Источник: [vec4-ext.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-230) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26742df5a68de69e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23010)

  гладкая интерполяция Эрмита между двумя векторами

  **Форма вызова [`glm_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23010):**

  ```lm2
  math\linear\cglm\vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: t^2 * (3 - 2*t)

  </details>

  **Реализация в заголовке:** [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1213) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  Источник: [vec4.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1201) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1213) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8db61fcf4a684edd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23019)

  гладкая интерполяция Эрмита между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23019):**

  ```lm2
  math\linear\cglm\vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: t^2 * (3 - 2*t)

  </details>

  **Реализация в заголовке:** [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1235) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  Источник: [vec4.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1223) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1235) · [Адаптер LMX: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3a97a86906f1235).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27577)

  пороговая function с плавным переходом

  **Форма вызова [`glm_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27577):**

  ```lm2
  math\linear\cglm\vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1194) · [Адаптер LMX: math.lm2:27561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27561)

  Источник: [vec4.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1184) · [Адаптер LMX: math.lm2:27561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27561) · [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1194) · [Адаптер LMX: math.lm2:27561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8d8eb8821ea7cc5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13627)

  пороговая function с плавным переходом (одномерная)

  **Форма вызова [`glm_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13627):**

  ```lm2
  math\linear\cglm\vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1177) · [Адаптер LMX: math.lm2:13610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13610)

  Источник: [vec4.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1167) · [Адаптер LMX: math.lm2:13610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13610) · [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1177) · [Адаптер LMX: math.lm2:13610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13610)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ae5709fef1f8a99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27793)

  квадратный корень из каждого элемента вектора

  **Форма вызова [`glm_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27793):**

  ```lm2
  math\linear\cglm\vec4_sqrt(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-389) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  Источник: [vec4-ext.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-381) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-389) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25fe0f3a8fbcf180).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27595)

  пороговая function

  **Форма вызова [`glm_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27595):**

  ```lm2
  math\linear\cglm\vec4_step(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1160) · [Адаптер LMX: math.lm2:27581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27581)

  Источник: [vec4.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1151) · [Адаптер LMX: math.lm2:27581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27581) · [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1160) · [Адаптер LMX: math.lm2:27581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27581)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0aba096689fa1d3f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22689)

  пороговое значение с *вектором* в качестве порогового условия: (x <edge[i]) ? 0.0 : 1.0

  **Форма вызова [`glm_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22689):**

  ```lm2
  math\linear\cglm\vec4_stepr(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-355) · [Адаптер LMX: math.lm2:22673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22673)

  Источник: [vec4-ext.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-345) · [Адаптер LMX: math.lm2:22673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22673) · [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-355) · [Адаптер LMX: math.lm2:22673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22673)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00086266c34fba62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14101)

  пороговое значение каждого элемента вектора со скалярным условием: (x[i] < ребро) ? 0.0 : 1.0

  **Форма вызова [`glm_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14101):**

  ```lm2
  math\linear\cglm\vec4_steps(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-338) · [Адаптер LMX: math.lm2:14086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14086)

  Источник: [vec4-ext.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-328) · [Адаптер LMX: math.lm2:14086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14086) · [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-338) · [Адаптер LMX: math.lm2:14086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14086)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c547d7aae9ca29b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27427)

  вычесть вектор b из результата векторного сохранения в dest (d = a - b)

  **Форма вызова [`glm_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27427):**

  ```lm2
  math\linear\cglm\vec4_sub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-392) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-383) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-392) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f64275acf8cf35d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27435)

  под два вектора и добавить результат в dest

  **Форма вызова [`glm_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27435):**

  ```lm2
  math\linear\cglm\vec4_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-580) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-569) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-580) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7c0bf2998044b3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22784)

  вычесть скаляр из вектора v, сохранить результат в dest (d = v - vec(s))

  **Форма вызова [`glm_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22784):**

  ```lm2
  math\linear\cglm\vec4_subs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-416) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693)

  Источник: [vec4.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-407) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-416) · [Адаптер LMX: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a615d1b565231f65).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27443)

  под два вектора и подрезультат к dest

  **Форма вызова [`glm_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27443):**

  ```lm2
  math\linear\cglm\vec4_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-714) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  Источник: [vec4.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-703) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-714) · [Адаптер LMX: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bca7479d6fbdce94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27539)

  поменять местами два вектора

  **Форма вызова [`glm_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27539):**

  ```lm2
  math\linear\cglm\vec4_swap(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1354) · [Адаптер LMX: math.lm2:27527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27527)

  Источник: [vec4.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1349) · [Адаптер LMX: math.lm2:27527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27527) · [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1354) · [Адаптер LMX: math.lm2:27527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27527)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6bd45db12f4c5259).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22805)

  Компоненты вектора Swizzle

  **Форма вызова [`glm_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22805):**

  ```lm2
  math\linear\cglm\vec4_swizzle(input_v input_mask input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вы можете использовать существующие mask, например. GLM_XXXX, GLM_WZYX

  </details>

  **Реализация в заголовке:** [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1269) · [Адаптер LMX: math.lm2:22789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22789)

  Источник: [vec4.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1258) · [Адаптер LMX: math.lm2:22789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22789) · [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1269) · [Адаптер LMX: math.lm2:22789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22789)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b46e50c38b3c0999).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27800)

  скопировать все member [a] в [dest]

  **Форма вызова [`glm_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27800):**

  ```lm2
  math\linear\cglm\vec4_ucopy(input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alignment не требуется

  </details>

  **Реализация в заголовке:** [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  Источник: [vec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d70f2a573a4bef10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28017)

  сделать вектор нулевым

  **Форма вызова [`glm_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28017):**

  ```lm2
  math\linear\cglm\vec4_zero(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974)

  Источник: [vec4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974) · [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee4c9b60b6f7c059).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27618)

  **Форма вызова [`glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27618):**

  ```lm2
  math\linear\cglm\glmc_perlin_vec4(input_point)
  ```

  **Реализация C:** [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-13)

  Источник: [noise.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:27613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27613) · [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e69031dee91cbd60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27603)

  **Форма вызова [`glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27603):**

  ```lm2
  math\linear\cglm\glmc_plane_normalize(input_plane)
  ```

  **Реализация C:** [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=ru#line-13)

  Источник: [plane.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fplane.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:27599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27599) · [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_645713e6caca3aec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14126)

  **Форма вызова [`glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14126):**

  ```lm2
  math\linear\cglm\glmc_ivec2(input_v input_dest)
  ```

  **Реализация C:** [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-13)

  Источник: [ivec2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:14120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14120) · [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3576f0132ca2bb9f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10254)

  **Форма вызова [`glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10254):**

  ```lm2
  math\linear\cglm\glmc_ivec2_abs(input_v input_dest)
  ```

  **Реализация C:** [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-247)

  Источник: [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:10249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10249) · [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d55e468118e34cff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L9896)

  **Форма вызова [`glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L9896):**

  ```lm2
  math\linear\cglm\glmc_ivec2_add(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-49)

  Источник: [ivec2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ab54451e7562a4b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L9903)

  **Форма вызова [`glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L9903):**

  ```lm2
  math\linear\cglm\glmc_ivec2_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-103)

  Источник: [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a528898006187eac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14234)

  **Форма вызова [`glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14234):**

  ```lm2
  math\linear\cglm\glmc_ivec2_addadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-109)

  Источник: [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14226) · [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a805e16a8dc64e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14329)

  **Форма вызова [`glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14329):**

  ```lm2
  math\linear\cglm\glmc_ivec2_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-55)

  Источник: [ivec2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14321) · [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_babc113dc48b4529).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L9910)

  **Форма вызова [`glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L9910):**

  ```lm2
  math\linear\cglm\glmc_ivec2_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-163)

  Источник: [ivec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e168ed610d12d603).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14241)

  **Форма вызова [`glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14241):**

  ```lm2
  math\linear\cglm\glmc_ivec2_addsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-169)

  Источник: [ivec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14226) · [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4356fd1aa81b7912).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14213)

  **Форма вызова [`glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14213):**

  ```lm2
  math\linear\cglm\glmc_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-241)

  Источник: [ivec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:14206](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14206) · [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dfb8bed2a459d16c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10153)

  **Форма вызова [`glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10153):**

  ```lm2
  math\linear\cglm\glmc_ivec2_copy(input_a input_dest)
  ```

  **Реализация C:** [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-19)

  Источник: [ivec2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:10148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10148) · [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b0452525d1e9530).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10199)

  **Форма вызова [`glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10199):**

  ```lm2
  math\linear\cglm\glmc_ivec2_cross(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-43)

  Источник: [ivec2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10193) · [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fbbb56b82b5ca25a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10181)

  **Форма вызова [`glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10181):**

  ```lm2
  math\linear\cglm\glmc_ivec2_distance(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-205)

  Источник: [ivec2.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:10175](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10175) · [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_71ab03db3c8b656a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10205)

  **Форма вызова [`glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10205):**

  ```lm2
  math\linear\cglm\glmc_ivec2_distance2(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-199)

  Источник: [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10193) · [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a5095be24a74af4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L9917)

  **Форма вызова [`glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L9917):**

  ```lm2
  math\linear\cglm\glmc_ivec2_div(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-85)

  Источник: [ivec2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a412f23ffb41bec9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14336)

  **Форма вызова [`glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14336):**

  ```lm2
  math\linear\cglm\glmc_ivec2_divs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-91)

  Источник: [ivec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14321) · [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43772c6189d0009e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10211)

  **Форма вызова [`glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10211):**

  ```lm2
  math\linear\cglm\glmc_ivec2_dot(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-37)

  Источник: [ivec2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:10193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10193) · [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a11f7057f3dfaf7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14184)

  **Форма вызова [`glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14184):**

  ```lm2
  math\linear\cglm\glmc_ivec2_eq(input_v input_val)
  ```

  <a id="worked-capi_09a70b963da21ddf"></a>
  **Пример на LMX · `glmc_ivec2_eq`**

  Сохраним ответ `glmc_ivec2_eq` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math\linear\cglm\glmc_ivec2_eq(v val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-217)

  Источник: [ivec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:14177](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14177) · [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09a70b963da21ddf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10245)

  **Форма вызова [`glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10245):**

  ```lm2
  math\linear\cglm\glmc_ivec2_eqv(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-223)

  Источник: [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:10239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10239) · [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7bbb2fd05117b197).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14194)

  **Форма вызова [`glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14194):**

  ```lm2
  math\linear\cglm\glmc_ivec2_fill(input_v input_val)
  ```

  **Реализация C:** [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-211)

  Источник: [ivec2.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:14188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14188) · [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a36c387655fea4b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9924)

  **Форма вызова [`glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9924):**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-139)

  Источник: [ivec2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad00ac80fa2464cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9931)

  **Форма вызова [`glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9931):**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-187)

  Источник: [ivec2.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e753552450b7f593).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L9938)

  **Форма вызова [`glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L9938):**

  ```lm2
  math\linear\cglm\glmc_ivec2_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-229)

  Источник: [ivec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9fd49e79cbcee66b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L9945)

  **Форма вызова [`glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L9945):**

  ```lm2
  math\linear\cglm\glmc_ivec2_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-145)

  Источник: [ivec2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50918c695c74112b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L9952)

  **Форма вызова [`glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L9952):**

  ```lm2
  math\linear\cglm\glmc_ivec2_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-193)

  Источник: [ivec2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d16c6f151bd010fe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L9959)

  **Форма вызова [`glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L9959):**

  ```lm2
  math\linear\cglm\glmc_ivec2_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-235)

  Источник: [ivec2.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-166) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_78d3662cb3e7d1e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L9966)

  **Форма вызова [`glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L9966):**

  ```lm2
  math\linear\cglm\glmc_ivec2_mod(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-97)

  Источник: [ivec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_687dbca255f7c05c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L9973)

  **Форма вызова [`glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L9973):**

  ```lm2
  math\linear\cglm\glmc_ivec2_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-73)

  Источник: [ivec2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e37b18a27fafa0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L9980)

  **Форма вызова [`glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L9980):**

  ```lm2
  math\linear\cglm\glmc_ivec2_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-127)

  Источник: [ivec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_44243c0fe9a4bf62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14248)

  **Форма вызова [`glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14248):**

  ```lm2
  math\linear\cglm\glmc_ivec2_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-133)

  Источник: [ivec2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14226) · [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a1d81c3e19af272).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9987)

  **Форма вызова [`glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9987):**

  ```lm2
  math\linear\cglm\glmc_ivec2_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-175)

  Источник: [ivec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c50e93389c9fe350).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14255)

  **Форма вызова [`glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14255):**

  ```lm2
  math\linear\cglm\glmc_ivec2_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-181)

  Источник: [ivec2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14226) · [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04ec580c81e71b6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10269)

  **Форма вызова [`glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10269):**

  ```lm2
  math\linear\cglm\glmc_ivec2_one(input_v)
  ```

  **Реализация C:** [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-31)

  Источник: [ivec2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10265) · [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9df4fda28fc7a112).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14343)

  **Форма вызова [`glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14343):**

  ```lm2
  math\linear\cglm\glmc_ivec2_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-79)

  Источник: [ivec2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14321) · [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b31b50be5a24512).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L9994)

  **Форма вызова [`glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L9994):**

  ```lm2
  math\linear\cglm\glmc_ivec2_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-61)

  Источник: [ivec2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42c86441f86433d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10001)

  **Форма вызова [`glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10001):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-115)

  Источник: [ivec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3ef6c71d77fde14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14262)

  **Форма вызова [`glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14262):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-121)

  Источник: [ivec2.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14226) · [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf7a6f32eadc4b6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14350)

  **Форма вызова [`glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14350):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-67)

  Источник: [ivec2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:14321](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14321) · [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce9299716175229c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10008)

  **Форма вызова [`glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10008):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-151)

  Источник: [ivec2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:9890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9890) · [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbe9948c65600d0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14269)

  **Форма вызова [`glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14269):**

  ```lm2
  math\linear\cglm\glmc_ivec2_subsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-157)

  Источник: [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:14226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14226) · [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42064c2f8f629c6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10274)

  **Форма вызова [`glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10274):**

  ```lm2
  math\linear\cglm\glmc_ivec2_zero(input_v)
  ```

  **Реализация C:** [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-25)

  Источник: [ivec2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:10265](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10265) · [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_192575bb476ce63d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15169)

  **Форма вызова [`glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15169):**

  ```lm2
  math\linear\cglm\glmc_ivec3(input_v4 input_dest)
  ```

  **Реализация C:** [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-13)

  Источник: [ivec3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:15163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15163) · [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf30f2aedd91cc91).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10837)

  **Форма вызова [`glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10837):**

  ```lm2
  math\linear\cglm\glmc_ivec3_abs(input_v input_dest)
  ```

  **Реализация C:** [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-253)

  Источник: [ivec3.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:10832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10832) · [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a19e0878de403715).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10493)

  **Форма вызова [`glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10493):**

  ```lm2
  math\linear\cglm\glmc_ivec3_add(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-55)

  Источник: [ivec3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_975d2b8b0562b89a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10500)

  **Форма вызова [`glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10500):**

  ```lm2
  math\linear\cglm\glmc_ivec3_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-109)

  Источник: [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc408b31670c778b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14633)

  **Форма вызова [`glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14633):**

  ```lm2
  math\linear\cglm\glmc_ivec3_addadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-115)

  Источник: [ivec3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14625) · [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f88c7af71091c735).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14728)

  **Форма вызова [`glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14728):**

  ```lm2
  math\linear\cglm\glmc_ivec3_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-61)

  Источник: [ivec3.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14720) · [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89e1308c5787e03d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10507)

  **Форма вызова [`glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10507):**

  ```lm2
  math\linear\cglm\glmc_ivec3_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-169)

  Источник: [ivec3.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ff91cd5cbdba079).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14640)

  **Форма вызова [`glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14640):**

  ```lm2
  math\linear\cglm\glmc_ivec3_addsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-175)

  Источник: [ivec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14625) · [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_857c00745ed7905f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14612)

  **Форма вызова [`glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14612):**

  ```lm2
  math\linear\cglm\glmc_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-247)

  Источник: [ivec3.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:14605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14605) · [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b040a82fadc870c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10750)

  **Форма вызова [`glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10750):**

  ```lm2
  math\linear\cglm\glmc_ivec3_copy(input_a input_dest)
  ```

  **Реализация C:** [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-19)

  Источник: [ivec3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:10745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10745) · [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c175f46baf4f098e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10778)

  **Форма вызова [`glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10778):**

  ```lm2
  math\linear\cglm\glmc_ivec3_distance(input_a input_b)
  ```

  **Реализация C:** [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-211)

  Источник: [ivec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:10772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10772) · [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_054b03383c263e24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10796)

  **Форма вызова [`glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10796):**

  ```lm2
  math\linear\cglm\glmc_ivec3_distance2(input_a input_b)
  ```

  **Реализация C:** [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-205)

  Источник: [ivec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:10790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10790) · [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_118ece7ee49763d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10514)

  **Форма вызова [`glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10514):**

  ```lm2
  math\linear\cglm\glmc_ivec3_div(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-91)

  Источник: [ivec3.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ba6b32f5ba50d05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14735)

  **Форма вызова [`glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14735):**

  ```lm2
  math\linear\cglm\glmc_ivec3_divs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-97)

  Источник: [ivec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14720) · [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cd8ee1332be8fbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10802)

  **Форма вызова [`glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10802):**

  ```lm2
  math\linear\cglm\glmc_ivec3_dot(input_a input_b)
  ```

  **Реализация C:** [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-37)

  Источник: [ivec3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:10790](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10790) · [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40e3466e2606ff50).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14583)

  **Форма вызова [`glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14583):**

  ```lm2
  math\linear\cglm\glmc_ivec3_eq(input_v input_val)
  ```

  <a id="worked-capi_ed783f401765a040"></a>
  **Пример на LMX · `glmc_ivec3_eq`**

  Сохраним ответ `glmc_ivec3_eq` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math\linear\cglm\glmc_ivec3_eq(v val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-223)

  Источник: [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:14576](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14576) · [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed783f401765a040).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10828)

  **Форма вызова [`glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10828):**

  ```lm2
  math\linear\cglm\glmc_ivec3_eqv(input_a input_b)
  ```

  **Реализация C:** [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-229)

  Источник: [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:10822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10822) · [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93e9306bf3527819).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14593)

  **Форма вызова [`glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14593):**

  ```lm2
  math\linear\cglm\glmc_ivec3_fill(input_v input_val)
  ```

  **Реализация C:** [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-217)

  Источник: [ivec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:14587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14587) · [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ae7dceca7dc077a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10521)

  **Форма вызова [`glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10521):**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-145)

  Источник: [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_874ce32cc45400ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10528)

  **Форма вызова [`glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10528):**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-193)

  Источник: [ivec3.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acf6bc59a1705f02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10535)

  **Форма вызова [`glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10535):**

  ```lm2
  math\linear\cglm\glmc_ivec3_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-235)

  Источник: [ivec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-166) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2fdf2cb61f8d1bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10542)

  **Форма вызова [`glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10542):**

  ```lm2
  math\linear\cglm\glmc_ivec3_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-151)

  Источник: [ivec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cdbee92e52260a32).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10549)

  **Форма вызова [`glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10549):**

  ```lm2
  math\linear\cglm\glmc_ivec3_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-199)

  Источник: [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_789cce10f3086f6b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10556)

  **Форма вызова [`glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10556):**

  ```lm2
  math\linear\cglm\glmc_ivec3_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-241)

  Источник: [ivec3.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24281669ad275f8e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10563)

  **Форма вызова [`glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10563):**

  ```lm2
  math\linear\cglm\glmc_ivec3_mod(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-103)

  Источник: [ivec3.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66794f4ee0835a7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10570)

  **Форма вызова [`glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10570):**

  ```lm2
  math\linear\cglm\glmc_ivec3_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-79)

  Источник: [ivec3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a77ef5b1d4d26054).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10577)

  **Форма вызова [`glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10577):**

  ```lm2
  math\linear\cglm\glmc_ivec3_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-133)

  Источник: [ivec3.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a083294e67d27342).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14647)

  **Форма вызова [`glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14647):**

  ```lm2
  math\linear\cglm\glmc_ivec3_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-139)

  Источник: [ivec3.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14625) · [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40f6e24fa7024c12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10584)

  **Форма вызова [`glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10584):**

  ```lm2
  math\linear\cglm\glmc_ivec3_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-181)

  Источник: [ivec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70311950b7bc525b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14654)

  **Форма вызова [`glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14654):**

  ```lm2
  math\linear\cglm\glmc_ivec3_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-187)

  Источник: [ivec3.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14625) · [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45371c57a0ee03e1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10853)

  **Форма вызова [`glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10853):**

  ```lm2
  math\linear\cglm\glmc_ivec3_norm(input_v)
  ```

  **Реализация C:** [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-49)

  Источник: [ivec3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:10848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10848) · [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01b2d0f907de55a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10858)

  **Форма вызова [`glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10858):**

  ```lm2
  math\linear\cglm\glmc_ivec3_norm2(input_v)
  ```

  **Реализация C:** [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-43)

  Источник: [ivec3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:10848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10848) · [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45dfcf5322541159).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10880)

  **Форма вызова [`glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10880):**

  ```lm2
  math\linear\cglm\glmc_ivec3_one(input_v)
  ```

  **Реализация C:** [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-31)

  Источник: [ivec3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10876) · [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ba3350c8dfe2733).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14742)

  **Форма вызова [`glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14742):**

  ```lm2
  math\linear\cglm\glmc_ivec3_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-85)

  Источник: [ivec3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14720) · [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_020f08b8a04faaa4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10591)

  **Форма вызова [`glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10591):**

  ```lm2
  math\linear\cglm\glmc_ivec3_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-67)

  Источник: [ivec3.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aba4bd1f70cb5514).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10598)

  **Форма вызова [`glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10598):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-121)

  Источник: [ivec3.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da6a880d0573ae67).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14661)

  **Форма вызова [`glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14661):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-127)

  Источник: [ivec3.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14625) · [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_735acdab41879243).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14749)

  **Форма вызова [`glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14749):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-73)

  Источник: [ivec3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:14720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14720) · [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b80592886a17545a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10605)

  **Форма вызова [`glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10605):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-157)

  Источник: [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:10487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10487) · [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b5579cbc35b197a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14668)

  **Форма вызова [`glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14668):**

  ```lm2
  math\linear\cglm\glmc_ivec3_subsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-163)

  Источник: [ivec3.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:14625](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14625) · [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d56d3ba7fa25ae74).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10885)

  **Форма вызова [`glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10885):**

  ```lm2
  math\linear\cglm\glmc_ivec3_zero(input_v)
  ```

  **Реализация C:** [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-25)

  Источник: [ivec3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:10876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10876) · [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c68680b09ca3b93).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math\linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14794)

  **Форма вызова [`glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14794):**

  ```lm2
  math\linear\cglm\glmc_ivec4(input_v3 input_last input_dest)
  ```

  **Реализация C:** [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-13)

  Источник: [ivec4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:14786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14786) · [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d34a2ed0bbdc76d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11390)

  **Форма вызова [`glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11390):**

  ```lm2
  math\linear\cglm\glmc_ivec4_abs(input_v input_dest)
  ```

  **Реализация C:** [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-199)

  Источник: [ivec4.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:11385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11385) · [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_882bf0b660bbc1c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11111)

  **Форма вызова [`glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11111):**

  ```lm2
  math\linear\cglm\glmc_ivec4_add(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-37)

  Источник: [ivec4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f3b6a62ecedd1ba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11118)

  **Форма вызова [`glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11118):**

  ```lm2
  math\linear\cglm\glmc_ivec4_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-73)

  Источник: [ivec4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_030d7f7913440b89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15025)

  **Форма вызова [`glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15025):**

  ```lm2
  math\linear\cglm\glmc_ivec4_addadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-79)

  Источник: [ivec4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15017) · [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ef295c9b9b84cd7a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15120)

  **Форма вызова [`glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15120):**

  ```lm2
  math\linear\cglm\glmc_ivec4_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-43)

  Источник: [ivec4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15112) · [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_153c5f6b365a27bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11125)

  **Форма вызова [`glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11125):**

  ```lm2
  math\linear\cglm\glmc_ivec4_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-133)

  Источник: [ivec4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a9ae7217f3ea68f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15032)

  **Форма вызова [`glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15032):**

  ```lm2
  math\linear\cglm\glmc_ivec4_addsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-139)

  Источник: [ivec4.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15017) · [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_614f9db691f15b12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15004)

  **Форма вызова [`glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15004):**

  ```lm2
  math\linear\cglm\glmc_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-193)

  Источник: [ivec4.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:14997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14997) · [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb127e570c3cdf3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11338)

  **Форма вызова [`glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11338):**

  ```lm2
  math\linear\cglm\glmc_ivec4_copy(input_a input_dest)
  ```

  **Реализация C:** [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-19)

  Источник: [ivec4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:11333](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11333) · [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c90df8eb8f464b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11355)

  **Форма вызова [`glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11355):**

  ```lm2
  math\linear\cglm\glmc_ivec4_distance(input_a input_b)
  ```

  **Реализация C:** [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-175)

  Источник: [ivec4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:11349](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11349) · [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4522a13add486dbb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11373)

  **Форма вызова [`glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11373):**

  ```lm2
  math\linear\cglm\glmc_ivec4_distance2(input_a input_b)
  ```

  **Реализация C:** [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-169)

  Источник: [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:11367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11367) · [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fad8944a682d792d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11132)

  **Форма вызова [`glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11132):**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-109)

  Источник: [ivec4.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a6e1dd664e13fcd0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11139)

  **Форма вызова [`glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11139):**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-157)

  Источник: [ivec4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7817c3c703aa7ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11146)

  **Форма вызова [`glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11146):**

  ```lm2
  math\linear\cglm\glmc_ivec4_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-181)

  Источник: [ivec4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c49201ae03a05c30).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11153)

  **Форма вызова [`glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11153):**

  ```lm2
  math\linear\cglm\glmc_ivec4_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-115)

  Источник: [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_418497449a5a38d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11160)

  **Форма вызова [`glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11160):**

  ```lm2
  math\linear\cglm\glmc_ivec4_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-163)

  Источник: [ivec4.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_864f2d962c6beb8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11167)

  **Форма вызова [`glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11167):**

  ```lm2
  math\linear\cglm\glmc_ivec4_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-187)

  Источник: [ivec4.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3565a6ad25ad59ff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11174)

  **Форма вызова [`glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11174):**

  ```lm2
  math\linear\cglm\glmc_ivec4_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-61)

  Источник: [ivec4.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4cade4ea3c759903).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11181)

  **Форма вызова [`glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11181):**

  ```lm2
  math\linear\cglm\glmc_ivec4_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-97)

  Источник: [ivec4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_88dbfe435a6f20b4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15039)

  **Форма вызова [`glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15039):**

  ```lm2
  math\linear\cglm\glmc_ivec4_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-103)

  Источник: [ivec4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15017) · [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87cfb58129fc5239).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11188)

  **Форма вызова [`glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11188):**

  ```lm2
  math\linear\cglm\glmc_ivec4_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-145)

  Источник: [ivec4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b4936d8c663a8328).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15046)

  **Форма вызова [`glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15046):**

  ```lm2
  math\linear\cglm\glmc_ivec4_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-151)

  Источник: [ivec4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15017) · [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e8a5cdbbd0d1469).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11405)

  **Форма вызова [`glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11405):**

  ```lm2
  math\linear\cglm\glmc_ivec4_one(input_v)
  ```

  <a id="worked-capi_a16091969862dda3"></a>
  **Пример на LMX · `glmc_ivec4_one`**

  Посчитаем вызовы `glmc_ivec4_one` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math\linear\cglm\glmc_ivec4_one(v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [ivec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-31)

  Источник: [ivec4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11401) · [ivec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a16091969862dda3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15127)

  **Форма вызова [`glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15127):**

  ```lm2
  math\linear\cglm\glmc_ivec4_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-67)

  Источник: [ivec4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15112) · [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d813951daf31790a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11195)

  **Форма вызова [`glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11195):**

  ```lm2
  math\linear\cglm\glmc_ivec4_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-49)

  Источник: [ivec4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81348f32155f6576).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11202)

  **Форма вызова [`glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11202):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-85)

  Источник: [ivec4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f9d3640db81003a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15053)

  **Форма вызова [`glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15053):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-91)

  Источник: [ivec4.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15017) · [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a4e60a0e34b8751).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15134)

  **Форма вызова [`glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15134):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-55)

  Источник: [ivec4.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:15112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15112) · [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b640f0726a4b9a1d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11209)

  **Форма вызова [`glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11209):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-121)

  Источник: [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:11105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11105) · [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a75214a68e984407).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15060)

  **Форма вызова [`glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15060):**

  ```lm2
  math\linear\cglm\glmc_ivec4_subsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-127)

  Источник: [ivec4.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:15017](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15017) · [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_344bf07e22e40624).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11410)

  **Форма вызова [`glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11410):**

  ```lm2
  math\linear\cglm\glmc_ivec4_zero(input_v)
  ```

  **Реализация C:** [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-25)

  Источник: [ivec4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:11401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11401) · [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ec3518ba1f6d458).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-v2"></a>
### Векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 компонентов (`vec2`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minval`, `maxval` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24660)

  **Форма вызова [`glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24660):**

  ```lm2
  math\linear\cglm\glmc_perlin_vec2(input_point)
  ```

  **Реализация C:** [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-25)

  Источник: [noise.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:24655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24655) · [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f81ffb214847ae2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L13927)

  **Форма вызова [`glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L13927):**

  ```lm2
  math\linear\cglm\glmc_vec2(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-13)

  Источник: [vec2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:13921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13921) · [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c34cc367c21567f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24676)

  **Форма вызова [`glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24676):**

  ```lm2
  math\linear\cglm\glmc_vec2_abs(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-272)

  Источник: [vec2.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24671) · [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a05319e13d68044).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24222)

  **Форма вызова [`glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24222):**

  ```lm2
  math\linear\cglm\glmc_vec2_add(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-79)

  Источник: [vec2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2fd38ae187f5663e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24229)

  **Форма вызова [`glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24229):**

  ```lm2
  math\linear\cglm\glmc_vec2_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-133)

  Источник: [vec2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5e92c438a92e0d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19586)

  **Форма вызова [`glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19586):**

  ```lm2
  math\linear\cglm\glmc_vec2_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-85)

  Источник: [vec2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19578) · [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74bbd3a26d4a44a1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24236)

  **Форма вызова [`glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24236):**

  ```lm2
  math\linear\cglm\glmc_vec2_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-175)

  Источник: [vec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3913b4c3806e8efa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24243)

  **Форма вызова [`glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24243):**

  ```lm2
  math\linear\cglm\glmc_vec2_center(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-236)

  Источник: [vec2.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-166) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-236)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e211504239fccafd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19490)

  **Форма вызова [`glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19490):**

  ```lm2
  math\linear\cglm\glmc_vec2_clamp(input_v input_minval input_maxval)
  ```

  **Реализация C:** [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-266)

  Источник: [vec2.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-186) · [Адаптер LMX: math.lm2:19483](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19483) · [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f7cd18e464e63f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24509)

  **Форма вызова [`glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24509):**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_conjugate(input_a input_dest)
  ```

  **Реализация C:** [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-338)

  Источник: [vec2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-234) · [Адаптер LMX: math.lm2:24504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24504) · [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-338)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a225652db4f68d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24250)

  **Форма вызова [`glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24250):**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_div(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-332)

  Источник: [vec2.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-230) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-332)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4518f75d83fb3edf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24257)

  **Форма вызова [`glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24257):**

  ```lm2
  math\linear\cglm\glmc_vec2_complex_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-326)

  Источник: [vec2.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2852f235d3b70fd6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24515)

  **Форма вызова [`glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24515):**

  ```lm2
  math\linear\cglm\glmc_vec2_copy(input_a input_dest)
  ```

  **Реализация C:** [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-37)

  Источник: [vec2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:24504](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24504) · [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc16b3e07fc39a9b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24557)

  **Форма вызова [`glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24557):**

  ```lm2
  math\linear\cglm\glmc_vec2_cross(input_a input_b)
  ```

  **Реализация C:** [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-61)

  Источник: [vec2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24551) · [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_121f0363d438f6f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24563)

  **Форма вызова [`glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24563):**

  ```lm2
  math\linear\cglm\glmc_vec2_distance(input_a input_b)
  ```

  **Реализация C:** [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-248)

  Источник: [vec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24551) · [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6882403304de91a8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24569)

  **Форма вызова [`glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24569):**

  ```lm2
  math\linear\cglm\glmc_vec2_distance2(input_a input_b)
  ```

  **Реализация C:** [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-242)

  Источник: [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24551) · [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-242)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_759c65595ad584f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24264)

  **Форма вызова [`glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24264):**

  ```lm2
  math\linear\cglm\glmc_vec2_div(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-121)

  Источник: [vec2.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c36fcda683ce77f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19593)

  **Форма вызова [`glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19593):**

  ```lm2
  math\linear\cglm\glmc_vec2_divs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-127)

  Источник: [vec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19578) · [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97b8af3e6854c6c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24575)

  **Форма вызова [`glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24575):**

  ```lm2
  math\linear\cglm\glmc_vec2_dot(input_a input_b)
  ```

  **Реализация C:** [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-55)

  Источник: [vec2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:24551](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24551) · [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a3acce88a41dbd1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19461)

  **Форма вызова [`glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19461):**

  ```lm2
  math\linear\cglm\glmc_vec2_eq(input_v input_val)
  ```

  <a id="worked-capi_7e47bcd0f6d7fcf0"></a>
  **Пример на LMX · `glmc_vec2_eq`**

  Сохраним ответ `glmc_vec2_eq` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math\linear\cglm\glmc_vec2_eq(v val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-25)

  Источник: [vec2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:19454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19454) · [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e47bcd0f6d7fcf0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24617)

  **Форма вызова [`glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24617):**

  ```lm2
  math\linear\cglm\glmc_vec2_eqv(input_a input_b)
  ```

  **Реализация C:** [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-31)

  Источник: [vec2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:24611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24611) · [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d2c5dedc608d6b0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19471)

  **Форма вызова [`glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19471):**

  ```lm2
  math\linear\cglm\glmc_vec2_fill(input_v input_val)
  ```

  **Реализация C:** [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-19)

  Источник: [vec2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:19465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19465) · [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8b21a25ccfacd10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24682)

  **Форма вызова [`glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24682):**

  ```lm2
  math\linear\cglm\glmc_vec2_floor(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-284)

  Источник: [vec2.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-198) · [Адаптер LMX: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24671) · [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-284)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02490a3f4aaa6185).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24688)

  **Форма вызова [`glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24688):**

  ```lm2
  math\linear\cglm\glmc_vec2_fract(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-278)

  Источник: [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24671) · [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cf4a89d71ad2b1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19727)

  **Форма вызова [`glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19727):**

  ```lm2
  math\linear\cglm\glmc_vec2_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-320)

  Источник: [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:19718](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19718) · [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79c08a76d785325a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12973)

  **Форма вызова [`glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12973):**

  ```lm2
  math\linear\cglm\glmc_vec2_make(input_src input_dest)
  ```

  **Реализация C:** [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-344)

  Источник: [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:12967](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12967) · [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-344)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4e00c95d7519d9de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24271)

  **Форма вызова [`glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24271):**

  ```lm2
  math\linear\cglm\glmc_vec2_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-157)

  Источник: [vec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_177a3b6e1ec05b6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24278)

  **Форма вызова [`glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24278):**

  ```lm2
  math\linear\cglm\glmc_vec2_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-193)

  Источник: [vec2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3103f2df07b1c82a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24285)

  **Форма вызова [`glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24285):**

  ```lm2
  math\linear\cglm\glmc_vec2_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-254)

  Источник: [vec2.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-254)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dcad1a3e98cce583).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24292)

  **Форма вызова [`glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24292):**

  ```lm2
  math\linear\cglm\glmc_vec2_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-163)

  Источник: [vec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13246bbd7b6fcaae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24299)

  **Форма вызова [`glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24299):**

  ```lm2
  math\linear\cglm\glmc_vec2_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-199)

  Источник: [vec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f131d32f6c00ef39).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24306)

  **Форма вызова [`glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24306):**

  ```lm2
  math\linear\cglm\glmc_vec2_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-260)

  Источник: [vec2.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-182) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-260)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8a4a4987e816e0e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19600)

  **Форма вызова [`glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19600):**

  ```lm2
  math\linear\cglm\glmc_vec2_mods(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-290)

  Источник: [vec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19578) · [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d8644d7ef1471dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24313)

  **Форма вызова [`glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24313):**

  ```lm2
  math\linear\cglm\glmc_vec2_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-103)

  Источник: [vec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45dc4ffd4678f7dc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24320)

  **Форма вызова [`glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24320):**

  ```lm2
  math\linear\cglm\glmc_vec2_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-145)

  Источник: [vec2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e58b9179cc872d1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19511)

  **Форма вызова [`glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19511):**

  ```lm2
  math\linear\cglm\glmc_vec2_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-151)

  Источник: [vec2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19503) · [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_285e016cadf3f276).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24327)

  **Форма вызова [`glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24327):**

  ```lm2
  math\linear\cglm\glmc_vec2_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-181)

  Источник: [vec2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4292f767c8ad20c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19518)

  **Форма вызова [`glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19518):**

  ```lm2
  math\linear\cglm\glmc_vec2_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-187)

  Источник: [vec2.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:19503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19503) · [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5d9fb0cb38fab667).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24836)

  **Форма вызова [`glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24836):**

  ```lm2
  math\linear\cglm\glmc_vec2_negate(input_v)
  ```

  **Реализация C:** [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-212)

  Источник: [vec2.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24832) · [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e07caee11c52755).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24694)

  **Форма вызова [`glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24694):**

  ```lm2
  math\linear\cglm\glmc_vec2_negate_to(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-206)

  Источник: [vec2.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24671) · [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7ff280480b619ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24804)

  **Форма вызова [`glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24804):**

  ```lm2
  math\linear\cglm\glmc_vec2_norm(input_v)
  ```

  **Реализация C:** [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-73)

  Источник: [vec2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24799) · [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf04c6fccce28728).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24809)

  **Форма вызова [`glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24809):**

  ```lm2
  math\linear\cglm\glmc_vec2_norm2(input_v)
  ```

  **Реализация C:** [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-67)

  Источник: [vec2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:24799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24799) · [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a6a39aea6a47222).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24841)

  **Форма вызова [`glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24841):**

  ```lm2
  math\linear\cglm\glmc_vec2_normalize(input_v)
  ```

  **Реализация C:** [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-218)

  Источник: [vec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24832) · [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6896f2647298d69e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24700)

  **Форма вызова [`glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24700):**

  ```lm2
  math\linear\cglm\glmc_vec2_normalize_to(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-224)

  Источник: [vec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:24671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24671) · [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_465f3aab8b91a80a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24846)

  **Форма вызова [`glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24846):**

  ```lm2
  math\linear\cglm\glmc_vec2_one(input_v)
  ```

  **Реализация C:** [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-49)

  Источник: [vec2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24832) · [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fbe942fb33385d46).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24759)

  **Форма вызова [`glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24759):**

  ```lm2
  math\linear\cglm\glmc_vec2_reflect(input_v input_n input_dest)
  ```

  **Реализация C:** [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-350)

  Источник: [vec2.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:24753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24753) · [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-350)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1f4c9bc1889cd59).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19766)

  **Форма вызова [`glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19766):**

  ```lm2
  math\linear\cglm\glmc_vec2_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация C:** [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-356)

  Источник: [vec2.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:19756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19756) · [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_41fc7240a42f49c9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19566)

  **Форма вызова [`glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19566):**

  ```lm2
  math\linear\cglm\glmc_vec2_rotate(input_v input_angle input_dest)
  ```

  **Реализация C:** [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-230)

  Источник: [vec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:19558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19558) · [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2527410e40a329fd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19607)

  **Форма вызова [`glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19607):**

  ```lm2
  math\linear\cglm\glmc_vec2_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-109)

  Источник: [vec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19578) · [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9f22638e04e7272).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19614)

  **Форма вызова [`glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19614):**

  ```lm2
  math\linear\cglm\glmc_vec2_scale_as(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-115)

  Источник: [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19578) · [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bcdc3f07846052a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24643)

  **Форма вызова [`glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24643):**

  ```lm2
  math\linear\cglm\glmc_vec2_step(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-296)

  Источник: [vec2.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:24637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24637) · [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-296)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28b6b0ccbd1b62b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19546)

  **Форма вызова [`glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19546):**

  ```lm2
  math\linear\cglm\glmc_vec2_stepr(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-308)

  Источник: [vec2.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-222) · [Адаптер LMX: math.lm2:19538](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19538) · [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-308)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_52753903f860bfbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13946)

  **Форма вызова [`glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13946):**

  ```lm2
  math\linear\cglm\glmc_vec2_steps(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-302)

  Источник: [vec2.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:13939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13939) · [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-302)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da6384c760edf75e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24334)

  **Форма вызова [`glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24334):**

  ```lm2
  math\linear\cglm\glmc_vec2_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-91)

  Источник: [vec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9fcfda3e5ce8299).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24341)

  **Форма вызова [`glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24341):**

  ```lm2
  math\linear\cglm\glmc_vec2_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-139)

  Источник: [vec2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5548eb5a1184f7d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19621)

  **Форма вызова [`glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19621):**

  ```lm2
  math\linear\cglm\glmc_vec2_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-97)

  Источник: [vec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:19578](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19578) · [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f026e57d76d087d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24348)

  **Форма вызова [`glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24348):**

  ```lm2
  math\linear\cglm\glmc_vec2_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-169)

  Источник: [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:24216](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24216) · [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a32e44ac1a8c59f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24626)

  **Форма вызова [`glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24626):**

  ```lm2
  math\linear\cglm\glmc_vec2_swap(input_a input_b)
  ```

  **Реализация C:** [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-362)

  Источник: [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-250) · [Адаптер LMX: math.lm2:24621](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24621) · [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-362)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2d3be265221bb1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19682)

  **Форма вызова [`glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19682):**

  ```lm2
  math\linear\cglm\glmc_vec2_swizzle(input_v input_mask input_dest)
  ```

  **Реализация C:** [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-314)

  Источник: [vec2.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:19674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19674) · [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8fefd0d0a0efe700).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24851)

  **Форма вызова [`glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24851):**

  ```lm2
  math\linear\cglm\glmc_vec2_zero(input_v)
  ```

  **Реализация C:** [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-43)

  Источник: [vec2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:24832](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24832) · [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce1bba3600930208).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |

- [`math\linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25924)

  **Форма вызова [`glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25924):**

  ```lm2
  math\linear\cglm\glmc_perlin_vec3(input_point)
  ```

  **Реализация C:** [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-19)

  Источник: [noise.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:25919](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25919) · [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6642a6691b4c2a2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L22894)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L22894):**

  ```lm2
  math\linear\cglm\glmc_vec3(input_v4 input_dest)
  ```

  **Реализация C:** [vec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-13)

  Источник: [vec3.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:22887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22887) · [vec3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:22887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22887)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac327a0b915f1933).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:26 (cglm: glmc_vec3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:22887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22887)

- [`math\linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L25950)

  **Форма вызова [`glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L25950):**

  ```lm2
  math\linear\cglm\glmc_vec3_abs(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-435)

  Источник: [vec3.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-320) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945) · [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65d1c8d20041d55f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:320 (cglm: glmc_vec3_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-320) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945)

- [`math\linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25411)

  **Форма вызова [`glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25411):**

  ```lm2
  math\linear\cglm\glmc_vec3_add(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-91)

  Источник: [vec3.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d847aae4f1daf17).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:78 (cglm: glmc_vec3_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25418)

  **Форма вызова [`glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25418):**

  ```lm2
  math\linear\cglm\glmc_vec3_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-145)

  Источник: [vec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ae07b7a47dc64ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:114 (cglm: glmc_vec3_addadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20582)

  **Форма вызова [`glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20582):**

  ```lm2
  math\linear\cglm\glmc_vec3_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-97)

  Источник: [vec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20574) · [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e63b18f88d71543).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:82 (cglm: glmc_vec3_adds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20574)

- [`math\linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25425)

  **Форма вызова [`glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25425):**

  ```lm2
  math\linear\cglm\glmc_vec3_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-187)

  Источник: [vec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_151bb76620a6e032).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:142 (cglm: glmc_vec3_addsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25749)

  **Форма вызова [`glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25749):**

  ```lm2
  math\linear\cglm\glmc_vec3_angle(input_a input_b)
  ```

  **Реализация C:** [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-229)

  Источник: [vec3.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25735) · [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6749051c4c1c305f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:170 (cglm: glmc_vec3_angle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25735)

- [`math\linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13979)

  **Форма вызова [`glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13979):**

  ```lm2
  math\linear\cglm\glmc_vec3_broadcast(input_val input_d)
  ```

  **Реализация C:** [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-357)

  Источник: [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:13973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13973) · [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1499a4d0efe2aac4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:268 (cglm: glmc_vec3_broadcast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-268) · [Адаптер LMX: math.lm2:13973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13973)

- [`math\linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25432)

  **Форма вызова [`glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25432):**

  ```lm2
  math\linear\cglm\glmc_vec3_center(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-259)

  Источник: [vec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-259)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10707de985e714e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:190 (cglm: glmc_vec3_center)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20479)

  **Форма вызова [`glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20479):**

  ```lm2
  math\linear\cglm\glmc_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-289)

  Источник: [vec3.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20472) · [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-289)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43c023c0de2f1eef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:210 (cglm: glmc_vec3_clamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:20472](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20472)

- [`math\linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25706)

  **Форма вызова [`glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25706):**

  ```lm2
  math\linear\cglm\glmc_vec3_copy(input_a input_dest)
  ```

  **Реализация C:** [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-19)

  Источник: [vec3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25701) · [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_096ede779d6b6e99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:30 (cglm: glmc_vec3_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:25701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25701)

- [`math\linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25439)

  **Форма вызова [`glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25439):**

  ```lm2
  math\linear\cglm\glmc_vec3_cross(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-43)

  Источник: [vec3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_705c7076bc863a23).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:46 (cglm: glmc_vec3_cross)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25446)

  **Форма вызова [`glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25446):**

  ```lm2
  math\linear\cglm\glmc_vec3_crossn(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-49)

  Источник: [vec3.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73db2624c40f0eb5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:50 (cglm: glmc_vec3_crossn)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25755)

  **Форма вызова [`glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25755):**

  ```lm2
  math\linear\cglm\glmc_vec3_distance(input_a input_b)
  ```

  **Реализация C:** [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-265)

  Источник: [vec3.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-198) · [Адаптер LMX: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25735) · [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5ff0d162e217b91).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:198 (cglm: glmc_vec3_distance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-198) · [Адаптер LMX: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25735)

- [`math\linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25761)

  **Форма вызова [`glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25761):**

  ```lm2
  math\linear\cglm\glmc_vec3_distance2(input_a input_b)
  ```

  **Реализация C:** [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-271)

  Источник: [vec3.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25735) · [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-271)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3145226fd4929151).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:194 (cglm: glmc_vec3_distance2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25735)

- [`math\linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25453)

  **Форма вызова [`glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25453):**

  ```lm2
  math\linear\cglm\glmc_vec3_div(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-133)

  Источник: [vec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36ebd3ce53563a94).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:106 (cglm: glmc_vec3_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20500)

  **Форма вызова [`glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20500):**

  ```lm2
  math\linear\cglm\glmc_vec3_divs(input_a input_s input_dest)
  ```

  **Реализация C:** [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-139)

  Источник: [vec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20492) · [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_659ab190f4f39d1b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:110 (cglm: glmc_vec3_divs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20492)

- [`math\linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25767)

  **Форма вызова [`glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25767):**

  ```lm2
  math\linear\cglm\glmc_vec3_dot(input_a input_b)
  ```

  **Реализация C:** [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-37)

  Источник: [vec3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25735) · [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e856fe4de6ce11ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:42 (cglm: glmc_vec3_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:25735](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25735)

- [`math\linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20444)

  **Форма вызова [`glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20444):**

  ```lm2
  math\linear\cglm\glmc_vec3_eq(input_v input_val)
  ```

  **Реализация C:** [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-369)

  Источник: [vec3.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:20437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20437) · [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a05000f42cdedbee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:276 (cglm: glmc_vec3_eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:20437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20437)

- [`math\linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26199)

  **Форма вызова [`glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26199):**

  ```lm2
  math\linear\cglm\glmc_vec3_eq_all(input_v)
  ```

  **Реализация C:** [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-381)

  Источник: [vec3.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-284) · [Адаптер LMX: math.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26194) · [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-381)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb2862a738924bc3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:284 (cglm: glmc_vec3_eq_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-284) · [Адаптер LMX: math.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26194)

- [`math\linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20450)

  **Форма вызова [`glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20450):**

  ```lm2
  math\linear\cglm\glmc_vec3_eq_eps(input_v input_val)
  ```

  **Реализация C:** [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-375)

  Источник: [vec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:20437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20437) · [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-375)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b63c3491eb4de765).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:280 (cglm: glmc_vec3_eq_eps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:20437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20437)

- [`math\linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25809)

  **Форма вызова [`glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25809):**

  ```lm2
  math\linear\cglm\glmc_vec3_eqv(input_a input_b)
  ```

  **Реализация C:** [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-387)

  Источник: [vec3.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-288) · [Адаптер LMX: math.lm2:25803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25803) · [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efd2148980cdf431).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:288 (cglm: glmc_vec3_eqv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-288) · [Адаптер LMX: math.lm2:25803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25803)

- [`math\linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25815)

  **Форма вызова [`glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25815):**

  ```lm2
  math\linear\cglm\glmc_vec3_eqv_eps(input_a input_b)
  ```

  **Реализация C:** [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-393)

  Источник: [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:25803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25803) · [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d12eb7c12a9af85f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:292 (cglm: glmc_vec3_eqv_eps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:25803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25803)

- [`math\linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25906)

  **Форма вызова [`glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25906):**

  ```lm2
  math\linear\cglm\glmc_vec3_faceforward(input_n input_v input_nref input_dest)
  ```

  **Реализация C:** [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-489)

  Источник: [vec3.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-356) · [Адаптер LMX: math.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25899) · [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-489)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cfce1f564a87ada9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:356 (cglm: glmc_vec3_faceforward)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-356) · [Адаптер LMX: math.lm2:25899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25899)

- [`math\linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20460)

  **Форма вызова [`glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20460):**

  ```lm2
  math\linear\cglm\glmc_vec3_fill(input_v input_val)
  ```

  **Реализация C:** [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-363)

  Источник: [vec3.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:20454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20454) · [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5eddaa5c909ebef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:272 (cglm: glmc_vec3_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:20454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20454)

- [`math\linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L25956)

  **Форма вызова [`glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L25956):**

  ```lm2
  math\linear\cglm\glmc_vec3_floor(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-447)

  Источник: [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-328) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945) · [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4edc31563e7f30c8).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:328 (cglm: glmc_vec3_floor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-328) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945)

- [`math\linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L25962)

  **Форма вызова [`glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L25962):**

  ```lm2
  math\linear\cglm\glmc_vec3_fract(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-441)

  Источник: [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945) · [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-441)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b2aa2f90b48038b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:324 (cglm: glmc_vec3_fract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945)

- [`math\linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26110)

  **Форма вызова [`glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26110):**

  ```lm2
  math\linear\cglm\glmc_vec3_hadd(input_v)
  ```

  **Реализация C:** [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-471)

  Источник: [vec3.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-344) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105) · [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-471)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_de5e15eed9795671).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:344 (cglm: glmc_vec3_hadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-344) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105)

- [`math\linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26204)

  **Форма вызова [`glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26204):**

  ```lm2
  math\linear\cglm\glmc_vec3_isinf(input_v)
  ```

  **Реализация C:** [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-417)

  Источник: [vec3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-308) · [Адаптер LMX: math.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26194) · [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-417)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ddcd44c1147808d1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:308 (cglm: glmc_vec3_isinf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-308) · [Адаптер LMX: math.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26194)

- [`math\linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26209)

  **Форма вызова [`glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26209):**

  ```lm2
  math\linear\cglm\glmc_vec3_isnan(input_v)
  ```

  **Реализация C:** [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-411)

  Источник: [vec3.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26194) · [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-411)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a5718397d897000).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:304 (cglm: glmc_vec3_isnan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26194)

- [`math\linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26214)

  **Форма вызова [`glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26214):**

  ```lm2
  math\linear\cglm\glmc_vec3_isvalid(input_v)
  ```

  <a id="worked-capi_ee6db4513f138ded"></a>
  **Пример на LMX · `glmc_vec3_isvalid`**

  Сохраним ответ `glmc_vec3_isvalid` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math\linear\cglm\glmc_vec3_isvalid(v)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-423)

  Источник: [vec3.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26194) · [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee6db4513f138ded).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:312 (cglm: glmc_vec3_isvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-312) · [Адаптер LMX: math.lm2:26194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26194)

- [`math\linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21044)

  **Форма вызова [`glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21044):**

  ```lm2
  math\linear\cglm\glmc_vec3_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-301)

  Источник: [vec3.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035) · [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-301)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a10f41f9ee9214c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:218 (cglm: glmc_vec3_lerp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035)

- [`math\linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21052)

  **Форма вызова [`glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21052):**

  ```lm2
  math\linear\cglm\glmc_vec3_lerpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-307)

  Источник: [vec3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-222) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035) · [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7cc8a72d4d7d21).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:222 (cglm: glmc_vec3_lerpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-222) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035)

- [`math\linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12991)

  **Форма вызова [`glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12991):**

  ```lm2
  math\linear\cglm\glmc_vec3_make(input_src input_dest)
  ```

  **Реализация C:** [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-483)

  Источник: [vec3.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-352) · [Адаптер LMX: math.lm2:12985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12985) · [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-483)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99281e33b951065a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:352 (cglm: glmc_vec3_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-352) · [Адаптер LMX: math.lm2:12985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12985)

- [`math\linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26115)

  **Форма вызова [`glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26115):**

  ```lm2
  math\linear\cglm\glmc_vec3_max(input_v)
  ```

  **Реализация C:** [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-399)

  Источник: [vec3.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-296) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105) · [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_899390e1f47e17f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:296 (cglm: glmc_vec3_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-296) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105)

- [`math\linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25460)

  **Форма вызова [`glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25460):**

  ```lm2
  math\linear\cglm\glmc_vec3_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-169)

  Источник: [vec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50cd869042e146a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:130 (cglm: glmc_vec3_maxadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25467)

  **Форма вызова [`glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25467):**

  ```lm2
  math\linear\cglm\glmc_vec3_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-205)

  Источник: [vec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce64f7e0fcd171f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:154 (cglm: glmc_vec3_maxsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25474)

  **Форма вызова [`glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25474):**

  ```lm2
  math\linear\cglm\glmc_vec3_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-277)

  Источник: [vec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99fd04d46528114d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:202 (cglm: glmc_vec3_maxv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26120)

  **Форма вызова [`glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26120):**

  ```lm2
  math\linear\cglm\glmc_vec3_min(input_v)
  ```

  **Реализация C:** [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-405)

  Источник: [vec3.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105) · [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-405)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66fa91a33fbef240).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:300 (cglm: glmc_vec3_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-300) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105)

- [`math\linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25481)

  **Форма вызова [`glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25481):**

  ```lm2
  math\linear\cglm\glmc_vec3_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-175)

  Источник: [vec3.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e0075439ee60c37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:134 (cglm: glmc_vec3_minadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25488)

  **Форма вызова [`glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25488):**

  ```lm2
  math\linear\cglm\glmc_vec3_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-211)

  Источник: [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_026aa77dc64fd561).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:158 (cglm: glmc_vec3_minsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25495)

  **Форма вызова [`glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25495):**

  ```lm2
  math\linear\cglm\glmc_vec3_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-283)

  Источник: [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7d602630bbd844a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:206 (cglm: glmc_vec3_minv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-206) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21060)

  **Форма вызова [`glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21060):**

  ```lm2
  math\linear\cglm\glmc_vec3_mix(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035)

  Источник: [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035) · [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_274f88a16b9ec0ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:226 (cglm: glmc_vec3_mix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035)

- [`math\linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21068)

  **Форма вызова [`glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21068):**

  ```lm2
  math\linear\cglm\glmc_vec3_mixc(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035)

  Источник: [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035) · [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_38a29847a60fbaca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:232 (cglm: glmc_vec3_mixc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035)

- [`math\linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20589)

  **Форма вызова [`glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20589):**

  ```lm2
  math\linear\cglm\glmc_vec3_mods(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-453)

  Источник: [vec3.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-332) · [Адаптер LMX: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20574) · [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c74f4a231dfe89ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:332 (cglm: glmc_vec3_mods)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-332) · [Адаптер LMX: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20574)

- [`math\linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25849)

  **Форма вызова [`glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25849):**

  ```lm2
  math\linear\cglm\glmc_vec3_mul(input_a input_b input_d)
  ```

  **Реализация C:** [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-115)

  Источник: [vec3.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:25835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25835) · [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f33f5c31007f92a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:94 (cglm: glmc_vec3_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:25835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25835)

- [`math\linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25502)

  **Форма вызова [`glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25502):**

  ```lm2
  math\linear\cglm\glmc_vec3_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-157)

  Источник: [vec3.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25825a4de19e31f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:122 (cglm: glmc_vec3_muladd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20507)

  **Форма вызова [`glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20507):**

  ```lm2
  math\linear\cglm\glmc_vec3_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-163)

  Источник: [vec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20492) · [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ae4a7127413f7aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:126 (cglm: glmc_vec3_muladds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20492)

- [`math\linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25509)

  **Форма вызова [`glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25509):**

  ```lm2
  math\linear\cglm\glmc_vec3_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-193)

  Источник: [vec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5480164ca865ad0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:146 (cglm: glmc_vec3_mulsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20514)

  **Форма вызова [`glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20514):**

  ```lm2
  math\linear\cglm\glmc_vec3_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-199)

  Источник: [vec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20492) · [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1e94d1c9a2cae24d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:150 (cglm: glmc_vec3_mulsubs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:20492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20492)

- [`math\linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L25857)

  доб.

  **Форма вызова [`glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L25857):**

  ```lm2
  math\linear\cglm\glmc_vec3_mulv(input_a input_b input_d)
  ```

  **Реализация C:** [vec3.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-351)

  Источник: [vec3.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-347) · [vec3.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:25835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25835)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53f6d801774f8f3a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:264 (cglm: glmc_vec3_mulv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-264) · [Адаптер LMX: math.lm2:25835](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25835)

- [`math\linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26233)

  **Форма вызова [`glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26233):**

  ```lm2
  math\linear\cglm\glmc_vec3_negate(input_v)
  ```

  **Реализация C:** [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-217)

  Источник: [vec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26229) · [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_38673d1cc6ce16ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:162 (cglm: glmc_vec3_negate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26229)

- [`math\linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25968)

  **Форма вызова [`glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25968):**

  ```lm2
  math\linear\cglm\glmc_vec3_negate_to(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-223)

  Источник: [vec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-166) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945) · [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5bc4d6afe337f37c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:166 (cglm: glmc_vec3_negate_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-166) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945)

- [`math\linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26125)

  **Форма вызова [`glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26125):**

  ```lm2
  math\linear\cglm\glmc_vec3_norm(input_v)
  ```

  **Реализация C:** [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-55)

  Источник: [vec3.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105) · [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee6435e0ba3646f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:54 (cglm: glmc_vec3_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105)

- [`math\linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26130)

  **Форма вызова [`glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26130):**

  ```lm2
  math\linear\cglm\glmc_vec3_norm2(input_v)
  ```

  **Реализация C:** [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-73)

  Источник: [vec3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105) · [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_49b6e4a532c46af1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:58 (cglm: glmc_vec3_norm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105)

- [`math\linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26135)

  **Форма вызова [`glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26135):**

  ```lm2
  math\linear\cglm\glmc_vec3_norm_inf(input_v)
  ```

  **Реализация C:** [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-85)

  Источник: [vec3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105) · [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7e90001bc13e89e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:66 (cglm: glmc_vec3_norm_inf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105)

- [`math\linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26140)

  **Форма вызова [`glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26140):**

  ```lm2
  math\linear\cglm\glmc_vec3_norm_one(input_v)
  ```

  **Реализация C:** [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-79)

  Источник: [vec3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105) · [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da5fdb761d6397c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:62 (cglm: glmc_vec3_norm_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:26105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26105)

- [`math\linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26238)

  **Форма вызова [`glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26238):**

  ```lm2
  math\linear\cglm\glmc_vec3_normalize(input_v)
  ```

  **Реализация C:** [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-67)

  Источник: [vec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26229) · [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_758e646e198dfb6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:74 (cglm: glmc_vec3_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26229)

- [`math\linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25974)

  **Форма вызова [`glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25974):**

  ```lm2
  math\linear\cglm\glmc_vec3_normalize_to(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-61)

  Источник: [vec3.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945) · [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2beb2155d684ae5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:70 (cglm: glmc_vec3_normalize_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945)

- [`math\linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26243)

  **Форма вызова [`glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26243):**

  ```lm2
  math\linear\cglm\glmc_vec3_one(input_v)
  ```

  **Реализация C:** [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-31)

  Источник: [vec3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26229) · [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_949d7899a270f382).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:38 (cglm: glmc_vec3_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26229)

- [`math\linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L25980)

  **Форма вызова [`glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L25980):**

  ```lm2
  math\linear\cglm\glmc_vec3_ortho(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-295)

  Источник: [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945) · [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-295)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_744e61acb02b38df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: vec3.h:214 (cglm: glmc_vec3_ortho)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945)

- [`math\linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20407)

  **Форма вызова [`glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20407):**

  ```lm2
  math\linear\cglm\glmc_vec3_print(input_vec input_ostream)
  ```

  **Реализация C:** [io.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=ru#line-36)

  Источник: [io.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20401) · [io.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:20401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f32bc75ded7dd989).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25516)

  **Форма вызова [`glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25516):**

  ```lm2
  math\linear\cglm\glmc_vec3_proj(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-253)

  Источник: [vec3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-186) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e084cfb0bf0027a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:186 (cglm: glmc_vec3_proj)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-186) · [Адаптер LMX: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405)

- [`math\linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26065)

  **Форма вызова [`glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26065):**

  ```lm2
  math\linear\cglm\glmc_vec3_reflect(input_v input_n input_dest)
  ```

  **Реализация C:** [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-495)

  Источник: [vec3.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-360) · [Адаптер LMX: math.lm2:26059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26059) · [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70c67ec459b62d8d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:360 (cglm: glmc_vec3_reflect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-360) · [Адаптер LMX: math.lm2:26059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26059)

- [`math\linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21190)

  **Форма вызова [`glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21190):**

  ```lm2
  math\linear\cglm\glmc_vec3_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация C:** [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-501)

  Источник: [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-364) · [Адаптер LMX: math.lm2:21180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21180) · [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-501)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ff8b5f35f486afa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:364 (cglm: glmc_vec3_refract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-364) · [Адаптер LMX: math.lm2:21180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21180)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
