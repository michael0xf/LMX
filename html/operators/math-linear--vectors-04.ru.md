# Векторы — 4

Векторы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_linmath.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33082) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-vectors"></a>
## Векторы

Компоненты векторов, арифметика, нормы, направления и произведения.


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest`, `r` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `dst`, `len`, `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math.linear\glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26380)

  **Форма вызова [`glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26380):**

  ```lm2
  math.linear\cglm\glms_vec3_add(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-279) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-279) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-273) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_afdb952dac1fb0ff).

  <a id="reading-method-capi_afdb952dac1fb0ff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26290)

  **Форма вызова [`glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26290):**

  ```lm2
  math.linear\cglm\glms_vec3_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-416) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-416) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-410) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93d42598e56a4cb4).

  <a id="reading-method-capi_93d42598e56a4cb4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L22014)

  **Форма вызова [`glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L22014):**

  ```lm2
  math.linear\cglm\glms_vec3_adds(input_a input_s)
  ```

  **Реализация в заголовке:** [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-294) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006)

  Источник: [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-294) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006) · [vec3.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-288) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e44afc3af439d13b).

  <a id="reading-method-capi_e44afc3af439d13b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26298)

  **Форма вызова [`glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26298):**

  ```lm2
  math.linear\cglm\glms_vec3_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-528) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-528) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-522) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a95ede110c75f4ae).

  <a id="reading-method-capi_a95ede110c75f4ae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L26474)

  **Форма вызова [`glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L26474):**

  ```lm2
  math.linear\cglm\glms_vec3_angle(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-676) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460)

  Источник: [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-676) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460) · [vec3.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-669) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5db5ce77f628c708).

  <a id="reading-method-capi_5db5ce77f628c708"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9743)

  **Форма вызова [`glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9743):**

  ```lm2
  math.linear\cglm\glms_vec3_broadcast(input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9738)

  Источник: [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9738) · [vec3-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-51) · [LMX adapter: math.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9738)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5100b4fe2335be03).

  <a id="reading-method-capi_5100b4fe2335be03"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26386)

  **Форма вызова [`glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26386):**

  ```lm2
  math.linear\cglm\glms_vec3_center(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-755) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-755) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-749) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_120f9129ee425b8a).

  <a id="reading-method-capi_120f9129ee425b8a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L22117)

  **Форма вызова [`glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L22117):**

  ```lm2
  math.linear\cglm\glms_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-841) · [LMX adapter: math.lm2:22106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22106)

  Источник: [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-841) · [LMX adapter: math.lm2:22106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22106) · [vec3.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-836) · [LMX adapter: math.lm2:22106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_640795a74f8dcace).

  <a id="reading-method-capi_640795a74f8dcace"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26392)

  **Форма вызова [`glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26392):**

  ```lm2
  math.linear\cglm\glms_vec3_cross(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-645) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-645) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-639) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa0160b6c55fd47a).

  <a id="reading-method-capi_fa0160b6c55fd47a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26400)

  **Форма вызова [`glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26400):**

  ```lm2
  math.linear\cglm\glms_vec3_crossn(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-660) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-660) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-654) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_724967542cf61c90).

  <a id="reading-method-capi_724967542cf61c90"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L26482)

  **Форма вызова [`glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L26482):**

  ```lm2
  math.linear\cglm\glms_vec3_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-770) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460)

  Источник: [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-770) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460) · [vec3.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-764) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_961cbe84d96fb96a).

  <a id="reading-method-capi_961cbe84d96fb96a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L26490)

  **Форма вызова [`glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L26490):**

  ```lm2
  math.linear\cglm\glms_vec3_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-783) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460)

  Источник: [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-783) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460) · [vec3.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-777) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e16dfcf331dc195).

  <a id="reading-method-capi_2e16dfcf331dc195"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26406)

  **Форма вызова [`glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26406):**

  ```lm2
  math.linear\cglm\glms_vec3_div(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-384) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-384) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-378) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_14dfac36459d4640).

  <a id="reading-method-capi_14dfac36459d4640"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L22021)

  **Форма вызова [`glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L22021):**

  ```lm2
  math.linear\cglm\glms_vec3_divs(input_a input_s)
  ```

  **Реализация в заголовке:** [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-399) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006)

  Источник: [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-399) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006) · [vec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-393) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b49517fc0b7d023).

  <a id="reading-method-capi_2b49517fc0b7d023"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L26498)

  **Форма вызова [`glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L26498):**

  ```lm2
  math.linear\cglm\glms_vec3_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-197) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460)

  Источник: [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-197) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460) · [vec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-190) · [LMX adapter: math.lm2:26460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26460)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d2765ee91a77e5d).

  <a id="reading-method-capi_8d2765ee91a77e5d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L22066)

  **Форма вызова [`glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L22066):**

  ```lm2
  math.linear\cglm\glms_vec3_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:22058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22058)

  Источник: [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:22058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22058) · [vec3-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-79) · [LMX adapter: math.lm2:22058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22058)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_759f5512c85df775).

  <a id="reading-method-capi_759f5512c85df775"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26981)

  **Форма вызова [`glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26981):**

  ```lm2
  math.linear\cglm\glms_vec3_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975)

  Источник: [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975) · [vec3-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-103) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_700dacd478f41fb0).

  <a id="reading-method-capi_700dacd478f41fb0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22074)

  **Форма вызова [`glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22074):**

  ```lm2
  math.linear\cglm\glms_vec3_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:22058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22058)

  Источник: [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:22058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22058) · [vec3-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-91) · [LMX adapter: math.lm2:22058](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22058)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b989948a0c2cdad).

  <a id="reading-method-capi_1b989948a0c2cdad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L26448)

  **Форма вызова [`glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L26448):**

  ```lm2
  math.linear\cglm\glms_vec3_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26440)

  Источник: [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26440) · [vec3-ext.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-114) · [LMX adapter: math.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26440)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb89d349ea7e326b).

  <a id="reading-method-capi_fb89d349ea7e326b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L26456)

  **Форма вызова [`glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L26456):**

  ```lm2
  math.linear\cglm\glms_vec3_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26440)

  Источник: [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26440) · [vec3-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:26440](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26440)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e3667479674c32d4).

  <a id="reading-method-capi_e3667479674c32d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L26881)

  **Форма вызова [`glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L26881):**

  ```lm2
  math.linear\cglm\glms_vec3_faceforward(input_n input_v input_nref)
  ```

  **Реализация в заголовке:** [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1091) · [LMX adapter: math.lm2:26871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26871)

  Источник: [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1091) · [LMX adapter: math.lm2:26871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26871) · [vec3.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1084) · [LMX adapter: math.lm2:26871](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26871)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b03dd6e40d302667).

  <a id="reading-method-capi_b03dd6e40d302667"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L9748)

  **Форма вызова [`glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L9748):**

  ```lm2
  math.linear\cglm\glms_vec3_fill(input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9738)

  Источник: [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9738) · [vec3-ext.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-65) · [LMX adapter: math.lm2:9738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9738)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d0075b8edd381e7).

  <a id="reading-method-capi_7d0075b8edd381e7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L26923)

  **Форма вызова [`glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L26923):**

  ```lm2
  math.linear\cglm\glms_vec3_flipsign(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-605) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  Источник: [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-605) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906) · [vec3.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-600) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c2ef8bda19c8ad00).

  <a id="reading-method-capi_c2ef8bda19c8ad00"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26929)

  **Форма вызова [`glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26929):**

  ```lm2
  math.linear\cglm\glms_vec3_floor(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  Источник: [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906) · [vec3-ext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-240) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_22aa4d62ce82de7b).

  <a id="reading-method-capi_22aa4d62ce82de7b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26934)

  **Форма вызова [`glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26934):**

  ```lm2
  math.linear\cglm\glms_vec3_fract(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  Источник: [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906) · [vec3-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-226) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5c74962a3cf112c).

  <a id="reading-method-capi_b5c74962a3cf112c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27006)

  **Форма вызова [`glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27006):**

  ```lm2
  math.linear\cglm\glms_vec3_hadd(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  Источник: [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001) · [vec3-ext.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-302) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9843a9355c69a216).

  <a id="reading-method-capi_9843a9355c69a216"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26986)

  **Форма вызова [`glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26986):**

  ```lm2
  math.linear\cglm\glms_vec3_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975)

  Источник: [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975) · [vec3-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-173) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_486e9bb8ce63947f).

  <a id="reading-method-capi_486e9bb8ce63947f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26991)

  **Форма вызова [`glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26991):**

  ```lm2
  math.linear\cglm\glms_vec3_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975)

  Источник: [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975) · [vec3-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-161) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d4d48192e07841a).

  <a id="reading-method-capi_6d4d48192e07841a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26997)

  **Форма вызова [`glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26997):**

  ```lm2
  math.linear\cglm\glms_vec3_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975)

  Источник: [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975) · [vec3-ext.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-185) · [LMX adapter: math.lm2:26975](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26975)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e801ef0a6731c47).

  <a id="reading-method-capi_8e801ef0a6731c47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22332)

  **Форма вызова [`glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22332):**

  ```lm2
  math.linear\cglm\glms_vec3_lerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-858) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  Источник: [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-858) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324) · [vec3.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-851) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_603fd5e3e8592841).

  <a id="reading-method-capi_603fd5e3e8592841"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22342)

  **Форма вызова [`glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22342):**

  ```lm2
  math.linear\cglm\glms_vec3_lerpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-876) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  Источник: [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-876) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324) · [vec3.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-869) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9463c2c6df32010b).

  <a id="reading-method-capi_9463c2c6df32010b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L8767)

  **Форма вызова [`glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L8767):**

  ```lm2
  math.linear\cglm\glms_vec3_make(input_src)
  ```

  **Реализация в заголовке:** [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1073) · [LMX adapter: math.lm2:8761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8761)

  Источник: [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1073) · [LMX adapter: math.lm2:8761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8761) · [vec3.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1068) · [LMX adapter: math.lm2:8761](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8761)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4aa2c8918fe88c1a).

  <a id="reading-method-capi_4aa2c8918fe88c1a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27011)

  **Форма вызова [`glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27011):**

  ```lm2
  math.linear\cglm\glms_vec3_max(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  Источник: [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001) · [vec3-ext.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-138) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56b8bc3ed632cc2e).

  <a id="reading-method-capi_56b8bc3ed632cc2e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26306)

  **Форма вызова [`glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26306):**

  ```lm2
  math.linear\cglm\glms_vec3_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-480) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-480) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-474) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_948406e9b939550e).

  <a id="reading-method-capi_948406e9b939550e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26314)

  **Форма вызова [`glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26314):**

  ```lm2
  math.linear\cglm\glms_vec3_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-576) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-576) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-570) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_067adbe0b9800114).

  <a id="reading-method-capi_067adbe0b9800114"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26412)

  **Форма вызова [`glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26412):**

  ```lm2
  math.linear\cglm\glms_vec3_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-796) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-796) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-790) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6dd1b0411a0f8d16).

  <a id="reading-method-capi_6dd1b0411a0f8d16"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27016)

  **Форма вызова [`glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27016):**

  ```lm2
  math.linear\cglm\glms_vec3_min(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  Источник: [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001) · [vec3-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-149) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2550161eb11a13a).

  <a id="reading-method-capi_b2550161eb11a13a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26322)

  **Форма вызова [`glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26322):**

  ```lm2
  math.linear\cglm\glms_vec3_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-496) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-496) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-490) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6597c9c3da13fd5a).

  <a id="reading-method-capi_6597c9c3da13fd5a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26330)

  **Форма вызова [`glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26330):**

  ```lm2
  math.linear\cglm\glms_vec3_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-592) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-592) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-586) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_181998fe3b5aeaf4).

  <a id="reading-method-capi_181998fe3b5aeaf4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26418)

  **Форма вызова [`glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26418):**

  ```lm2
  math.linear\cglm\glms_vec3_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-811) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-811) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-805) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_03046bf8b525759a).

  <a id="reading-method-capi_03046bf8b525759a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22349)

  **Форма вызова [`glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22349):**

  ```lm2
  math.linear\cglm\glms_vec3_mix(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-894) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  Источник: [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-894) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324) · [vec3.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-887) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aabc04b2afaaff26).

  <a id="reading-method-capi_aabc04b2afaaff26"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22359)

  **Форма вызова [`glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22359):**

  ```lm2
  math.linear\cglm\glms_vec3_mixc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-912) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  Источник: [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-912) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324) · [vec3.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-905) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4215b3dbae26f87).

  <a id="reading-method-capi_e4215b3dbae26f87"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L22086)

  **Форма вызова [`glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L22086):**

  ```lm2
  math.linear\cglm\glms_vec3_mods(input_v input_s)
  ```

  **Реализация в заголовке:** [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078)

  Источник: [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078) · [vec3-ext.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-255) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23e15f500d04a4ed).

  <a id="reading-method-capi_23e15f500d04a4ed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L26424)

  **Форма вызова [`glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L26424):**

  ```lm2
  math.linear\cglm\glms_vec3_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-339) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-339) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-333) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d33174bc64d1280).

  <a id="reading-method-capi_1d33174bc64d1280"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26338)

  **Форма вызова [`glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26338):**

  ```lm2
  math.linear\cglm\glms_vec3_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-448) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-448) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-442) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50c48be4132804bc).

  <a id="reading-method-capi_50c48be4132804bc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L22133)

  **Форма вызова [`glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L22133):**

  ```lm2
  math.linear\cglm\glms_vec3_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-464) · [LMX adapter: math.lm2:22122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22122)

  Источник: [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-464) · [LMX adapter: math.lm2:22122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22122) · [vec3.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-458) · [LMX adapter: math.lm2:22122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_34f9417bd4c3ed84).

  <a id="reading-method-capi_34f9417bd4c3ed84"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26346)

  **Форма вызова [`glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26346):**

  ```lm2
  math.linear\cglm\glms_vec3_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-544) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-544) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-538) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ddcca4c953aa3d3).

  <a id="reading-method-capi_8ddcca4c953aa3d3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22142)

  **Форма вызова [`glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22142):**

  ```lm2
  math.linear\cglm\glms_vec3_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-560) · [LMX adapter: math.lm2:22122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22122)

  Источник: [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-560) · [LMX adapter: math.lm2:22122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22122) · [vec3.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-554) · [LMX adapter: math.lm2:22122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_baa40c9b3c5f919f).

  <a id="reading-method-capi_baa40c9b3c5f919f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26939)

  **Форма вызова [`glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26939):**

  ```lm2
  math.linear\cglm\glms_vec3_negate(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-618) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  Источник: [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-618) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906) · [vec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-613) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d731c5adf682a2e).

  <a id="reading-method-capi_2d731c5adf682a2e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27021)

  **Форма вызова [`glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27021):**

  ```lm2
  math.linear\cglm\glms_vec3_norm(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-227) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  Источник: [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-227) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001) · [vec3.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-221) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fcdf0c42f11f6bb4).

  <a id="reading-method-capi_fcdf0c42f11f6bb4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27027)

  **Форма вызова [`glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27027):**

  ```lm2
  math.linear\cglm\glms_vec3_norm2(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-214) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  Источник: [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-214) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001) · [vec3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-208) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c967c2f50ea74625).

  <a id="reading-method-capi_c967c2f50ea74625"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27033)

  **Форма вызова [`glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27033):**

  ```lm2
  math.linear\cglm\glms_vec3_norm_inf(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-266) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  Источник: [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-266) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001) · [vec3.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-260) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_11c27a1ccfc645d8).

  <a id="reading-method-capi_11c27a1ccfc645d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27039)

  **Форма вызова [`glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27039):**

  ```lm2
  math.linear\cglm\glms_vec3_norm_one(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  Источник: [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001) · [vec3.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-241) · [LMX adapter: math.lm2:27001](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27001)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_447f2dc6aa913e21).

  <a id="reading-method-capi_447f2dc6aa913e21"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26944)

  **Форма вызова [`glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26944):**

  ```lm2
  math.linear\cglm\glms_vec3_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-631) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  Источник: [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-631) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906) · [vec3.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-626) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80dfeaf4260e98a4).

  <a id="reading-method-capi_80dfeaf4260e98a4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L23928)

  **Форма вызова [`glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L23928):**

  ```lm2
  math.linear\cglm\glms_vec3_one()
  ```

  **Реализация в заголовке:** [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-181) · [LMX adapter: math.lm2:23923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23923)

  Источник: [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-181) · [LMX adapter: math.lm2:23923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23923)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acd7d0c799000898).

  <a id="reading-method-capi_acd7d0c799000898"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26950)

  **Форма вызова [`glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26950):**

  ```lm2
  math.linear\cglm\glms_vec3_ortho(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-825) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  Источник: [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-825) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906) · [vec3.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-820) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aa6d663e412c42b).

  <a id="reading-method-capi_9aa6d663e412c42b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L22001)

  **Форма вызова [`glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L22001):**

  ```lm2
  math.linear\cglm\glms_vec3_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-136) · [LMX adapter: math.lm2:21990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21990)

  Источник: [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-136) · [LMX adapter: math.lm2:21990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21990) · [vec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-130) · [LMX adapter: math.lm2:21990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b9bdef2c87f24b0).

  <a id="reading-method-capi_6b9bdef2c87f24b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L21826)

  **Форма вызова [`glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L21826):**

  ```lm2
  math.linear\cglm\glms_vec3_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-63) · [LMX adapter: math.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21820)

  Источник: [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-63) · [LMX adapter: math.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21820) · [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-63) · [LMX adapter: math.lm2:21820](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21820)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2593f727a7f0ba48).

  <a id="reading-method-capi_2593f727a7f0ba48"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26430)

  **Форма вызова [`glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26430):**

  ```lm2
  math.linear\cglm\glms_vec3_proj(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-740) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-740) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-734) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be54926ecdb05255).

  <a id="reading-method-capi_be54926ecdb05255"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27067)

  **Форма вызова [`glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27067):**

  ```lm2
  math.linear\cglm\glms_vec3_reflect(input_v input_n)
  ```

  **Реализация в заголовке:** [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1106) · [LMX adapter: math.lm2:27061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27061)

  Источник: [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1106) · [LMX adapter: math.lm2:27061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27061) · [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1106) · [LMX adapter: math.lm2:27061](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27061)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6012c5d681390d3f).

  <a id="reading-method-capi_6012c5d681390d3f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22407)

  **Форма вызова [`glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22407):**

  ```lm2
  math.linear\cglm\glms_vec3_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1128) · [LMX adapter: math.lm2:22393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22393)

  Источник: [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1128) · [LMX adapter: math.lm2:22393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22393) · [vec3.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1122) · [LMX adapter: math.lm2:22393](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22393)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6465146e9f7c047f).

  <a id="reading-method-capi_6465146e9f7c047f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L22173)

  **Форма вызова [`glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L22173):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate(input_v input_angle input_axis)
  ```

  **Реализация в заголовке:** [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-690) · [LMX adapter: math.lm2:22161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22161)

  Источник: [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-690) · [LMX adapter: math.lm2:22161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22161) · [vec3.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-685) · [LMX adapter: math.lm2:22161](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22161)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ca080b5dc2fc91b).

  <a id="reading-method-capi_8ca080b5dc2fc91b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16285)

  **Форма вызова [`glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16285):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate_m3(input_m input_v)
  ```

  **Реализация в заголовке:** [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-725) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16271)

  Источник: [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-725) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16271) · [vec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-719) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16271)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d382ed94a702531).

  <a id="reading-method-capi_7d382ed94a702531"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18935)

  **Форма вызова [`glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18935):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate_m4(input_m input_v)
  ```

  **Реализация в заголовке:** [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-710) · [LMX adapter: math.lm2:18928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18928)

  Источник: [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-710) · [LMX adapter: math.lm2:18928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18928) · [vec3.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-704) · [LMX adapter: math.lm2:18928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18928)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_08ba83d415aa8263).

  <a id="reading-method-capi_08ba83d415aa8263"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L22093)

  **Форма вызова [`glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L22093):**

  ```lm2
  math.linear\cglm\glms_vec3_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-354) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078)

  Источник: [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-354) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078) · [vec3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-349) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db6f55636e4ba507).

  <a id="reading-method-capi_db6f55636e4ba507"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22101)

  **Форма вызова [`glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22101):**

  ```lm2
  math.linear\cglm\glms_vec3_scale_as(input_v input_s)
  ```

  **Реализация в заголовке:** [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-369) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078)

  Источник: [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-369) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078) · [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-364) · [LMX adapter: math.lm2:22078](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22078)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a32456939283c54b).

  <a id="reading-method-capi_a32456939283c54b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26955)

  **Форма вызова [`glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26955):**

  ```lm2
  math.linear\cglm\glms_vec3_sign(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  Источник: [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906) · [vec3-ext.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-198) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4892e614cd8911e9).

  <a id="reading-method-capi_4892e614cd8911e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22366)

  **Форма вызова [`glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22366):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothinterp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-977) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  Источник: [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-977) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324) · [vec3.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-970) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70eaabf6b9ff3238).

  <a id="reading-method-capi_70eaabf6b9ff3238"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22376)

  **Форма вызова [`glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22376):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothinterpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-995) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  Источник: [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-995) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324) · [vec3.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-988) · [LMX adapter: math.lm2:22324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63a42aaf2f26ef01).

  <a id="reading-method-capi_63a42aaf2f26ef01"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L26700)

  **Форма вызова [`glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L26700):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothstep(input_edge0 input_edge1 input_x)
  ```

  **Реализация в заголовке:** [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-959) · [LMX adapter: math.lm2:26690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26690)

  Источник: [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-959) · [LMX adapter: math.lm2:26690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26690) · [vec3.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-952) · [LMX adapter: math.lm2:26690](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26690)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1ca0db4eaead2d4).

  <a id="reading-method-capi_e1ca0db4eaead2d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13604)

  **Форма вызова [`glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13604):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothstep_uni(input_edge0 input_edge1 input_x)
  ```

  **Реализация в заголовке:** [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-943) · [LMX adapter: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13593)

  Источник: [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-943) · [LMX adapter: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13593) · [vec3.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-936) · [LMX adapter: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13593)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aeb9bc2769a9f901).

  <a id="reading-method-capi_aeb9bc2769a9f901"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26960)

  **Форма вызова [`glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26960):**

  ```lm2
  math.linear\cglm\glms_vec3_sqrt(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  Источник: [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906) · [vec3-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-314) · [LMX adapter: math.lm2:26906](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26906)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5272e17235644426).

  <a id="reading-method-capi_5272e17235644426"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L26711)

  **Форма вызова [`glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L26711):**

  ```lm2
  math.linear\cglm\glms_vec3_step(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-927) · [LMX adapter: math.lm2:26704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26704)

  Источник: [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-927) · [LMX adapter: math.lm2:26704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26704) · [vec3.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-921) · [LMX adapter: math.lm2:26704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26704)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97a66ca75c1085ea).

  <a id="reading-method-capi_97a66ca75c1085ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L22041)

  **Форма вызова [`glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L22041):**

  ```lm2
  math.linear\cglm\glms_vec3_stepr(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:22032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22032)

  Источник: [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:22032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22032) · [vec3-ext.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-286) · [LMX adapter: math.lm2:22032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22032)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0aee1d251a510cc8).

  <a id="reading-method-capi_0aee1d251a510cc8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14045)

  **Форма вызова [`glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14045):**

  ```lm2
  math.linear\cglm\glms_vec3_steps(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:14036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14036)

  Источник: [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:14036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14036) · [vec3-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-270) · [LMX adapter: math.lm2:14036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1141915c61ce4ccd).

  <a id="reading-method-capi_1141915c61ce4ccd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26436)

  **Форма вызова [`glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26436):**

  ```lm2
  math.linear\cglm\glms_vec3_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-309) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  Источник: [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-309) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366) · [vec3.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-303) · [LMX adapter: math.lm2:26366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26366)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7478b4de59be2c7).

  <a id="reading-method-capi_f7478b4de59be2c7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26354)

  **Форма вызова [`glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26354):**

  ```lm2
  math.linear\cglm\glms_vec3_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-432) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-432) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-426) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f940d7137c01b67).

  <a id="reading-method-capi_1f940d7137c01b67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L22028)

  **Форма вызова [`glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L22028):**

  ```lm2
  math.linear\cglm\glms_vec3_subs(input_a input_s)
  ```

  **Реализация в заголовке:** [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006)

  Источник: [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006) · [vec3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-318) · [LMX adapter: math.lm2:22006](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22006)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ece61445a085bd7).

  <a id="reading-method-capi_4ece61445a085bd7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26362)

  **Форма вызова [`glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26362):**

  ```lm2
  math.linear\cglm\glms_vec3_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-512) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  Источник: [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-512) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282) · [vec3.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-506) · [LMX adapter: math.lm2:26282](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26282)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83971dc735e5c96a).

  <a id="reading-method-capi_83971dc735e5c96a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22199)

  **Форма вызова [`glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22199):**

  ```lm2
  math.linear\cglm\glms_vec3_swizzle(input_v input_mask)
  ```

  **Реализация в заголовке:** [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1059) · [LMX adapter: math.lm2:22192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22192)

  Источник: [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1059) · [LMX adapter: math.lm2:22192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22192) · [vec3.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1054) · [LMX adapter: math.lm2:22192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_417d81c980cd9d3d).

  <a id="reading-method-capi_417d81c980cd9d3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L20395)

  **Форма вызова [`glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L20395):**

  ```lm2
  math.linear\cglm\glms_vec3_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-153) · [LMX adapter: math.lm2:20384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20384)

  Источник: [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-153) · [LMX adapter: math.lm2:20384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20384) · [vec3.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-147) · [LMX adapter: math.lm2:20384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20384)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e23bc4d8c721dc66).

  <a id="reading-method-capi_e23bc4d8c721dc66"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L23933)

  **Форма вызова [`glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L23933):**

  ```lm2
  math.linear\cglm\glms_vec3_zero()
  ```

  **Реализация в заголовке:** [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-168) · [LMX adapter: math.lm2:23923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23923)

  Источник: [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-168) · [LMX adapter: math.lm2:23923](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23923)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7d2a6591338e2dc).

  <a id="reading-method-capi_b7d2a6591338e2dc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L33528)

  **Форма вызова [`vec3_add`](../../docs/core_catalog/bindings/math.lm2#L33528):**

  ```lm2
  math.linear\linmath\vec3_add(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8837e9f7a560dfec).

  <a id="reading-method-capi_8837e9f7a560dfec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L33493)

  **Форма вызова [`vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L33493):**

  ```lm2
  math.linear\linmath\vec3_dup(input_r input_src)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33487) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33487)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33487)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a86acfcb885e9437).

  <a id="reading-method-capi_a86acfcb885e9437"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_len`](../../docs/core_catalog/bindings/math.lm2#L33734)

  **Форма вызова [`vec3_len`](../../docs/core_catalog/bindings/math.lm2#L33734):**

  ```lm2
  math.linear\linmath\vec3_len(input_v)
  ```

  <a id="worked-capi_42d5cad74d4b3777"></a>
  **Пример на LMX · `vec3_len`**

  За две секунды объект сместился по трём осям на 2, 3 и 6 метров. Вектор shift хранит эти три числа.

  ```lm2
  float:
      metres := math.linear\linmath\vec3_len(shift), speed := metres / 2.0
  ```

  Длина перемещения равна 7 м. При прямолинейном движении средняя скорость равна 3,5 м/с.

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33729) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33729)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33729)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_42d5cad74d4b3777).

  <a id="reading-method-capi_42d5cad74d4b3777"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L33535)

  **Форма вызова [`vec3_max`](../../docs/core_catalog/bindings/math.lm2#L33535):**

  ```lm2
  math.linear\linmath\vec3_max(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_125370c9e087d9bb).

  <a id="reading-method-capi_125370c9e087d9bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L33542)

  **Форма вызова [`vec3_min`](../../docs/core_catalog/bindings/math.lm2#L33542):**

  ```lm2
  math.linear\linmath\vec3_min(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_cc37153428952ed4).

  <a id="reading-method-capi_cc37153428952ed4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L33549)

  **Форма вызова [`vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L33549):**

  ```lm2
  math.linear\linmath\vec3_mul_cross(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-74) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  Источник: [linmath.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-74) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_c2c0d25870ffffef).

  <a id="reading-method-capi_c2c0d25870ffffef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-linmath-triangle-normal"></a>
  **Площадь треугольника и нормаль поверхности**

  Дан треугольник A=(0,0,0), B=(3,0,0), C=(0,4,0). Векторное произведение AB×AC перпендикулярно его плоскости; половина длины этого вектора равна площади треугольника. Нормировка даёт направление поверхности.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathTriangleNormal:
      return: int
      run:
          math.linear\linmath\vec3:
              a := [0.0, 0.0, 0.0]
              b := [3.0, 0.0, 0.0]
              c := [0.0, 4.0, 0.0]
              ab := [0.0, 0.0, 0.0]
              ac := [0.0, 0.0, 0.0]
              cross := [0.0, 0.0, 0.0]
              normal := [0.0, 0.0, 0.0]
          math.linear\linmath\vec3_sub(ab b a)
          math.linear\linmath\vec3_sub(ac c a)
          math.linear\vec3_mul_cross(cross ab ac)
          area :float (0.5 * math.linear\vec3_len(cross))
          standard.assert(area > 0.0)
          math.linear\linmath\vec3_norm(normal cross)
          standard.assert(area = 6.0)
          standard.assert(normal[0] = 0.0)
          standard.assert(normal[1] = 0.0)
          standard.assert(normal[2] = 1.0)
          standard.puts("area = 6; normal = (0, 0, 1)")
          return: 0
  ```

  Площадь равна 6, единичная нормаль направлена вдоль положительной оси Z: (0,0,1). Порядок вершин определяет знак нормали.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.lm3&lang=ru&ref=main#line-1)

- [`math.linear\vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33725)

  **Форма вызова [`vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33725):**

  ```lm2
  math.linear\linmath\vec3_mul_inner(input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33719) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33719)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33719](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33719)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_02d076ab6e28e8e5).

  <a id="reading-method-capi_02d076ab6e28e8e5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L33503)

  **Форма вызова [`vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L33503):**

  ```lm2
  math.linear\linmath\vec3_norm(input_r input_v)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33497) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33497)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33497](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33497)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_d08e79c165afb3f4).

  <a id="reading-method-capi_d08e79c165afb3f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-linmath-unit-direction"></a>
  **Направление движения и один шаг**

  Объект находится в точке (1,2,3), цель — (4,6,3). Вычтем координаты, измерим расстояние и нормируем вектор: после нормировки его длина равна единице. Умножение на 2 задаст шаг длиной два метра.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathUnitDirection:
      return: int
      run:
          math.linear\linmath\vec3:
              start := [1.0, 2.0, 3.0]
              target := [4.0, 6.0, 3.0]
              difference := [0.0, 0.0, 0.0]
              direction := [0.0, 0.0, 0.0]
              step := [0.0, 0.0, 0.0]
          math.linear\linmath\vec3_sub(difference target start)
          distance :float math.linear\vec3_len(difference)
          standard.assert(distance > 0.0)
          math.linear\linmath\vec3_norm(direction difference)
          math.linear\linmath\vec3_scale(step direction 2.0)
          standard.assert(math.fabs(distance - 5.0) < 1e-6)
          standard.assert(math.fabs(math.linear\vec3_len(direction) - 1.0) < 1e-6)
          standard.assert(math.fabs(step[0] - 1.2) < 1e-6)
          standard.assert(math.fabs(step[1] - 1.6) < 1e-6)
          standard.puts("distance = 5; step = (1.2, 1.6, 0)")
          return: 0
  ```

  Расстояние до цели равно 5. Единичное направление — (0,6; 0,8; 0), а смещение на два метра — (1,2; 1,6; 0).

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=ru&ref=main#line-1)

- [`math.linear\linmath\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L33567)

  **Форма вызова [`vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L33567):**

  ```lm2
  math.linear\linmath\vec3_reflect(input_r input_v input_n)
  ```

  **Реализация в заголовке:** [linmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-81) · [LMX adapter: math.lm2:33560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33560)

  Источник: [linmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-81) · [LMX adapter: math.lm2:33560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33560)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_763aa2eac7af0f53).

  <a id="reading-method-capi_763aa2eac7af0f53"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-linmath-reflection"></a>
  **Отражение скорости от плоскости**

  Скорость (3,−4,0) направлена к горизонтальной плоскости. Её единичная нормаль равна (0,1,0). Отразим скорость относительно этой нормали и проверим, что длина вектора сохранилась.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathReflection:
      return: int
      run:
          math.linear\linmath\vec3:
              incoming := [3.0, -4.0, 0.0]
              normal := [0.0, 1.0, 0.0]
              reflected := [0.0, 0.0, 0.0]
          math.linear\linmath\vec3_reflect(reflected incoming normal)
          standard.assert(reflected[0] = 3.0)
          standard.assert(reflected[1] = 4.0)
          standard.assert(reflected[2] = 0.0)
          standard.assert(math.linear\vec3_len(reflected) = math.linear\vec3_len(incoming))
          standard.puts("reflected velocity = (3, 4, 0); speed = 5")
          return: 0
  ```

  После отражения скорость равна (3,4,0): составляющая вдоль плоскости не меняется, перпендикулярная меняет знак. Модуль скорости остаётся равным 5.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.lm3&lang=ru&ref=main#line-1)

- [`math.linear\linmath\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L33516)

  **Форма вызова [`vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L33516):**

  ```lm2
  math.linear\linmath\vec3_scale(input_r input_v input_s)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33508) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33508)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33508)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_47a40462dc5b626b).

  <a id="reading-method-capi_47a40462dc5b626b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L33556)

  **Форма вызова [`vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L33556):**

  ```lm2
  math.linear\linmath\vec3_sub(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33521](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33521)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_70258d73d1786e94).

  <a id="reading-method-capi_70258d73d1786e94"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest`, `r` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `dst`, `len`, `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math.linear\glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L22054)

  инициализировать vec4 с помощью vec3

  **Результат:** пункт назначения

  **Форма вызова [`glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L22054):**

  ```lm2
  math.linear\cglm\glms_vec4(input_v3 input_last)
  ```

  **Реализация в заголовке:** [vec4.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-105) · [LMX adapter: math.lm2:22045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22045)

  Источник: [vec4.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-96) · [LMX adapter: math.lm2:22045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22045) · [vec4.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-105) · [LMX adapter: math.lm2:22045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22045)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_27f5c2b409eddfd1).

  <a id="reading-method-capi_27f5c2b409eddfd1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L8645)

  **Форма вызова [`glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L8645):**

  ```lm2
  math.linear\cglm\glms_vec4_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (76)</summary>

  - [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-117) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-119) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-133) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-149) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-164) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-181) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-196) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-209) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-242) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-255) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-275) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-307) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-322) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-337) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-352) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-367) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-382) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-397) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-412) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-427) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-444) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-460) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-476) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-492) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-508) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-524) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-540) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-556) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-572) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-588) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-604) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-620) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-633) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-646) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-660) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-673) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-686) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-701) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-717) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-734) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-752) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-770) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-788) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-803) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-819) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-835) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-853) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-871) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-885) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-902) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-916) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-931) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)
  - [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-957) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)

  </details>

  Источник: [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-117) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638) · [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-117) · [LMX adapter: math.lm2:8638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8638)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54c8e81651d3b795).

  <a id="reading-method-capi_54c8e81651d3b795"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L28278)

  **Форма вызова [`glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L28278):**

  ```lm2
  math.linear\cglm\glms_vec4_abs(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-212) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d9ea45941771144).

  <a id="reading-method-capi_1d9ea45941771144"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L28111)

  **Форма вызова [`glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L28111):**

  ```lm2
  math.linear\cglm\glms_vec4_add(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-307) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  Источник: [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-307) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105) · [vec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-301) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46655c46060f2799).

  <a id="reading-method-capi_46655c46060f2799"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L28029)

  **Форма вызова [`glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L28029):**

  ```lm2
  math.linear\cglm\glms_vec4_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-444) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-444) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-438) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01e4f302652ce405).

  <a id="reading-method-capi_01e4f302652ce405"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23150)

  **Форма вызова [`glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23150):**

  ```lm2
  math.linear\cglm\glms_vec4_adds(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-322) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  Источник: [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-322) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142) · [vec4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-317) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13c146de46b41383).

  <a id="reading-method-capi_13c146de46b41383"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L28037)

  **Форма вызова [`glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L28037):**

  ```lm2
  math.linear\cglm\glms_vec4_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-556) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-556) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-550) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_427f29e8d8a301b4).

  <a id="reading-method-capi_427f29e8d8a301b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9757)

  **Форма вызова [`glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9757):**

  ```lm2
  math.linear\cglm\glms_vec4_broadcast(input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9752)

  Источник: [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9752) · [vec4-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-51) · [LMX adapter: math.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9752)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3eef1085c1f4019e).

  <a id="reading-method-capi_3eef1085c1f4019e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23202)

  **Форма вызова [`glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23202):**

  ```lm2
  math.linear\cglm\glms_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-717) · [LMX adapter: math.lm2:23191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23191)

  Источник: [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-717) · [LMX adapter: math.lm2:23191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23191) · [vec4.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-712) · [LMX adapter: math.lm2:23191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23191)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ac3660d5c4ae0bf).

  <a id="reading-method-capi_6ac3660d5c4ae0bf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L28283)

  **Форма вызова [`glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L28283):**

  ```lm2
  math.linear\cglm\glms_vec4_copy(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-133) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-133) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-128) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af10535fee7ffccb).

  <a id="reading-method-capi_af10535fee7ffccb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L28406)

  **Форма вызова [`glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L28406):**

  ```lm2
  math.linear\cglm\glms_vec4_copy3(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-119) · [LMX adapter: math.lm2:28401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28401)

  Источник: [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-119) · [LMX adapter: math.lm2:28401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28401) · [vec4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-114) · [LMX adapter: math.lm2:28401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28401)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2beb2f9d652fe428).

  <a id="reading-method-capi_2beb2f9d652fe428"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9341)

  **Форма вызова [`glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9341):**

  ```lm2
  math.linear\cglm\glms_vec4_cubic(input_s)
  ```

  **Реализация в заголовке:** [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-885) · [LMX adapter: math.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9335)

  Источник: [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-885) · [LMX adapter: math.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9335) · [vec4.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-880) · [LMX adapter: math.lm2:9335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9335)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d6116319278409f).

  <a id="reading-method-capi_0d6116319278409f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28173)

  **Форма вызова [`glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28173):**

  ```lm2
  math.linear\cglm\glms_vec4_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-660) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  Источник: [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-660) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165) · [vec4.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-654) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e63efaf7271d44c).

  <a id="reading-method-capi_8e63efaf7271d44c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28181)

  **Форма вызова [`glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28181):**

  ```lm2
  math.linear\cglm\glms_vec4_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-673) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  Источник: [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-673) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165) · [vec4.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-667) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_294c93075f40bf2f).

  <a id="reading-method-capi_294c93075f40bf2f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L28117)

  **Форма вызова [`glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L28117):**

  ```lm2
  math.linear\cglm\glms_vec4_div(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-412) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  Источник: [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-412) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105) · [vec4.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-406) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d90e3323b77c1682).

  <a id="reading-method-capi_d90e3323b77c1682"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23157)

  **Форма вызова [`glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23157):**

  ```lm2
  math.linear\cglm\glms_vec4_divs(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-427) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  Источник: [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-427) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142) · [vec4.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-422) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70977a8adeb5b6a6).

  <a id="reading-method-capi_70977a8adeb5b6a6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28189)

  **Форма вызова [`glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28189):**

  ```lm2
  math.linear\cglm\glms_vec4_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  Источник: [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165) · [vec4.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-218) · [LMX adapter: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6680cd0453d897).

  <a id="reading-method-capi_af6680cd0453d897"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23130)

  **Форма вызова [`glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23130):**

  ```lm2
  math.linear\cglm\glms_vec4_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:23122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23122)

  Источник: [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:23122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23122) · [vec4-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-79) · [LMX adapter: math.lm2:23122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c175fd04810136f9).

  <a id="reading-method-capi_c175fd04810136f9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28340)

  **Форма вызова [`glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28340):**

  ```lm2
  math.linear\cglm\glms_vec4_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334)

  Источник: [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334) · [vec4-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-103) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7733a4989a8db280).

  <a id="reading-method-capi_7733a4989a8db280"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23138)

  **Форма вызова [`glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23138):**

  ```lm2
  math.linear\cglm\glms_vec4_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:23122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23122)

  Источник: [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:23122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23122) · [vec4-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-91) · [LMX adapter: math.lm2:23122](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23122)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b215170bf6120e62).

  <a id="reading-method-capi_b215170bf6120e62"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28153)

  **Форма вызова [`glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28153):**

  ```lm2
  math.linear\cglm\glms_vec4_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:28145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28145)

  Источник: [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:28145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28145) · [vec4-ext.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-114) · [LMX adapter: math.lm2:28145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_018fb35803797cc3).

  <a id="reading-method-capi_018fb35803797cc3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28161)

  **Форма вызова [`glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28161):**

  ```lm2
  math.linear\cglm\glms_vec4_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:28145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28145)

  Источник: [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:28145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28145) · [vec4-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:28145](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b0185a5d109b64f).

  <a id="reading-method-capi_7b0185a5d109b64f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L9762)

  **Форма вызова [`glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L9762):**

  ```lm2
  math.linear\cglm\glms_vec4_fill(input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9752)

  Источник: [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9752) · [vec4-ext.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-65) · [LMX adapter: math.lm2:9752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9752)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d4f1c6608f8c3d5).

  <a id="reading-method-capi_9d4f1c6608f8c3d5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28289)

  **Форма вызова [`glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28289):**

  ```lm2
  math.linear\cglm\glms_vec4_floor(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4-ext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-240) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d5df7f7d5bf2b07).

  <a id="reading-method-capi_2d5df7f7d5bf2b07"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28294)

  **Форма вызова [`glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28294):**

  ```lm2
  math.linear\cglm\glms_vec4_fract(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-226) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f37d191e4f5840c).

  <a id="reading-method-capi_0f37d191e4f5840c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28365)

  **Форма вызова [`glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28365):**

  ```lm2
  math.linear\cglm\glms_vec4_hadd(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  Источник: [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360) · [vec4-ext.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-302) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2bcd7a61c374563d).

  <a id="reading-method-capi_2bcd7a61c374563d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28345)

  **Форма вызова [`glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28345):**

  ```lm2
  math.linear\cglm\glms_vec4_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334)

  Источник: [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334) · [vec4-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-173) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_55e814e3c32df070).

  <a id="reading-method-capi_55e814e3c32df070"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28350)

  **Форма вызова [`glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28350):**

  ```lm2
  math.linear\cglm\glms_vec4_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334)

  Источник: [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334) · [vec4-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-161) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a6c41a2d4f7ae72a).

  <a id="reading-method-capi_a6c41a2d4f7ae72a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28356)

  **Форма вызова [`glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28356):**

  ```lm2
  math.linear\cglm\glms_vec4_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334)

  Источник: [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334) · [vec4-ext.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-185) · [LMX adapter: math.lm2:28334](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28334)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c662d0ad5233cc42).

  <a id="reading-method-capi_c662d0ad5233cc42"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23293)

  **Форма вызова [`glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23293):**

  ```lm2
  math.linear\cglm\glms_vec4_lerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-734) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  Источник: [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-734) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285) · [vec4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-727) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8e851831a965a67).

  <a id="reading-method-capi_a8e851831a965a67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23303)

  **Форма вызова [`glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23303):**

  ```lm2
  math.linear\cglm\glms_vec4_lerpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-752) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  Источник: [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-752) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285) · [vec4.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-745) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4beb40d566cdf9da).

  <a id="reading-method-capi_4beb40d566cdf9da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L8777)

  **Форма вызова [`glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L8777):**

  ```lm2
  math.linear\cglm\glms_vec4_make(input_src)
  ```

  **Реализация в заголовке:** [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-916) · [LMX adapter: math.lm2:8771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8771)

  Источник: [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-916) · [LMX adapter: math.lm2:8771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8771) · [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-911) · [LMX adapter: math.lm2:8771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8771)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56f8abcb73f745dd).

  <a id="reading-method-capi_56f8abcb73f745dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28370)

  **Форма вызова [`glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28370):**

  ```lm2
  math.linear\cglm\glms_vec4_max(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  Источник: [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360) · [vec4-ext.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-138) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_276a6c75f330d127).

  <a id="reading-method-capi_276a6c75f330d127"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28045)

  **Форма вызова [`glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28045):**

  ```lm2
  math.linear\cglm\glms_vec4_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-508) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-508) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-502) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_916586b71e79405c).

  <a id="reading-method-capi_916586b71e79405c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28053)

  **Форма вызова [`glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28053):**

  ```lm2
  math.linear\cglm\glms_vec4_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-604) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-604) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-598) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f11e6beb2287b50c).

  <a id="reading-method-capi_f11e6beb2287b50c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28123)

  **Форма вызова [`glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28123):**

  ```lm2
  math.linear\cglm\glms_vec4_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-686) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  Источник: [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-686) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105) · [vec4.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-680) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4cbec78953bc1523).

  <a id="reading-method-capi_4cbec78953bc1523"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28375)

  **Форма вызова [`glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28375):**

  ```lm2
  math.linear\cglm\glms_vec4_min(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  Источник: [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360) · [vec4-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-149) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_daf2bb759f2534ee).

  <a id="reading-method-capi_daf2bb759f2534ee"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28061)

  **Форма вызова [`glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28061):**

  ```lm2
  math.linear\cglm\glms_vec4_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-524) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-524) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-518) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8db9d0bc295315de).

  <a id="reading-method-capi_8db9d0bc295315de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28069)

  **Форма вызова [`glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28069):**

  ```lm2
  math.linear\cglm\glms_vec4_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-620) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-620) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-614) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26f7bb65b5aad8d6).

  <a id="reading-method-capi_26f7bb65b5aad8d6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28129)

  **Форма вызова [`glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28129):**

  ```lm2
  math.linear\cglm\glms_vec4_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-701) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  Источник: [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-701) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105) · [vec4.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-695) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea14be68bb95ed8d).

  <a id="reading-method-capi_ea14be68bb95ed8d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23310)

  **Форма вызова [`glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23310):**

  ```lm2
  math.linear\cglm\glms_vec4_mix(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-770) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  Источник: [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-770) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285) · [vec4.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-763) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7043a5a1ddbec3).

  <a id="reading-method-capi_2c7043a5a1ddbec3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23320)

  **Форма вызова [`glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23320):**

  ```lm2
  math.linear\cglm\glms_vec4_mixc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-788) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  Источник: [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-788) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285) · [vec4.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-781) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93eddd8b10d58cc5).

  <a id="reading-method-capi_93eddd8b10d58cc5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23164)

  **Форма вызова [`glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23164):**

  ```lm2
  math.linear\cglm\glms_vec4_mods(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  Источник: [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142) · [vec4-ext.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-255) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_671df23399ffb399).

  <a id="reading-method-capi_671df23399ffb399"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28135)

  **Форма вызова [`glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28135):**

  ```lm2
  math.linear\cglm\glms_vec4_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-367) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  Источник: [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-367) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105) · [vec4.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-361) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_662af5ca4fb8c527).

  <a id="reading-method-capi_662af5ca4fb8c527"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28077)

  **Форма вызова [`glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28077):**

  ```lm2
  math.linear\cglm\glms_vec4_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-476) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-476) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-470) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4f11735530f7b317).

  <a id="reading-method-capi_4f11735530f7b317"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23218)

  **Форма вызова [`glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23218):**

  ```lm2
  math.linear\cglm\glms_vec4_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-492) · [LMX adapter: math.lm2:23207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23207)

  Источник: [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-492) · [LMX adapter: math.lm2:23207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23207) · [vec4.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-486) · [LMX adapter: math.lm2:23207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23207)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_572e70987b978fcb).

  <a id="reading-method-capi_572e70987b978fcb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28085)

  **Форма вызова [`glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28085):**

  ```lm2
  math.linear\cglm\glms_vec4_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-572) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-572) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-566) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_408f3f818c620321).

  <a id="reading-method-capi_408f3f818c620321"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23227)

  **Форма вызова [`glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23227):**

  ```lm2
  math.linear\cglm\glms_vec4_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-588) · [LMX adapter: math.lm2:23207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23207)

  Источник: [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-588) · [LMX adapter: math.lm2:23207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23207) · [vec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-582) · [LMX adapter: math.lm2:23207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23207)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f6eb55bdb15a714).

  <a id="reading-method-capi_9f6eb55bdb15a714"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28299)

  **Форма вызова [`glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28299):**

  ```lm2
  math.linear\cglm\glms_vec4_negate(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-633) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-633) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-628) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_30c3dcb9f7dda435).

  <a id="reading-method-capi_30c3dcb9f7dda435"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28380)

  **Форма вызова [`glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28380):**

  ```lm2
  math.linear\cglm\glms_vec4_norm(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-255) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  Источник: [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-255) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360) · [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-249) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_32f78ef6008d2a83).

  <a id="reading-method-capi_32f78ef6008d2a83"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28385)

  **Форма вызова [`glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28385):**

  ```lm2
  math.linear\cglm\glms_vec4_norm2(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-242) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  Источник: [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-242) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360) · [vec4.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-236) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_085409f124bbc9b2).

  <a id="reading-method-capi_085409f124bbc9b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28391)

  **Форма вызова [`glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28391):**

  ```lm2
  math.linear\cglm\glms_vec4_norm_inf(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  Источник: [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360) · [vec4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-288) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ff1bd9f338e226f).

  <a id="reading-method-capi_0ff1bd9f338e226f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28397)

  **Форма вызова [`glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28397):**

  ```lm2
  math.linear\cglm\glms_vec4_norm_one(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-275) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  Источник: [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-275) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360) · [vec4.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-269) · [LMX adapter: math.lm2:28360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_616efaab7da033d8).

  <a id="reading-method-capi_616efaab7da033d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28304)

  **Форма вызова [`glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28304):**

  ```lm2
  math.linear\cglm\glms_vec4_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-646) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-646) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-641) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8a40ba7f65a12b92).

  <a id="reading-method-capi_8a40ba7f65a12b92"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L23941)

  **Форма вызова [`glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L23941):**

  ```lm2
  math.linear\cglm\glms_vec4_one()
  ```

  **Реализация в заголовке:** [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-209) · [LMX adapter: math.lm2:23936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23936)

  Источник: [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-209) · [LMX adapter: math.lm2:23936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23936)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01b5b0075fe5a9b1).

  <a id="reading-method-capi_01b5b0075fe5a9b1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L23104)

  **Форма вызова [`glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L23104):**

  ```lm2
  math.linear\cglm\glms_vec4_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-164) · [LMX adapter: math.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23093)

  Источник: [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-164) · [LMX adapter: math.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23093) · [vec4.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-158) · [LMX adapter: math.lm2:23093](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23093)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bdac9e16d24d1ade).

  <a id="reading-method-capi_bdac9e16d24d1ade"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23059)

  **Форма вызова [`glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23059):**

  ```lm2
  math.linear\cglm\glms_vec4_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-49) · [LMX adapter: math.lm2:23053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23053)

  Источник: [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-49) · [LMX adapter: math.lm2:23053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23053) · [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-49) · [LMX adapter: math.lm2:23053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23053)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33d6f37709b8ea8c).

  <a id="reading-method-capi_33d6f37709b8ea8c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28418)

  **Форма вызова [`glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28418):**

  ```lm2
  math.linear\cglm\glms_vec4_reflect(input_v input_n)
  ```

  **Реализация в заголовке:** [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-931) · [LMX adapter: math.lm2:28410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28410)

  Источник: [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-931) · [LMX adapter: math.lm2:28410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28410) · [vec4.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-926) · [LMX adapter: math.lm2:28410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28410)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65bd5a8483d13b56).

  <a id="reading-method-capi_65bd5a8483d13b56"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23356)

  **Форма вызова [`glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23356):**

  ```lm2
  math.linear\cglm\glms_vec4_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-957) · [LMX adapter: math.lm2:23342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23342)

  Источник: [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-957) · [LMX adapter: math.lm2:23342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23342) · [vec4.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-951) · [LMX adapter: math.lm2:23342](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23342)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1c6d9f2d5d59a0a).

  <a id="reading-method-capi_a1c6d9f2d5d59a0a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23171)

  **Форма вызова [`glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23171):**

  ```lm2
  math.linear\cglm\glms_vec4_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-382) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  Источник: [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-382) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142) · [vec4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-377) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e02c443c1268995).

  <a id="reading-method-capi_8e02c443c1268995"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23179)

  **Форма вызова [`glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23179):**

  ```lm2
  math.linear\cglm\glms_vec4_scale_as(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-397) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  Источник: [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-397) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142) · [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-392) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8d060bcb2e21187).

  <a id="reading-method-capi_d8d060bcb2e21187"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28309)

  **Форма вызова [`glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28309):**

  ```lm2
  math.linear\cglm\glms_vec4_sign(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4-ext.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-198) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be421d73451d1514).

  <a id="reading-method-capi_be421d73451d1514"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23327)

  **Форма вызова [`glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23327):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothinterp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-853) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  Источник: [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-853) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285) · [vec4.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-846) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_88157b742b830365).

  <a id="reading-method-capi_88157b742b830365"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23337)

  **Форма вызова [`glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23337):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothinterpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-871) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  Источник: [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-871) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285) · [vec4.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-864) · [LMX adapter: math.lm2:23285](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23285)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56c0384e006f3acc).

  <a id="reading-method-capi_56c0384e006f3acc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28203)

  **Форма вызова [`glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28203):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothstep(input_edge0 input_edge1 input_x)
  ```

  **Реализация в заголовке:** [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-835) · [LMX adapter: math.lm2:28193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28193)

  Источник: [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-835) · [LMX adapter: math.lm2:28193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28193) · [vec4.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-828) · [LMX adapter: math.lm2:28193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a5cfa6b01507fc8).

  <a id="reading-method-capi_5a5cfa6b01507fc8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13642)

  **Форма вызова [`glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13642):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothstep_uni(input_edge0 input_edge1 input_x)
  ```

  **Реализация в заголовке:** [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-819) · [LMX adapter: math.lm2:13631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13631)

  Источник: [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-819) · [LMX adapter: math.lm2:13631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13631) · [vec4.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-812) · [LMX adapter: math.lm2:13631](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13631)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b59f6f5fc43aa827).

  <a id="reading-method-capi_b59f6f5fc43aa827"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28314)

  **Форма вызова [`glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28314):**

  ```lm2
  math.linear\cglm\glms_vec4_sqrt(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-314) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7b78e81fe02a142).

  <a id="reading-method-capi_e7b78e81fe02a142"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28214)

  **Форма вызова [`glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28214):**

  ```lm2
  math.linear\cglm\glms_vec4_step(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-803) · [LMX adapter: math.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28207)

  Источник: [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-803) · [LMX adapter: math.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28207) · [vec4.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-797) · [LMX adapter: math.lm2:28207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28207)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fafafa361d2a9394).

  <a id="reading-method-capi_fafafa361d2a9394"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23118)

  **Форма вызова [`glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23118):**

  ```lm2
  math.linear\cglm\glms_vec4_stepr(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:23109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23109)

  Источник: [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:23109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23109) · [vec4-ext.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-286) · [LMX adapter: math.lm2:23109](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73cd35ed819b0ecf).

  <a id="reading-method-capi_73cd35ed819b0ecf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14114)

  **Форма вызова [`glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14114):**

  ```lm2
  math.linear\cglm\glms_vec4_steps(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:14105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14105)

  Источник: [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:14105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14105) · [vec4-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-270) · [LMX adapter: math.lm2:14105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b08e3e9703584bc7).

  <a id="reading-method-capi_b08e3e9703584bc7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28141)

  **Форма вызова [`glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28141):**

  ```lm2
  math.linear\cglm\glms_vec4_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-337) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  Источник: [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-337) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105) · [vec4.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-331) · [LMX adapter: math.lm2:28105](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28105)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c0281075c8b536e).

  <a id="reading-method-capi_5c0281075c8b536e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28093)

  **Форма вызова [`glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28093):**

  ```lm2
  math.linear\cglm\glms_vec4_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-460) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-460) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-454) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1978ffdb355d18ad).

  <a id="reading-method-capi_1978ffdb355d18ad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23186)

  **Форма вызова [`glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23186):**

  ```lm2
  math.linear\cglm\glms_vec4_subs(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-352) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  Источник: [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-352) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142) · [vec4.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-347) · [LMX adapter: math.lm2:23142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ffe915afe5a40a9).

  <a id="reading-method-capi_3ffe915afe5a40a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28101)

  **Форма вызова [`glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28101):**

  ```lm2
  math.linear\cglm\glms_vec4_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-540) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  Источник: [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-540) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021) · [vec4.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-534) · [LMX adapter: math.lm2:28021](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28021)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5bd7857894331b0c).

  <a id="reading-method-capi_5bd7857894331b0c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23239)

  **Форма вызова [`glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23239):**

  ```lm2
  math.linear\cglm\glms_vec4_swizzle(input_v input_mask)
  ```

  **Реализация в заголовке:** [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-902) · [LMX adapter: math.lm2:23232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23232)

  Источник: [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-902) · [LMX adapter: math.lm2:23232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23232) · [vec4.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-897) · [LMX adapter: math.lm2:23232](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23232)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b92470433789006).

  <a id="reading-method-capi_8b92470433789006"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28319)

  **Форма вызова [`glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28319):**

  ```lm2
  math.linear\cglm\glms_vec4_ucopy(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-149) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  Источник: [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-149) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273) · [vec4.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-144) · [LMX adapter: math.lm2:28273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aeb715f0006a3bd4).

  <a id="reading-method-capi_aeb715f0006a3bd4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L22541)

  **Форма вызова [`glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L22541):**

  ```lm2
  math.linear\cglm\glms_vec4_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-181) · [LMX adapter: math.lm2:22530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22530)

  Источник: [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-181) · [LMX adapter: math.lm2:22530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22530) · [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-175) · [LMX adapter: math.lm2:22530](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22530)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_75ad7bcb0e66ab18).

  <a id="reading-method-capi_75ad7bcb0e66ab18"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L23946)

  **Форма вызова [`glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L23946):**

  ```lm2
  math.linear\cglm\glms_vec4_zero()
  ```

  **Реализация в заголовке:** [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-196) · [LMX adapter: math.lm2:23936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23936)

  Источник: [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-196) · [LMX adapter: math.lm2:23936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23936)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b45158c3464b936e).

  <a id="reading-method-capi_b45158c3464b936e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L33646)

  **Форма вызова [`vec4_add`](../../docs/core_catalog/bindings/math.lm2#L33646):**

  ```lm2
  math.linear\linmath\vec4_add(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_1054cdafabdcde67).

  <a id="reading-method-capi_1054cdafabdcde67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L33611)

  **Форма вызова [`vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L33611):**

  ```lm2
  math.linear\linmath\vec4_dup(input_r input_src)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33605) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33605)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33605](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33605)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_592e2f3698f98abf).

  <a id="reading-method-capi_592e2f3698f98abf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_len`](../../docs/core_catalog/bindings/math.lm2#L33754)

  **Форма вызова [`vec4_len`](../../docs/core_catalog/bindings/math.lm2#L33754):**

  ```lm2
  math.linear\linmath\vec4_len(input_v)
  ```

  <a id="worked-capi_fb32102f2f826c46"></a>
  **Пример на LMX · `vec4_len`**

  Измерим отклонение результата `vec4_len` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\linmath\vec4_len(v), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33749) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33749)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33749)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_fb32102f2f826c46).

  <a id="reading-method-capi_fb32102f2f826c46"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L33653)

  **Форма вызова [`vec4_max`](../../docs/core_catalog/bindings/math.lm2#L33653):**

  ```lm2
  math.linear\linmath\vec4_max(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_c2577f0dc927051e).

  <a id="reading-method-capi_c2577f0dc927051e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L33660)

  **Форма вызова [`vec4_min`](../../docs/core_catalog/bindings/math.lm2#L33660):**

  ```lm2
  math.linear\linmath\vec4_min(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_390b861e222afb84).

  <a id="reading-method-capi_390b861e222afb84"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L33667)

  **Форма вызова [`vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L33667):**

  ```lm2
  math.linear\linmath\vec4_mul_cross(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-89) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  Источник: [linmath.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-89) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_2e7fc4260d3a971f).

  <a id="reading-method-capi_2e7fc4260d3a971f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33745)

  **Форма вызова [`vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33745):**

  ```lm2
  math.linear\linmath\vec4_mul_inner(input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33739) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33739)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33739)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9b1fb88d351e0ac6).

  <a id="reading-method-capi_9b1fb88d351e0ac6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L33621)

  **Форма вызова [`vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L33621):**

  ```lm2
  math.linear\linmath\vec4_norm(input_r input_v)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33615) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33615)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33615)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9208b0b639fad5d1).

  <a id="reading-method-capi_9208b0b639fad5d1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L33685)

  **Форма вызова [`vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L33685):**

  ```lm2
  math.linear\linmath\vec4_reflect(input_r input_v input_n)
  ```

  **Реализация в заголовке:** [linmath.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-97) · [LMX adapter: math.lm2:33678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33678)

  Источник: [linmath.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-97) · [LMX adapter: math.lm2:33678](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33678)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_842a6b2a5bc01aa4).

  <a id="reading-method-capi_842a6b2a5bc01aa4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L33634)

  **Форма вызова [`vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L33634):**

  ```lm2
  math.linear\linmath\vec4_scale(input_r input_v input_s)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33626) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33626)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33626](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33626)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7ad0cbf141e70f42).

  <a id="reading-method-capi_7ad0cbf141e70f42"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L33674)

  **Форма вызова [`vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L33674):**

  ```lm2
  math.linear\linmath\vec4_sub(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33639)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8633c19e00659e77).

  <a id="reading-method-capi_8633c19e00659e77"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b` | Входные векторы `v2d`/`v3d` с компонентами Q16.16; в `mul_s` и `div_s` аргумент `b` — скаляр. |
| `dest` | Место для вектора результата. |
| `angle` | Угол поворота в радианах, также в Q16.16. |

- [`math.linear\v2d_add`](../../docs/core_catalog/bindings/math.lm2#L32778)

  Основная арифметика

  **Форма вызова [`v2d_add`](../../docs/core_catalog/bindings/math.lm2#L32778):**

  ```lm2
  math.linear\libfixmatrix\v2d_add(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-5)

  Источник: [fixvector2d.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-4) · [fixvector2d.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-13) · [LMX adapter: math.lm2:32770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32770)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_bb07c74937b31e4f).

  <a id="reading-method-capi_bb07c74937b31e4f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L32758)

  **Форма вызова [`v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L32758):**

  ```lm2
  math.linear\libfixmatrix\v2d_div_s(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-23)

  Источник: [fixvector2d.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-17) · [LMX adapter: math.lm2:32750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32750)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_fd8c7329fd804b48).

  <a id="reading-method-capi_fd8c7329fd804b48"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L32915)

  Скалярное произведение

  **Форма вызова [`v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L32915):**

  ```lm2
  math.linear\libfixmatrix\v2d_dot(input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-41)

  Источник: [fixvector2d.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-40) · [fixvector2d.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-23) · [LMX adapter: math.lm2:32908](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32908)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0200870c1a405c7c).

  <a id="reading-method-capi_0200870c1a405c7c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32765)

  **Форма вызова [`v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32765):**

  ```lm2
  math.linear\libfixmatrix\v2d_mul_s(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-17)

  Источник: [fixvector2d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-16) · [LMX adapter: math.lm2:32750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32750)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_cabe3f5691f8419f).

  <a id="reading-method-capi_cabe3f5691f8419f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L32904)

  Норма

  **Форма вызова [`v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L32904):**

  ```lm2
  math.linear\libfixmatrix\v2d_norm(input_a)
  ```

  <a id="worked-capi_116d8407d7e2e312"></a>
  **Пример на LMX · `v2d_norm`**

  Соберём входные данные для `v2d_norm` в одном описании метода.

  ```lm2
  ReadV2dNorm:
      const: a :@math.linear\libfixmatrix\v2d
      return: math.linear\libfixmatrix\fix16_t
      run:
          return: math.linear\libfixmatrix\v2d_norm(a)
  ```

  При вызове `run` получим значение типа `fix16_t`. Его можно передать следующему методу с таким же типом входа.

  **Реализация C:** [fixvector2d.c:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-30)

  Источник: [fixvector2d.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-29) · [fixvector2d.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-19) · [LMX adapter: math.lm2:32898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32898)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_116d8407d7e2e312).

  <a id="reading-method-capi_116d8407d7e2e312"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L32732)

  **Форма вызова [`v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L32732):**

  ```lm2
  math.linear\libfixmatrix\v2d_normalize(input_dest input_a)
  ```

  **Реализация C:** [fixvector2d.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-35)

  Источник: [fixvector2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-21) · [LMX adapter: math.lm2:32726](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32726)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_acaedb4ac69e43da).

  <a id="reading-method-capi_acaedb4ac69e43da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L32746)

  Вращение (положительное направление = против часовой стрелки, угол в радианах)

  **Форма вызова [`v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L32746):**

  ```lm2
  math.linear\libfixmatrix\v2d_rotate(input_dest input_a input_angle)
  ```

  **Реализация C:** [fixvector2d.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-47)

  Источник: [fixvector2d.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-46) · [fixvector2d.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-26) · [LMX adapter: math.lm2:32737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32737)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8e0f0da3ab9f40da).

  <a id="reading-method-capi_8e0f0da3ab9f40da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L32785)

  **Форма вызова [`v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L32785):**

  ```lm2
  math.linear\libfixmatrix\v2d_sub(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-11)

  Источник: [fixvector2d.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-15) · [LMX adapter: math.lm2:32770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32770)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_5c8c60e05182f6b8).

  <a id="reading-method-capi_5c8c60e05182f6b8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_add`](../../docs/core_catalog/bindings/math.lm2#L32854)

  Основная арифметика

  **Форма вызова [`v3d_add`](../../docs/core_catalog/bindings/math.lm2#L32854):**

  ```lm2
  math.linear\libfixmatrix\v3d_add(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-4)

  Источник: [fixvector3d.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-14) · [LMX adapter: math.lm2:32846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32846) · [fixvector3d.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-15) · [LMX adapter: math.lm2:32846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32846)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_001a2a64d8f1e3ef).

  <a id="reading-method-capi_001a2a64d8f1e3ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L32862)

  Перекрестное произведение

  **Форма вызова [`v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L32862):**

  ```lm2
  math.linear\libfixmatrix\v3d_cross(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-50)

  Источник: [fixvector3d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-49) · [fixvector3d.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-27) · [LMX adapter: math.lm2:32846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32846)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_b0f9f67632c9f374).

  <a id="reading-method-capi_b0f9f67632c9f374"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L32834)

  **Форма вызова [`v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L32834):**

  ```lm2
  math.linear\libfixmatrix\v3d_div_s(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-25)

  Источник: [fixvector3d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-18) · [LMX adapter: math.lm2:32826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32826)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_ad09d934997d9760).

  <a id="reading-method-capi_ad09d934997d9760"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L32937)

  Скалярное произведение

  **Форма вызова [`v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L32937):**

  ```lm2
  math.linear\libfixmatrix\v3d_dot(input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-44)

  Источник: [fixvector3d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-43) · [fixvector3d.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-24) · [LMX adapter: math.lm2:32930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32930)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_d2a7f51042d2c690).

  <a id="reading-method-capi_d2a7f51042d2c690"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32841)

  **Форма вызова [`v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32841):**

  ```lm2
  math.linear\libfixmatrix\v3d_mul_s(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-18)

  Источник: [fixvector3d.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-17) · [LMX adapter: math.lm2:32826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32826)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_2eca95d81c0327c1).

  <a id="reading-method-capi_2eca95d81c0327c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L32926)

  Норма

  **Форма вызова [`v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L32926):**

  ```lm2
  math.linear\libfixmatrix\v3d_norm(input_a)
  ```

  **Реализация C:** [fixvector3d.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-33)

  Источник: [fixvector3d.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-32) · [fixvector3d.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-20) · [LMX adapter: math.lm2:32920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32920)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_b0bf8822bf94a129).

  <a id="reading-method-capi_b0bf8822bf94a129"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L32821)

  **Форма вызова [`v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L32821):**

  ```lm2
  math.linear\libfixmatrix\v3d_normalize(input_dest input_a)
  ```

  **Реализация C:** [fixvector3d.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-38)

  Источник: [fixvector3d.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-22) · [LMX adapter: math.lm2:32815](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32815)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_41ba0c60e8b9e45e).

  <a id="reading-method-capi_41ba0c60e8b9e45e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L32869)

  **Форма вызова [`v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L32869):**

  ```lm2
  math.linear\libfixmatrix\v3d_sub(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-11)

  Источник: [fixvector3d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-16) · [LMX adapter: math.lm2:32846](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32846)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_9674cd49e2002f6a).

  <a id="reading-method-capi_9674cd49e2002f6a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="example-capi_0200870c1a405c7c"></a>
#### Пример на LMX · `v2d_dot`

Запишем векторы (1, 2) и (3, 4) в формате Q16.16. Для каждой координаты её целое представление в 65536 раз больше значения.

```lm2
DotProduct:
    const: first :@math.linear\libfixmatrix\v2d
    const: second :@math.linear\libfixmatrix\v2d
    return: math.linear\libfixmatrix\fix16_t
    run:
        return: math.linear\libfixmatrix\v2d_dot(first second)
```

Скалярное произведение равно 1 × 3 + 2 × 4, то есть 11. В том же формате результат записывается как 720896.

[`v2d_dot`](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0200870c1a405c7c) · [Исходные данные](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2#L50) · [Проверка вызова](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2#L63)

**Практические примеры**

- [Масштабирование точки матрицей](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#scenario-more_science_fixed_matrix_scale)

<a id="family-v2"></a>
### Векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Двухкомпонентные векторы `float`; скалярные произведения и нормы возвращают число. |
| `r` | Двухкомпонентный вектор для результата. |
| `s` | Скалярный множитель для масштабирования. |
| `src` | Исходные два компонента при копировании. |

- [`math.linear\linmath\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L33448)

  **Форма вызова [`vec2_add`](../../docs/core_catalog/bindings/math.lm2#L33448):**

  ```lm2
  math.linear\linmath\vec2_add(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7c57a17e3e2a4640).

  <a id="reading-method-capi_7c57a17e3e2a4640"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L33413)

  **Форма вызова [`vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L33413):**

  ```lm2
  math.linear\linmath\vec2_dup(input_r input_src)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33407) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33407)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33407](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33407)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_816ed4ecb7343a99).

  <a id="reading-method-capi_816ed4ecb7343a99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_len`](../../docs/core_catalog/bindings/math.lm2#L33714)

  **Форма вызова [`vec2_len`](../../docs/core_catalog/bindings/math.lm2#L33714):**

  ```lm2
  math.linear\linmath\vec2_len(input_v)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33709) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33709)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33709](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33709)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_5c0df10b87cda4a9).

  <a id="reading-method-capi_5c0df10b87cda4a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L33455)

  **Форма вызова [`vec2_max`](../../docs/core_catalog/bindings/math.lm2#L33455):**

  ```lm2
  math.linear\linmath\vec2_max(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6fe99029c7aadc88).

  <a id="reading-method-capi_6fe99029c7aadc88"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L33462)

  **Форма вызова [`vec2_min`](../../docs/core_catalog/bindings/math.lm2#L33462):**

  ```lm2
  math.linear\linmath\vec2_min(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_4526a73f6e67a342).

  <a id="reading-method-capi_4526a73f6e67a342"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33705)

  **Форма вызова [`vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33705):**

  ```lm2
  math.linear\linmath\vec2_mul_inner(input_a input_b)
  ```

  <a id="worked-capi_bef171615258660d"></a>
  **Пример на LMX · `vec2_mul_inner`**

  Вектор движения step равен (−3, 2), единичное направление east равно (1, 0). Найдём составляющую движения на восток.

  ```lm2
  along :float math.linear\linmath\vec2_mul_inner(step east)
  westward :int (along < 0.0)
  ```

  Проекция равна −3. Объект переместился на три единицы к западу.

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33699) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33699)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33699](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33699)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_bef171615258660d).

  <a id="reading-method-capi_bef171615258660d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L33423)

  **Форма вызова [`vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L33423):**

  ```lm2
  math.linear\linmath\vec2_norm(input_r input_v)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33417) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33417)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33417)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_36efb80671c9a764).

  <a id="reading-method-capi_36efb80671c9a764"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L33436)

  **Форма вызова [`vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L33436):**

  ```lm2
  math.linear\linmath\vec2_scale(input_r input_v input_s)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33428) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33428)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33428](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33428)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_39048a8e9f420dac).

  <a id="reading-method-capi_39048a8e9f420dac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L33469)

  **Форма вызова [`vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L33469):**

  ```lm2
  math.linear\linmath\vec2_sub(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33441)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_bb351ab02faf5012).

  <a id="reading-method-capi_bb351ab02faf5012"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="example-capi_5c0df10b87cda4a9"></a>
#### Пример на LMX · `vec2_len`

Из начальной точки нужно пройти на 3 единицы вправо и на 4 вверх. Вектор `displacement` содержит эти две координаты.

```lm2
RoundTrip:
    const: displacement :math.linear\linmath\vec2
    return: float
    run:
        distance :float math.linear\linmath\vec2_len(displacement)
        return: distance * 2.0
```

Прямое расстояние равно 5 по теореме Пифагора. Путь туда и обратно имеет длину 10.

[`vec2_len`](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_5c0df10b87cda4a9) · [Исходные данные](../../docs/core_catalog/bindings/base_linmath.help.lm2#L46) · [Проверка вызова](../../docs/core_catalog/bindings/base_linmath.help.lm2#L59)

**Практические примеры**

- [Поворот направления на четверть оборота](../../docs/core_catalog/bindings/help/base_linmath.ru.md#scenario-linmath-quaternion-turn)
- [Отражение скорости от плоскости](../../docs/core_catalog/bindings/help/base_linmath.ru.md#scenario-linmath-reflection)
- [Перенос точки и обратное преобразование](../../docs/core_catalog/bindings/help/base_linmath.ru.md#scenario-linmath-transform-roundtrip)
- [Площадь треугольника и нормаль поверхности](../../docs/core_catalog/bindings/help/base_linmath.ru.md#scenario-linmath-triangle-normal)
- [Направление движения и один шаг](../../docs/core_catalog/bindings/help/base_linmath.ru.md#scenario-linmath-unit-direction)
