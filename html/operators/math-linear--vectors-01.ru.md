# Векторы — 1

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


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math.linear\cross`](../../docs/core_catalog/bindings/math.lm2#L25841)

  векторное произведение vec3

  **Форма вызова [`glm_cross`](../../docs/core_catalog/bindings/math.lm2#L25841):**

  ```lm2
  math.linear\cglm\cross(input_a input_b input_d)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1134) · [LMX adapter: math.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25834)

  Источник: [vec3.h:1123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1123) · [LMX adapter: math.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25834) · [vec3.h:1134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1134) · [LMX adapter: math.lm2:25834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25834)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f4e0195964cdd9f).

  <a id="reading-method-capi_0f4e0195964cdd9f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\dot`](../../docs/core_catalog/bindings/math.lm2#L25742)

  скалярное произведение vec3

  **Результат:** скалярное произведение

  **Форма вызова [`glm_dot`](../../docs/core_catalog/bindings/math.lm2#L25742):**

  ```lm2
  math.linear\cglm\dot(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1150) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  Источник: [vec3.h:1138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1138) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.h:1150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1150) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8434446e96c9cf94).

  <a id="reading-method-capi_8434446e96c9cf94"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\normalize`](../../docs/core_catalog/bindings/math.lm2#L26253)

  нормализовать vec3 и сохранить результат в том же vec

  **Форма вызова [`glm_normalize`](../../docs/core_catalog/bindings/math.lm2#L26253):**

  ```lm2
  math.linear\cglm\normalize(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1163) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  Источник: [vec3.h:1154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1154) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228) · [vec3.h:1163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1163) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e2191d835b5e686).

  <a id="reading-method-capi_9e2191d835b5e686"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25998)

  нормализовать vec3 до dest

  **Форма вызова [`glm_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L25998):**

  ```lm2
  math.linear\cglm\normalize_to(input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1177) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3.h:1167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1167) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.h:1177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1177) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_de69953bc6c30be9).

  <a id="reading-method-capi_de69953bc6c30be9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25930)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glm_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L25930):**

  ```lm2
  math.linear\cglm\perlin_vec3(input_point)
  ```

  **Реализация в заголовке:** [noise.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-508) · [LMX adapter: math.lm2:25918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25918)

  Источник: [noise.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-500) · [LMX adapter: math.lm2:25918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25918) · [noise.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-508) · [LMX adapter: math.lm2:25918](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25918)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18a61c702d50bb2f).

  <a id="reading-method-capi_18a61c702d50bb2f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3`](../../docs/core_catalog/bindings/math.lm2#L22900)

  инициализировать vec3 с помощью vec4

  **Форма вызова [`glm_vec3`](../../docs/core_catalog/bindings/math.lm2#L22900):**

  ```lm2
  math.linear\cglm\vec3(input_v4 input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-144) · [LMX adapter: math.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22886)

  Источник: [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-136) · [LMX adapter: math.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22886) · [vec3.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-144) · [LMX adapter: math.lm2:22886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22886)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a67e8e8e2a036190).

  <a id="reading-method-capi_a67e8e8e2a036190"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26005)

  абсолютное значение каждого элемента вектора

  **Форма вызова [`glm_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26005):**

  ```lm2
  math.linear\cglm\vec3_abs(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec3-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-239) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-239) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8904a08b735f2191).

  <a id="reading-method-capi_8904a08b735f2191"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25544)

  добавить вектор в вектор b, сохранить результат в dest

  **Форма вызова [`glm_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L25544):**

  ```lm2
  math.linear\cglm\vec3_add(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-283) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-274) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-283) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7f20c36cf4ec81b).

  <a id="reading-method-capi_b7f20c36cf4ec81b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25552)

  добавить два вектора и добавить результат к сумме

  **Форма вызова [`glm_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L25552):**

  ```lm2
  math.linear\cglm\vec3_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-426) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-415) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-426) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad919c47cfd36f13).

  <a id="reading-method-capi_ad919c47cfd36f13"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20617)

  добавить скаляр к вектору v, сохранить результат в dest (d = v + s)

  **Форма вызова [`glm_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L20617):**

  ```lm2
  math.linear\cglm\vec3_adds(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-298) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  Источник: [vec3.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-289) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573) · [vec3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-298) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_740cee93aa29787d).

  <a id="reading-method-capi_740cee93aa29787d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25560)

  добавить два вектора и дополнительный результат в dest

  **Форма вызова [`glm_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L25560):**

  ```lm2
  math.linear\cglm\vec3_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-545) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-534) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:545](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-545) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f43e9741372c2e76).

  <a id="reading-method-capi_f43e9741372c2e76"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25774)

  угол между двумя векторами

  **Результат:** угол в радианах

  **Форма вызова [`glm_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L25774):**

  ```lm2
  math.linear\cglm\vec3_angle(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-727) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  Источник: [vec3.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-717) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-727) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ac615dd1cf689f6).

  <a id="reading-method-capi_5ac615dd1cf689f6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L26224)

  конвертирует vec3 в SIMD type Apple simd_float3

  **Результат:** simd_float3

  **Форма вызова [`glm_vec3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L26224):**

  ```lm2
  math.linear\cglm\vec3_applesimd(input_v)
  ```

  **Реализация в заголовке:** [applesimd.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-91) · [LMX adapter: math.lm2:26217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26217)

  Источник: [applesimd.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-85) · [LMX adapter: math.lm2:26217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26217) · [applesimd.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-91) · [LMX adapter: math.lm2:26217](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b31d317012316c7).

  <a id="reading-method-capi_0b31d317012316c7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13985)

  заполнить вектор указанным значением

  **Форма вызова [`glm_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L13985):**

  ```lm2
  math.linear\cglm\vec3_broadcast(input_val input_d)
  ```

  **Реализация в заголовке:** [vec3-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-51) · [LMX adapter: math.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13972)

  Источник: [vec3-ext.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-43) · [LMX adapter: math.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13972) · [vec3-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-51) · [LMX adapter: math.lm2:13972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13972)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_046863e1c4168f6c).

  <a id="reading-method-capi_046863e1c4168f6c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25568)

  найти центральную точку двух векторов

  **Форма вызова [`glm_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L25568):**

  ```lm2
  math.linear\cglm\vec3_center(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-854) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:845](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-845) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:854](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-854) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26b0363e28aeab06).

  <a id="reading-method-capi_26b0363e28aeab06"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20486)

  зафиксировать отдельные элементы вектора между минимальным и максимальным значениями

  **Форма вызова [`glm_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L20486):**

  ```lm2
  math.linear\cglm\vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [vec3.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-941) · [LMX adapter: math.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20471)

  Источник: [vec3.h:932](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-932) · [LMX adapter: math.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20471) · [vec3.h:941](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-941) · [LMX adapter: math.lm2:20471](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20471)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60fad97bb09e1311).

  <a id="reading-method-capi_60fad97bb09e1311"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25712)

  скопировать все member [a] в [dest]

  **Форма вызова [`glm_vec3_copy`](../../docs/core_catalog/bindings/math.lm2#L25712):**

  ```lm2
  math.linear\cglm\vec3_copy(input_a input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-158) · [LMX adapter: math.lm2:25700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25700)

  Источник: [vec3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-150) · [LMX adapter: math.lm2:25700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25700) · [vec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-158) · [LMX adapter: math.lm2:25700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25700)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23397551da1bf5bb).

  <a id="reading-method-capi_23397551da1bf5bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25576)

  векторное произведение двух векторов (RH)

  **Форма вызова [`glm_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L25576):**

  ```lm2
  math.linear\cglm\vec3_cross(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-694) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-685) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-694) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5985de1a3cb85e46).

  <a id="reading-method-capi_5985de1a3cb85e46"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25584)

  векторное произведение двух векторов (RH) и нормализовать результат

  **Форма вызова [`glm_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L25584):**

  ```lm2
  math.linear\cglm\vec3_crossn(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-712) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-703) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-712) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e02c7beccbdd593b).

  <a id="reading-method-capi_e02c7beccbdd593b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25782)

  расстояние между двумя векторами

  **Результат:** расстояние возврата

  **Форма вызова [`glm_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L25782):**

  ```lm2
  math.linear\cglm\vec3_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-883) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  Источник: [vec3.h:874](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-874) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.h:883](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-883) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c67a8de2589fa0a0).

  <a id="reading-method-capi_c67a8de2589fa0a0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25790)

  квадрат расстояния между двумя векторами

  **Результат:** возвращает квадрат расстояния (расстояние * расстояние)

  **Форма вызова [`glm_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L25790):**

  ```lm2
  math.linear\cglm\vec3_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-868) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  Источник: [vec3.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-859) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.h:868](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-868) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c064b1b590ea545d).

  <a id="reading-method-capi_c064b1b590ea545d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25592)

  вектор div с другим покомпонентным делением: d = a/b

  **Форма вызова [`glm_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L25592):**

  ```lm2
  math.linear\cglm\vec3_div(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-394) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:385](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-385) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:394](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-394) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b51dbd9c87aabbf1).

  <a id="reading-method-capi_b51dbd9c87aabbf1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20625)

  вектор div со скаляром: d = v/s

  **Форма вызова [`glm_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L20625):**

  ```lm2
  math.linear\cglm\vec3_divs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-409) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  Источник: [vec3.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-400) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573) · [vec3.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-409) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_205546adc3801bb1).

  <a id="reading-method-capi_205546adc3801bb1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25798)

  скалярное произведение vec3

  **Результат:** скалярное произведение

  **Форма вызова [`glm_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L25798):**

  ```lm2
  math.linear\cglm\vec3_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-196) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  Источник: [vec3.h:186](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-186) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734) · [vec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-196) · [LMX adapter: math.lm2:25734](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25734)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5556b3ac3b0eead1).

  <a id="reading-method-capi_5556b3ac3b0eead1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20425)

  проверьте, равен ли вектор значению (без эпсилон)

  **Форма вызова [`glm_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L20425):**

  ```lm2
  math.linear\cglm\vec3_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-75) · [LMX adapter: math.lm2:20417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20417)

  Источник: [vec3-ext.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-67) · [LMX adapter: math.lm2:20417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20417) · [vec3-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-75) · [LMX adapter: math.lm2:20417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20417)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d0a82037cbbaf9f6).

  <a id="reading-method-capi_d0a82037cbbaf9f6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26082)

  проверить, равны ли member вектора (без эпсилона)

  **Форма вызова [`glm_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26082):**

  ```lm2
  math.linear\cglm\vec3_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-100) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076)

  Источник: [vec3-ext.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-93) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076) · [vec3-ext.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-100) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec13178c215d2893).

  <a id="reading-method-capi_ec13178c215d2893"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20432)

  проверьте, равен ли вектор значению (с эпсилоном)

  **Форма вызова [`glm_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20432):**

  ```lm2
  math.linear\cglm\vec3_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-87) · [LMX adapter: math.lm2:20417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20417)

  Источник: [vec3-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-79) · [LMX adapter: math.lm2:20417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20417) · [vec3-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-87) · [LMX adapter: math.lm2:20417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20417)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c5608425758860b6).

  <a id="reading-method-capi_c5608425758860b6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25723)

  проверить, равен ли вектор другому (без эпсилона)

  **Форма вызова [`glm_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L25723):**

  ```lm2
  math.linear\cglm\vec3_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3-ext.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-112) · [LMX adapter: math.lm2:25716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25716)

  Источник: [vec3-ext.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-104) · [LMX adapter: math.lm2:25716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25716) · [vec3-ext.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-112) · [LMX adapter: math.lm2:25716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25716)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e436724437abefb8).

  <a id="reading-method-capi_e436724437abefb8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25730)

  проверьте, равен ли вектор другому (с эпсилоном)

  **Форма вызова [`glm_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25730):**

  ```lm2
  math.linear\cglm\vec3_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:25716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25716)

  Источник: [vec3-ext.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-118) · [LMX adapter: math.lm2:25716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25716) · [vec3-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:25716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25716)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6009df783d955fa5).

  <a id="reading-method-capi_6009df783d955fa5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25914)

  вектор, указывающий в том же направлении, что и другой

  **Форма вызова [`glm_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L25914):**

  ```lm2
  math.linear\cglm\vec3_faceforward(input_n input_v input_nref input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ориентирует вектор так, чтобы он указывал от поверхности, как это определено его нормалью

  </details>

  **Реализация в заголовке:** [vec3.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1207) · [LMX adapter: math.lm2:25898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25898)

  Источник: [vec3.h:1195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1195) · [LMX adapter: math.lm2:25898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25898) · [vec3.h:1207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1207) · [LMX adapter: math.lm2:25898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25898)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb063a7291c0b218).

  <a id="reading-method-capi_fb063a7291c0b218"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20466)

  заполнить вектор указанным значением

  **Форма вызова [`glm_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L20466):**

  ```lm2
  math.linear\cglm\vec3_fill(input_v input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-63) · [LMX adapter: math.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20453)

  Источник: [vec3-ext.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-55) · [LMX adapter: math.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20453) · [vec3-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-63) · [LMX adapter: math.lm2:20453](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20453)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b251256da5296e51).

  <a id="reading-method-capi_b251256da5296e51"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26012)

  пол каждого векторного элемента

  **Форма вызова [`glm_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26012):**

  ```lm2
  math.linear\cglm\vec3_floor(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec3-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-267) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3-ext.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-259) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-267) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec7e5a000dba1d72).

  <a id="reading-method-capi_ec7e5a000dba1d72"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26019)

  дробная часть каждого элемента вектора

  **Форма вызова [`glm_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26019):**

  ```lm2
  math.linear\cglm\vec3_fract(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec3-ext.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-253) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3-ext.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-253) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb7789bb101153ef).

  <a id="reading-method-capi_fb7789bb101153ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26146)

  векторное сокращение путем суммирования

  **Результат:** сумма всех элементов вектора

  **Форма вызова [`glm_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L26146):**

  ```lm2
  math.linear\cglm\vec3_hadd(input_v)
  ```

  <a id="worked-capi_c7d59a88860f5568"></a>
  **Пример на LMX · `glm_vec3_hadd`**

  Измерим отклонение результата `vec3_hadd` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\vec3_hadd(v), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  предупреждение: может переполниться

  </details>

  **Реализация в заголовке:** [vec3-ext.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-329) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  Источник: [vec3-ext.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-320) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3-ext.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-329) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7d59a88860f5568).

  <a id="reading-method-capi_c7d59a88860f5568"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26088)

  проверьте, является ли один из элементов INFINITY, вы должны использовать его только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glm_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26088):**

  ```lm2
  math.linear\cglm\vec3_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-195) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076)

  Источник: [vec3-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-187) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076) · [vec3-ext.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-195) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3dfecbb23ba014b).

  <a id="reading-method-capi_b3dfecbb23ba014b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26094)

  проверьте, является ли один из элементов NaN (а не числом), вы должны использовать это только в режиме DEBUG или в очень критических утверждениях

  **Форма вызова [`glm_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26094):**

  ```lm2
  math.linear\cglm\vec3_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-178) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076)

  Источник: [vec3-ext.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-170) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076) · [vec3-ext.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-178) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ae830a1173954ce2).

  <a id="reading-method-capi_ae830a1173954ce2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26100)

  проверьте, все ли элементы действительны. Номер следует использовать только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glm_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26100):**

  ```lm2
  math.linear\cglm\vec3_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-212) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076)

  Источник: [vec3-ext.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-204) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076) · [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-212) · [LMX adapter: math.lm2:26076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b56c23bbbac53880).

  <a id="reading-method-capi_b56c23bbbac53880"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21092)

  линейная интерполяция между двумя векторами

  **Форма вызова [`glm_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L21092):**

  ```lm2
  math.linear\cglm\vec3_lerp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + s * (до – от)

  </details>

  **Реализация в заголовке:** [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-959) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  Источник: [vec3.h:947](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-947) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-959) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c029e58fa25ea05b).

  <a id="reading-method-capi_c029e58fa25ea05b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21101)

  линейная интерполяция между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L21101):**

  ```lm2
  math.linear\cglm\vec3_lerpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + s * (до – от)

  </details>

  **Реализация в заголовке:** [vec3.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-981) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  Источник: [vec3.h:969](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-969) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.h:981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-981) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36732bb8037a85cb).

  <a id="reading-method-capi_36732bb8037a85cb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12997)

  Создать трехмерный вектор из pointer

  **Форма вызова [`glm_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L12997):**

  ```lm2
  math.linear\cglm\vec3_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1189) · [LMX adapter: math.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12984)

  Источник: [vec3.h:1181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1181) · [LMX adapter: math.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12984) · [vec3.h:1189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1189) · [LMX adapter: math.lm2:12984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12984)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ca1f5037a3b5ea3).

  <a id="reading-method-capi_5ca1f5037a3b5ea3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26152)

  максимальное значение вектора

  **Форма вызова [`glm_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L26152):**

  ```lm2
  math.linear\cglm\vec3_max(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-139) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  Источник: [vec3-ext.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-132) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3-ext.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-139) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2aeda8b71dd3be6d).

  <a id="reading-method-capi_2aeda8b71dd3be6d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25600)

  добавить максимум два вектора в результат/назначение

  **Форма вызова [`glm_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25600):**

  ```lm2
  math.linear\cglm\vec3_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-494) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-483) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:494](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-494) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ae89655f9cedbeca).

  <a id="reading-method-capi_ae89655f9cedbeca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25608)

  субмакс. из двух векторов для результата/назначения

  **Форма вызова [`glm_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25608):**

  ```lm2
  math.linear\cglm\vec3_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-596) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-585) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:596](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-596) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4bf1f2a7716b98f3).

  <a id="reading-method-capi_4bf1f2a7716b98f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25616)

  максимальные значения векторов

  **Форма вызова [`glm_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L25616):**

  ```lm2
  math.linear\cglm\vec3_maxv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-896) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-887) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:896](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-896) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4920bb0f377ad3d0).

  <a id="reading-method-capi_4920bb0f377ad3d0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26158)

  минимальное значение вектора

  **Форма вызова [`glm_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L26158):**

  ```lm2
  math.linear\cglm\vec3_min(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-158) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  Источник: [vec3-ext.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-151) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3-ext.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-158) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b9e6ff7bccba406).

  <a id="reading-method-capi_3b9e6ff7bccba406"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25624)

  добавить минимум двух векторов в результат/назначение

  **Форма вызова [`glm_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L25624):**

  ```lm2
  math.linear\cglm\vec3_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-511) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-500) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-511) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba022b5bf57e9709).

  <a id="reading-method-capi_ba022b5bf57e9709"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25632)

  субминимум двух векторов для результата/назначения

  **Форма вызова [`glm_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L25632):**

  ```lm2
  math.linear\cglm\vec3_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-613) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-602) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-613) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_61662b11829601e5).

  <a id="reading-method-capi_61662b11829601e5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25640)

  минимальные значения векторов

  **Форма вызова [`glm_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L25640):**

  ```lm2
  math.linear\cglm\vec3_minv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-911) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-902) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-911) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_044481e0ded78687).

  <a id="reading-method-capi_044481e0ded78687"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21110)

  линейная интерполяция между двумя векторами

  **Форма вызова [`glm_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L21110):**

  ```lm2
  math.linear\cglm\vec3_mix(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + s * (до – от)

  </details>

  **Реализация в заголовке:** [vec3.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-997) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  Источник: [vec3.h:985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-985) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-997) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb174a703748a722).

  <a id="reading-method-capi_bb174a703748a722"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21119)

  линейная интерполяция между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L21119):**

  ```lm2
  math.linear\cglm\vec3_mixc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + s * (до – от)

  </details>

  **Реализация в заголовке:** [vec3.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1013) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  Источник: [vec3.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1001) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.h:1013](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1013) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3af55615c0c16659).

  <a id="reading-method-capi_3af55615c0c16659"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20633)

  mod каждого элемента вектора, результат записывается в dest (dest = v % s)

  **Форма вызова [`glm_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L20633):**

  ```lm2
  math.linear\cglm\vec3_mods(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-282) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  Источник: [vec3-ext.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-273) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573) · [vec3-ext.h:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-282) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eae2402cdb32b6df).

  <a id="reading-method-capi_eae2402cdb32b6df"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25648)

  умножить два вектора (покомпонентное умножение)

  **Форма вызова [`glm_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L25648):**

  ```lm2
  math.linear\cglm\vec3_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-343) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-334) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-343) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8eb0932934ac6356).

  <a id="reading-method-capi_8eb0932934ac6356"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25656)

  mul двух векторов и добавить результат в dest

  **Форма вызова [`glm_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L25656):**

  ```lm2
  math.linear\cglm\vec3_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-460) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:449](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-449) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-460) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_579248bb9f1729b4).

  <a id="reading-method-capi_579248bb9f1729b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20521)

  вектор mul со скаляром и добавить результат к сумме

  **Форма вызова [`glm_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L20521):**

  ```lm2
  math.linear\cglm\vec3_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-477) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491)

  Источник: [vec3.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-466) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491) · [vec3.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-477) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4b18dc124658d3a).

  <a id="reading-method-capi_a4b18dc124658d3a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25664)

  mul двух векторов и дополнительный результат в dest

  **Форма вызова [`glm_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25664):**

  ```lm2
  math.linear\cglm\vec3_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-562) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-551) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-562) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_725dd3440d3989b6).

  <a id="reading-method-capi_725dd3440d3989b6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20529)

  вектор mul со скаляром и дополнительным результатом для dest

  **Форма вызова [`glm_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20529):**

  ```lm2
  math.linear\cglm\vec3_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-579) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491)

  Источник: [vec3.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-568) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491) · [vec3.h:579](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-579) · [LMX adapter: math.lm2:20491](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20491)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a3dca2dd6b6dfb7).

  <a id="reading-method-capi_5a3dca2dd6b6dfb7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26259)

  отрицание векторных компонентов

  **Форма вызова [`glm_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26259):**

  ```lm2
  math.linear\cglm\vec3_negate(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-640) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  Источник: [vec3.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-633) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228) · [vec3.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-640) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b992572c9b0bb1b).

  <a id="reading-method-capi_8b992572c9b0bb1b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L26026)

  инвертировать компоненты вектора и сохранить результат в dest

  **Форма вызова [`glm_vec3_negate_to`](../../docs/core_catalog/bindings/math.lm2#L26026):**

  ```lm2
  math.linear\cglm\vec3_negate_to(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-627) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-619) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-627) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b48333a733a576f3).

  <a id="reading-method-capi_b48333a733a576f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26165)

  евклидова норма (величина), также называемая нормой L2, это даст величину вектора в евклидовом пространстве.

  **Результат:** норма

  **Форма вызова [`glm_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L26165):**

  ```lm2
  math.linear\cglm\vec3_norm(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-227) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  Источник: [vec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-217) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-227) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b876ce0b9907a0ae).

  <a id="reading-method-capi_b876ce0b9907a0ae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26172)

  норма * норма (величина) vec

  **Результат:** норма * норма

  **Форма вызова [`glm_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L26172):**

  ```lm2
  math.linear\cglm\vec3_norm2(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  мы можем использовать эту function вместо вызова норма * норма, потому что она вызовет function sqrtf дважды, но с помощью этой function мы можем избежать вызова function, возможно, это не хорошее имя для этой function

  </details>

  **Реализация в заголовке:** [vec3.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-213) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  Источник: [vec3.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-200) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-213) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b923e3ac2a9afff7).

  <a id="reading-method-capi_b923e3ac2a9afff7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26180)

  норма бесконечности vec3 Также известна как максимальная норма. Норма бесконечности — это наибольшая величина среди каждого элемента вектора. Он рассчитывается как максимальное из абсолютных значений компонент вектора.

  **Результат:** норма бесконечности

  **Форма вызова [`glm_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L26180):**

  ```lm2
  math.linear\cglm\vec3_norm_inf(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вычисляет:
  inf норма = max(|v[0]|, |v[1]|, |v[2]|)

  </details>

  **Реализация в заголовке:** [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-268) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  Источник: [vec3.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-253) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-268) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63f92a185085b8ca).

  <a id="reading-method-capi_63f92a185085b8ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26189)

  L1 норма vec3 Также известна как норма Манхэттенского расстояния или норма такси. L1 Норма — это сумма величин векторов в пространстве. Он рассчитывается как сумма абсолютных значений компонент вектора. В этой норме все компоненты вектора имеют одинаковый вес.

  **Результат:** L1 норма

  **Форма вызова [`glm_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L26189):**

  ```lm2
  math.linear\cglm\vec3_norm_one(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Это вычисляет:
  р = |v[0]| + |v[1]| + |v[2]|

  </details>

  **Реализация в заголовке:** [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  Источник: [vec3.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-231) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104) · [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:26104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_90f093f1568a00e9).

  <a id="reading-method-capi_90f093f1568a00e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26265)

  нормализовать vec3 и сохранить результат в том же vec

  **Форма вызова [`glm_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26265):**

  ```lm2
  math.linear\cglm\vec3_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-651) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  Источник: [vec3.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-644) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228) · [vec3.h:651](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-651) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a9bb78acc7adb32).

  <a id="reading-method-capi_9a9bb78acc7adb32"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L26033)

  нормализовать vec3 до dest

  **Форма вызова [`glm_vec3_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L26033):**

  ```lm2
  math.linear\cglm\vec3_normalize_to(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-672) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3.h:664](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-664) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.h:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-672) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c668b3a072004c8).

  <a id="reading-method-capi_9c668b3a072004c8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26271)

  сделать вектор одним

  **Форма вызова [`glm_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L26271):**

  ```lm2
  math.linear\cglm\vec3_one(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-182) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  Источник: [vec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-175) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228) · [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-182) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a3b4c0a2f84e11bb).

  <a id="reading-method-capi_a3b4c0a2f84e11bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26040)

  возможный ортогональный/перпендикулярный вектор

  **Форма вызова [`glm_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26040):**

  ```lm2
  math.linear\cglm\vec3_ortho(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-925) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-917) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3.h:925](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-925) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3885261e5d4a4557).

  <a id="reading-method-capi_3885261e5d4a4557"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20412)

  **Форма вызова [`glm_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L20412):**

  ```lm2
  math.linear\cglm\vec3_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-287) · [LMX adapter: math.lm2:20400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20400)

  Источник: [io.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-287) · [LMX adapter: math.lm2:20400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20400) · [io.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-287) · [LMX adapter: math.lm2:20400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20400)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_075c27239ea6f3be).

  <a id="reading-method-capi_075c27239ea6f3be"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25672)

  проецировать вектор на вектор b

  **Форма вызова [`glm_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L25672):**

  ```lm2
  math.linear\cglm\vec3_proj(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-839) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-830) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:839](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-839) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_465eea2101facc4c).

  <a id="reading-method-capi_465eea2101facc4c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26072)

  вектор отражения с использованием падающего луча и нормали к поверхности

  **Форма вызова [`glm_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L26072):**

  ```lm2
  math.linear\cglm\vec3_reflect(input_v input_n input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1226) · [LMX adapter: math.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26058)

  Источник: [vec3.h:1217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1217) · [LMX adapter: math.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26058) · [vec3.h:1226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1226) · [LMX adapter: math.lm2:26058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26058)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_abc6058923b99acc).

  <a id="reading-method-capi_abc6058923b99acc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21175)

  вычисляет вектор преломления для вектора падения и нормали к поверхности.

  **Результат:** true, если происходит рефракция; false, если происходит полное внутреннее отражение.

  **Форма вызова [`glm_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L21175):**

  ```lm2
  math.linear\cglm\vec3_refract(input_v input_n input_eta input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет вектор преломления на основе закона Снеллиуса. Если происходит полное внутреннее отражение (угол слишком велик для данной эта), dest устанавливается в ноль и возвращает false.
  В противном случае вычисляет вектор преломления, сохраняет его в dest и возвращает true.

  </details>

  **Реализация в заголовке:** [vec3.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1248) · [LMX adapter: math.lm2:21163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21163)

  Источник: [vec3.h:1232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1232) · [LMX adapter: math.lm2:21163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21163) · [vec3.h:1248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1248) · [LMX adapter: math.lm2:21163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17d5a06bb5fac1a2).

  <a id="reading-method-capi_17d5a06bb5fac1a2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L20569)

  повернуть vec3 вокруг оси на угол, используя формулу вращения Родригеса

  **Форма вызова [`glm_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L20569):**

  ```lm2
  math.linear\cglm\vec3_rotate(input_v input_angle input_axis)
  ```

  **Реализация в заголовке:** [vec3.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-751) · [LMX adapter: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20553)

  Источник: [vec3.h:742](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-742) · [LMX adapter: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20553) · [vec3.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-751) · [LMX adapter: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20553)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_102920dc93621ae7).

  <a id="reading-method-capi_102920dc93621ae7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16093)

  применить матрицу вращения к вектору

  **Форма вызова [`glm_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16093):**

  ```lm2
  math.linear\cglm\vec3_rotate_m3(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-812) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16063)

  Источник: [vec3.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-803) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16063) · [vec3.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-812) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16063)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b666ed1bcfad00f1).

  <a id="reading-method-capi_b666ed1bcfad00f1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L17991)

  применить матрицу вращения к вектору

  **Форма вызова [`glm_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L17991):**

  ```lm2
  math.linear\cglm\vec3_rotate_m4(input_m input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  format матрицы должен быть (без перспективы):
  a b c x e f g y i j k z 0  0  0  w

  </details>

  **Реализация в заголовке:** [vec3.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-789) · [LMX adapter: math.lm2:17976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17976)

  Источник: [vec3.h:774](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-774) · [LMX adapter: math.lm2:17976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17976) · [vec3.h:789](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-789) · [LMX adapter: math.lm2:17976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17976)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b158750a9c5a513e).

  <a id="reading-method-capi_b158750a9c5a513e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L20641)

  умножить/масштабировать вектор vec3 со скаляром: результат = v * s

  **Форма вызова [`glm_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L20641):**

  ```lm2
  math.linear\cglm\vec3_scale(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-358) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  Источник: [vec3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-349) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573) · [vec3.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-358) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbb776f86d1a4db8).

  <a id="reading-method-capi_dbb776f86d1a4db8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20649)

  сделайте векторный масштаб vec3, как указано: результат = единица (v) * s

  **Форма вызова [`glm_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20649):**

  ```lm2
  math.linear\cglm\vec3_scale_as(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-373) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  Источник: [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-364) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573) · [vec3.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-373) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ddb6f54dd68cbd4).

  <a id="reading-method-capi_4ddb6f54dd68cbd4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26047)

  получить знак bit 32 float как +1, -1, 0

  **Форма вызова [`glm_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26047):**

  ```lm2
  math.linear\cglm\vec3_sign(input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Важно: он возвращает 0 для ввода нуля/NaN.

  </details>

  **Реализация в заголовке:** [vec3-ext.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-225) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3-ext.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-216) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3-ext.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-225) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50549ce0840bbd17).

  <a id="reading-method-capi_50549ce0840bbd17"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21128)

  гладкая интерполяция Эрмита между двумя векторами

  **Форма вызова [`glm_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21128):**

  ```lm2
  math.linear\cglm\vec3_smoothinterp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + s * (до – от)

  </details>

  **Реализация в заголовке:** [vec3.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1076) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  Источник: [vec3.h:1064](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1064) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.h:1076](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1076) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e80a03a244dee8ac).

  <a id="reading-method-capi_e80a03a244dee8ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21137)

  гладкая интерполяция Эрмита между двумя векторами (с фиксированием)

  **Форма вызова [`glm_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21137):**

  ```lm2
  math.linear\cglm\vec3_smoothinterpc(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + s * (до – от)

  </details>

  **Реализация в заголовке:** [vec3.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1098) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  Источник: [vec3.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1086) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034) · [vec3.h:1098](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1098) · [LMX adapter: math.lm2:21034](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21034)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a90baa609697a98).

  <a id="reading-method-capi_1a90baa609697a98"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L25876)

  пороговая function с плавным переходом

  **Форма вызова [`glm_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L25876):**

  ```lm2
  math.linear\cglm\vec3_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1058) · [LMX adapter: math.lm2:25860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25860)

  Источник: [vec3.h:1048](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1048) · [LMX adapter: math.lm2:25860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25860) · [vec3.h:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1058) · [LMX adapter: math.lm2:25860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25860)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72ead695e142c490).

  <a id="reading-method-capi_72ead695e142c490"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13588)

  пороговая function с плавным переходом (одномерная)

  **Форма вызова [`glm_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13588):**

  ```lm2
  math.linear\cglm\vec3_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1042) · [LMX adapter: math.lm2:13571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13571)

  Источник: [vec3.h:1032](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1032) · [LMX adapter: math.lm2:13571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13571) · [vec3.h:1042](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1042) · [LMX adapter: math.lm2:13571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13571)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1e434cd9bca6222).

  <a id="reading-method-capi_f1e434cd9bca6222"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26054)

  квадратный корень из каждого элемента вектора

  **Форма вызова [`glm_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26054):**

  ```lm2
  math.linear\cglm\vec3_sqrt(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec3-ext.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-341) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  Источник: [vec3-ext.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-333) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944) · [vec3-ext.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-341) · [LMX adapter: math.lm2:25944](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25944)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_885a7d6960637883).

  <a id="reading-method-capi_885a7d6960637883"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_step`](../../docs/core_catalog/bindings/math.lm2#L25894)

  пороговая function

  **Форма вызова [`glm_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L25894):**

  ```lm2
  math.linear\cglm\vec3_step(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1026) · [LMX adapter: math.lm2:25880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25880)

  Источник: [vec3.h:1017](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1017) · [LMX adapter: math.lm2:25880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25880) · [vec3.h:1026](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1026) · [LMX adapter: math.lm2:25880](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25880)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96f41faf3dde2f89).

  <a id="reading-method-capi_96f41faf3dde2f89"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L20549)

  пороговое значение с *вектором* в качестве порогового условия: (x <edge[i]) ? 0.0 : 1.0

  **Форма вызова [`glm_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L20549):**

  ```lm2
  math.linear\cglm\vec3_stepr(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec3-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-314) · [LMX adapter: math.lm2:20533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20533)

  Источник: [vec3-ext.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-304) · [LMX adapter: math.lm2:20533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20533) · [vec3-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-314) · [LMX adapter: math.lm2:20533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20533)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_522f202e56072cc3).

  <a id="reading-method-capi_522f202e56072cc3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14005)

  пороговое значение каждого элемента вектора со скалярным условием: (x[i] < ребро) ? 0.0 : 1.0

  **Форма вызова [`glm_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14005):**

  ```lm2
  math.linear\cglm\vec3_steps(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec3-ext.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-298) · [LMX adapter: math.lm2:13990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13990)

  Источник: [vec3-ext.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-288) · [LMX adapter: math.lm2:13990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13990) · [vec3-ext.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3-ext.h&lang=ru#line-298) · [LMX adapter: math.lm2:13990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d1f8411a9ae92dc2).

  <a id="reading-method-capi_d1f8411a9ae92dc2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L25680)

  вычесть вектор b из векторного хранилища результата в dest

  **Форма вызова [`glm_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L25680):**

  ```lm2
  math.linear\cglm\vec3_sub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-313) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-304) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-313) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_788401d6d0fab3e0).

  <a id="reading-method-capi_788401d6d0fab3e0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L25688)

  под два вектора и добавить результат в dest

  **Форма вызова [`glm_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L25688):**

  ```lm2
  math.linear\cglm\vec3_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-443) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-432) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-443) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8766349b6ed76c6).

  <a id="reading-method-capi_c8766349b6ed76c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L20657)

  вычесть скаляр из вектора v, сохранить результат в dest (d = v - s)

  **Форма вызова [`glm_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L20657):**

  ```lm2
  math.linear\cglm\vec3_subs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-328) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  Источник: [vec3.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-319) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573) · [vec3.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-328) · [LMX adapter: math.lm2:20573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2af3ed9b5d7ff9ab).

  <a id="reading-method-capi_2af3ed9b5d7ff9ab"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L25696)

  под два вектора и подрезультат к dest

  **Форма вызова [`glm_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L25696):**

  ```lm2
  math.linear\cglm\vec3_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-528) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  Источник: [vec3.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-517) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404) · [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-528) · [LMX adapter: math.lm2:25404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4f54ba71568cacfe).

  <a id="reading-method-capi_4f54ba71568cacfe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L25830)

  поменять местами два вектора

  **Форма вызова [`glm_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L25830):**

  ```lm2
  math.linear\cglm\vec3_swap(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1270) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  Источник: [vec3.h:1265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1265) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818) · [vec3.h:1270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1270) · [LMX adapter: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2be73a02bd30beae).

  <a id="reading-method-capi_2be73a02bd30beae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20726)

  Компоненты вектора Swizzle

  **Форма вызова [`glm_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20726):**

  ```lm2
  math.linear\cglm\vec3_swizzle(input_v input_mask input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вы можете использовать существующие mask, например. GLM_XXX, GLM_ZYX

  </details>

  **Реализация в заголовке:** [vec3.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1113) · [LMX adapter: math.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20710)

  Источник: [vec3.h:1102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1102) · [LMX adapter: math.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20710) · [vec3.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-1113) · [LMX adapter: math.lm2:20710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20710)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac50ac16bd66dc10).

  <a id="reading-method-capi_ac50ac16bd66dc10"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26277)

  сделать вектор нулевым

  **Форма вызова [`glm_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26277):**

  ```lm2
  math.linear\cglm\vec3_zero(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-171) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  Источник: [vec3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-164) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228) · [vec3.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec3.h&lang=ru#line-171) · [LMX adapter: math.lm2:26228](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26228)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a3446c797f417e76).

  <a id="reading-method-capi_a3446c797f417e76"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math.linear\ivec2`](../../docs/core_catalog/bindings/math.lm2#L14132)

  инициализировать ivec2, используя vec3 или vec4

  **Форма вызова [`glm_ivec2`](../../docs/core_catalog/bindings/math.lm2#L14132):**

  ```lm2
  math.linear\cglm\ivec2(input_v input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-78) · [LMX adapter: math.lm2:14119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14119)

  Источник: [ivec2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-70) · [LMX adapter: math.lm2:14119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14119) · [ivec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-78) · [LMX adapter: math.lm2:14119](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14119)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac82061cb7b1de07).

  <a id="reading-method-capi_ac82061cb7b1de07"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10260)

  абсолютное значение v

  **Форма вызова [`glm_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10260):**

  ```lm2
  math.linear\cglm\ivec2_abs(input_v input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-654) · [LMX adapter: math.lm2:10248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10248)

  Источник: [ivec2.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-646) · [LMX adapter: math.lm2:10248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10248) · [ivec2.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-654) · [LMX adapter: math.lm2:10248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10248)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89838cdba260378e).

  <a id="reading-method-capi_89838cdba260378e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10015)

  добавить вектор [a] к вектору [b] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10015):**

  ```lm2
  math.linear\cglm\ivec2_add(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-157) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-148) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-157) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5164138d0063881d).

  <a id="reading-method-capi_5164138d0063881d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10023)

  добавить вектор [a] с вектором [b] и добавить результат в вектор [dest]

  **Форма вызова [`glm_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10023):**

  ```lm2
  math.linear\cglm\ivec2_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-285) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-274) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-285) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c56971d7329bed5).

  <a id="reading-method-capi_3c56971d7329bed5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14276)

  добавить скаляр [s] к вектору [a] и добавить результат к вектору [dest]

  **Форма вызова [`glm_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14276):**

  ```lm2
  math.linear\cglm\ivec2_addadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-301) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  Источник: [ivec2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-290) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-301) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7f8252426f006df).

  <a id="reading-method-capi_a7f8252426f006df"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14357)

  добавить скаляр к вектору [v] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14357):**

  ```lm2
  math.linear\cglm\ivec2_adds(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-171) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320)

  Источник: [ivec2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-162) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320) · [ivec2.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-171) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aea946a7e096521e).

  <a id="reading-method-capi_aea946a7e096521e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10031)

  добавить вектор [a] к вектору [b] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10031):**

  ```lm2
  math.linear\cglm\ivec2_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-445) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:434](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-434) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-445) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1bba2f0366482984).

  <a id="reading-method-capi_1bba2f0366482984"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14284)

  добавить скаляр [s] к вектору [a] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14284):**

  ```lm2
  math.linear\cglm\ivec2_addsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-461) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  Источник: [ivec2.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-450) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-461) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36bb0e966056cc47).

  <a id="reading-method-capi_36bb0e966056cc47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14220)

  зажмите каждый member [v] между minVal и maxVal (включительно)

  **Форма вызова [`glm_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14220):**

  ```lm2
  math.linear\cglm\ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec2.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-634) · [LMX adapter: math.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14205)

  Источник: [ivec2.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-625) · [LMX adapter: math.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14205) · [ivec2.h:634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-634) · [LMX adapter: math.lm2:14205](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b55b5a06b04b095d).

  <a id="reading-method-capi_b55b5a06b04b095d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10159)

  скопировать все member [a] в [dest]

  **Форма вызова [`glm_ivec2_copy`](../../docs/core_catalog/bindings/math.lm2#L10159):**

  ```lm2
  math.linear\cglm\ivec2_copy(input_a input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-91) · [LMX adapter: math.lm2:10147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10147)

  Источник: [ivec2.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-83) · [LMX adapter: math.lm2:10147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10147) · [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-91) · [LMX adapter: math.lm2:10147](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10147)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46fd903055b3620e).

  <a id="reading-method-capi_46fd903055b3620e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10218)

  перекрестное произведение ivec2

  **Результат:** Z-компонент векторного произведения

  **Форма вызова [`glm_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10218):**

  ```lm2
  math.linear\cglm\ivec2_cross(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  REF: http://allenchou.net/2013/07/cross-product-of-2d-vectors/

  </details>

  **Реализация в заголовке:** [ivec2.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-144) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192)

  Источник: [ivec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-132) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192) · [ivec2.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-144) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db0ce1231c40ee20).

  <a id="reading-method-capi_db0ce1231c40ee20"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10188)

  расстояние между двумя векторами

  **Результат:** расстояние возврата

  **Форма вызова [`glm_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10188):**

  ```lm2
  math.linear\cglm\ivec2_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-555) · [LMX adapter: math.lm2:10174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10174)

  Источник: [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-546) · [LMX adapter: math.lm2:10174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10174) · [ivec2.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-555) · [LMX adapter: math.lm2:10174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10174)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0713727b1eba3e48).

  <a id="reading-method-capi_0713727b1eba3e48"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10226)

  квадрат расстояния между двумя векторами

  **Результат:** возвращает квадрат расстояния (расстояние * расстояние)

  **Форма вызова [`glm_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10226):**

  ```lm2
  math.linear\cglm\ivec2_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-539) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192)

  Источник: [ivec2.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-530) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192) · [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-539) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c52d0a5f7fc939de).

  <a id="reading-method-capi_c52d0a5f7fc939de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10039)

  вектор div с другим покомпонентным делением: d = a/b

  **Форма вызова [`glm_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10039):**

  ```lm2
  math.linear\cglm\ivec2_div(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-241) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-232) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-241) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7556832d441832a).

  <a id="reading-method-capi_e7556832d441832a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14365)

  вектор div со скаляром: d = v/s

  **Форма вызова [`glm_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14365):**

  ```lm2
  math.linear\cglm\ivec2_divs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-255) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320)

  Источник: [ivec2.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-246) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320) · [ivec2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-255) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cbc7ae29bee6e01).

  <a id="reading-method-capi_7cbc7ae29bee6e01"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10234)

  ivec2 скалярное произведение

  **Результат:** скалярное произведение

  **Форма вызова [`glm_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10234):**

  ```lm2
  math.linear\cglm\ivec2_dot(input_a input_b)
  ```

  <a id="worked-capi_bbd7383ce32b8f69"></a>
  **Пример на LMX · `glm_ivec2_dot`**

  Проверим, перпендикулярны ли два ненулевых вектора сетки с координатами (2, 1) и (−1, 2).

  ```lm2
  int:
      product := math.linear\cglm\ivec2_dot(first second), perpendicular := product = 0
  ```

  Скалярное произведение равно −2 + 2 = 0. Направления образуют прямой угол.

  **Реализация в заголовке:** [ivec2.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-128) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192)

  Источник: [ivec2.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-118) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192) · [ivec2.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-128) · [LMX adapter: math.lm2:10192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bbd7383ce32b8f69).

  <a id="reading-method-capi_bbd7383ce32b8f69"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14172)

  проверьте, равен ли вектор значению

  **Форма вызова [`glm_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14172):**

  ```lm2
  math.linear\cglm\ivec2_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-580) · [LMX adapter: math.lm2:14164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14164)

  Источник: [ivec2.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-572) · [LMX adapter: math.lm2:14164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14164) · [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-580) · [LMX adapter: math.lm2:14164](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14164)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c204324e3cc14bcf).

  <a id="reading-method-capi_c204324e3cc14bcf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10170)

  проверить, равен ли вектор другому

  **Форма вызова [`glm_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10170):**

  ```lm2
  math.linear\cglm\ivec2_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-592) · [LMX adapter: math.lm2:10163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10163)

  Источник: [ivec2.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-584) · [LMX adapter: math.lm2:10163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10163) · [ivec2.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-592) · [LMX adapter: math.lm2:10163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cbfcd71271582377).

  <a id="reading-method-capi_cbfcd71271582377"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14200)

  заполнить вектор указанным значением

  **Форма вызова [`glm_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L14200):**

  ```lm2
  math.linear\cglm\ivec2_fill(input_v input_val)
  ```

  **Реализация в заголовке:** [ivec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-568) · [LMX adapter: math.lm2:14187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14187)

  Источник: [ivec2.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-560) · [LMX adapter: math.lm2:14187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14187) · [ivec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-568) · [LMX adapter: math.lm2:14187](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1256b484423f7f99).

  <a id="reading-method-capi_1256b484423f7f99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10047)

  добавить максимум вектора [a] и вектора [b] к вектору [dest]

  **Форма вызова [`glm_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10047):**

  ```lm2
  math.linear\cglm\ivec2_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-381) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-370) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-381) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6066dae70e6b4b93).

  <a id="reading-method-capi_6066dae70e6b4b93"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10055)

  вычесть максимум вектора [a] и вектора [b] из вектора [dest]

  **Форма вызова [`glm_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10055):**

  ```lm2
  math.linear\cglm\ivec2_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-509) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-498) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-509) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f5c1809f98e3fa4).

  <a id="reading-method-capi_1f5c1809f98e3fa4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10063)

  установите каждый member dest на большее из векторов a и b

  **Форма вызова [`glm_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10063):**

  ```lm2
  math.linear\cglm\ivec2_maxv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-606) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-597) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-606) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c2c73d28ae29fac).

  <a id="reading-method-capi_4c2c73d28ae29fac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10071)

  добавить минимум вектора [a] и вектора [b] к вектору [dest]

  **Форма вызова [`glm_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10071):**

  ```lm2
  math.linear\cglm\ivec2_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-397) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-386) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-397) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_41eaeff61065f25f).

  <a id="reading-method-capi_41eaeff61065f25f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10079)

  вычесть минимум вектора [a] и вектора [b] из вектора [dest]

  **Форма вызова [`glm_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10079):**

  ```lm2
  math.linear\cglm\ivec2_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-525) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-514) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-525) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d28f5bb319fa2d6e).

  <a id="reading-method-capi_d28f5bb319fa2d6e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10087)

  установите каждый member dest на меньший из векторов a и b

  **Форма вызова [`glm_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10087):**

  ```lm2
  math.linear\cglm\ivec2_minv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-620) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-611) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-620) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_11a99095528e59ab).

  <a id="reading-method-capi_11a99095528e59ab"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10095)

  вектор mod с другим покомпонентным модулем: d = a % b

  **Форма вызова [`glm_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10095):**

  ```lm2
  math.linear\cglm\ivec2_mod(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-269) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-260) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-269) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1fa03c15516340f3).

  <a id="reading-method-capi_1fa03c15516340f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10103)

  умножить вектор [a] на вектор [b] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10103):**

  ```lm2
  math.linear\cglm\ivec2_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-213) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-204) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-213) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9adc18c63aaed0a0).

  <a id="reading-method-capi_9adc18c63aaed0a0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10111)

  умножьте вектор [a] на вектор [b] и добавьте результат в [dest]

  **Форма вызова [`glm_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10111):**

  ```lm2
  math.linear\cglm\ivec2_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-349) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-338) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-349) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ad72fadc9cfe2df).

  <a id="reading-method-capi_6ad72fadc9cfe2df"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14292)

  умножьте вектор [a] на скаляр [s] и добавьте результат в [dest]

  **Форма вызова [`glm_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14292):**

  ```lm2
  math.linear\cglm\ivec2_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-365) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  Источник: [ivec2.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-354) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-365) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3bb266e3ba71c902).

  <a id="reading-method-capi_3bb266e3ba71c902"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10119)

  умножьте вектор [a] и вектор [b] и вычтите результат из [dest]

  **Форма вызова [`glm_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10119):**

  ```lm2
  math.linear\cglm\ivec2_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-477) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:466](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-466) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-477) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_923b897375134df5).

  <a id="reading-method-capi_923b897375134df5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14300)

  умножьте вектор [a] на скаляр [s] и вычтите результат из [dest]

  **Форма вызова [`glm_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14300):**

  ```lm2
  math.linear\cglm\ivec2_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-493) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  Источник: [ivec2.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-482) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.h:493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-493) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35a10e0c239c45fb).

  <a id="reading-method-capi_35a10e0c239c45fb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10279)

  установить все member [v] в одно

  **Форма вызова [`glm_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L10279):**

  ```lm2
  math.linear\cglm\ivec2_one(input_v)
  ```

  **Реализация в заголовке:** [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-114) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10264)

  Источник: [ivec2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-107) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10264) · [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-114) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10264)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_326ff72bd56f6008).

  <a id="reading-method-capi_326ff72bd56f6008"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14159)

  **Форма вызова [`glm_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14159):**

  ```lm2
  math.linear\cglm\ivec2_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-349) · [LMX adapter: math.lm2:14153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14153)

  Источник: [io.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-349) · [LMX adapter: math.lm2:14153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14153) · [io.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-349) · [LMX adapter: math.lm2:14153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3651fe38bc869034).

  <a id="reading-method-capi_3651fe38bc869034"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14373)

  умножить вектор [a] на скаляр s и сохранить результат в [dest]

  **Форма вызова [`glm_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14373):**

  ```lm2
  math.linear\cglm\ivec2_scale(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-227) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320)

  Источник: [ivec2.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-218) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320) · [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-227) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2372f2257055a54d).

  <a id="reading-method-capi_2372f2257055a54d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10127)

  вычесть вектор [b] из вектора [a] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10127):**

  ```lm2
  math.linear\cglm\ivec2_sub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-185) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-176) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-185) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31f3cb8016c420b8).

  <a id="reading-method-capi_31f3cb8016c420b8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10135)

  вычесть вектор [a] из вектора [b] и добавить результат в [dest]

  **Форма вызова [`glm_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10135):**

  ```lm2
  math.linear\cglm\ivec2_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-317) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-306) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-317) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7ae2ae386191809).

  <a id="reading-method-capi_b7ae2ae386191809"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14308)

  вычесть скаляр [s] из вектора [a] и добавить результат в [dest]

  **Форма вызова [`glm_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14308):**

  ```lm2
  math.linear\cglm\ivec2_subadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-333) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  Источник: [ivec2.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-322) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-333) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_097a0a523bfe7c58).

  <a id="reading-method-capi_097a0a523bfe7c58"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14381)

  вычесть скаляр s из вектора [v] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14381):**

  ```lm2
  math.linear\cglm\ivec2_subs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-199) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320)

  Источник: [ivec2.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-190) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320) · [ivec2.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-199) · [LMX adapter: math.lm2:14320](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14320)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eee87348465f8b1b).

  <a id="reading-method-capi_eee87348465f8b1b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10143)

  вычесть вектор [a] из вектора [b] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10143):**

  ```lm2
  math.linear\cglm\ivec2_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-413) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  Источник: [ivec2.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-402) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889) · [ivec2.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-413) · [LMX adapter: math.lm2:9889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9889)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18e2112b4c12470c).

  <a id="reading-method-capi_18e2112b4c12470c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14316)

  вычесть скаляр [s] из вектора [a] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14316):**

  ```lm2
  math.linear\cglm\ivec2_subsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-429) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  Источник: [ivec2.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-418) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225) · [ivec2.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-429) · [LMX adapter: math.lm2:14225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2068944cfe82280b).

  <a id="reading-method-capi_2068944cfe82280b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10285)

  установить все member [v] в ноль

  **Форма вызова [`glm_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L10285):**

  ```lm2
  math.linear\cglm\ivec2_zero(input_v)
  ```

  **Реализация в заголовке:** [ivec2.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-103) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10264)

  Источник: [ivec2.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-96) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10264) · [ivec2.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec2.h&lang=ru#line-103) · [LMX adapter: math.lm2:10264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10264)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_32d9ca6681b1d81f).

  <a id="reading-method-capi_32d9ca6681b1d81f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math.linear\ivec3`](../../docs/core_catalog/bindings/math.lm2#L15175)

  инициализировать ivec3 с помощью ivec4

  **Форма вызова [`glm_ivec3`](../../docs/core_catalog/bindings/math.lm2#L15175):**

  ```lm2
  math.linear\cglm\ivec3(input_v4 input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-79) · [LMX adapter: math.lm2:15162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15162)

  Источник: [ivec3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-71) · [LMX adapter: math.lm2:15162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15162) · [ivec3.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-79) · [LMX adapter: math.lm2:15162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ea4629b008bbd46).

  <a id="reading-method-capi_0ea4629b008bbd46"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10843)

  абсолютное значение v

  **Форма вызова [`glm_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L10843):**

  ```lm2
  math.linear\cglm\ivec3_abs(input_v input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-707) · [LMX adapter: math.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10831)

  Источник: [ivec3.h:699](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-699) · [LMX adapter: math.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10831) · [ivec3.h:707](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-707) · [LMX adapter: math.lm2:10831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10831)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e76fdd31feb5a723).

  <a id="reading-method-capi_e76fdd31feb5a723"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10612)

  добавить вектор [a] к вектору [b] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10612):**

  ```lm2
  math.linear\cglm\ivec3_add(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-175) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:166](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-166) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-175) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6333e127491c9d2b).

  <a id="reading-method-capi_6333e127491c9d2b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10620)

  добавить вектор [a] с вектором [b] и добавить результат в вектор [dest]

  **Форма вызова [`glm_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10620):**

  ```lm2
  math.linear\cglm\ivec3_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-314) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-303) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-314) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b1971be0e2c05c7).

  <a id="reading-method-capi_6b1971be0e2c05c7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14675)

  добавить скаляр [s] к вектору [a] и добавить результат к вектору [dest]

  **Форма вызова [`glm_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14675):**

  ```lm2
  math.linear\cglm\ivec3_addadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-331) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  Источник: [ivec3.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-320) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-331) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eba3cd3391e0eb6e).

  <a id="reading-method-capi_eba3cd3391e0eb6e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14756)

  добавить скаляр к вектору [v] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14756):**

  ```lm2
  math.linear\cglm\ivec3_adds(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-190) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719)

  Источник: [ivec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-181) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719) · [ivec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-190) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7171d61dd77e5fbb).

  <a id="reading-method-capi_7171d61dd77e5fbb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10628)

  добавить вектор [a] к вектору [b] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10628):**

  ```lm2
  math.linear\cglm\ivec3_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-484) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:473](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-473) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-484) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7060b285e2a81845).

  <a id="reading-method-capi_7060b285e2a81845"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14683)

  добавить скаляр [s] к вектору [a] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14683):**

  ```lm2
  math.linear\cglm\ivec3_addsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-501) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  Источник: [ivec3.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-490) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-501) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20d94f16b57064a2).

  <a id="reading-method-capi_20d94f16b57064a2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14619)

  зажмите каждый member [v] между minVal и maxVal (включительно)

  **Форма вызова [`glm_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14619):**

  ```lm2
  math.linear\cglm\ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec3.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-682) · [LMX adapter: math.lm2:14604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14604)

  Источник: [ivec3.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-673) · [LMX adapter: math.lm2:14604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14604) · [ivec3.h:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-682) · [LMX adapter: math.lm2:14604](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14604)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_716f2f9136df255e).

  <a id="reading-method-capi_716f2f9136df255e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10756)

  скопировать все member [a] в [dest]

  **Форма вызова [`glm_ivec3_copy`](../../docs/core_catalog/bindings/math.lm2#L10756):**

  ```lm2
  math.linear\cglm\ivec3_copy(input_a input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-93) · [LMX adapter: math.lm2:10744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10744)

  Источник: [ivec3.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-85) · [LMX adapter: math.lm2:10744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10744) · [ivec3.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-93) · [LMX adapter: math.lm2:10744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10744)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b31a6244c3d16522).

  <a id="reading-method-capi_b31a6244c3d16522"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10785)

  расстояние между двумя векторами

  **Результат:** расстояние возврата

  **Форма вызова [`glm_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L10785):**

  ```lm2
  math.linear\cglm\ivec3_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-601) · [LMX adapter: math.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10771)

  Источник: [ivec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-592) · [LMX adapter: math.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10771) · [ivec3.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-601) · [LMX adapter: math.lm2:10771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10771)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7eb37bb20dba91d6).

  <a id="reading-method-capi_7eb37bb20dba91d6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10809)

  квадрат расстояния между двумя векторами

  **Результат:** возвращает квадрат расстояния (расстояние * расстояние)

  **Форма вызова [`glm_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L10809):**

  ```lm2
  math.linear\cglm\ivec3_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-584) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10789)

  Источник: [ivec3.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-575) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10789) · [ivec3.h:584](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-584) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10789)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bac5aaa0065f568f).

  <a id="reading-method-capi_bac5aaa0065f568f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10636)

  вектор div с другим покомпонентным делением: d = a/b

  **Форма вызова [`glm_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L10636):**

  ```lm2
  math.linear\cglm\ivec3_div(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-265) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-256) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-265) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f73f04d06ab6ecd4).

  <a id="reading-method-capi_f73f04d06ab6ecd4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14764)

  вектор div со скаляром: d = v/s

  **Форма вызова [`glm_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14764):**

  ```lm2
  math.linear\cglm\ivec3_divs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-280) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719)

  Источник: [ivec3.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-271) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719) · [ivec3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-280) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c529f2855e42b39f).

  <a id="reading-method-capi_c529f2855e42b39f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10817)

  ivec3 скалярное произведение

  **Результат:** скалярное произведение

  **Форма вызова [`glm_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L10817):**

  ```lm2
  math.linear\cglm\ivec3_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-131) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10789)

  Источник: [ivec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-121) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10789) · [ivec3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-131) · [LMX adapter: math.lm2:10789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10789)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aee21e673a1bc4b).

  <a id="reading-method-capi_9aee21e673a1bc4b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14571)

  проверьте, равен ли вектор значению

  **Форма вызова [`glm_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14571):**

  ```lm2
  math.linear\cglm\ivec3_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [ivec3.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-625) · [LMX adapter: math.lm2:14563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14563)

  Источник: [ivec3.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-617) · [LMX adapter: math.lm2:14563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14563) · [ivec3.h:625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-625) · [LMX adapter: math.lm2:14563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14563)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d40785b278c850fe).

  <a id="reading-method-capi_d40785b278c850fe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10767)

  проверить, равен ли вектор другому

  **Форма вызова [`glm_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L10767):**

  ```lm2
  math.linear\cglm\ivec3_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-637) · [LMX adapter: math.lm2:10760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10760)

  Источник: [ivec3.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-629) · [LMX adapter: math.lm2:10760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10760) · [ivec3.h:637](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-637) · [LMX adapter: math.lm2:10760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10760)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c502d34ce941ebe).

  <a id="reading-method-capi_5c502d34ce941ebe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14599)

  заполнить вектор указанным значением

  **Форма вызова [`glm_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L14599):**

  ```lm2
  math.linear\cglm\ivec3_fill(input_v input_val)
  ```

  **Реализация в заголовке:** [ivec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-613) · [LMX adapter: math.lm2:14586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14586)

  Источник: [ivec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-605) · [LMX adapter: math.lm2:14586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14586) · [ivec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-613) · [LMX adapter: math.lm2:14586](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14586)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9eb187898786cb59).

  <a id="reading-method-capi_9eb187898786cb59"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10644)

  добавить максимум вектора [a] и вектора [b] к вектору [dest]

  **Форма вызова [`glm_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10644):**

  ```lm2
  math.linear\cglm\ivec3_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-416) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-405) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-416) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_860eb00e06469abf).

  <a id="reading-method-capi_860eb00e06469abf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10652)

  вычесть максимум вектора [a] и вектора [b] из вектора [dest]

  **Форма вызова [`glm_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10652):**

  ```lm2
  math.linear\cglm\ivec3_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-552) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-541) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:552](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-552) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d211c917c0edf1a6).

  <a id="reading-method-capi_d211c917c0edf1a6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10660)

  установите каждый member dest на большее из векторов a и b

  **Форма вызова [`glm_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L10660):**

  ```lm2
  math.linear\cglm\ivec3_maxv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-652) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-643) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-652) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f246f51f20e7d322).

  <a id="reading-method-capi_f246f51f20e7d322"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10668)

  добавить минимум вектора [a] и вектора [b] к вектору [dest]

  **Форма вызова [`glm_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10668):**

  ```lm2
  math.linear\cglm\ivec3_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-433) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-422) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:433](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-433) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_332ed961106cfbf3).

  <a id="reading-method-capi_332ed961106cfbf3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10676)

  вычесть минимум вектора [a] и вектора [b] из вектора [dest]

  **Форма вызова [`glm_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10676):**

  ```lm2
  math.linear\cglm\ivec3_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-569) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:558](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-558) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-569) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cb1115ae831ccd3).

  <a id="reading-method-capi_7cb1115ae831ccd3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10684)

  установите каждый member dest на меньший из векторов a и b

  **Форма вызова [`glm_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L10684):**

  ```lm2
  math.linear\cglm\ivec3_minv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-667) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-658) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-667) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f0a081dd80f6fa85).

  <a id="reading-method-capi_f0a081dd80f6fa85"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10692)

  Поэлементная операция по модулю над векторами ivec3: dest = a % b

  **Форма вызова [`glm_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L10692):**

  ```lm2
  math.linear\cglm\ivec3_mod(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Выполняет поэлементное выражение по модулю для каждого компонента векторов `a` и `b`.

  </details>

  **Реализация в заголовке:** [ivec3.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-297) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-286) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-297) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00c347d3c173b10d).

  <a id="reading-method-capi_00c347d3c173b10d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10700)

  умножить вектор [a] на вектор [b] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L10700):**

  ```lm2
  math.linear\cglm\ivec3_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-235) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-226) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-235) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d20cff28cc384a9f).

  <a id="reading-method-capi_d20cff28cc384a9f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10708)

  умножьте вектор [a] на вектор [b] и добавьте результат в [dest]

  **Форма вызова [`glm_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10708):**

  ```lm2
  math.linear\cglm\ivec3_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-382) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-371) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-382) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fbef0625e02af51b).

  <a id="reading-method-capi_fbef0625e02af51b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14691)

  умножьте вектор [a] на скаляр [s] и добавьте результат в [dest]

  **Форма вызова [`glm_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14691):**

  ```lm2
  math.linear\cglm\ivec3_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-399) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  Источник: [ivec3.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-388) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-399) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6aa7c2d128f861e0).

  <a id="reading-method-capi_6aa7c2d128f861e0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10716)

  умножьте вектор [a] и вектор [b] и вычтите результат из [dest]

  **Форма вызова [`glm_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10716):**

  ```lm2
  math.linear\cglm\ivec3_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-518) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-507) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-518) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66075354957bb1b3).

  <a id="reading-method-capi_66075354957bb1b3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14699)

  умножьте вектор [a] на скаляр [s] и вычтите результат из [dest]

  **Форма вызова [`glm_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14699):**

  ```lm2
  math.linear\cglm\ivec3_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-535) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  Источник: [ivec3.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-524) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.h:535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-535) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7eee04e2fcd7ba14).

  <a id="reading-method-capi_7eee04e2fcd7ba14"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10864)

  евклидова норма (величина), также называемая нормой L2, это даст величину вектора в евклидовом пространстве.

  **Результат:** норма

  **Форма вызова [`glm_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L10864):**

  ```lm2
  math.linear\cglm\ivec3_norm(input_v)
  ```

  <a id="worked-capi_7b8a3b71460854ec"></a>
  **Пример на LMX · `glm_ivec3_norm`**

  Сверим ответ `ivec3_norm` с контрольным значением `expected` того же типа.

  ```lm2
  int:
      observed := math.linear\cglm\ivec3_norm(v), matches := observed = expected
  ```

  Метод вызывается один раз. При несовпадении для разбора доступны и ожидаемое значение, и полученное.

  **Реализация в заголовке:** [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-162) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10847)

  Источник: [ivec3.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-152) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10847) · [ivec3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-162) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10847)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b8a3b71460854ec).

  <a id="reading-method-capi_7b8a3b71460854ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10871)

  норма * норма (величина) vec

  **Результат:** норма * норма

  **Форма вызова [`glm_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L10871):**

  ```lm2
  math.linear\cglm\ivec3_norm2(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  мы можем использовать эту function вместо вызова норма * норма, потому что она вызовет function sqrtf дважды, но с помощью этой function мы можем избежать вызова function, возможно, это не хорошее имя для этой function

  </details>

  **Реализация в заголовке:** [ivec3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-148) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10847)

  Источник: [ivec3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-135) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10847) · [ivec3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-148) · [LMX adapter: math.lm2:10847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10847)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f745c705d963c51f).

  <a id="reading-method-capi_f745c705d963c51f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10890)

  установить все member [v] в одно

  **Форма вызова [`glm_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L10890):**

  ```lm2
  math.linear\cglm\ivec3_one(input_v)
  ```

  **Реализация в заголовке:** [ivec3.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-117) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10875)

  Источник: [ivec3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-110) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10875) · [ivec3.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-117) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10875)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8fe8a99a78a9d81b).

  <a id="reading-method-capi_8fe8a99a78a9d81b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L14558)

  **Форма вызова [`glm_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L14558):**

  ```lm2
  math.linear\cglm\ivec3_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-309) · [LMX adapter: math.lm2:14552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14552)

  Источник: [io.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-309) · [LMX adapter: math.lm2:14552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14552) · [io.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-309) · [LMX adapter: math.lm2:14552](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14552)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec03bd9128410dbc).

  <a id="reading-method-capi_ec03bd9128410dbc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14772)

  умножить вектор [a] на скаляр s и сохранить результат в [dest]

  **Форма вызова [`glm_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14772):**

  ```lm2
  math.linear\cglm\ivec3_scale(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-250) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719)

  Источник: [ivec3.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-241) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719) · [ivec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-250) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fca18ee1ab7b7ae5).

  <a id="reading-method-capi_fca18ee1ab7b7ae5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10724)

  вычесть вектор [b] из вектора [a] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L10724):**

  ```lm2
  math.linear\cglm\ivec3_sub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-205) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-196) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-205) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7f00bd5431d8a9e).

  <a id="reading-method-capi_b7f00bd5431d8a9e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10732)

  вычесть вектор [a] из вектора [b] и добавить результат в [dest]

  **Форма вызова [`glm_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10732):**

  ```lm2
  math.linear\cglm\ivec3_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-348) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-337) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-348) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_106465eb7602c8fd).

  <a id="reading-method-capi_106465eb7602c8fd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14707)

  вычесть скаляр [s] из вектора [a] и добавить результат в [dest]

  **Форма вызова [`glm_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14707):**

  ```lm2
  math.linear\cglm\ivec3_subadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-365) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  Источник: [ivec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-354) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.h:365](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-365) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4185b1021f83f22d).

  <a id="reading-method-capi_4185b1021f83f22d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14780)

  вычесть скаляр s из вектора [v] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14780):**

  ```lm2
  math.linear\cglm\ivec3_subs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-220) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719)

  Источник: [ivec3.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-211) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719) · [ivec3.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-220) · [LMX adapter: math.lm2:14719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14719)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb9c94bc047110a2).

  <a id="reading-method-capi_bb9c94bc047110a2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10740)

  вычесть вектор [a] из вектора [b] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10740):**

  ```lm2
  math.linear\cglm\ivec3_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-450) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  Источник: [ivec3.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-439) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486) · [ivec3.h:450](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-450) · [LMX adapter: math.lm2:10486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_08e5ba41cfac1180).

  <a id="reading-method-capi_08e5ba41cfac1180"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14715)

  вычесть скаляр [s] из вектора [a] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14715):**

  ```lm2
  math.linear\cglm\ivec3_subsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec3.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-467) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  Источник: [ivec3.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-456) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624) · [ivec3.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-467) · [LMX adapter: math.lm2:14624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eac7c2f622ab7845).

  <a id="reading-method-capi_eac7c2f622ab7845"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10896)

  установить все member [v] в ноль

  **Форма вызова [`glm_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L10896):**

  ```lm2
  math.linear\cglm\ivec3_zero(input_v)
  ```

  **Реализация в заголовке:** [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-106) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10875)

  Источник: [ivec3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-99) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10875) · [ivec3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec3.h&lang=ru#line-106) · [LMX adapter: math.lm2:10875](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10875)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4d3428cc4044c8d).

  <a id="reading-method-capi_a4d3428cc4044c8d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math.linear\ivec4`](../../docs/core_catalog/bindings/math.lm2#L14801)

  инициализировать ivec4 с помощью ivec3

  **Форма вызова [`glm_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14801):**

  ```lm2
  math.linear\cglm\ivec4(input_v3 input_last input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-71) · [LMX adapter: math.lm2:14785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14785)

  Источник: [ivec4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-62) · [LMX adapter: math.lm2:14785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14785) · [ivec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-71) · [LMX adapter: math.lm2:14785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14785)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acea7d827a5919b5).

  <a id="reading-method-capi_acea7d827a5919b5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11396)

  абсолютное значение v

  **Форма вызова [`glm_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11396):**

  ```lm2
  math.linear\cglm\ivec4_abs(input_v input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-601) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384)

  Источник: [ivec4.h:593](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-593) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384) · [ivec4.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-601) · [LMX adapter: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1843fa4e4c99c36c).

  <a id="reading-method-capi_1843fa4e4c99c36c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11216)

  добавить вектор [a] к вектору [b] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11216):**

  ```lm2
  math.linear\cglm\ivec4_add(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-124) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-115) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-124) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e61a104db4653919).

  <a id="reading-method-capi_e61a104db4653919"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11224)

  добавить вектор [a] с вектором [b] и добавить результат в вектор [dest]

  **Форма вызова [`glm_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11224):**

  ```lm2
  math.linear\cglm\ivec4_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-222) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-211) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-222) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_204d733b80ed920b).

  <a id="reading-method-capi_204d733b80ed920b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15067)

  добавить скаляр [s] к вектору [a] и добавить результат к вектору [dest]

  **Форма вызова [`glm_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15067):**

  ```lm2
  math.linear\cglm\ivec4_addadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-240) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  Источник: [ivec4.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-229) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-240) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f54b61fb1f3cc85c).

  <a id="reading-method-capi_f54b61fb1f3cc85c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15141)

  добавить скаляр к вектору [v] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15141):**

  ```lm2
  math.linear\cglm\ivec4_adds(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-140) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111)

  Источник: [ivec4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-131) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111) · [ivec4.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-140) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a6fd84797a4533f).

  <a id="reading-method-capi_7a6fd84797a4533f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11232)

  добавить вектор [a] к вектору [b] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11232):**

  ```lm2
  math.linear\cglm\ivec4_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-402) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:391](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-391) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:402](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-402) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8133f8d9db25652).

  <a id="reading-method-capi_a8133f8d9db25652"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15075)

  добавить скаляр [s] к вектору [a] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15075):**

  ```lm2
  math.linear\cglm\ivec4_addsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-420) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  Источник: [ivec4.h:409](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-409) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-420) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00c35b36a9b49c3c).

  <a id="reading-method-capi_00c35b36a9b49c3c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15011)

  зажмите каждый member [v] между minVal и maxVal (включительно)

  **Форма вызова [`glm_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15011):**

  ```lm2
  math.linear\cglm\ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec4.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-571) · [LMX adapter: math.lm2:14996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14996)

  Источник: [ivec4.h:562](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-562) · [LMX adapter: math.lm2:14996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14996) · [ivec4.h:571](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-571) · [LMX adapter: math.lm2:14996](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14996)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ebc145abeb5fe912).

  <a id="reading-method-capi_ebc145abeb5fe912"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11344)

  скопировать все member [a] в [dest]

  **Форма вызова [`glm_ivec4_copy`](../../docs/core_catalog/bindings/math.lm2#L11344):**

  ```lm2
  math.linear\cglm\ivec4_copy(input_a input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-86) · [LMX adapter: math.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11332)

  Источник: [ivec4.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-78) · [LMX adapter: math.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11332) · [ivec4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-86) · [LMX adapter: math.lm2:11332](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11332)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7eaea3117288b2f5).

  <a id="reading-method-capi_7eaea3117288b2f5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11362)

  расстояние между двумя векторами

  **Результат:** расстояние возврата

  **Форма вызова [`glm_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11362):**

  ```lm2
  math.linear\cglm\ivec4_distance(input_a input_b)
  ```

  <a id="worked-capi_f9eb8dcdc35706b4"></a>
  **Пример на LMX · `glm_ivec4_distance`**

  Измерим отклонение результата `ivec4_distance` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\ivec4_distance(a b)
      difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [ivec4.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-526) · [LMX adapter: math.lm2:11348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11348)

  Источник: [ivec4.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-517) · [LMX adapter: math.lm2:11348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11348) · [ivec4.h:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-526) · [LMX adapter: math.lm2:11348](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11348)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f9eb8dcdc35706b4).

  <a id="reading-method-capi_f9eb8dcdc35706b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11380)

  квадрат расстояния между двумя векторами

  **Результат:** возвращает квадрат расстояния (расстояние * расстояние)

  **Форма вызова [`glm_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11380):**

  ```lm2
  math.linear\cglm\ivec4_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-508) · [LMX adapter: math.lm2:11366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11366)

  Источник: [ivec4.h:499](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-499) · [LMX adapter: math.lm2:11366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11366) · [ivec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-508) · [LMX adapter: math.lm2:11366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1aa4ddfee64e75d).

  <a id="reading-method-capi_c1aa4ddfee64e75d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11240)

  добавить максимум вектора [a] и вектора [b] к вектору [dest]

  **Форма вызова [`glm_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11240):**

  ```lm2
  math.linear\cglm\ivec4_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-330) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-319) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-330) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8a561c1e0ba023a).

  <a id="reading-method-capi_a8a561c1e0ba023a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11248)

  вычесть максимум вектора [a] и вектора [b] из вектора [dest]

  **Форма вызова [`glm_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11248):**

  ```lm2
  math.linear\cglm\ivec4_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-474) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-463) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-474) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26b1855cece213b5).

  <a id="reading-method-capi_26b1855cece213b5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11256)

  установите каждый member dest на большее из векторов a и b

  **Форма вызова [`glm_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11256):**

  ```lm2
  math.linear\cglm\ivec4_maxv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-539) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:530](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-530) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-539) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f180399108fcb79).

  <a id="reading-method-capi_9f180399108fcb79"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11264)

  добавить минимум вектора [a] и вектора [b] к вектору [dest]

  **Форма вызова [`glm_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11264):**

  ```lm2
  math.linear\cglm\ivec4_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-348) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-337) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-348) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb36bdee07c4d64d).

  <a id="reading-method-capi_fb36bdee07c4d64d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11272)

  вычесть минимум вектора [a] и вектора [b] из вектора [dest]

  **Форма вызова [`glm_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11272):**

  ```lm2
  math.linear\cglm\ivec4_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-492) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-481) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-492) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04bd76197bea806a).

  <a id="reading-method-capi_04bd76197bea806a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11280)

  установите каждый member dest на меньший из векторов a и b

  **Форма вызова [`glm_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11280):**

  ```lm2
  math.linear\cglm\ivec4_minv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-555) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-546) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-555) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ef1835e47bef66ff).

  <a id="reading-method-capi_ef1835e47bef66ff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11288)

  умножить вектор [a] на вектор [b] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11288):**

  ```lm2
  math.linear\cglm\ivec4_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-188) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-179) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-188) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_162d608a37e454f5).

  <a id="reading-method-capi_162d608a37e454f5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11296)

  умножьте вектор [a] на вектор [b] и добавьте результат в [dest]

  **Форма вызова [`glm_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11296):**

  ```lm2
  math.linear\cglm\ivec4_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-283) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8ebc65d21e1f5fd).

  <a id="reading-method-capi_c8ebc65d21e1f5fd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15083)

  умножьте вектор [a] на скаляр [s] и добавьте результат в [dest]

  **Форма вызова [`glm_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15083):**

  ```lm2
  math.linear\cglm\ivec4_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-312) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  Источник: [ivec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-301) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-312) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5d61f0b0a391dfe).

  <a id="reading-method-capi_d5d61f0b0a391dfe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11304)

  умножьте вектор [a] и вектор [b] и вычтите результат из [dest]

  **Форма вызова [`glm_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11304):**

  ```lm2
  math.linear\cglm\ivec4_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-438) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-427) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-438) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8e0688d1ee8dfa1).

  <a id="reading-method-capi_c8e0688d1ee8dfa1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15091)

  умножьте вектор [a] на скаляр [s] и вычтите результат из [dest]

  **Форма вызова [`glm_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15091):**

  ```lm2
  math.linear\cglm\ivec4_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-456) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  Источник: [ivec4.h:445](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-445) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.h:456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-456) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f5155b973083b486).

  <a id="reading-method-capi_f5155b973083b486"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11415)

  установить все member [v] в одно

  **Форма вызова [`glm_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L11415):**

  ```lm2
  math.linear\cglm\ivec4_one(input_v)
  ```

  **Реализация в заголовке:** [ivec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-111) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11400)

  Источник: [ivec4.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-104) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11400) · [ivec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-111) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11400)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_466cd8b3ee34ba2e).

  <a id="reading-method-capi_466cd8b3ee34ba2e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L14991)

  **Форма вызова [`glm_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L14991):**

  ```lm2
  math.linear\cglm\ivec4_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-269) · [LMX adapter: math.lm2:14985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14985)

  Источник: [io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-269) · [LMX adapter: math.lm2:14985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14985) · [io.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-269) · [LMX adapter: math.lm2:14985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14985)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a96c8a9760d93d8).

  <a id="reading-method-capi_4a96c8a9760d93d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15149)

  умножить вектор [a] на скаляр s и сохранить результат в [dest]

  **Форма вызова [`glm_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15149):**

  ```lm2
  math.linear\cglm\ivec4_scale(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-204) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111)

  Источник: [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-195) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111) · [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-204) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95befbe790832486).

  <a id="reading-method-capi_95befbe790832486"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11312)

  вычесть вектор [b] из вектора [a] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11312):**

  ```lm2
  math.linear\cglm\ivec4_sub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-156) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-147) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-156) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_785299f87000ce49).

  <a id="reading-method-capi_785299f87000ce49"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11320)

  вычесть вектор [a] из вектора [b] и добавить результат в [dest]

  **Форма вызова [`glm_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11320):**

  ```lm2
  math.linear\cglm\ivec4_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-258) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-247) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-258) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3f5e88a88975a92b).

  <a id="reading-method-capi_3f5e88a88975a92b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15099)

  вычесть скаляр [s] из вектора [a] и добавить результат в [dest]

  **Форма вызова [`glm_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15099):**

  ```lm2
  math.linear\cglm\ivec4_subadds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-276) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  Источник: [ivec4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-265) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-276) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a78eb4016c1ed281).

  <a id="reading-method-capi_a78eb4016c1ed281"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15157)

  вычесть скаляр s из вектора [v] и сохранить результат в [dest]

  **Форма вызова [`glm_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15157):**

  ```lm2
  math.linear\cglm\ivec4_subs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-172) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111)

  Источник: [ivec4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-163) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111) · [ivec4.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-172) · [LMX adapter: math.lm2:15111](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15111)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac4ac7194066c5c6).

  <a id="reading-method-capi_ac4ac7194066c5c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11328)

  вычесть вектор [a] из вектора [b] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11328):**

  ```lm2
  math.linear\cglm\ivec4_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-366) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  Источник: [ivec4.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-355) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104) · [ivec4.h:366](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-366) · [LMX adapter: math.lm2:11104](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11104)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5b37a2cceaa4fd3).

  <a id="reading-method-capi_e5b37a2cceaa4fd3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15107)

  вычесть скаляр [s] из вектора [a] и вычесть результат из [dest]

  **Форма вызова [`glm_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15107):**

  ```lm2
  math.linear\cglm\ivec4_subsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [ivec4.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-384) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  Источник: [ivec4.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-373) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016) · [ivec4.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-384) · [LMX adapter: math.lm2:15016](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15016)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4f81d0fea0116127).

  <a id="reading-method-capi_4f81d0fea0116127"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11421)

  установить все member [v] в ноль

  **Форма вызова [`glm_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L11421):**

  ```lm2
  math.linear\cglm\ivec4_zero(input_v)
  ```

  **Реализация в заголовке:** [ivec4.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-100) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11400)

  Источник: [ivec4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-93) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11400) · [ivec4.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fivec4.h&lang=ru#line-100) · [LMX adapter: math.lm2:11400](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11400)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c297658d3c2f921).

  <a id="reading-method-capi_4c297658d3c2f921"></a>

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

- [`math.linear\perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24666)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glm_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L24666):**

  ```lm2
  math.linear\cglm\perlin_vec2(input_point)
  ```

  **Реализация в заголовке:** [noise.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-635) · [LMX adapter: math.lm2:24654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24654)

  Источник: [noise.h:627](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-627) · [LMX adapter: math.lm2:24654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24654) · [noise.h:635](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-635) · [LMX adapter: math.lm2:24654](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24654)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ff83dca358632db).

  <a id="reading-method-capi_7ff83dca358632db"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2`](../../docs/core_catalog/bindings/math.lm2#L13933)

  инициализировать vec2, используя другой вектор

  **Форма вызова [`glm_vec2`](../../docs/core_catalog/bindings/math.lm2#L13933):**

  ```lm2
  math.linear\cglm\vec2(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-86) · [LMX adapter: math.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13920)

  Источник: [vec2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-78) · [LMX adapter: math.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13920) · [vec2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-86) · [LMX adapter: math.lm2:13920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13920)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b0d827d90cb424d).

  <a id="reading-method-capi_2b0d827d90cb424d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24706)

  абсолютное значение v

  **Форма вызова [`glm_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L24706):**

  ```lm2
  math.linear\cglm\vec2_abs(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  Источник: [vec2-ext.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-195) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ea4abd893f7b841).

  <a id="reading-method-capi_4ea4abd893f7b841"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24355)

  добавить вектор в вектор b, сохранить результат в dest

  **Форма вызова [`glm_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L24355):**

  ```lm2
  math.linear\cglm\vec2_add(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-196) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-187) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-196) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_796cab86fbac86c2).

  <a id="reading-method-capi_796cab86fbac86c2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24363)

  добавить два вектора и добавить результат к сумме

  **Форма вызова [`glm_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24363):**

  ```lm2
  math.linear\cglm\vec2_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-331) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-320) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-331) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21e3e73f734f7c1f).

  <a id="reading-method-capi_21e3e73f734f7c1f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19628)

  добавить скаляр к вектору v, сохранить результат в dest (d = v + s)

  **Форма вызова [`glm_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19628):**

  ```lm2
  math.linear\cglm\vec2_adds(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-210) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  Источник: [vec2.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-201) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-210) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1fff91b822e3e2ba).

  <a id="reading-method-capi_1fff91b822e3e2ba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24371)

  добавить два вектора и дополнительный результат в dest

  **Форма вызова [`glm_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24371):**

  ```lm2
  math.linear\cglm\vec2_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-443) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-432) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:443](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-443) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_685945d35b2db017).

  <a id="reading-method-capi_685945d35b2db017"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24379)

  найти центральную точку двух векторов

  **Форма вызова [`glm_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L24379):**

  ```lm2
  math.linear\cglm\vec2_center(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-612) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-603) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:612](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-612) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0950b036650b417a).

  <a id="reading-method-capi_0950b036650b417a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19497)

  зафиксировать отдельные элементы вектора между минимальным и максимальным значениями

  **Форма вызова [`glm_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19497):**

  ```lm2
  math.linear\cglm\vec2_clamp(input_v input_minval input_maxval)
  ```

  **Реализация в заголовке:** [vec2.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-680) · [LMX adapter: math.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19482)

  Источник: [vec2.h:671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-671) · [LMX adapter: math.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19482) · [vec2.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-680) · [LMX adapter: math.lm2:19482](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19482)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7758e515a6a6037d).

  <a id="reading-method-capi_7758e515a6a6037d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24521)

  рассматривайте вектор как комплексное число и сопрягайте его как таковое.

  **Форма вызова [`glm_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L24521):**

  ```lm2
  math.linear\cglm\vec2_complex_conjugate(input_a input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-334) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24503)

  Источник: [vec2-ext.h:326](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-326) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24503) · [vec2-ext.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-334) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24503)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12853873f2170d65).

  <a id="reading-method-capi_12853873f2170d65"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24387)

  рассматривать векторы как комплексные числа и делить их как таковые.

  **Форма вызова [`glm_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24387):**

  ```lm2
  math.linear\cglm\vec2_complex_div(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-317) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2-ext.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-308) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2-ext.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-317) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5255d73b5d73275).

  <a id="reading-method-capi_d5255d73b5d73275"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24395)

  относитесь к векторам как к комплексным числам и умножайте их как таковые.

  **Форма вызова [`glm_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24395):**

  ```lm2
  math.linear\cglm\vec2_complex_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-270) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2-ext.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-261) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-270) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f53a728f7cefdad9).

  <a id="reading-method-capi_f53a728f7cefdad9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24528)

  скопировать все member [a] в [dest]

  **Форма вызова [`glm_vec2_copy`](../../docs/core_catalog/bindings/math.lm2#L24528):**

  ```lm2
  math.linear\cglm\vec2_copy(input_a input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-99) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24503)

  Источник: [vec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-91) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24503) · [vec2.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-99) · [LMX adapter: math.lm2:24503](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24503)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8671ddb867a3ec15).

  <a id="reading-method-capi_8671ddb867a3ec15"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24582)

  векторное произведение vec2

  **Результат:** Z-компонент векторного произведения

  **Форма вызова [`glm_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L24582):**

  ```lm2
  math.linear\cglm\vec2_cross(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  REF: http://allenchou.net/2013/07/cross-product-of-2d-vectors/

  </details>

  **Реализация в заголовке:** [vec2.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-152) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550)

  Источник: [vec2.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-140) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550) · [vec2.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-152) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc6d5709c28170d6).

  <a id="reading-method-capi_fc6d5709c28170d6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24590)

  расстояние между двумя векторами

  **Результат:** расстояние возврата

  **Форма вызова [`glm_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L24590):**

  ```lm2
  math.linear\cglm\vec2_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-639) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550)

  Источник: [vec2.h:630](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-630) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550) · [vec2.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-639) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1604a7f1ca46639).

  <a id="reading-method-capi_f1604a7f1ca46639"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24598)

  квадрат расстояния между двумя векторами

  **Результат:** возвращает квадрат расстояния (расстояние * расстояние)

  **Форма вызова [`glm_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L24598):**

  ```lm2
  math.linear\cglm\vec2_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-626) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550)

  Источник: [vec2.h:617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-617) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550) · [vec2.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-626) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53016d5fc778222b).

  <a id="reading-method-capi_53016d5fc778222b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24403)

  вектор div с другим покомпонентным делением: d = a/b

  **Форма вызова [`glm_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L24403):**

  ```lm2
  math.linear\cglm\vec2_div(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-301) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-292) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-301) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15a14a82ac437470).

  <a id="reading-method-capi_15a14a82ac437470"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19636)

  вектор div со скаляром: d = v/s

  **Форма вызова [`glm_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19636):**

  ```lm2
  math.linear\cglm\vec2_divs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-315) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  Источник: [vec2.h:306](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-306) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.h:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-315) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5c61563e829bccc).

  <a id="reading-method-capi_d5c61563e829bccc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24606)

  скалярное произведение vec2

  **Результат:** скалярное произведение

  **Форма вызова [`glm_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L24606):**

  ```lm2
  math.linear\cglm\vec2_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-136) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550)

  Источник: [vec2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-126) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550) · [vec2.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-136) · [LMX adapter: math.lm2:24550](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24550)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a032ce975e6f5efc).

  <a id="reading-method-capi_a032ce975e6f5efc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19442)

  проверьте, равен ли вектор значению (без эпсилон)

  **Форма вызова [`glm_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19442):**

  ```lm2
  math.linear\cglm\vec2_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-60) · [LMX adapter: math.lm2:19434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19434)

  Источник: [vec2-ext.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-52) · [LMX adapter: math.lm2:19434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19434) · [vec2-ext.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-60) · [LMX adapter: math.lm2:19434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19434)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d0b5eb473aae4e54).

  <a id="reading-method-capi_d0b5eb473aae4e54"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L24776)

  проверить, равны ли member вектора (без эпсилона)

  **Форма вызова [`glm_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L24776):**

  ```lm2
  math.linear\cglm\vec2_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770)

  Источник: [vec2-ext.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-77) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770) · [vec2-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a8b644b757722fd).

  <a id="reading-method-capi_4a8b644b757722fd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L19449)

  проверьте, равен ли вектор значению (с эпсилоном)

  **Форма вызова [`glm_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L19449):**

  ```lm2
  math.linear\cglm\vec2_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-72) · [LMX adapter: math.lm2:19434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19434)

  Источник: [vec2-ext.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-64) · [LMX adapter: math.lm2:19434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19434) · [vec2-ext.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-72) · [LMX adapter: math.lm2:19434](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19434)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ebde96948e034196).

  <a id="reading-method-capi_ebde96948e034196"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24539)

  проверить, равен ли вектор другому (без эпсилона)

  **Форма вызова [`glm_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L24539):**

  ```lm2
  math.linear\cglm\vec2_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:24532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24532)

  Источник: [vec2-ext.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-88) · [LMX adapter: math.lm2:24532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24532) · [vec2-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:24532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24532)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8cb20ee498a54e33).

  <a id="reading-method-capi_8cb20ee498a54e33"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L24546)

  проверьте, равен ли вектор другому (с эпсилоном)

  **Форма вызова [`glm_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L24546):**

  ```lm2
  math.linear\cglm\vec2_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2-ext.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-108) · [LMX adapter: math.lm2:24532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24532)

  Источник: [vec2-ext.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-100) · [LMX adapter: math.lm2:24532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24532) · [vec2-ext.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-108) · [LMX adapter: math.lm2:24532](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24532)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54df2cc3030fc1ed).

  <a id="reading-method-capi_54df2cc3030fc1ed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19477)

  заполнить вектор указанным значением

  **Форма вызова [`glm_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L19477):**

  ```lm2
  math.linear\cglm\vec2_fill(input_v input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-48) · [LMX adapter: math.lm2:19464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19464)

  Источник: [vec2-ext.h:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-40) · [LMX adapter: math.lm2:19464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19464) · [vec2-ext.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-48) · [LMX adapter: math.lm2:19464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19464)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cc7a1b06c74b6230).

  <a id="reading-method-capi_cc7a1b06c74b6230"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24713)

  пол каждого векторного элемента

  **Форма вызова [`glm_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L24713):**

  ```lm2
  math.linear\cglm\vec2_floor(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-229) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  Источник: [vec2-ext.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-221) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-229) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e77f12a9bac9634).

  <a id="reading-method-capi_7e77f12a9bac9634"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24720)

  дробная часть каждого элемента вектора

  **Форма вызова [`glm_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L24720):**

  ```lm2
  math.linear\cglm\vec2_fract(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-216) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  Источник: [vec2-ext.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-208) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2-ext.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-216) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b346081db6c84ab9).

  <a id="reading-method-capi_b346081db6c84ab9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L24782)

  проверьте, является ли один из элементов INFINITY, вы должны использовать его только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glm_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L24782):**

  ```lm2
  math.linear\cglm\vec2_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-160) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770)

  Источник: [vec2-ext.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-152) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770) · [vec2-ext.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-160) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a512f00c6e19c426).

  <a id="reading-method-capi_a512f00c6e19c426"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L24788)

  проверьте, является ли один из элементов NaN (а не числом), вы должны использовать это только в режиме DEBUG или в очень критических утверждениях

  **Форма вызова [`glm_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L24788):**

  ```lm2
  math.linear\cglm\vec2_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-143) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770)

  Источник: [vec2-ext.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-135) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770) · [vec2-ext.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-143) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a258933b957af22).

  <a id="reading-method-capi_5a258933b957af22"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24794)

  проверьте, все ли элементы действительны. Номер следует использовать только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glm_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L24794):**

  ```lm2
  math.linear\cglm\vec2_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770)

  Источник: [vec2-ext.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-169) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770) · [vec2-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:24770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24770)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e16742566e886bee).

  <a id="reading-method-capi_e16742566e886bee"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19735)

  линейная интерполяция между двумя векторами

  **Форма вызова [`glm_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19735):**

  ```lm2
  math.linear\cglm\vec2_lerp(input_from input_to input_t input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  формула: от + s * (до – от)

  </details>

  **Реализация в заголовке:** [vec2.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-715) · [LMX adapter: math.lm2:19717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19717)

  Источник: [vec2.h:703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-703) · [LMX adapter: math.lm2:19717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19717) · [vec2.h:715](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-715) · [LMX adapter: math.lm2:19717](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19717)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f9111b7408eb4e42).

  <a id="reading-method-capi_f9111b7408eb4e42"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12979)

  Создать двумерный вектор из pointer

  **Форма вызова [`glm_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L12979):**

  ```lm2
  math.linear\cglm\vec2_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-747) · [LMX adapter: math.lm2:12966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12966)

  Источник: [vec2.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-739) · [LMX adapter: math.lm2:12966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12966) · [vec2.h:747](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-747) · [LMX adapter: math.lm2:12966](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12966)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ac70cd84b82a384).

  <a id="reading-method-capi_2ac70cd84b82a384"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L24814)

  максимальное значение вектора

  **Форма вызова [`glm_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L24814):**

  ```lm2
  math.linear\cglm\vec2_max(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-120) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798)

  Источник: [vec2-ext.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-113) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798) · [vec2-ext.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-120) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1053f417003b7c70).

  <a id="reading-method-capi_1053f417003b7c70"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24411)

  добавить максимум два вектора в результат/назначение

  **Форма вызова [`glm_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24411):**

  ```lm2
  math.linear\cglm\vec2_maxadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-395) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-384) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:395](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-395) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2fce02890a8bce3).

  <a id="reading-method-capi_a2fce02890a8bce3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24419)

  субмакс. из двух векторов для результата/назначения

  **Форма вызова [`glm_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24419):**

  ```lm2
  math.linear\cglm\vec2_maxsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-491) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-480) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-491) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d2134ceebba6259d).

  <a id="reading-method-capi_d2134ceebba6259d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24427)

  максимальные значения векторов

  **Форма вызова [`glm_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L24427):**

  ```lm2
  math.linear\cglm\vec2_maxv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-652) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:643](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-643) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-652) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_add03bebdb976aa0).

  <a id="reading-method-capi_add03bebdb976aa0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L24820)

  минимальное значение вектора

  **Форма вызова [`glm_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L24820):**

  ```lm2
  math.linear\cglm\vec2_min(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798)

  Источник: [vec2-ext.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-124) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798) · [vec2-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ac602afb9d666d7).

  <a id="reading-method-capi_3ac602afb9d666d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24435)

  добавить минимум двух векторов в результат/назначение

  **Форма вызова [`glm_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24435):**

  ```lm2
  math.linear\cglm\vec2_minadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-411) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-400) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-411) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9040ea1d7aa73c91).

  <a id="reading-method-capi_9040ea1d7aa73c91"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24443)

  субминимум двух векторов для результата/назначения

  **Форма вызова [`glm_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24443):**

  ```lm2
  math.linear\cglm\vec2_minsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-507) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-496) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-507) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7c465dc7a59cfce0).

  <a id="reading-method-capi_7c465dc7a59cfce0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24451)

  минимальные значения векторов

  **Форма вызова [`glm_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L24451):**

  ```lm2
  math.linear\cglm\vec2_minv(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-666) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-657) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-666) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99f4c6bd87597cb4).

  <a id="reading-method-capi_99f4c6bd87597cb4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19644)

  mod каждого элемента вектора, результат записывается в dest (dest = v % s)

  **Форма вызова [`glm_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19644):**

  ```lm2
  math.linear\cglm\vec2_mods(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-243) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  Источник: [vec2-ext.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-234) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2-ext.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-243) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95614fda92aa5278).

  <a id="reading-method-capi_95614fda92aa5278"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24459)

  умножить два вектора (покомпонентное умножение)

  **Форма вызова [`glm_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L24459):**

  ```lm2
  math.linear\cglm\vec2_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-252) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-243) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:252](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-252) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c12bd6c988061c7d).

  <a id="reading-method-capi_c12bd6c988061c7d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24467)

  mul двух векторов и добавить результат в dest

  **Форма вызова [`glm_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24467):**

  ```lm2
  math.linear\cglm\vec2_muladd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-363) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-352) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-363) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b5e772d5612d3e7).

  <a id="reading-method-capi_3b5e772d5612d3e7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19525)

  вектор mul со скаляром и добавить результат к сумме

  **Форма вызова [`glm_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19525):**

  ```lm2
  math.linear\cglm\vec2_muladds(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-379) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19502)

  Источник: [vec2.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-368) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19502) · [vec2.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-379) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19502)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b5277784cb3ca0b).

  <a id="reading-method-capi_5b5277784cb3ca0b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24475)

  mul двух векторов и дополнительный результат в dest

  **Форма вызова [`glm_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24475):**

  ```lm2
  math.linear\cglm\vec2_mulsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-459) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-448) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-459) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5a9d58cf157aa5c).

  <a id="reading-method-capi_e5a9d58cf157aa5c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19533)

  вектор mul со скаляром и дополнительным результатом для суммирования

  **Форма вызова [`glm_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19533):**

  ```lm2
  math.linear\cglm\vec2_mulsubs(input_a input_s input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-475) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19502)

  Источник: [vec2.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-464) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19502) · [vec2.h:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-475) · [LMX adapter: math.lm2:19502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19502)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5394961ad4412744).

  <a id="reading-method-capi_5394961ad4412744"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24856)

  отрицание векторных компонентов

  **Форма вызова [`glm_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L24856):**

  ```lm2
  math.linear\cglm\vec2_negate(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-532) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831)

  Источник: [vec2.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-525) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831) · [vec2.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-532) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c6361825e2afd6d).

  <a id="reading-method-capi_0c6361825e2afd6d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24727)

  инвертировать компоненты вектора и сохранить результат в dest

  **Форма вызова [`glm_vec2_negate_to`](../../docs/core_catalog/bindings/math.lm2#L24727):**

  ```lm2
  math.linear\cglm\vec2_negate_to(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-520) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  Источник: [vec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-512) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-520) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c53acdb17501659).

  <a id="reading-method-capi_9c53acdb17501659"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24885)

  норма (величина) vec2

  **Результат:** норма

  **Форма вызова [`glm_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L24885):**

  ```lm2
  math.linear\cglm\vec2_norm(input_vec)
  ```

  <a id="worked-capi_a028f3301369c1d8"></a>
  **Пример на LMX · `glm_vec2_norm`**

  Указатель мыши сместился на 6 пикселей по горизонтали и 8 по вертикали. Проверим порог перетаскивания в 5 пикселей.

  ```lm2
  pixels :float math.linear\cglm\vec2_norm(delta)
  dragging :int (pixels >= 5.0)
  ```

  Длина смещения delta равна 10 пикселям. Можно начинать перетаскивание.

  **Реализация в заголовке:** [vec2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-183) · [LMX adapter: math.lm2:24878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24878)

  Источник: [vec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-174) · [LMX adapter: math.lm2:24878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24878) · [vec2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-183) · [LMX adapter: math.lm2:24878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24878)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a028f3301369c1d8).

  <a id="reading-method-capi_a028f3301369c1d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24827)

  норма * норма (величина) vec

  **Результат:** норма * норма

  **Форма вызова [`glm_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L24827):**

  ```lm2
  math.linear\cglm\vec2_norm2(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  мы можем использовать эту function вместо вызова норма * норма, потому что она вызовет function sqrtf дважды, но с помощью этой function мы можем избежать вызова function, возможно, это не хорошее имя для этой function

  </details>

  **Реализация в заголовке:** [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-170) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798)

  Источник: [vec2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-157) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798) · [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-170) · [LMX adapter: math.lm2:24798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24798)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4cfeb91638383d19).

  <a id="reading-method-capi_4cfeb91638383d19"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24862)

  нормализовать вектор и сохранить результат в том же векторе

  **Форма вызова [`glm_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L24862):**

  ```lm2
  math.linear\cglm\vec2_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-543) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831)

  Источник: [vec2.h:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-536) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831) · [vec2.h:543](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-543) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06629f3df06bda1d).

  <a id="reading-method-capi_06629f3df06bda1d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24734)

  нормализовать вектор до dest

  **Форма вызова [`glm_vec2_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L24734):**

  ```lm2
  math.linear\cglm\vec2_normalize_to(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-564) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  Источник: [vec2.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-556) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-564) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57dfbf894ffabc64).

  <a id="reading-method-capi_57dfbf894ffabc64"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24868)

  сделать вектор одним

  **Форма вызова [`glm_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24868):**

  ```lm2
  math.linear\cglm\vec2_one(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-122) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831)

  Источник: [vec2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-115) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831) · [vec2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-122) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe8eae2de0eacdb6).

  <a id="reading-method-capi_fe8eae2de0eacdb6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_print`](../../docs/core_catalog/bindings/math.lm2#L19429)

  **Форма вызова [`glm_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L19429):**

  ```lm2
  math.linear\cglm\vec2_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-327) · [LMX adapter: math.lm2:19423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19423)

  Источник: [io.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-327) · [LMX adapter: math.lm2:19423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19423) · [io.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-327) · [LMX adapter: math.lm2:19423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a4e29a09707a731).

  <a id="reading-method-capi_1a4e29a09707a731"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24766)

  вектор отражения с использованием падающего луча и нормали к поверхности

  **Форма вызова [`glm_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L24766):**

  ```lm2
  math.linear\cglm\vec2_reflect(input_v input_n input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-760) · [LMX adapter: math.lm2:24752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24752)

  Источник: [vec2.h:751](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-751) · [LMX adapter: math.lm2:24752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24752) · [vec2.h:760](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-760) · [LMX adapter: math.lm2:24752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24752)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13df33954609e8ea).

  <a id="reading-method-capi_13df33954609e8ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19751)

  вычисляет вектор преломления для вектора падения и нормали к поверхности.

  **Результат:** true, если происходит рефракция; false, если происходит полное внутреннее отражение.

  **Форма вызова [`glm_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L19751):**

  ```lm2
  math.linear\cglm\vec2_refract(input_v input_n input_eta input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  вычисляет вектор преломления на основе закона Снеллиуса. Если происходит полное внутреннее отражение (угол слишком велик для данной эта), dest устанавливается в ноль и возвращает false.
  В противном случае вычисляет вектор преломления, сохраняет его в dest и возвращает true.

  </details>

  **Реализация в заголовке:** [vec2.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-782) · [LMX adapter: math.lm2:19739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19739)

  Источник: [vec2.h:766](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-766) · [LMX adapter: math.lm2:19739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19739) · [vec2.h:782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-782) · [LMX adapter: math.lm2:19739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31b8780b5a5b79e9).

  <a id="reading-method-capi_31b8780b5a5b79e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19573)

  повернуть vec2 вокруг начала координат на угол (CCW: против часовой стрелки)

  **Форма вызова [`glm_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19573):**

  ```lm2
  math.linear\cglm\vec2_rotate(input_v input_angle input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Формула:
  𝑥2 = cos(a)𝑥1 − sin(a)𝑦1 𝑦2 = sin(a)𝑥1 + cos(a)𝑦1

  </details>

  **Реализация в заголовке:** [vec2.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-590) · [LMX adapter: math.lm2:19557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19557)

  Источник: [vec2.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-577) · [LMX adapter: math.lm2:19557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19557) · [vec2.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-590) · [LMX adapter: math.lm2:19557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19557)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_236d1e18a7f77ceb).

  <a id="reading-method-capi_236d1e18a7f77ceb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19652)

  вектор умножения/масштабирования со скаляром: результат = v * s

  **Форма вызова [`glm_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19652):**

  ```lm2
  math.linear\cglm\vec2_scale(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-266) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  Источник: [vec2.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-257) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-266) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_995b7a6f2281016a).

  <a id="reading-method-capi_995b7a6f2281016a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19660)

  масштабировать как указанный вектор: результат = единица (v) * с

  **Форма вызова [`glm_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19660):**

  ```lm2
  math.linear\cglm\vec2_scale_as(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-280) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  Источник: [vec2.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-271) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-280) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_184533f317a1eb58).

  <a id="reading-method-capi_184533f317a1eb58"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L24741)

  получить знак bit 32 float как +1, -1, 0

  **Форма вызова [`glm_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L24741):**

  ```lm2
  math.linear\cglm\vec2_sign(input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Важно: он возвращает 0 для ввода нуля/NaN.

  </details>

  **Реализация в заголовке:** [vec2-ext.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-190) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  Источник: [vec2-ext.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-181) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2-ext.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-190) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_845abc0de66baa34).

  <a id="reading-method-capi_845abc0de66baa34"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L24748)

  квадратный корень из каждого элемента вектора

  **Форма вызова [`glm_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L24748):**

  ```lm2
  math.linear\cglm\vec2_sqrt(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-256) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  Источник: [vec2-ext.h:248](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-248) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670) · [vec2-ext.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-256) · [LMX adapter: math.lm2:24670](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24670)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cef6056245112e08).

  <a id="reading-method-capi_cef6056245112e08"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24650)

  пороговая function

  **Форма вызова [`glm_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L24650):**

  ```lm2
  math.linear\cglm\vec2_step(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-734) · [LMX adapter: math.lm2:24636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24636)

  Источник: [vec2.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-725) · [LMX adapter: math.lm2:24636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24636) · [vec2.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-734) · [LMX adapter: math.lm2:24636](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24636)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_348a30150cb08272).

  <a id="reading-method-capi_348a30150cb08272"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19553)

  пороговое значение с *вектором* в качестве порогового условия: (x <edge[i]) ? 0.0 : 1.0

  **Форма вызова [`glm_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19553):**

  ```lm2
  math.linear\cglm\vec2_stepr(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-303) · [LMX adapter: math.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19537)

  Источник: [vec2-ext.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-293) · [LMX adapter: math.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19537) · [vec2-ext.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-303) · [LMX adapter: math.lm2:19537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19537)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70744632611b697d).

  <a id="reading-method-capi_70744632611b697d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13953)

  пороговое значение каждого элемента вектора со скалярным условием: (x[i] < ребро) ? 0.0 : 1.0

  **Форма вызова [`glm_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13953):**

  ```lm2
  math.linear\cglm\vec2_steps(input_edge input_x input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-288) · [LMX adapter: math.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13938)

  Источник: [vec2-ext.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-278) · [LMX adapter: math.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13938) · [vec2-ext.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2-ext.h&lang=ru#line-288) · [LMX adapter: math.lm2:13938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13938)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acd1dce4430408e1).

  <a id="reading-method-capi_acd1dce4430408e1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24483)

  вычесть вектор b из векторного хранилища результата в dest

  **Форма вызова [`glm_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L24483):**

  ```lm2
  math.linear\cglm\vec2_sub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-224) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-215) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-224) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2be91ccd5dc673dd).

  <a id="reading-method-capi_2be91ccd5dc673dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24491)

  под два вектора и добавить результат в dest

  **Форма вызова [`glm_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24491):**

  ```lm2
  math.linear\cglm\vec2_subadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-347) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-336) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-347) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7213a5235147e653).

  <a id="reading-method-capi_7213a5235147e653"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19668)

  вычесть скаляр из вектора v, сохранить результат в dest (d = v - s)

  **Форма вызова [`glm_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19668):**

  ```lm2
  math.linear\cglm\vec2_subs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-238) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  Источник: [vec2.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-229) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577) · [vec2.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-238) · [LMX adapter: math.lm2:19577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19577)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_22df6b0e29aee6f7).

  <a id="reading-method-capi_22df6b0e29aee6f7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24499)

  под два вектора и подрезультат к dest

  **Форма вызова [`glm_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24499):**

  ```lm2
  math.linear\cglm\vec2_subsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-427) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  Источник: [vec2.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-416) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215) · [vec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-427) · [LMX adapter: math.lm2:24215](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24215)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd578dee95e3a8e2).

  <a id="reading-method-capi_bd578dee95e3a8e2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24632)

  поменять местами два вектора

  **Форма вызова [`glm_vec2_swap`](../../docs/core_catalog/bindings/math.lm2#L24632):**

  ```lm2
  math.linear\cglm\vec2_swap(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-804) · [LMX adapter: math.lm2:24620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24620)

  Источник: [vec2.h:799](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-799) · [LMX adapter: math.lm2:24620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24620) · [vec2.h:804](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-804) · [LMX adapter: math.lm2:24620](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24620)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c103b6e88a79d26f).

  <a id="reading-method-capi_c103b6e88a79d26f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19689)

  Компоненты вектора Swizzle

  **Форма вызова [`glm_vec2_swizzle`](../../docs/core_catalog/bindings/math.lm2#L19689):**

  ```lm2
  math.linear\cglm\vec2_swizzle(input_v input_mask input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-694) · [LMX adapter: math.lm2:19673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19673)

  Источник: [vec2.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-685) · [LMX adapter: math.lm2:19673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19673) · [vec2.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-694) · [LMX adapter: math.lm2:19673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19673)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5331241c5cc408e2).

  <a id="reading-method-capi_5331241c5cc408e2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24874)

  сделать вектор нулевым

  **Форма вызова [`glm_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24874):**

  ```lm2
  math.linear\cglm\vec2_zero(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-111) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831)

  Источник: [vec2.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-104) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831) · [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec2.h&lang=ru#line-111) · [LMX adapter: math.lm2:24831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24831)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a85a56675983cf6).

  <a id="reading-method-capi_9a85a56675983cf6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |

- [`math.linear\perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27624)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glm_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L27624):**

  ```lm2
  math.linear\cglm\perlin_vec4(input_point)
  ```

  <a id="worked-capi_35a2e3dae8c83f74"></a>
  **Пример на LMX · `glm_perlin_vec4`**

  Измерим отклонение результата `perlin_vec4` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\perlin_vec4(point), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [noise.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-298) · [LMX adapter: math.lm2:27612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27612)

  Источник: [noise.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-290) · [LMX adapter: math.lm2:27612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27612) · [noise.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fnoise.h&lang=ru#line-298) · [LMX adapter: math.lm2:27612](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27612)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35a2e3dae8c83f74).

  <a id="reading-method-capi_35a2e3dae8c83f74"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27608)

  нормализует самолет

  **Форма вызова [`glm_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L27608):**

  ```lm2
  math.linear\cglm\plane_normalize(input_plane)
  ```

  **Реализация в заголовке:** [plane.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fplane.h&lang=ru#line-33) · [LMX adapter: math.lm2:27598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27598)

  Источник: [plane.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fplane.h&lang=ru#line-26) · [LMX adapter: math.lm2:27598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27598) · [plane.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fplane.h&lang=ru#line-33) · [LMX adapter: math.lm2:27598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27598)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a110e2a5ddab22ef).

  <a id="reading-method-capi_a110e2a5ddab22ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4`](../../docs/core_catalog/bindings/math.lm2#L20679)

  инициализировать vec4 с помощью vec3

  **Форма вызова [`glm_vec4`](../../docs/core_catalog/bindings/math.lm2#L20679):**

  ```lm2
  math.linear\cglm\vec4(input_v3 input_last input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-121) · [LMX adapter: math.lm2:20662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20662)

  Источник: [vec4.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-112) · [LMX adapter: math.lm2:20662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20662) · [vec4.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-121) · [LMX adapter: math.lm2:20662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20662)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd4614473f9ea3bf).

  <a id="reading-method-capi_fd4614473f9ea3bf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L27743)

  абсолютное значение каждого элемента вектора

  **Форма вызова [`glm_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L27743):**

  ```lm2
  math.linear\cglm\vec4_abs(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-267) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4-ext.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-259) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4-ext.h:267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-267) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c7de10622b378050).

  <a id="reading-method-capi_c7de10622b378050"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27322)

  добавить вектор b в результат векторного сохранения в dest

  **Форма вызова [`glm_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27322):**

  ```lm2
  math.linear\cglm\vec4_add(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-344) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-335) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:344](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-344) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e63f1be771b0ec4e).

  <a id="reading-method-capi_e63f1be771b0ec4e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27330)

  добавить два вектора и добавить результат к сумме

  **Форма вызова [`glm_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27330):**

  ```lm2
  math.linear\cglm\vec4_addadd(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator +=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-548) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-537) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:548](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-548) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2134a2ec2f54d3dd).

  <a id="reading-method-capi_2134a2ec2f54d3dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L22743)

  добавить скаляр к вектору v, сохранить результат в dest (d = v + vec(s))

  **Форма вызова [`glm_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L22743):**

  ```lm2
  math.linear\cglm\vec4_adds(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-368) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  Источник: [vec4.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-359) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692) · [vec4.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-368) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f0b484d190e028af).

  <a id="reading-method-capi_f0b484d190e028af"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27338)

  добавить два вектора и дополнительный результат в dest

  **Форма вызова [`glm_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27338):**

  ```lm2
  math.linear\cglm\vec4_addsub(input_a input_b input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  применяется operator -=, поэтому необходимо инициализировать dest

  </details>

  **Реализация в заголовке:** [vec4.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-746) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:735](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-735) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-746) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ac014b551fa2443c).

  <a id="reading-method-capi_ac014b551fa2443c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L27969)

  конвертирует vec4 в SIMD type Apple simd_float4

  **Результат:** simd_float4

  **Форма вызова [`glm_vec4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L27969):**

  ```lm2
  math.linear\cglm\vec4_applesimd(input_v)
  ```

  **Реализация в заголовке:** [applesimd.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-81) · [LMX adapter: math.lm2:27962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27962)

  Источник: [applesimd.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-75) · [LMX adapter: math.lm2:27962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27962) · [applesimd.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-81) · [LMX adapter: math.lm2:27962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27962)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3bf2007f369c34b6).

  <a id="reading-method-capi_3bf2007f369c34b6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14080)

  заполнить вектор указанным значением

  **Форма вызова [`glm_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14080):**

  ```lm2
  math.linear\cglm\vec4_broadcast(input_val input_d)
  ```

  **Реализация в заголовке:** [vec4-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-51) · [LMX adapter: math.lm2:14067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14067)

  Источник: [vec4-ext.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-43) · [LMX adapter: math.lm2:14067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14067) · [vec4-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-51) · [LMX adapter: math.lm2:14067](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14067)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3eae280491b202bd).

  <a id="reading-method-capi_3eae280491b202bd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L22632)

  зафиксировать отдельные элементы вектора между минимальным и максимальным значениями

  **Форма вызова [`glm_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L22632):**

  ```lm2
  math.linear\cglm\vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [vec4.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1063) · [LMX adapter: math.lm2:22617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22617)

  Источник: [vec4.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1054) · [LMX adapter: math.lm2:22617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22617) · [vec4.h:1063](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1063) · [LMX adapter: math.lm2:22617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22617)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96adc36d7ec682cf).

  <a id="reading-method-capi_96adc36d7ec682cf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L27750)

  скопировать все member [a] в [dest]

  **Форма вызова [`glm_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L27750):**

  ```lm2
  math.linear\cglm\vec4_copy(input_v input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-150) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  Источник: [vec4.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-142) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683) · [vec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-150) · [LMX adapter: math.lm2:27683](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27683)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56a52b99364ea380).

  <a id="reading-method-capi_56a52b99364ea380"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L22859)

  скопировать первые элементы 3 из [a] в [dest]

  **Форма вызова [`glm_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L22859):**

  ```lm2
  math.linear\cglm\vec4_copy3(input_a input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-136) · [LMX adapter: math.lm2:22852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22852)

  Источник: [vec4.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-128) · [LMX adapter: math.lm2:22852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22852) · [vec4.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-136) · [LMX adapter: math.lm2:22852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22852)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9fe0a43dd3e8811d).

  <a id="reading-method-capi_9fe0a43dd3e8811d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14063)

  помощник для заполнения vec4 как [S^3, S^2, S, 1]

  **Форма вызова [`glm_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14063):**

  ```lm2
  math.linear\cglm\vec4_cubic(input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1247) · [LMX adapter: math.lm2:14050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14050)

  Источник: [vec4.h:1239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1239) · [LMX adapter: math.lm2:14050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14050) · [vec4.h:1247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-1247) · [LMX adapter: math.lm2:14050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14050)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c25a7133f1ced3a).

  <a id="reading-method-capi_8c25a7133f1ced3a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L27490)

  расстояние между двумя векторами

  **Результат:** расстояние возврата

  **Форма вызова [`glm_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L27490):**

  ```lm2
  math.linear\cglm\vec4_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-975) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464)

  Источник: [vec4.h:966](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-966) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464) · [vec4.h:975](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-975) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4530d5534c8eb129).

  <a id="reading-method-capi_4530d5534c8eb129"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L27498)

  квадрат расстояния между двумя векторами

  **Результат:** возвращает квадрат расстояния

  **Форма вызова [`glm_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L27498):**

  ```lm2
  math.linear\cglm\vec4_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-999) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464)

  Источник: [vec4.h:990](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-990) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464) · [vec4.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-999) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c4fb5bbd0e993cb9).

  <a id="reading-method-capi_c4fb5bbd0e993cb9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27346)

  вектор div с другим покомпонентным делением: d = a/b

  **Форма вызова [`glm_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27346):**

  ```lm2
  math.linear\cglm\vec4_div(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-509) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  Источник: [vec4.h:500](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-500) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210) · [vec4.h:509](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-509) · [LMX adapter: math.lm2:27210](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27210)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd8f8c6ec3070dfa).

  <a id="reading-method-capi_dd8f8c6ec3070dfa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L22751)

  Вектор div vec4 со скаляром: d = v/s

  **Форма вызова [`glm_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L22751):**

  ```lm2
  math.linear\cglm\vec4_divs(input_v input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-529) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  Источник: [vec4.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-520) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692) · [vec4.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-529) · [LMX adapter: math.lm2:22692](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22692)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb66fdfff0f0ced5).

  <a id="reading-method-capi_eb66fdfff0f0ced5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L27506)

  скалярное произведение vec4

  **Результат:** скалярное произведение

  **Форма вызова [`glm_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L27506):**

  ```lm2
  math.linear\cglm\vec4_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-241) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464)

  Источник: [vec4.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-231) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464) · [vec4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4.h&lang=ru#line-241) · [LMX adapter: math.lm2:27464](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27464)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d5458f2d7d028932).

  <a id="reading-method-capi_d5458f2d7d028932"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L22571)

  проверьте, равен ли вектор значению (без эпсилон)

  **Форма вызова [`glm_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L22571):**

  ```lm2
  math.linear\cglm\vec4_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-87) · [LMX adapter: math.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22563)

  Источник: [vec4-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-79) · [LMX adapter: math.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22563) · [vec4-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-87) · [LMX adapter: math.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22563)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bbbe7bc59ef669c7).

  <a id="reading-method-capi_bbbe7bc59ef669c7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27827)

  проверить, равны ли member вектора (без эпсилона)

  **Форма вызова [`glm_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27827):**

  ```lm2
  math.linear\cglm\vec4_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-116) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821)

  Источник: [vec4-ext.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-109) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821) · [vec4-ext.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-116) · [LMX adapter: math.lm2:27821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27821)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ff8d2226f3c05116).

  <a id="reading-method-capi_ff8d2226f3c05116"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22578)

  проверьте, равен ли вектор значению (с эпсилоном)

  **Форма вызова [`glm_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22578):**

  ```lm2
  math.linear\cglm\vec4_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-102) · [LMX adapter: math.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22563)

  Источник: [vec4-ext.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-94) · [LMX adapter: math.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22563) · [vec4-ext.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fvec4-ext.h&lang=ru#line-102) · [LMX adapter: math.lm2:22563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22563)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f9ce1be3260c3ad9).

  <a id="reading-method-capi_f9ce1be3260c3ad9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
