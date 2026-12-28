# Векторы — 2

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math.linear\vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27453)

  проверить, равен ли вектор другому (без эпсилона)

  **Форма вызова [`glm_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27453):**

  ```lm2
  math.linear\cglm\vec4_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-128) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27446)

  Источник: [vec4-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-120) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27446) · [vec4-ext.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-128) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27446)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e85e45c274ddafde).

  <a id="reading-method-capi_e85e45c274ddafde"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27460)

  проверьте, равен ли вектор другому (с эпсилоном)

  **Форма вызова [`glm_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27460):**

  ```lm2
  math.linear\cglm\vec4_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-143) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27446)

  Источник: [vec4-ext.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-135) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27446) · [vec4-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-143) · [LMX adapter: math.lm2:27446](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27446)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_121239f273ddf13f).

  <a id="reading-method-capi_121239f273ddf13f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22612)

  заполнить вектор указанным значением

  **Форма вызова [`glm_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22612):**

  ```lm2
  math.linear\cglm\vec4_fill(input_v input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-69) · [LMX adapter: math.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22599)

  Источник: [vec4-ext.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-61) · [LMX adapter: math.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22599) · [vec4-ext.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-69) · [LMX adapter: math.lm2:22599](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22599)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_454b935604582d28).

  <a id="reading-method-capi_454b935604582d28"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27757)

  пол каждого векторного элемента

  **Форма вызова [`glm_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27757):**

  ```lm2
  math.linear\cglm\vec4_floor(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-305) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4-ext.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-297) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-305) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9401df4e2d3f8f9d).

  <a id="reading-method-capi_9401df4e2d3f8f9d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27764)

  дробная часть каждого элемента вектора

  **Форма вызова [`glm_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27764):**

  ```lm2
  math.linear\cglm\vec4_fract(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-290) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-282) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-290) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd718f10daa520ff).

  <a id="reading-method-capi_cd718f10daa520ff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27891)

  векторное сокращение путем суммирования

  **Результат:** сумма всех элементов вектора

  **Форма вызова [`glm_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27891):**

  ```lm2
  math.linear\cglm\vec4_hadd(input_v)
  ```

  <a id="worked-capi_af6d08ea0335af7a"></a>
  **Пример на LMX · `glm_vec4_hadd`**

  Вектор readings хранит четыре температуры — 18, 20, 21 и 21 градус. Вычислим среднее.

  ```lm2
  float:
      total := math.linear\cglm\vec4_hadd(readings), mean := total / 4.0
  ```

  Сумма равна 80, средняя температура равна 20 градусам.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: может переполниться

  </details>

  **Реализация в заголовке:** [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-371) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  Источник: [vec4-ext.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-362) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849) · [vec4-ext.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-371) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6d08ea0335af7a).

  <a id="reading-method-capi_af6d08ea0335af7a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27833)

  проверьте, является ли один из элементов INFINITY, вы должны использовать его только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glm_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27833):**

  ```lm2
  math.linear\cglm\vec4_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-209) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821)

  Источник: [vec4-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-201) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821) · [vec4-ext.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-209) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_129e41b448fcdd17).

  <a id="reading-method-capi_129e41b448fcdd17"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27839)

  проверьте, является ли один из элементов NaN (а не числом), вы должны использовать это только в режиме DEBUG или в очень критических утверждениях

  **Форма вызова [`glm_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27839):**

  ```lm2
  math.linear\cglm\vec4_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-192) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821)

  Источник: [vec4-ext.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-184) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821) · [vec4-ext.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-192) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1045af68755fee5f).

  <a id="reading-method-capi_1045af68755fee5f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27845)

  проверьте, все ли элементы действительны. Номер следует использовать только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glm_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27845):**

  ```lm2
  math.linear\cglm\vec4_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-226) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821)

  Источник: [vec4-ext.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-218) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821) · [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-226) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e7d18025546e4c1).

  <a id="reading-method-capi_3e7d18025546e4c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22973)

  линейная интерполяция между двумя векторами

  **Форма вызова [`glm_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22973):**

  ```lm2
  math.linear\cglm\vec4_lerp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1093) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  Источник: [vec4.h:1081](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1081) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915) · [vec4.h:1093](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1093) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42e50574366d6300).

  <a id="reading-method-capi_42e50574366d6300"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22982)

  линейная интерполяция между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22982):**

  ```lm2
  math.linear\cglm\vec4_lerpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1115) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  Источник: [vec4.h:1103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1103) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915) · [vec4.h:1115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1115) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04cd58b65b677ab1).

  <a id="reading-method-capi_04cd58b65b677ab1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13015)

  Создать четырехмерный вектор из pointer

  **Форма вызова [`glm_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13015):**

  ```lm2
  math.linear\cglm\vec4_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1288) · [LMX adapter: math.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13002)

  Источник: [vec4.h:1280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1280) · [LMX adapter: math.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13002) · [vec4.h:1288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1288) · [LMX adapter: math.lm2:13002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d1dd70b8116d0e6).

  <a id="reading-method-capi_2d1dd70b8116d0e6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27897)

  максимальное значение вектора

  **Форма вызова [`glm_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27897):**

  ```lm2
  math.linear\cglm\vec4_max(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-157) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  Источник: [vec4-ext.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-150) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849) · [vec4-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-157) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09c883d26b87b80d).

  <a id="reading-method-capi_09c883d26b87b80d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27354)

  добавить максимум два вектора в результат/назначение

  **Форма вызова [`glm_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27354):**

  ```lm2
  math.linear\cglm\vec4_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-656) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-645) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-656) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad1a2edbcbc59935).

  <a id="reading-method-capi_ad1a2edbcbc59935"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27362)

  субмакс из двух векторов в dest

  **Форма вызова [`glm_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27362):**

  ```lm2
  math.linear\cglm\vec4_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-822) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-811) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:822](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-822) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a9b674a2bb8d415).

  <a id="reading-method-capi_2a9b674a2bb8d415"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27370)

  максимальные значения векторов

  **Форма вызова [`glm_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27370):**

  ```lm2
  math.linear\cglm\vec4_maxv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1023) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:1014](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1014) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:1023](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1023) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6675bbd332a6ff9b).

  <a id="reading-method-capi_6675bbd332a6ff9b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27903)

  минимальное значение вектора

  **Форма вызова [`glm_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27903):**

  ```lm2
  math.linear\cglm\vec4_min(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-174) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  Источник: [vec4-ext.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-167) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849) · [vec4-ext.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-174) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c0652f940cf62854).

  <a id="reading-method-capi_c0652f940cf62854"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27378)

  добавить минимум двух векторов в результат/назначение

  **Форма вызова [`glm_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27378):**

  ```lm2
  math.linear\cglm\vec4_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-685) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:674](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-674) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-685) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_453253034fb39a2d).

  <a id="reading-method-capi_453253034fb39a2d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27386)

  субмин двух векторов до dest

  **Форма вызова [`glm_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27386):**

  ```lm2
  math.linear\cglm\vec4_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-851) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:840](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-840) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-851) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95f2dc3a1bd9b3d8).

  <a id="reading-method-capi_95f2dc3a1bd9b3d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27394)

  минимальные значения векторов

  **Форма вызова [`glm_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27394):**

  ```lm2
  math.linear\cglm\vec4_minv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1043) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1034) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1043) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f642ebf71d0f25fd).

  <a id="reading-method-capi_f642ebf71d0f25fd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22991)

  линейная интерполяция между двумя векторами

  **Форма вызова [`glm_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22991):**

  ```lm2
  math.linear\cglm\vec4_mix(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1131) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  Источник: [vec4.h:1119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1119) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915) · [vec4.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1131) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7d4c6adeb60bfc7).

  <a id="reading-method-capi_b7d4c6adeb60bfc7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23000)

  линейная интерполяция между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23000):**

  ```lm2
  math.linear\cglm\vec4_mixc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + т * (до – от)

  </details>

  **Реализация в заголовке:** [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1147) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  Источник: [vec4.h:1135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1135) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915) · [vec4.h:1147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1147) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa5a62de4fe61e7d).

  <a id="reading-method-capi_fa5a62de4fe61e7d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22759)

  mod каждого элемента вектора, результат записывается в dest (dest = v % s)

  **Форма вызова [`glm_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22759):**

  ```lm2
  math.linear\cglm\vec4_mods(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-321) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  Источник: [vec4-ext.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-312) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692) · [vec4-ext.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-321) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3697d63819b2b8e9).

  <a id="reading-method-capi_3697d63819b2b8e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27402)

  умножить два вектора (покомпонентное умножение)

  **Форма вызова [`glm_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27402):**

  ```lm2
  math.linear\cglm\vec4_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-440) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-431) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-440) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25ea1786e5a06c0b).

  <a id="reading-method-capi_25ea1786e5a06c0b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27410)

  mul двух векторов и добавить результат в dest

  **Форма вызова [`glm_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27410):**

  ```lm2
  math.linear\cglm\vec4_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-612) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-601) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-612) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d67f07ba41c9215c).

  <a id="reading-method-capi_d67f07ba41c9215c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22660)

  вектор mul со скаляром и добавить результат к сумме

  **Форма вызова [`glm_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22660):**

  ```lm2
  math.linear\cglm\vec4_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-634) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22637)

  Источник: [vec4.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-623) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22637) · [vec4.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-634) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22637)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_158cbbff180ecd8a).

  <a id="reading-method-capi_158cbbff180ecd8a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27418)

  mul двух векторов и дополнительный результат в dest

  **Форма вызова [`glm_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27418):**

  ```lm2
  math.linear\cglm\vec4_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-778) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:767](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-767) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-778) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0829eb392e0886b0).

  <a id="reading-method-capi_0829eb392e0886b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22668)

  вектор mul со скаляром и дополнительным результатом для dest

  **Форма вызова [`glm_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22668):**

  ```lm2
  math.linear\cglm\vec4_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-800) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22637)

  Источник: [vec4.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-789) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22637) · [vec4.h:800](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-800) · [LMX adapter: math.lm2:22637](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22637)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_92503056ae32de16).

  <a id="reading-method-capi_92503056ae32de16"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27998)

  перевернутый знак всех member vec4

  **Форма вызова [`glm_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27998):**

  ```lm2
  math.linear\cglm\vec4_negate(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-899) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973)

  Источник: [vec4.h:892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-892) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973) · [vec4.h:899](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-899) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_27bc2b7b1104c6f1).

  <a id="reading-method-capi_27bc2b7b1104c6f1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27771)

  инвертировать компоненты вектора и сохранить результат в dest

  **Форма вызова [`glm_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27771):**

  ```lm2
  math.linear\cglm\vec4_negate_to(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-877) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-869) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4.h:877](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-877) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6589afde10d421a).

  <a id="reading-method-capi_d6589afde10d421a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27910)

  евклидова норма (величина), также называемая нормой L2, это даст величину вектора в евклидовом пространстве.

  **Результат:** норма

  **Форма вызова [`glm_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27910):**

  ```lm2
  math.linear\cglm\vec4_norm(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-276) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  Источник: [vec4.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-266) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849) · [vec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-276) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c7547c4682374f5).

  <a id="reading-method-capi_1c7547c4682374f5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27917)

  норма * норма (величина) vec

  **Результат:** норма * норма

  **Форма вызова [`glm_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27917):**

  ```lm2
  math.linear\cglm\vec4_norm2(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  мы можем использовать эту function вместо вызова норма * норма, потому что она вызовет function sqrtf дважды, но с помощью этой function мы можем избежать вызова function, возможно, это не хорошее имя для этой function

  </details>

  **Реализация в заголовке:** [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-262) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  Источник: [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-249) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849) · [vec4.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-262) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_556d5c255978f221).

  <a id="reading-method-capi_556d5c255978f221"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27925)

  норма бесконечности vec4 Также известна как максимальная норма. Норма бесконечности — это наибольшая величина среди каждого элемента вектора. Он рассчитывается как максимальное из абсолютных значений компонент вектора.

  **Результат:** норма бесконечности

  **Форма вызова [`glm_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27925):**

  ```lm2
  math.linear\cglm\vec4_norm_inf(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вычисляет:
  inf норма = max(|v[0]|, |v[1]|, |v[2]|, |v[3]|)

  </details>

  **Реализация в заголовке:** [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-325) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  Источник: [vec4.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-310) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849) · [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-325) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cec5369ab4aa4c69).

  <a id="reading-method-capi_cec5369ab4aa4c69"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27934)

  L1 норма vec4 Также известна как норма Манхэттенского расстояния или норма такси. L1 Норма — это сумма величин векторов в пространстве. Он рассчитывается как сумма абсолютных значений компонент вектора. В этой норме все компоненты вектора имеют одинаковый вес.

  **Результат:** L1 норма

  **Форма вызова [`glm_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27934):**

  ```lm2
  math.linear\cglm\vec4_norm_one(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вычисляет:
  L1 норма = |v[0]| + |v[1]| + |v[2]| + |v[3]|

  </details>

  **Реализация в заголовке:** [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-300) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  Источник: [vec4.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-284) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849) · [vec4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-300) · [LMX adapter: math.lm2:27849](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27849)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_507db8d61e288fb0).

  <a id="reading-method-capi_507db8d61e288fb0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28004)

  нормализовать vec4 и сохранить результат в том же vec

  **Форма вызова [`glm_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28004):**

  ```lm2
  math.linear\cglm\vec4_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-962) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973)

  Источник: [vec4.h:955](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-955) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973) · [vec4.h:962](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-962) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b3c6c186ef6e5cb).

  <a id="reading-method-capi_8b3c6c186ef6e5cb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27778)

  нормализовать vec4 до dest

  **Форма вызова [`glm_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27778):**

  ```lm2
  math.linear\cglm\vec4_normalize_to(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-911) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4.h:903](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-903) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-911) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f689255c8e66827).

  <a id="reading-method-capi_8f689255c8e66827"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28010)

  сделать вектор одним

  **Форма вызова [`glm_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28010):**

  ```lm2
  math.linear\cglm\vec4_one(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-216) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973)

  Источник: [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-209) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973) · [vec4.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-216) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3526bb425a89146b).

  <a id="reading-method-capi_3526bb425a89146b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22558)

  **Форма вызова [`glm_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22558):**

  ```lm2
  math.linear\cglm\vec4_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-247) · [LMX adapter: math.lm2:22546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22546)

  Источник: [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-247) · [LMX adapter: math.lm2:22546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22546) · [io.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-247) · [LMX adapter: math.lm2:22546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22546)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_213d7970c35d4abd).

  <a id="reading-method-capi_213d7970c35d4abd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27817)

  вектор отражения с использованием падающего луча и нормали к поверхности

  **Форма вызова [`glm_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27817):**

  ```lm2
  math.linear\cglm\vec4_reflect(input_v input_n input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1302) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27803)

  Источник: [vec4.h:1293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1293) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27803) · [vec4.h:1302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1302) · [LMX adapter: math.lm2:27803](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27803)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_03cbc4b6fb0cb31e).

  <a id="reading-method-capi_03cbc4b6fb0cb31e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23034)

  вычисляет вектор преломления для вектора падения и нормали к поверхности.

  **Результат:** true, если происходит рефракция; false, если происходит полное внутреннее отражение.

  **Форма вызова [`glm_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23034):**

  ```lm2
  math.linear\cglm\vec4_refract(input_v input_n input_eta input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет вектор преломления на основе закона Снеллиуса. Если происходит полное внутреннее отражение (угол слишком велик для данной эта), dest устанавливается в ноль и возвращает false.
  В противном случае вычисляет вектор преломления, сохраняет его в dest и возвращает true.

  эта реализация не сохраняет явно компонент 'w' вектора инцидентов 'I' в выходных данных 'dest', пользователи, которым требуется сохранение компонента 'w', должны вручную настроить 'dest' после вызова этой function.

  </details>

  **Реализация в заголовке:** [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1332) · [LMX adapter: math.lm2:23022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23022)

  Источник: [vec4.h:1312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1312) · [LMX adapter: math.lm2:23022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23022) · [vec4.h:1332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1332) · [LMX adapter: math.lm2:23022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15432721a9c0564f).

  <a id="reading-method-capi_15432721a9c0564f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22767)

  умножить/масштабировать вектор vec4 со скаляром: результат = v * s

  **Форма вызова [`glm_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22767):**

  ```lm2
  math.linear\cglm\vec4_scale(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-464) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  Источник: [vec4.h:455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-455) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692) · [vec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-464) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acad670a8e7e44eb).

  <a id="reading-method-capi_acad670a8e7e44eb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22775)

  сделайте векторный масштаб vec4, как указано: результат = единица (v) * s

  **Форма вызова [`glm_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22775):**

  ```lm2
  math.linear\cglm\vec4_scale_as(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-488) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  Источник: [vec4.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-479) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692) · [vec4.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-488) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2815f1e7de448575).

  <a id="reading-method-capi_2815f1e7de448575"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27785)

  получить знак bit 32 float как +1, -1, 0

  **Форма вызова [`glm_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27785):**

  ```lm2
  math.linear\cglm\vec4_sign(input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Важно: он возвращает 0 для ввода нуля/NaN.

  </details>

  **Реализация в заголовке:** [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-239) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4-ext.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-230) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-239) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26742df5a68de69e).

  <a id="reading-method-capi_26742df5a68de69e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23009)

  гладкая интерполяция Эрмита между двумя векторами

  **Форма вызова [`glm_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23009):**

  ```lm2
  math.linear\cglm\vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: t^2 * (3 - 2*t)

  </details>

  **Реализация в заголовке:** [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1213) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  Источник: [vec4.h:1201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1201) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915) · [vec4.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1213) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8db61fcf4a684edd).

  <a id="reading-method-capi_8db61fcf4a684edd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23018)

  гладкая интерполяция Эрмита между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23018):**

  ```lm2
  math.linear\cglm\vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: t^2 * (3 - 2*t)

  </details>

  **Реализация в заголовке:** [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1235) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  Источник: [vec4.h:1223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1223) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915) · [vec4.h:1235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1235) · [LMX adapter: math.lm2:22915](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22915)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3a97a86906f1235).

  <a id="reading-method-capi_f3a97a86906f1235"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27576)

  пороговая function с плавным переходом

  **Форма вызова [`glm_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27576):**

  ```lm2
  math.linear\cglm\vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1194) · [LMX adapter: math.lm2:27560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27560)

  Источник: [vec4.h:1184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1184) · [LMX adapter: math.lm2:27560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27560) · [vec4.h:1194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1194) · [LMX adapter: math.lm2:27560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27560)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8d8eb8821ea7cc5).

  <a id="reading-method-capi_d8d8eb8821ea7cc5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13626)

  пороговая function с плавным переходом (одномерная)

  **Форма вызова [`glm_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13626):**

  ```lm2
  math.linear\cglm\vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1177) · [LMX adapter: math.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13609)

  Источник: [vec4.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1167) · [LMX adapter: math.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13609) · [vec4.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1177) · [LMX adapter: math.lm2:13609](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13609)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ae5709fef1f8a99).

  <a id="reading-method-capi_4ae5709fef1f8a99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27792)

  квадратный корень из каждого элемента вектора

  **Форма вызова [`glm_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27792):**

  ```lm2
  math.linear\cglm\vec4_sqrt(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-389) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4-ext.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-381) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4-ext.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-389) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25fe0f3a8fbcf180).

  <a id="reading-method-capi_25fe0f3a8fbcf180"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27594)

  пороговая function

  **Форма вызова [`glm_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27594):**

  ```lm2
  math.linear\cglm\vec4_step(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1160) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27580)

  Источник: [vec4.h:1151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1151) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27580) · [vec4.h:1160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1160) · [LMX adapter: math.lm2:27580](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27580)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0aba096689fa1d3f).

  <a id="reading-method-capi_0aba096689fa1d3f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22688)

  пороговое значение с *вектором* в качестве порогового условия: (x <edge[i]) ? 0.0 : 1.0

  **Форма вызова [`glm_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22688):**

  ```lm2
  math.linear\cglm\vec4_stepr(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-355) · [LMX adapter: math.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22672)

  Источник: [vec4-ext.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-345) · [LMX adapter: math.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22672) · [vec4-ext.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-355) · [LMX adapter: math.lm2:22672](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22672)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00086266c34fba62).

  <a id="reading-method-capi_00086266c34fba62"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14100)

  пороговое значение каждого элемента вектора со скалярным условием: (x[i] < ребро) ? 0.0 : 1.0

  **Форма вызова [`glm_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14100):**

  ```lm2
  math.linear\cglm\vec4_steps(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-338) · [LMX adapter: math.lm2:14085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14085)

  Источник: [vec4-ext.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-328) · [LMX adapter: math.lm2:14085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14085) · [vec4-ext.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-338) · [LMX adapter: math.lm2:14085](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14085)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c547d7aae9ca29b0).

  <a id="reading-method-capi_c547d7aae9ca29b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27426)

  вычесть вектор b из результата векторного сохранения в dest (d = a - b)

  **Форма вызова [`glm_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27426):**

  ```lm2
  math.linear\cglm\vec4_sub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-392) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-383) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-392) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f64275acf8cf35d).

  <a id="reading-method-capi_9f64275acf8cf35d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27434)

  под два вектора и добавить результат в dest

  **Форма вызова [`glm_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27434):**

  ```lm2
  math.linear\cglm\vec4_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-580) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-569) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-580) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7c0bf2998044b3d).

  <a id="reading-method-capi_c7c0bf2998044b3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22783)

  вычесть скаляр из вектора v, сохранить результат в dest (d = v - vec(s))

  **Форма вызова [`glm_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22783):**

  ```lm2
  math.linear\cglm\vec4_subs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-416) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  Источник: [vec4.h:407](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-407) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692) · [vec4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-416) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a615d1b565231f65).

  <a id="reading-method-capi_a615d1b565231f65"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27442)

  под два вектора и подрезультат к dest

  **Форма вызова [`glm_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27442):**

  ```lm2
  math.linear\cglm\vec4_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-714) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-703) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-714) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bca7479d6fbdce94).

  <a id="reading-method-capi_bca7479d6fbdce94"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27538)

  поменять местами два вектора

  **Форма вызова [`glm_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27538):**

  ```lm2
  math.linear\cglm\vec4_swap(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1354) · [LMX adapter: math.lm2:27526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27526)

  Источник: [vec4.h:1349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1349) · [LMX adapter: math.lm2:27526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27526) · [vec4.h:1354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1354) · [LMX adapter: math.lm2:27526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6bd45db12f4c5259).

  <a id="reading-method-capi_6bd45db12f4c5259"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22804)

  Компоненты вектора Swizzle

  **Форма вызова [`glm_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22804):**

  ```lm2
  math.linear\cglm\vec4_swizzle(input_v input_mask input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вы можете использовать существующие mask, например. GLM_XXXX, GLM_WZYX

  </details>

  **Реализация в заголовке:** [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1269) · [LMX adapter: math.lm2:22788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22788)

  Источник: [vec4.h:1258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1258) · [LMX adapter: math.lm2:22788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22788) · [vec4.h:1269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1269) · [LMX adapter: math.lm2:22788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22788)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b46e50c38b3c0999).

  <a id="reading-method-capi_b46e50c38b3c0999"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27799)

  скопировать все member [a] в [dest]

  **Форма вызова [`glm_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27799):**

  ```lm2
  math.linear\cglm\vec4_ucopy(input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  alignment не требуется

  </details>

  **Реализация в заголовке:** [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-175) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-165) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-175) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d70f2a573a4bef10).

  <a id="reading-method-capi_d70f2a573a4bef10"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28016)

  сделать вектор нулевым

  **Форма вызова [`glm_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28016):**

  ```lm2
  math.linear\cglm\vec4_zero(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-194) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973)

  Источник: [vec4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-187) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973) · [vec4.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-194) · [LMX adapter: math.lm2:27973](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27973)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee4c9b60b6f7c059).

  <a id="reading-method-capi_ee4c9b60b6f7c059"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27617)

  **Форма вызова [`glmc_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27617):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec4(input_point)
  ```

  **Реализация C:** [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-13)

  Источник: [noise.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=ru#line-18) · [LMX adapter: math.lm2:27612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27612) · [noise.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e69031dee91cbd60).

  <a id="reading-method-capi_e69031dee91cbd60"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27602)

  **Форма вызова [`glmc_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27602):**

  ```lm2
  math.linear\cglm\glmc_plane_normalize(input_plane)
  ```

  **Реализация C:** [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=ru#line-13)

  Источник: [plane.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fplane.h&lang=ru#line-18) · [LMX adapter: math.lm2:27598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27598) · [plane.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fplane.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_645713e6caca3aec).

  <a id="reading-method-capi_645713e6caca3aec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math.linear\glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14125)

  **Форма вызова [`glmc_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14125):**

  ```lm2
  math.linear\cglm\glmc_ivec2(input_v input_dest)
  ```

  **Реализация C:** [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-13)

  Источник: [ivec2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-18) · [LMX adapter: math.lm2:14119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14119) · [ivec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3576f0132ca2bb9f).

  <a id="reading-method-capi_3576f0132ca2bb9f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10253)

  **Форма вызова [`glmc_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10253):**

  ```lm2
  math.linear\cglm\glmc_ivec2_abs(input_v input_dest)
  ```

  **Реализация C:** [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-247)

  Источник: [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-174) · [LMX adapter: math.lm2:10248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10248) · [ivec2.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d55e468118e34cff).

  <a id="reading-method-capi_d55e468118e34cff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L9895)

  **Форма вызова [`glmc_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L9895):**

  ```lm2
  math.linear\cglm\glmc_ivec2_add(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-49)

  Источник: [ivec2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-42) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ab54451e7562a4b).

  <a id="reading-method-capi_1ab54451e7562a4b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L9902)

  **Форма вызова [`glmc_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L9902):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-103)

  Источник: [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-78) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a528898006187eac).

  <a id="reading-method-capi_a528898006187eac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14233)

  **Форма вызова [`glmc_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14233):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-109)

  Источник: [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-82) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a805e16a8dc64e6).

  <a id="reading-method-capi_3a805e16a8dc64e6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14328)

  **Форма вызова [`glmc_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14328):**

  ```lm2
  math.linear\cglm\glmc_ivec2_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-55)

  Источник: [ivec2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-46) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320) · [ivec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_babc113dc48b4529).

  <a id="reading-method-capi_babc113dc48b4529"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L9909)

  **Форма вызова [`glmc_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L9909):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-163)

  Источник: [ivec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-118) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e168ed610d12d603).

  <a id="reading-method-capi_e168ed610d12d603"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14240)

  **Форма вызова [`glmc_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14240):**

  ```lm2
  math.linear\cglm\glmc_ivec2_addsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-169)

  Источник: [ivec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-122) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4356fd1aa81b7912).

  <a id="reading-method-capi_4356fd1aa81b7912"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14212)

  **Форма вызова [`glmc_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14212):**

  ```lm2
  math.linear\cglm\glmc_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-241)

  Источник: [ivec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-170) · [LMX adapter: math.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14205) · [ivec2.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dfb8bed2a459d16c).

  <a id="reading-method-capi_dfb8bed2a459d16c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10152)

  **Форма вызова [`glmc_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10152):**

  ```lm2
  math.linear\cglm\glmc_ivec2_copy(input_a input_dest)
  ```

  **Реализация C:** [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-19)

  Источник: [ivec2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-22) · [LMX adapter: math.lm2:10147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10147) · [ivec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b0452525d1e9530).

  <a id="reading-method-capi_2b0452525d1e9530"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10198)

  **Форма вызова [`glmc_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10198):**

  ```lm2
  math.linear\cglm\glmc_ivec2_cross(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-43)

  Источник: [ivec2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-38) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192) · [ivec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fbbb56b82b5ca25a).

  <a id="reading-method-capi_fbbb56b82b5ca25a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10180)

  **Форма вызова [`glmc_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10180):**

  ```lm2
  math.linear\cglm\glmc_ivec2_distance(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-205)

  Источник: [ivec2.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-146) · [LMX adapter: math.lm2:10174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10174) · [ivec2.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_71ab03db3c8b656a).

  <a id="reading-method-capi_71ab03db3c8b656a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10204)

  **Форма вызова [`glmc_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10204):**

  ```lm2
  math.linear\cglm\glmc_ivec2_distance2(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-199)

  Источник: [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-142) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192) · [ivec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a5095be24a74af4).

  <a id="reading-method-capi_6a5095be24a74af4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L9916)

  **Форма вызова [`glmc_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L9916):**

  ```lm2
  math.linear\cglm\glmc_ivec2_div(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-85)

  Источник: [ivec2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-66) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a412f23ffb41bec9).

  <a id="reading-method-capi_a412f23ffb41bec9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14335)

  **Форма вызова [`glmc_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14335):**

  ```lm2
  math.linear\cglm\glmc_ivec2_divs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-91)

  Источник: [ivec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-70) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320) · [ivec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43772c6189d0009e).

  <a id="reading-method-capi_43772c6189d0009e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10210)

  **Форма вызова [`glmc_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10210):**

  ```lm2
  math.linear\cglm\glmc_ivec2_dot(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-37)

  Источник: [ivec2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-34) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192) · [ivec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a11f7057f3dfaf7).

  <a id="reading-method-capi_0a11f7057f3dfaf7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14183)

  **Форма вызова [`glmc_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14183):**

  ```lm2
  math.linear\cglm\glmc_ivec2_eq(input_v input_val)
  ```

  <a id="worked-capi_09a70b963da21ddf"></a>
  **Пример на LMX · `glmc_ivec2_eq`**

  Сохраним ответ `glmc_ivec2_eq` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_ivec2_eq(v val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-217)

  Источник: [ivec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-154) · [LMX adapter: math.lm2:14176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14176) · [ivec2.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09a70b963da21ddf).

  <a id="reading-method-capi_09a70b963da21ddf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10244)

  **Форма вызова [`glmc_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10244):**

  ```lm2
  math.linear\cglm\glmc_ivec2_eqv(input_a input_b)
  ```

  **Реализация C:** [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-223)

  Источник: [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-158) · [LMX adapter: math.lm2:10238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10238) · [ivec2.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7bbb2fd05117b197).

  <a id="reading-method-capi_7bbb2fd05117b197"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14193)

  **Форма вызова [`glmc_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14193):**

  ```lm2
  math.linear\cglm\glmc_ivec2_fill(input_v input_val)
  ```

  **Реализация C:** [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-211)

  Источник: [ivec2.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-150) · [LMX adapter: math.lm2:14187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14187) · [ivec2.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a36c387655fea4b).

  <a id="reading-method-capi_5a36c387655fea4b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9923)

  **Форма вызова [`glmc_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L9923):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-139)

  Источник: [ivec2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-102) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad00ac80fa2464cf).

  <a id="reading-method-capi_ad00ac80fa2464cf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9930)

  **Форма вызова [`glmc_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L9930):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-187)

  Источник: [ivec2.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-134) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e753552450b7f593).

  <a id="reading-method-capi_e753552450b7f593"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L9937)

  **Форма вызова [`glmc_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L9937):**

  ```lm2
  math.linear\cglm\glmc_ivec2_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-229)

  Источник: [ivec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-162) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9fd49e79cbcee66b).

  <a id="reading-method-capi_9fd49e79cbcee66b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L9944)

  **Форма вызова [`glmc_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L9944):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-145)

  Источник: [ivec2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-106) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50918c695c74112b).

  <a id="reading-method-capi_50918c695c74112b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L9951)

  **Форма вызова [`glmc_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L9951):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-193)

  Источник: [ivec2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-138) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d16c6f151bd010fe).

  <a id="reading-method-capi_d16c6f151bd010fe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L9958)

  **Форма вызова [`glmc_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L9958):**

  ```lm2
  math.linear\cglm\glmc_ivec2_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-235)

  Источник: [ivec2.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-166) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_78d3662cb3e7d1e7).

  <a id="reading-method-capi_78d3662cb3e7d1e7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L9965)

  **Форма вызова [`glmc_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L9965):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mod(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-97)

  Источник: [ivec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-74) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_687dbca255f7c05c).

  <a id="reading-method-capi_687dbca255f7c05c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L9972)

  **Форма вызова [`glmc_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L9972):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-73)

  Источник: [ivec2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-58) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e37b18a27fafa0d).

  <a id="reading-method-capi_8e37b18a27fafa0d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L9979)

  **Форма вызова [`glmc_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L9979):**

  ```lm2
  math.linear\cglm\glmc_ivec2_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-127)

  Источник: [ivec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-94) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_44243c0fe9a4bf62).

  <a id="reading-method-capi_44243c0fe9a4bf62"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14247)

  **Форма вызова [`glmc_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14247):**

  ```lm2
  math.linear\cglm\glmc_ivec2_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-133)

  Источник: [ivec2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-98) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a1d81c3e19af272).

  <a id="reading-method-capi_3a1d81c3e19af272"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9986)

  **Форма вызова [`glmc_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L9986):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-175)

  Источник: [ivec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-126) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c50e93389c9fe350).

  <a id="reading-method-capi_c50e93389c9fe350"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14254)

  **Форма вызова [`glmc_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14254):**

  ```lm2
  math.linear\cglm\glmc_ivec2_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-181)

  Источник: [ivec2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-130) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04ec580c81e71b6f).

  <a id="reading-method-capi_04ec580c81e71b6f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10268)

  **Форма вызова [`glmc_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10268):**

  ```lm2
  math.linear\cglm\glmc_ivec2_one(input_v)
  ```

  **Реализация C:** [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-31)

  Источник: [ivec2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-30) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10264) · [ivec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9df4fda28fc7a112).

  <a id="reading-method-capi_9df4fda28fc7a112"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14342)

  **Форма вызова [`glmc_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14342):**

  ```lm2
  math.linear\cglm\glmc_ivec2_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-79)

  Источник: [ivec2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-62) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320) · [ivec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b31b50be5a24512).

  <a id="reading-method-capi_0b31b50be5a24512"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L9993)

  **Форма вызова [`glmc_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L9993):**

  ```lm2
  math.linear\cglm\glmc_ivec2_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-61)

  Источник: [ivec2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-50) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42c86441f86433d2).

  <a id="reading-method-capi_42c86441f86433d2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10000)

  **Форма вызова [`glmc_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10000):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-115)

  Источник: [ivec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-86) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3ef6c71d77fde14).

  <a id="reading-method-capi_b3ef6c71d77fde14"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14261)

  **Форма вызова [`glmc_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14261):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-121)

  Источник: [ivec2.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-90) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf7a6f32eadc4b6f).

  <a id="reading-method-capi_cf7a6f32eadc4b6f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14349)

  **Форма вызова [`glmc_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14349):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-67)

  Источник: [ivec2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-54) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320) · [ivec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce9299716175229c).

  <a id="reading-method-capi_ce9299716175229c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10007)

  **Форма вызова [`glmc_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10007):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-151)

  Источник: [ivec2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-110) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbe9948c65600d0d).

  <a id="reading-method-capi_dbe9948c65600d0d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14268)

  **Форма вызова [`glmc_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14268):**

  ```lm2
  math.linear\cglm\glmc_ivec2_subsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-157)

  Источник: [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-114) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42064c2f8f629c6d).

  <a id="reading-method-capi_42064c2f8f629c6d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10273)

  **Форма вызова [`glmc_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10273):**

  ```lm2
  math.linear\cglm\glmc_ivec2_zero(input_v)
  ```

  **Реализация C:** [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-25)

  Источник: [ivec2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec2.h&lang=ru#line-26) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10264) · [ivec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec2.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_192575bb476ce63d).

  <a id="reading-method-capi_192575bb476ce63d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math.linear\glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15168)

  **Форма вызова [`glmc_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15168):**

  ```lm2
  math.linear\cglm\glmc_ivec3(input_v4 input_dest)
  ```

  **Реализация C:** [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-13)

  Источник: [ivec3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-18) · [LMX adapter: math.lm2:15162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15162) · [ivec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf30f2aedd91cc91).

  <a id="reading-method-capi_bf30f2aedd91cc91"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10836)

  **Форма вызова [`glmc_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10836):**

  ```lm2
  math.linear\cglm\glmc_ivec3_abs(input_v input_dest)
  ```

  **Реализация C:** [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-253)

  Источник: [ivec3.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-178) · [LMX adapter: math.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10831) · [ivec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a19e0878de403715).

  <a id="reading-method-capi_a19e0878de403715"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10492)

  **Форма вызова [`glmc_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10492):**

  ```lm2
  math.linear\cglm\glmc_ivec3_add(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-55)

  Источник: [ivec3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-46) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_975d2b8b0562b89a).

  <a id="reading-method-capi_975d2b8b0562b89a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10499)

  **Форма вызова [`glmc_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10499):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-109)

  Источник: [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-82) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc408b31670c778b).

  <a id="reading-method-capi_fc408b31670c778b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14632)

  **Форма вызова [`glmc_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14632):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-115)

  Источник: [ivec3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-86) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f88c7af71091c735).

  <a id="reading-method-capi_f88c7af71091c735"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14727)

  **Форма вызова [`glmc_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14727):**

  ```lm2
  math.linear\cglm\glmc_ivec3_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-61)

  Источник: [ivec3.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-50) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719) · [ivec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89e1308c5787e03d).

  <a id="reading-method-capi_89e1308c5787e03d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10506)

  **Форма вызова [`glmc_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10506):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-169)

  Источник: [ivec3.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-122) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ff91cd5cbdba079).

  <a id="reading-method-capi_1ff91cd5cbdba079"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14639)

  **Форма вызова [`glmc_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14639):**

  ```lm2
  math.linear\cglm\glmc_ivec3_addsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-175)

  Источник: [ivec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-126) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_857c00745ed7905f).

  <a id="reading-method-capi_857c00745ed7905f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14611)

  **Форма вызова [`glmc_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14611):**

  ```lm2
  math.linear\cglm\glmc_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-247)

  Источник: [ivec3.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-174) · [LMX adapter: math.lm2:14604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14604) · [ivec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b040a82fadc870c9).

  <a id="reading-method-capi_b040a82fadc870c9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10749)

  **Форма вызова [`glmc_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10749):**

  ```lm2
  math.linear\cglm\glmc_ivec3_copy(input_a input_dest)
  ```

  **Реализация C:** [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-19)

  Источник: [ivec3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-22) · [LMX adapter: math.lm2:10744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10744) · [ivec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c175f46baf4f098e).

  <a id="reading-method-capi_c175f46baf4f098e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10777)

  **Форма вызова [`glmc_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10777):**

  ```lm2
  math.linear\cglm\glmc_ivec3_distance(input_a input_b)
  ```

  **Реализация C:** [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-211)

  Источник: [ivec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-150) · [LMX adapter: math.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10771) · [ivec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_054b03383c263e24).

  <a id="reading-method-capi_054b03383c263e24"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10795)

  **Форма вызова [`glmc_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10795):**

  ```lm2
  math.linear\cglm\glmc_ivec3_distance2(input_a input_b)
  ```

  **Реализация C:** [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-205)

  Источник: [ivec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-146) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10789) · [ivec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_118ece7ee49763d2).

  <a id="reading-method-capi_118ece7ee49763d2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10513)

  **Форма вызова [`glmc_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10513):**

  ```lm2
  math.linear\cglm\glmc_ivec3_div(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-91)

  Источник: [ivec3.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-70) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ba6b32f5ba50d05).

  <a id="reading-method-capi_0ba6b32f5ba50d05"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14734)

  **Форма вызова [`glmc_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14734):**

  ```lm2
  math.linear\cglm\glmc_ivec3_divs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-97)

  Источник: [ivec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-74) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719) · [ivec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cd8ee1332be8fbf).

  <a id="reading-method-capi_9cd8ee1332be8fbf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10801)

  **Форма вызова [`glmc_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10801):**

  ```lm2
  math.linear\cglm\glmc_ivec3_dot(input_a input_b)
  ```

  **Реализация C:** [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-37)

  Источник: [ivec3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-34) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10789) · [ivec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40e3466e2606ff50).

  <a id="reading-method-capi_40e3466e2606ff50"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14582)

  **Форма вызова [`glmc_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14582):**

  ```lm2
  math.linear\cglm\glmc_ivec3_eq(input_v input_val)
  ```

  <a id="worked-capi_ed783f401765a040"></a>
  **Пример на LMX · `glmc_ivec3_eq`**

  Сохраним ответ `glmc_ivec3_eq` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_ivec3_eq(v val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-223)

  Источник: [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-158) · [LMX adapter: math.lm2:14575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14575) · [ivec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed783f401765a040).

  <a id="reading-method-capi_ed783f401765a040"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10827)

  **Форма вызова [`glmc_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10827):**

  ```lm2
  math.linear\cglm\glmc_ivec3_eqv(input_a input_b)
  ```

  **Реализация C:** [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-229)

  Источник: [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-162) · [LMX adapter: math.lm2:10821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10821) · [ivec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93e9306bf3527819).

  <a id="reading-method-capi_93e9306bf3527819"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14592)

  **Форма вызова [`glmc_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14592):**

  ```lm2
  math.linear\cglm\glmc_ivec3_fill(input_v input_val)
  ```

  **Реализация C:** [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-217)

  Источник: [ivec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-154) · [LMX adapter: math.lm2:14586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14586) · [ivec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ae7dceca7dc077a7).

  <a id="reading-method-capi_ae7dceca7dc077a7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10520)

  **Форма вызова [`glmc_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10520):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-145)

  Источник: [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-106) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_874ce32cc45400ae).

  <a id="reading-method-capi_874ce32cc45400ae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10527)

  **Форма вызова [`glmc_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10527):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-193)

  Источник: [ivec3.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-138) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acf6bc59a1705f02).

  <a id="reading-method-capi_acf6bc59a1705f02"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10534)

  **Форма вызова [`glmc_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10534):**

  ```lm2
  math.linear\cglm\glmc_ivec3_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-235)

  Источник: [ivec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-166) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2fdf2cb61f8d1bb).

  <a id="reading-method-capi_a2fdf2cb61f8d1bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10541)

  **Форма вызова [`glmc_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10541):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-151)

  Источник: [ivec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-110) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cdbee92e52260a32).

  <a id="reading-method-capi_cdbee92e52260a32"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10548)

  **Форма вызова [`glmc_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10548):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-199)

  Источник: [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-142) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_789cce10f3086f6b).

  <a id="reading-method-capi_789cce10f3086f6b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10555)

  **Форма вызова [`glmc_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10555):**

  ```lm2
  math.linear\cglm\glmc_ivec3_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-241)

  Источник: [ivec3.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-170) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24281669ad275f8e).

  <a id="reading-method-capi_24281669ad275f8e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10562)

  **Форма вызова [`glmc_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10562):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mod(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-103)

  Источник: [ivec3.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-78) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66794f4ee0835a7b).

  <a id="reading-method-capi_66794f4ee0835a7b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10569)

  **Форма вызова [`glmc_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10569):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-79)

  Источник: [ivec3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-62) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a77ef5b1d4d26054).

  <a id="reading-method-capi_a77ef5b1d4d26054"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10576)

  **Форма вызова [`glmc_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10576):**

  ```lm2
  math.linear\cglm\glmc_ivec3_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-133)

  Источник: [ivec3.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-98) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a083294e67d27342).

  <a id="reading-method-capi_a083294e67d27342"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14646)

  **Форма вызова [`glmc_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14646):**

  ```lm2
  math.linear\cglm\glmc_ivec3_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-139)

  Источник: [ivec3.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-102) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40f6e24fa7024c12).

  <a id="reading-method-capi_40f6e24fa7024c12"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10583)

  **Форма вызова [`glmc_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10583):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-181)

  Источник: [ivec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-130) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70311950b7bc525b).

  <a id="reading-method-capi_70311950b7bc525b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14653)

  **Форма вызова [`glmc_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14653):**

  ```lm2
  math.linear\cglm\glmc_ivec3_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-187)

  Источник: [ivec3.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-134) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45371c57a0ee03e1).

  <a id="reading-method-capi_45371c57a0ee03e1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10852)

  **Форма вызова [`glmc_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10852):**

  ```lm2
  math.linear\cglm\glmc_ivec3_norm(input_v)
  ```

  **Реализация C:** [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-49)

  Источник: [ivec3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-42) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10847) · [ivec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01b2d0f907de55a9).

  <a id="reading-method-capi_01b2d0f907de55a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10857)

  **Форма вызова [`glmc_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10857):**

  ```lm2
  math.linear\cglm\glmc_ivec3_norm2(input_v)
  ```

  **Реализация C:** [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-43)

  Источник: [ivec3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-38) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10847) · [ivec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45dfcf5322541159).

  <a id="reading-method-capi_45dfcf5322541159"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10879)

  **Форма вызова [`glmc_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10879):**

  ```lm2
  math.linear\cglm\glmc_ivec3_one(input_v)
  ```

  **Реализация C:** [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-31)

  Источник: [ivec3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-30) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10875) · [ivec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ba3350c8dfe2733).

  <a id="reading-method-capi_8ba3350c8dfe2733"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14741)

  **Форма вызова [`glmc_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14741):**

  ```lm2
  math.linear\cglm\glmc_ivec3_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-85)

  Источник: [ivec3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-66) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719) · [ivec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_020f08b8a04faaa4).

  <a id="reading-method-capi_020f08b8a04faaa4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10590)

  **Форма вызова [`glmc_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10590):**

  ```lm2
  math.linear\cglm\glmc_ivec3_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-67)

  Источник: [ivec3.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-54) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aba4bd1f70cb5514).

  <a id="reading-method-capi_aba4bd1f70cb5514"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10597)

  **Форма вызова [`glmc_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10597):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-121)

  Источник: [ivec3.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-90) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da6a880d0573ae67).

  <a id="reading-method-capi_da6a880d0573ae67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14660)

  **Форма вызова [`glmc_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14660):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-127)

  Источник: [ivec3.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-94) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_735acdab41879243).

  <a id="reading-method-capi_735acdab41879243"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14748)

  **Форма вызова [`glmc_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14748):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-73)

  Источник: [ivec3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-58) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719) · [ivec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b80592886a17545a).

  <a id="reading-method-capi_b80592886a17545a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10604)

  **Форма вызова [`glmc_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10604):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-157)

  Источник: [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-114) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b5579cbc35b197a).

  <a id="reading-method-capi_6b5579cbc35b197a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14667)

  **Форма вызова [`glmc_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14667):**

  ```lm2
  math.linear\cglm\glmc_ivec3_subsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-163)

  Источник: [ivec3.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-118) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d56d3ba7fa25ae74).

  <a id="reading-method-capi_d56d3ba7fa25ae74"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10884)

  **Форма вызова [`glmc_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10884):**

  ```lm2
  math.linear\cglm\glmc_ivec3_zero(input_v)
  ```

  **Реализация C:** [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-25)

  Источник: [ivec3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec3.h&lang=ru#line-26) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10875) · [ivec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec3.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c68680b09ca3b93).

  <a id="reading-method-capi_8c68680b09ca3b93"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math.linear\glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14793)

  **Форма вызова [`glmc_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14793):**

  ```lm2
  math.linear\cglm\glmc_ivec4(input_v3 input_last input_dest)
  ```

  **Реализация C:** [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-13)

  Источник: [ivec4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-18) · [LMX adapter: math.lm2:14785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14785) · [ivec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d34a2ed0bbdc76d).

  <a id="reading-method-capi_1d34a2ed0bbdc76d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11389)

  **Форма вызова [`glmc_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11389):**

  ```lm2
  math.linear\cglm\glmc_ivec4_abs(input_v input_dest)
  ```

  **Реализация C:** [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-199)

  Источник: [ivec4.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-142) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384) · [ivec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_882bf0b660bbc1c2).

  <a id="reading-method-capi_882bf0b660bbc1c2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11110)

  **Форма вызова [`glmc_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11110):**

  ```lm2
  math.linear\cglm\glmc_ivec4_add(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-37)

  Источник: [ivec4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-34) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f3b6a62ecedd1ba).

  <a id="reading-method-capi_2f3b6a62ecedd1ba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11117)

  **Форма вызова [`glmc_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11117):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-73)

  Источник: [ivec4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-58) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_030d7f7913440b89).

  <a id="reading-method-capi_030d7f7913440b89"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15024)

  **Форма вызова [`glmc_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15024):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-79)

  Источник: [ivec4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-62) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ef295c9b9b84cd7a).

  <a id="reading-method-capi_ef295c9b9b84cd7a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15119)

  **Форма вызова [`glmc_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15119):**

  ```lm2
  math.linear\cglm\glmc_ivec4_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-43)

  Источник: [ivec4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-38) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111) · [ivec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_153c5f6b365a27bd).

  <a id="reading-method-capi_153c5f6b365a27bd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11124)

  **Форма вызова [`glmc_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11124):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-133)

  Источник: [ivec4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-98) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a9ae7217f3ea68f).

  <a id="reading-method-capi_2a9ae7217f3ea68f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15031)

  **Форма вызова [`glmc_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15031):**

  ```lm2
  math.linear\cglm\glmc_ivec4_addsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-139)

  Источник: [ivec4.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-102) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_614f9db691f15b12).

  <a id="reading-method-capi_614f9db691f15b12"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15003)

  **Форма вызова [`glmc_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15003):**

  ```lm2
  math.linear\cglm\glmc_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-193)

  Источник: [ivec4.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-138) · [LMX adapter: math.lm2:14996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14996) · [ivec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb127e570c3cdf3e).

  <a id="reading-method-capi_eb127e570c3cdf3e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11337)

  **Форма вызова [`glmc_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11337):**

  ```lm2
  math.linear\cglm\glmc_ivec4_copy(input_a input_dest)
  ```

  **Реализация C:** [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-19)

  Источник: [ivec4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-22) · [LMX adapter: math.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11332) · [ivec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c90df8eb8f464b1).

  <a id="reading-method-capi_4c90df8eb8f464b1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11354)

  **Форма вызова [`glmc_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11354):**

  ```lm2
  math.linear\cglm\glmc_ivec4_distance(input_a input_b)
  ```

  **Реализация C:** [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-175)

  Источник: [ivec4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-126) · [LMX adapter: math.lm2:11348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11348) · [ivec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4522a13add486dbb).

  <a id="reading-method-capi_4522a13add486dbb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11372)

  **Форма вызова [`glmc_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11372):**

  ```lm2
  math.linear\cglm\glmc_ivec4_distance2(input_a input_b)
  ```

  **Реализация C:** [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-169)

  Источник: [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-122) · [LMX adapter: math.lm2:11366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11366) · [ivec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fad8944a682d792d).

  <a id="reading-method-capi_fad8944a682d792d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11131)

  **Форма вызова [`glmc_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11131):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-109)

  Источник: [ivec4.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-82) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a6e1dd664e13fcd0).

  <a id="reading-method-capi_a6e1dd664e13fcd0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11138)

  **Форма вызова [`glmc_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11138):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-157)

  Источник: [ivec4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-114) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7817c3c703aa7ef).

  <a id="reading-method-capi_f7817c3c703aa7ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11145)

  **Форма вызова [`glmc_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11145):**

  ```lm2
  math.linear\cglm\glmc_ivec4_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-181)

  Источник: [ivec4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-130) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c49201ae03a05c30).

  <a id="reading-method-capi_c49201ae03a05c30"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11152)

  **Форма вызова [`glmc_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11152):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-115)

  Источник: [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-86) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_418497449a5a38d2).

  <a id="reading-method-capi_418497449a5a38d2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11159)

  **Форма вызова [`glmc_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11159):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-163)

  Источник: [ivec4.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-118) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_864f2d962c6beb8d).

  <a id="reading-method-capi_864f2d962c6beb8d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11166)

  **Форма вызова [`glmc_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11166):**

  ```lm2
  math.linear\cglm\glmc_ivec4_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-187)

  Источник: [ivec4.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-134) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3565a6ad25ad59ff).

  <a id="reading-method-capi_3565a6ad25ad59ff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11173)

  **Форма вызова [`glmc_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11173):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-61)

  Источник: [ivec4.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-50) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4cade4ea3c759903).

  <a id="reading-method-capi_4cade4ea3c759903"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11180)

  **Форма вызова [`glmc_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11180):**

  ```lm2
  math.linear\cglm\glmc_ivec4_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-97)

  Источник: [ivec4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-74) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_88dbfe435a6f20b4).

  <a id="reading-method-capi_88dbfe435a6f20b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15038)

  **Форма вызова [`glmc_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15038):**

  ```lm2
  math.linear\cglm\glmc_ivec4_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-103)

  Источник: [ivec4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-78) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87cfb58129fc5239).

  <a id="reading-method-capi_87cfb58129fc5239"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11187)

  **Форма вызова [`glmc_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11187):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-145)

  Источник: [ivec4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-106) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b4936d8c663a8328).

  <a id="reading-method-capi_b4936d8c663a8328"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15045)

  **Форма вызова [`glmc_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15045):**

  ```lm2
  math.linear\cglm\glmc_ivec4_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-151)

  Источник: [ivec4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-110) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e8a5cdbbd0d1469).

  <a id="reading-method-capi_3e8a5cdbbd0d1469"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11404)

  **Форма вызова [`glmc_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11404):**

  ```lm2
  math.linear\cglm\glmc_ivec4_one(input_v)
  ```

  <a id="worked-capi_a16091969862dda3"></a>
  **Пример на LMX · `glmc_ivec4_one`**

  Посчитаем вызовы `glmc_ivec4_one` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math.linear\cglm\glmc_ivec4_one(v)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  **Реализация C:** [ivec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-31)

  Источник: [ivec4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-30) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11400) · [ivec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a16091969862dda3).

  <a id="reading-method-capi_a16091969862dda3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15126)

  **Форма вызова [`glmc_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15126):**

  ```lm2
  math.linear\cglm\glmc_ivec4_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-67)

  Источник: [ivec4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-54) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111) · [ivec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d813951daf31790a).

  <a id="reading-method-capi_d813951daf31790a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11194)

  **Форма вызова [`glmc_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11194):**

  ```lm2
  math.linear\cglm\glmc_ivec4_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-49)

  Источник: [ivec4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-42) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81348f32155f6576).

  <a id="reading-method-capi_81348f32155f6576"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11201)

  **Форма вызова [`glmc_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11201):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-85)

  Источник: [ivec4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-66) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f9d3640db81003a9).

  <a id="reading-method-capi_f9d3640db81003a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15052)

  **Форма вызова [`glmc_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15052):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subadds(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-91)

  Источник: [ivec4.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-70) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a4e60a0e34b8751).

  <a id="reading-method-capi_0a4e60a0e34b8751"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15133)

  **Форма вызова [`glmc_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15133):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-55)

  Источник: [ivec4.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-46) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111) · [ivec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b640f0726a4b9a1d).

  <a id="reading-method-capi_b640f0726a4b9a1d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11208)

  **Форма вызова [`glmc_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11208):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-121)

  Источник: [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-90) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a75214a68e984407).

  <a id="reading-method-capi_a75214a68e984407"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15059)

  **Форма вызова [`glmc_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15059):**

  ```lm2
  math.linear\cglm\glmc_ivec4_subsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-127)

  Источник: [ivec4.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-94) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_344bf07e22e40624).

  <a id="reading-method-capi_344bf07e22e40624"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11409)

  **Форма вызова [`glmc_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11409):**

  ```lm2
  math.linear\cglm\glmc_ivec4_zero(input_v)
  ```

  **Реализация C:** [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-25)

  Источник: [ivec4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fivec4.h&lang=ru#line-26) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11400) · [ivec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fivec4.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ec3518ba1f6d458).

  <a id="reading-method-capi_0ec3518ba1f6d458"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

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

- [`math.linear\glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24659)

  **Форма вызова [`glmc_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24659):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec2(input_point)
  ```

  **Реализация C:** [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-25)

  Источник: [noise.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=ru#line-26) · [LMX adapter: math.lm2:24654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24654) · [noise.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f81ffb214847ae2b).

  <a id="reading-method-capi_f81ffb214847ae2b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L13926)

  **Форма вызова [`glmc_vec2`](../../docs/core_catalog/bindings/math.lm2#L13926):**

  ```lm2
  math.linear\cglm\glmc_vec2(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-13)

  Источник: [vec2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-18) · [LMX adapter: math.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13920) · [vec2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c34cc367c21567f).

  <a id="reading-method-capi_0c34cc367c21567f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24675)

  **Форма вызова [`glmc_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24675):**

  ```lm2
  math.linear\cglm\glmc_vec2_abs(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-272)

  Источник: [vec2.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-190) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2.c:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a05319e13d68044).

  <a id="reading-method-capi_2a05319e13d68044"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24221)

  **Форма вызова [`glmc_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24221):**

  ```lm2
  math.linear\cglm\glmc_vec2_add(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-79)

  Источник: [vec2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-62) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2fd38ae187f5663e).

  <a id="reading-method-capi_2fd38ae187f5663e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24228)

  **Форма вызова [`glmc_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24228):**

  ```lm2
  math.linear\cglm\glmc_vec2_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-133)

  Источник: [vec2.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-98) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5e92c438a92e0d4).

  <a id="reading-method-capi_a5e92c438a92e0d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19585)

  **Форма вызова [`glmc_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19585):**

  ```lm2
  math.linear\cglm\glmc_vec2_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-85)

  Источник: [vec2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-66) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_74bbd3a26d4a44a1).

  <a id="reading-method-capi_74bbd3a26d4a44a1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24235)

  **Форма вызова [`glmc_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24235):**

  ```lm2
  math.linear\cglm\glmc_vec2_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-175)

  Источник: [vec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-126) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3913b4c3806e8efa).

  <a id="reading-method-capi_3913b4c3806e8efa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24242)

  **Форма вызова [`glmc_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24242):**

  ```lm2
  math.linear\cglm\glmc_vec2_center(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-236)

  Источник: [vec2.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-166) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-236)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e211504239fccafd).

  <a id="reading-method-capi_e211504239fccafd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19489)

  **Форма вызова [`glmc_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19489):**

  ```lm2
  math.linear\cglm\glmc_vec2_clamp(input_v input_minval input_maxval)
  ```

  **Реализация C:** [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-266)

  Источник: [vec2.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-186) · [LMX adapter: math.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19482) · [vec2.c:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-266)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f7cd18e464e63f4).

  <a id="reading-method-capi_2f7cd18e464e63f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24508)

  **Форма вызова [`glmc_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24508):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_conjugate(input_a input_dest)
  ```

  **Реализация C:** [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-338)

  Источник: [vec2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-234) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24503) · [vec2.c:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-338)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a225652db4f68d2).

  <a id="reading-method-capi_1a225652db4f68d2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24249)

  **Форма вызова [`glmc_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24249):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_div(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-332)

  Источник: [vec2.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-230) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-332)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4518f75d83fb3edf).

  <a id="reading-method-capi_4518f75d83fb3edf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24256)

  **Форма вызова [`glmc_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24256):**

  ```lm2
  math.linear\cglm\glmc_vec2_complex_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-326)

  Источник: [vec2.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-226) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-326)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2852f235d3b70fd6).

  <a id="reading-method-capi_2852f235d3b70fd6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24514)

  **Форма вызова [`glmc_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24514):**

  ```lm2
  math.linear\cglm\glmc_vec2_copy(input_a input_dest)
  ```

  **Реализация C:** [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-37)

  Источник: [vec2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-34) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24503) · [vec2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc16b3e07fc39a9b).

  <a id="reading-method-capi_fc16b3e07fc39a9b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24556)

  **Форма вызова [`glmc_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24556):**

  ```lm2
  math.linear\cglm\glmc_vec2_cross(input_a input_b)
  ```

  **Реализация C:** [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-61)

  Источник: [vec2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-50) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550) · [vec2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_121f0363d438f6f3).

  <a id="reading-method-capi_121f0363d438f6f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24562)

  **Форма вызова [`glmc_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24562):**

  ```lm2
  math.linear\cglm\glmc_vec2_distance(input_a input_b)
  ```

  **Реализация C:** [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-248)

  Источник: [vec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-174) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550) · [vec2.c:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6882403304de91a8).

  <a id="reading-method-capi_6882403304de91a8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24568)

  **Форма вызова [`glmc_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24568):**

  ```lm2
  math.linear\cglm\glmc_vec2_distance2(input_a input_b)
  ```

  **Реализация C:** [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-242)

  Источник: [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-170) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550) · [vec2.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-242)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_759c65595ad584f8).

  <a id="reading-method-capi_759c65595ad584f8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24263)

  **Форма вызова [`glmc_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24263):**

  ```lm2
  math.linear\cglm\glmc_vec2_div(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-121)

  Источник: [vec2.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-90) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c36fcda683ce77f).

  <a id="reading-method-capi_3c36fcda683ce77f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19592)

  **Форма вызова [`glmc_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19592):**

  ```lm2
  math.linear\cglm\glmc_vec2_divs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-127)

  Источник: [vec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-94) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97b8af3e6854c6c1).

  <a id="reading-method-capi_97b8af3e6854c6c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24574)

  **Форма вызова [`glmc_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24574):**

  ```lm2
  math.linear\cglm\glmc_vec2_dot(input_a input_b)
  ```

  **Реализация C:** [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-55)

  Источник: [vec2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-46) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550) · [vec2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a3acce88a41dbd1).

  <a id="reading-method-capi_4a3acce88a41dbd1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19460)

  **Форма вызова [`glmc_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19460):**

  ```lm2
  math.linear\cglm\glmc_vec2_eq(input_v input_val)
  ```

  <a id="worked-capi_7e47bcd0f6d7fcf0"></a>
  **Пример на LMX · `glmc_vec2_eq`**

  Сохраним ответ `glmc_vec2_eq` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_vec2_eq(v val)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-25)

  Источник: [vec2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-26) · [LMX adapter: math.lm2:19453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19453) · [vec2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e47bcd0f6d7fcf0).

  <a id="reading-method-capi_7e47bcd0f6d7fcf0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24616)

  **Форма вызова [`glmc_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24616):**

  ```lm2
  math.linear\cglm\glmc_vec2_eqv(input_a input_b)
  ```

  **Реализация C:** [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-31)

  Источник: [vec2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-30) · [LMX adapter: math.lm2:24610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24610) · [vec2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d2c5dedc608d6b0).

  <a id="reading-method-capi_8d2c5dedc608d6b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19470)

  **Форма вызова [`glmc_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19470):**

  ```lm2
  math.linear\cglm\glmc_vec2_fill(input_v input_val)
  ```

  **Реализация C:** [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-19)

  Источник: [vec2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-22) · [LMX adapter: math.lm2:19464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19464) · [vec2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f8b21a25ccfacd10).

  <a id="reading-method-capi_f8b21a25ccfacd10"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24681)

  **Форма вызова [`glmc_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24681):**

  ```lm2
  math.linear\cglm\glmc_vec2_floor(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-284)

  Источник: [vec2.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-198) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2.c:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-284)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02490a3f4aaa6185).

  <a id="reading-method-capi_02490a3f4aaa6185"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24687)

  **Форма вызова [`glmc_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24687):**

  ```lm2
  math.linear\cglm\glmc_vec2_fract(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-278)

  Источник: [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-194) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2.c:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9cf4a89d71ad2b1b).

  <a id="reading-method-capi_9cf4a89d71ad2b1b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19726)

  **Форма вызова [`glmc_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19726):**

  ```lm2
  math.linear\cglm\glmc_vec2_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-320)

  Источник: [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-210) · [LMX adapter: math.lm2:19717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19717) · [vec2.c:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79c08a76d785325a).

  <a id="reading-method-capi_79c08a76d785325a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12972)

  **Форма вызова [`glmc_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12972):**

  ```lm2
  math.linear\cglm\glmc_vec2_make(input_src input_dest)
  ```

  **Реализация C:** [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-344)

  Источник: [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-238) · [LMX adapter: math.lm2:12966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12966) · [vec2.c:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-344)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4e00c95d7519d9de).

  <a id="reading-method-capi_4e00c95d7519d9de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24270)

  **Форма вызова [`glmc_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24270):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-157)

  Источник: [vec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-114) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_177a3b6e1ec05b6d).

  <a id="reading-method-capi_177a3b6e1ec05b6d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24277)

  **Форма вызова [`glmc_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24277):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-193)

  Источник: [vec2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-138) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3103f2df07b1c82a).

  <a id="reading-method-capi_3103f2df07b1c82a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24284)

  **Форма вызова [`glmc_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24284):**

  ```lm2
  math.linear\cglm\glmc_vec2_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-254)

  Источник: [vec2.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-178) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-254)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dcad1a3e98cce583).

  <a id="reading-method-capi_dcad1a3e98cce583"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24291)

  **Форма вызова [`glmc_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24291):**

  ```lm2
  math.linear\cglm\glmc_vec2_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-163)

  Источник: [vec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-118) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13246bbd7b6fcaae).

  <a id="reading-method-capi_13246bbd7b6fcaae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24298)

  **Форма вызова [`glmc_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24298):**

  ```lm2
  math.linear\cglm\glmc_vec2_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-199)

  Источник: [vec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-142) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f131d32f6c00ef39).

  <a id="reading-method-capi_f131d32f6c00ef39"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24305)

  **Форма вызова [`glmc_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24305):**

  ```lm2
  math.linear\cglm\glmc_vec2_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-260)

  Источник: [vec2.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-182) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-260)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8a4a4987e816e0e6).

  <a id="reading-method-capi_8a4a4987e816e0e6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19599)

  **Форма вызова [`glmc_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19599):**

  ```lm2
  math.linear\cglm\glmc_vec2_mods(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-290)

  Источник: [vec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-202) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.c:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d8644d7ef1471dc).

  <a id="reading-method-capi_8d8644d7ef1471dc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24312)

  **Форма вызова [`glmc_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24312):**

  ```lm2
  math.linear\cglm\glmc_vec2_mul(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-103)

  Источник: [vec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-78) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45dc4ffd4678f7dc).

  <a id="reading-method-capi_45dc4ffd4678f7dc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24319)

  **Форма вызова [`glmc_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24319):**

  ```lm2
  math.linear\cglm\glmc_vec2_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-145)

  Источник: [vec2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-106) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e58b9179cc872d1b).

  <a id="reading-method-capi_e58b9179cc872d1b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19510)

  **Форма вызова [`glmc_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19510):**

  ```lm2
  math.linear\cglm\glmc_vec2_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-151)

  Источник: [vec2.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-110) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19502) · [vec2.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_285e016cadf3f276).

  <a id="reading-method-capi_285e016cadf3f276"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24326)

  **Форма вызова [`glmc_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24326):**

  ```lm2
  math.linear\cglm\glmc_vec2_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-181)

  Источник: [vec2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-130) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4292f767c8ad20c0).

  <a id="reading-method-capi_4292f767c8ad20c0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19517)

  **Форма вызова [`glmc_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19517):**

  ```lm2
  math.linear\cglm\glmc_vec2_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-187)

  Источник: [vec2.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-134) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19502) · [vec2.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5d9fb0cb38fab667).

  <a id="reading-method-capi_5d9fb0cb38fab667"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24835)

  **Форма вызова [`glmc_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24835):**

  ```lm2
  math.linear\cglm\glmc_vec2_negate(input_v)
  ```

  **Реализация C:** [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-212)

  Источник: [vec2.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-150) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831) · [vec2.c:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-212)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e07caee11c52755).

  <a id="reading-method-capi_3e07caee11c52755"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24693)

  **Форма вызова [`glmc_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24693):**

  ```lm2
  math.linear\cglm\glmc_vec2_negate_to(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-206)

  Источник: [vec2.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-146) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2.c:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-206)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7ff280480b619ec).

  <a id="reading-method-capi_e7ff280480b619ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24803)

  **Форма вызова [`glmc_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24803):**

  ```lm2
  math.linear\cglm\glmc_vec2_norm(input_v)
  ```

  **Реализация C:** [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-73)

  Источник: [vec2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-58) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798) · [vec2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf04c6fccce28728).

  <a id="reading-method-capi_bf04c6fccce28728"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24808)

  **Форма вызова [`glmc_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24808):**

  ```lm2
  math.linear\cglm\glmc_vec2_norm2(input_v)
  ```

  **Реализация C:** [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-67)

  Источник: [vec2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-54) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798) · [vec2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a6a39aea6a47222).

  <a id="reading-method-capi_5a6a39aea6a47222"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24840)

  **Форма вызова [`glmc_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24840):**

  ```lm2
  math.linear\cglm\glmc_vec2_normalize(input_v)
  ```

  **Реализация C:** [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-218)

  Источник: [vec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-154) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831) · [vec2.c:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-218)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6896f2647298d69e).

  <a id="reading-method-capi_6896f2647298d69e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24699)

  **Форма вызова [`glmc_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24699):**

  ```lm2
  math.linear\cglm\glmc_vec2_normalize_to(input_v input_dest)
  ```

  **Реализация C:** [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-224)

  Источник: [vec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-158) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2.c:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-224)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_465f3aab8b91a80a).

  <a id="reading-method-capi_465f3aab8b91a80a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24845)

  **Форма вызова [`glmc_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24845):**

  ```lm2
  math.linear\cglm\glmc_vec2_one(input_v)
  ```

  **Реализация C:** [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-49)

  Источник: [vec2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-42) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831) · [vec2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fbe942fb33385d46).

  <a id="reading-method-capi_fbe942fb33385d46"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24758)

  **Форма вызова [`glmc_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24758):**

  ```lm2
  math.linear\cglm\glmc_vec2_reflect(input_v input_n input_dest)
  ```

  **Реализация C:** [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-350)

  Источник: [vec2.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-242) · [LMX adapter: math.lm2:24752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24752) · [vec2.c:350](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-350)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1f4c9bc1889cd59).

  <a id="reading-method-capi_c1f4c9bc1889cd59"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19765)

  **Форма вызова [`glmc_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19765):**

  ```lm2
  math.linear\cglm\glmc_vec2_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация C:** [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-356)

  Источник: [vec2.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-246) · [LMX adapter: math.lm2:19755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19755) · [vec2.c:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-356)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_41fc7240a42f49c9).

  <a id="reading-method-capi_41fc7240a42f49c9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19565)

  **Форма вызова [`glmc_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19565):**

  ```lm2
  math.linear\cglm\glmc_vec2_rotate(input_v input_angle input_dest)
  ```

  **Реализация C:** [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-230)

  Источник: [vec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-162) · [LMX adapter: math.lm2:19557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19557) · [vec2.c:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-230)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2527410e40a329fd).

  <a id="reading-method-capi_2527410e40a329fd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19606)

  **Форма вызова [`glmc_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19606):**

  ```lm2
  math.linear\cglm\glmc_vec2_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-109)

  Источник: [vec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-82) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9f22638e04e7272).

  <a id="reading-method-capi_a9f22638e04e7272"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19613)

  **Форма вызова [`glmc_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19613):**

  ```lm2
  math.linear\cglm\glmc_vec2_scale_as(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-115)

  Источник: [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-86) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bcdc3f07846052a6).

  <a id="reading-method-capi_bcdc3f07846052a6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24642)

  **Форма вызова [`glmc_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24642):**

  ```lm2
  math.linear\cglm\glmc_vec2_step(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-296)

  Источник: [vec2.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-214) · [LMX adapter: math.lm2:24636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24636) · [vec2.c:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-296)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28b6b0ccbd1b62b8).

  <a id="reading-method-capi_28b6b0ccbd1b62b8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19545)

  **Форма вызова [`glmc_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19545):**

  ```lm2
  math.linear\cglm\glmc_vec2_stepr(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-308)

  Источник: [vec2.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-222) · [LMX adapter: math.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19537) · [vec2.c:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-308)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_52753903f860bfbf).

  <a id="reading-method-capi_52753903f860bfbf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13945)

  **Форма вызова [`glmc_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13945):**

  ```lm2
  math.linear\cglm\glmc_vec2_steps(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-302)

  Источник: [vec2.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-218) · [LMX adapter: math.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13938) · [vec2.c:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-302)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da6384c760edf75e).

  <a id="reading-method-capi_da6384c760edf75e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24333)

  **Форма вызова [`glmc_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24333):**

  ```lm2
  math.linear\cglm\glmc_vec2_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-91)

  Источник: [vec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-70) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9fcfda3e5ce8299).

  <a id="reading-method-capi_e9fcfda3e5ce8299"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24340)

  **Форма вызова [`glmc_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24340):**

  ```lm2
  math.linear\cglm\glmc_vec2_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-139)

  Источник: [vec2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-102) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5548eb5a1184f7d7).

  <a id="reading-method-capi_5548eb5a1184f7d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19620)

  **Форма вызова [`glmc_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19620):**

  ```lm2
  math.linear\cglm\glmc_vec2_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-97)

  Источник: [vec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-74) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f026e57d76d087d).

  <a id="reading-method-capi_6f026e57d76d087d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24347)

  **Форма вызова [`glmc_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24347):**

  ```lm2
  math.linear\cglm\glmc_vec2_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-169)

  Источник: [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-122) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a32e44ac1a8c59f).

  <a id="reading-method-capi_4a32e44ac1a8c59f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24625)

  **Форма вызова [`glmc_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24625):**

  ```lm2
  math.linear\cglm\glmc_vec2_swap(input_a input_b)
  ```

  **Реализация C:** [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-362)

  Источник: [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-250) · [LMX adapter: math.lm2:24620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24620) · [vec2.c:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-362)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2d3be265221bb1f).

  <a id="reading-method-capi_e2d3be265221bb1f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19681)

  **Форма вызова [`glmc_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19681):**

  ```lm2
  math.linear\cglm\glmc_vec2_swizzle(input_v input_mask input_dest)
  ```

  **Реализация C:** [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-314)

  Источник: [vec2.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-206) · [LMX adapter: math.lm2:19673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19673) · [vec2.c:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8fefd0d0a0efe700).

  <a id="reading-method-capi_8fefd0d0a0efe700"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24850)

  **Форма вызова [`glmc_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24850):**

  ```lm2
  math.linear\cglm\glmc_vec2_zero(input_v)
  ```

  **Реализация C:** [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-43)

  Источник: [vec2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec2.h&lang=ru#line-38) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831) · [vec2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec2.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce1bba3600930208).

  <a id="reading-method-capi_ce1bba3600930208"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |

- [`math.linear\glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25923)

  **Форма вызова [`glmc_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25923):**

  ```lm2
  math.linear\cglm\glmc_perlin_vec3(input_point)
  ```

  **Реализация C:** [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-19)

  Источник: [noise.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fnoise.h&lang=ru#line-22) · [LMX adapter: math.lm2:25918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25918) · [noise.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fnoise.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6642a6691b4c2a2d).

  <a id="reading-method-capi_6642a6691b4c2a2d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L22893)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_vec3`](../../docs/core_catalog/bindings/math.lm2#L22893):**

  ```lm2
  math.linear\cglm\glmc_vec3(input_v4 input_dest)
  ```

  **Реализация C:** [vec3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-13)

  Источник: [vec3.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-16) · [LMX adapter: math.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22886) · [vec3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-26) · [LMX adapter: math.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22886)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac327a0b915f1933).

  <a id="reading-method-capi_ac327a0b915f1933"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L25949)

  **Форма вызова [`glmc_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L25949):**

  ```lm2
  math.linear\cglm\glmc_vec3_abs(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-435)

  Источник: [vec3.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-320) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65d1c8d20041d55f).

  <a id="reading-method-capi_65d1c8d20041d55f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25410)

  **Форма вызова [`glmc_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25410):**

  ```lm2
  math.linear\cglm\glmc_vec3_add(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-91)

  Источник: [vec3.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-78) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d847aae4f1daf17).

  <a id="reading-method-capi_0d847aae4f1daf17"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25417)

  **Форма вызова [`glmc_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25417):**

  ```lm2
  math.linear\cglm\glmc_vec3_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-145)

  Источник: [vec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-114) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ae07b7a47dc64ac).

  <a id="reading-method-capi_3ae07b7a47dc64ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20581)

  **Форма вызова [`glmc_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20581):**

  ```lm2
  math.linear\cglm\glmc_vec3_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-97)

  Источник: [vec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-82) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573) · [vec3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e63b18f88d71543).

  <a id="reading-method-capi_3e63b18f88d71543"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25424)

  **Форма вызова [`glmc_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25424):**

  ```lm2
  math.linear\cglm\glmc_vec3_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-187)

  Источник: [vec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-142) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_151bb76620a6e032).

  <a id="reading-method-capi_151bb76620a6e032"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25748)

  **Форма вызова [`glmc_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25748):**

  ```lm2
  math.linear\cglm\glmc_vec3_angle(input_a input_b)
  ```

  **Реализация C:** [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-229)

  Источник: [vec3.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-170) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6749051c4c1c305f).

  <a id="reading-method-capi_6749051c4c1c305f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13978)

  **Форма вызова [`glmc_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13978):**

  ```lm2
  math.linear\cglm\glmc_vec3_broadcast(input_val input_d)
  ```

  **Реализация C:** [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-357)

  Источник: [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-268) · [LMX adapter: math.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13972) · [vec3.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1499a4d0efe2aac4).

  <a id="reading-method-capi_1499a4d0efe2aac4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25431)

  **Форма вызова [`glmc_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25431):**

  ```lm2
  math.linear\cglm\glmc_vec3_center(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-259)

  Источник: [vec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-190) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-259)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10707de985e714e2).

  <a id="reading-method-capi_10707de985e714e2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20478)

  **Форма вызова [`glmc_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20478):**

  ```lm2
  math.linear\cglm\glmc_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-289)

  Источник: [vec3.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-210) · [LMX adapter: math.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20471) · [vec3.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-289)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43c023c0de2f1eef).

  <a id="reading-method-capi_43c023c0de2f1eef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25705)

  **Форма вызова [`glmc_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25705):**

  ```lm2
  math.linear\cglm\glmc_vec3_copy(input_a input_dest)
  ```

  **Реализация C:** [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-19)

  Источник: [vec3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-30) · [LMX adapter: math.lm2:25700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25700) · [vec3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_096ede779d6b6e99).

  <a id="reading-method-capi_096ede779d6b6e99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25438)

  **Форма вызова [`glmc_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25438):**

  ```lm2
  math.linear\cglm\glmc_vec3_cross(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-43)

  Источник: [vec3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-46) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_705c7076bc863a23).

  <a id="reading-method-capi_705c7076bc863a23"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25445)

  **Форма вызова [`glmc_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25445):**

  ```lm2
  math.linear\cglm\glmc_vec3_crossn(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-49)

  Источник: [vec3.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-50) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73db2624c40f0eb5).

  <a id="reading-method-capi_73db2624c40f0eb5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25754)

  **Форма вызова [`glmc_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25754):**

  ```lm2
  math.linear\cglm\glmc_vec3_distance(input_a input_b)
  ```

  **Реализация C:** [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-265)

  Источник: [vec3.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-198) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5ff0d162e217b91).

  <a id="reading-method-capi_e5ff0d162e217b91"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25760)

  **Форма вызова [`glmc_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25760):**

  ```lm2
  math.linear\cglm\glmc_vec3_distance2(input_a input_b)
  ```

  **Реализация C:** [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-271)

  Источник: [vec3.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-194) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-271)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3145226fd4929151).

  <a id="reading-method-capi_3145226fd4929151"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25452)

  **Форма вызова [`glmc_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25452):**

  ```lm2
  math.linear\cglm\glmc_vec3_div(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-133)

  Источник: [vec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-106) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36ebd3ce53563a94).

  <a id="reading-method-capi_36ebd3ce53563a94"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20499)

  **Форма вызова [`glmc_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20499):**

  ```lm2
  math.linear\cglm\glmc_vec3_divs(input_a input_s input_dest)
  ```

  **Реализация C:** [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-139)

  Источник: [vec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-110) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491) · [vec3.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_659ab190f4f39d1b).

  <a id="reading-method-capi_659ab190f4f39d1b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25766)

  **Форма вызова [`glmc_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25766):**

  ```lm2
  math.linear\cglm\glmc_vec3_dot(input_a input_b)
  ```

  **Реализация C:** [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-37)

  Источник: [vec3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-42) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e856fe4de6ce11ca).

  <a id="reading-method-capi_e856fe4de6ce11ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20443)

  **Форма вызова [`glmc_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20443):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq(input_v input_val)
  ```

  **Реализация C:** [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-369)

  Источник: [vec3.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-276) · [LMX adapter: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20436) · [vec3.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a05000f42cdedbee).

  <a id="reading-method-capi_a05000f42cdedbee"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26198)

  **Форма вызова [`glmc_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26198):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq_all(input_v)
  ```

  **Реализация C:** [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-381)

  Источник: [vec3.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-284) · [LMX adapter: math.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26193) · [vec3.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-381)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb2862a738924bc3).

  <a id="reading-method-capi_bb2862a738924bc3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20449)

  **Форма вызова [`glmc_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20449):**

  ```lm2
  math.linear\cglm\glmc_vec3_eq_eps(input_v input_val)
  ```

  **Реализация C:** [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-375)

  Источник: [vec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-280) · [LMX adapter: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20436) · [vec3.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-375)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b63c3491eb4de765).

  <a id="reading-method-capi_b63c3491eb4de765"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25808)

  **Форма вызова [`glmc_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25808):**

  ```lm2
  math.linear\cglm\glmc_vec3_eqv(input_a input_b)
  ```

  **Реализация C:** [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-387)

  Источник: [vec3.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-288) · [LMX adapter: math.lm2:25802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25802) · [vec3.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efd2148980cdf431).

  <a id="reading-method-capi_efd2148980cdf431"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25814)

  **Форма вызова [`glmc_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25814):**

  ```lm2
  math.linear\cglm\glmc_vec3_eqv_eps(input_a input_b)
  ```

  **Реализация C:** [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-393)

  Источник: [vec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-292) · [LMX adapter: math.lm2:25802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25802) · [vec3.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d12eb7c12a9af85f).

  <a id="reading-method-capi_d12eb7c12a9af85f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25905)

  **Форма вызова [`glmc_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25905):**

  ```lm2
  math.linear\cglm\glmc_vec3_faceforward(input_n input_v input_nref input_dest)
  ```

  **Реализация C:** [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-489)

  Источник: [vec3.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-356) · [LMX adapter: math.lm2:25898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25898) · [vec3.c:489](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-489)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cfce1f564a87ada9).

  <a id="reading-method-capi_cfce1f564a87ada9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20459)

  **Форма вызова [`glmc_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20459):**

  ```lm2
  math.linear\cglm\glmc_vec3_fill(input_v input_val)
  ```

  **Реализация C:** [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-363)

  Источник: [vec3.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-272) · [LMX adapter: math.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20453) · [vec3.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5eddaa5c909ebef).

  <a id="reading-method-capi_d5eddaa5c909ebef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L25955)

  **Форма вызова [`glmc_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L25955):**

  ```lm2
  math.linear\cglm\glmc_vec3_floor(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-447)

  Источник: [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-328) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4edc31563e7f30c8).

  <a id="reading-method-capi_4edc31563e7f30c8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L25961)

  **Форма вызова [`glmc_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L25961):**

  ```lm2
  math.linear\cglm\glmc_vec3_fract(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-441)

  Источник: [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-441)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b2aa2f90b48038b).

  <a id="reading-method-capi_8b2aa2f90b48038b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26109)

  **Форма вызова [`glmc_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26109):**

  ```lm2
  math.linear\cglm\glmc_vec3_hadd(input_v)
  ```

  **Реализация C:** [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-471)

  Источник: [vec3.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-344) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.c:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-471)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_de5e15eed9795671).

  <a id="reading-method-capi_de5e15eed9795671"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26203)

  **Форма вызова [`glmc_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26203):**

  ```lm2
  math.linear\cglm\glmc_vec3_isinf(input_v)
  ```

  **Реализация C:** [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-417)

  Источник: [vec3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-308) · [LMX adapter: math.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26193) · [vec3.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-417)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ddcd44c1147808d1).

  <a id="reading-method-capi_ddcd44c1147808d1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26208)

  **Форма вызова [`glmc_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26208):**

  ```lm2
  math.linear\cglm\glmc_vec3_isnan(input_v)
  ```

  **Реализация C:** [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-411)

  Источник: [vec3.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-304) · [LMX adapter: math.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26193) · [vec3.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-411)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a5718397d897000).

  <a id="reading-method-capi_0a5718397d897000"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26213)

  **Форма вызова [`glmc_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26213):**

  ```lm2
  math.linear\cglm\glmc_vec3_isvalid(input_v)
  ```

  <a id="worked-capi_ee6db4513f138ded"></a>
  **Пример на LMX · `glmc_vec3_isvalid`**

  Сохраним ответ `glmc_vec3_isvalid` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_vec3_isvalid(v)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-423)

  Источник: [vec3.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-312) · [LMX adapter: math.lm2:26193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26193) · [vec3.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee6db4513f138ded).

  <a id="reading-method-capi_ee6db4513f138ded"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21043)

  **Форма вызова [`glmc_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21043):**

  ```lm2
  math.linear\cglm\glmc_vec3_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-301)

  Источник: [vec3.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-218) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-301)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a10f41f9ee9214c).

  <a id="reading-method-capi_5a10f41f9ee9214c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21051)

  **Форма вызова [`glmc_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21051):**

  ```lm2
  math.linear\cglm\glmc_vec3_lerpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-307)

  Источник: [vec3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-222) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7cc8a72d4d7d21).

  <a id="reading-method-capi_2c7cc8a72d4d7d21"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12990)

  **Форма вызова [`glmc_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12990):**

  ```lm2
  math.linear\cglm\glmc_vec3_make(input_src input_dest)
  ```

  **Реализация C:** [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-483)

  Источник: [vec3.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-352) · [LMX adapter: math.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12984) · [vec3.c:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-483)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99281e33b951065a).

  <a id="reading-method-capi_99281e33b951065a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26114)

  **Форма вызова [`glmc_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26114):**

  ```lm2
  math.linear\cglm\glmc_vec3_max(input_v)
  ```

  **Реализация C:** [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-399)

  Источник: [vec3.h:296](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-296) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_899390e1f47e17f8).

  <a id="reading-method-capi_899390e1f47e17f8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25459)

  **Форма вызова [`glmc_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25459):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-169)

  Источник: [vec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-130) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50cd869042e146a7).

  <a id="reading-method-capi_50cd869042e146a7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25466)

  **Форма вызова [`glmc_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25466):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-205)

  Источник: [vec3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-154) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ce64f7e0fcd171f4).

  <a id="reading-method-capi_ce64f7e0fcd171f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25473)

  **Форма вызова [`glmc_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25473):**

  ```lm2
  math.linear\cglm\glmc_vec3_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-277)

  Источник: [vec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-202) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99fd04d46528114d).

  <a id="reading-method-capi_99fd04d46528114d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26119)

  **Форма вызова [`glmc_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26119):**

  ```lm2
  math.linear\cglm\glmc_vec3_min(input_v)
  ```

  **Реализация C:** [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-405)

  Источник: [vec3.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-300) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-405)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66fa91a33fbef240).

  <a id="reading-method-capi_66fa91a33fbef240"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25480)

  **Форма вызова [`glmc_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25480):**

  ```lm2
  math.linear\cglm\glmc_vec3_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-175)

  Источник: [vec3.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-134) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e0075439ee60c37).

  <a id="reading-method-capi_5e0075439ee60c37"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25487)

  **Форма вызова [`glmc_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25487):**

  ```lm2
  math.linear\cglm\glmc_vec3_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-211)

  Источник: [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-158) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_026aa77dc64fd561).

  <a id="reading-method-capi_026aa77dc64fd561"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25494)

  **Форма вызова [`glmc_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25494):**

  ```lm2
  math.linear\cglm\glmc_vec3_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-283)

  Источник: [vec3.h:206](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-206) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7d602630bbd844a).

  <a id="reading-method-capi_f7d602630bbd844a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21059)

  **Форма вызова [`glmc_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21059):**

  ```lm2
  math.linear\cglm\glmc_vec3_mix(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-226) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  Источник: [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-226) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-226) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_274f88a16b9ec0ec).

  <a id="reading-method-capi_274f88a16b9ec0ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21067)

  **Форма вызова [`glmc_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21067):**

  ```lm2
  math.linear\cglm\glmc_vec3_mixc(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-232) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  Источник: [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-232) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-232) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_38a29847a60fbaca).

  <a id="reading-method-capi_38a29847a60fbaca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20588)

  **Форма вызова [`glmc_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20588):**

  ```lm2
  math.linear\cglm\glmc_vec3_mods(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-453)

  Источник: [vec3.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-332) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573) · [vec3.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c74f4a231dfe89ad).

  <a id="reading-method-capi_c74f4a231dfe89ad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25848)

  **Форма вызова [`glmc_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25848):**

  ```lm2
  math.linear\cglm\glmc_vec3_mul(input_a input_b input_d)
  ```

  **Реализация C:** [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-115)

  Источник: [vec3.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-94) · [LMX adapter: math.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25834) · [vec3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f33f5c31007f92a9).

  <a id="reading-method-capi_f33f5c31007f92a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25501)

  **Форма вызова [`glmc_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25501):**

  ```lm2
  math.linear\cglm\glmc_vec3_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-157)

  Источник: [vec3.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-122) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25825a4de19e31f0).

  <a id="reading-method-capi_25825a4de19e31f0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20506)

  **Форма вызова [`glmc_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20506):**

  ```lm2
  math.linear\cglm\glmc_vec3_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-163)

  Источник: [vec3.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-126) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491) · [vec3.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ae4a7127413f7aa).

  <a id="reading-method-capi_6ae4a7127413f7aa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25508)

  **Форма вызова [`glmc_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25508):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-193)

  Источник: [vec3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-146) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5480164ca865ad0).

  <a id="reading-method-capi_c5480164ca865ad0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20513)

  **Форма вызова [`glmc_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20513):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-199)

  Источник: [vec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-150) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491) · [vec3.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1e94d1c9a2cae24d).

  <a id="reading-method-capi_1e94d1c9a2cae24d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L25856)

  доб.

  **Форма вызова [`glmc_vec3_mulv`](../../docs/core_catalog/bindings/math.lm2#L25856):**

  ```lm2
  math.linear\cglm\glmc_vec3_mulv(input_a input_b input_d)
  ```

  **Реализация C:** [vec3.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-351)

  Источник: [vec3.c:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-347) · [vec3.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-260) · [LMX adapter: math.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25834)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53f6d801774f8f3a).

  <a id="reading-method-capi_53f6d801774f8f3a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26232)

  **Форма вызова [`glmc_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26232):**

  ```lm2
  math.linear\cglm\glmc_vec3_negate(input_v)
  ```

  **Реализация C:** [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-217)

  Источник: [vec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-162) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228) · [vec3.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_38673d1cc6ce16ce).

  <a id="reading-method-capi_38673d1cc6ce16ce"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25967)

  **Форма вызова [`glmc_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L25967):**

  ```lm2
  math.linear\cglm\glmc_vec3_negate_to(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-223)

  Источник: [vec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-166) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5bc4d6afe337f37c).

  <a id="reading-method-capi_5bc4d6afe337f37c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26124)

  **Форма вызова [`glmc_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26124):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm(input_v)
  ```

  **Реализация C:** [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-55)

  Источник: [vec3.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-54) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee6435e0ba3646f0).

  <a id="reading-method-capi_ee6435e0ba3646f0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26129)

  **Форма вызова [`glmc_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26129):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm2(input_v)
  ```

  **Реализация C:** [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-73)

  Источник: [vec3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-58) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_49b6e4a532c46af1).

  <a id="reading-method-capi_49b6e4a532c46af1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26134)

  **Форма вызова [`glmc_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26134):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm_inf(input_v)
  ```

  **Реализация C:** [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-85)

  Источник: [vec3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-66) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7e90001bc13e89e).

  <a id="reading-method-capi_c7e90001bc13e89e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26139)

  **Форма вызова [`glmc_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26139):**

  ```lm2
  math.linear\cglm\glmc_vec3_norm_one(input_v)
  ```

  **Реализация C:** [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-79)

  Источник: [vec3.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-62) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da5fdb761d6397c2).

  <a id="reading-method-capi_da5fdb761d6397c2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26237)

  **Форма вызова [`glmc_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26237):**

  ```lm2
  math.linear\cglm\glmc_vec3_normalize(input_v)
  ```

  **Реализация C:** [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-67)

  Источник: [vec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-74) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228) · [vec3.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_758e646e198dfb6f).

  <a id="reading-method-capi_758e646e198dfb6f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25973)

  **Форма вызова [`glmc_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25973):**

  ```lm2
  math.linear\cglm\glmc_vec3_normalize_to(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-61)

  Источник: [vec3.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-70) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2beb2155d684ae5).

  <a id="reading-method-capi_b2beb2155d684ae5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26242)

  **Форма вызова [`glmc_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26242):**

  ```lm2
  math.linear\cglm\glmc_vec3_one(input_v)
  ```

  **Реализация C:** [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-31)

  Источник: [vec3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-38) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228) · [vec3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_949d7899a270f382).

  <a id="reading-method-capi_949d7899a270f382"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L25979)

  **Форма вызова [`glmc_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L25979):**

  ```lm2
  math.linear\cglm\glmc_vec3_ortho(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-295)

  Источник: [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-214) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-295)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_744e61acb02b38df).

  <a id="reading-method-capi_744e61acb02b38df"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20406)

  **Форма вызова [`glmc_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20406):**

  ```lm2
  math.linear\cglm\glmc_vec3_print(input_vec input_ostream)
  ```

  **Реализация C:** [io.c:36](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=ru#line-36)

  Источник: [io.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-35) · [LMX adapter: math.lm2:20400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20400) · [io.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-35) · [LMX adapter: math.lm2:20400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20400)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f32bc75ded7dd989).

  <a id="reading-method-capi_f32bc75ded7dd989"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25515)

  **Форма вызова [`glmc_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25515):**

  ```lm2
  math.linear\cglm\glmc_vec3_proj(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-253)

  Источник: [vec3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-186) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e084cfb0bf0027a).

  <a id="reading-method-capi_5e084cfb0bf0027a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26064)

  **Форма вызова [`glmc_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26064):**

  ```lm2
  math.linear\cglm\glmc_vec3_reflect(input_v input_n input_dest)
  ```

  **Реализация C:** [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-495)

  Источник: [vec3.h:360](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-360) · [LMX adapter: math.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26058) · [vec3.c:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-495)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70c67ec459b62d8d).

  <a id="reading-method-capi_70c67ec459b62d8d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21189)

  **Форма вызова [`glmc_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21189):**

  ```lm2
  math.linear\cglm\glmc_vec3_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация C:** [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-501)

  Источник: [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-364) · [LMX adapter: math.lm2:21179](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21179) · [vec3.c:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-501)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ff8b5f35f486afa).

  <a id="reading-method-capi_5ff8b5f35f486afa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
