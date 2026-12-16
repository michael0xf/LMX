# Векторы — 4

Векторы — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_linmath.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33083) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8587) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32320) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math.linear\glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26381)

  **Форма вызова [`glms_vec3_add`](../../docs/core_catalog/bindings/math.lm2#L26381):**

  ```lm2
  math.linear\cglm\glms_vec3_add(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-279) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-279) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-273) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_afdb952dac1fb0ff).

  <a id="reading-method-capi_afdb952dac1fb0ff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26291)

  **Форма вызова [`glms_vec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L26291):**

  ```lm2
  math.linear\cglm\glms_vec3_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-416) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-416) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-410) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93d42598e56a4cb4).

  <a id="reading-method-capi_93d42598e56a4cb4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L22015)

  **Форма вызова [`glms_vec3_adds`](../../docs/core_catalog/bindings/math.lm2#L22015):**

  ```lm2
  math.linear\cglm\glms_vec3_adds(input_a input_s)
  ```

  **Реализация в заголовке:** [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-294) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007)

  Источник: [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-294) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007) · [vec3.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-288) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e44afc3af439d13b).

  <a id="reading-method-capi_e44afc3af439d13b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26299)

  **Форма вызова [`glms_vec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L26299):**

  ```lm2
  math.linear\cglm\glms_vec3_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-528) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-528) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-522) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a95ede110c75f4ae).

  <a id="reading-method-capi_a95ede110c75f4ae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L26475)

  **Форма вызова [`glms_vec3_angle`](../../docs/core_catalog/bindings/math.lm2#L26475):**

  ```lm2
  math.linear\cglm\glms_vec3_angle(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-676) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  Источник: [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-676) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461) · [vec3.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-669) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5db5ce77f628c708).

  <a id="reading-method-capi_5db5ce77f628c708"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9744)

  **Форма вызова [`glms_vec3_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9744):**

  ```lm2
  math.linear\cglm\glms_vec3_broadcast(input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:9739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9739)

  Источник: [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:9739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9739) · [vec3-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-51) · [LMX adapter: math.lm2:9739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5100b4fe2335be03).

  <a id="reading-method-capi_5100b4fe2335be03"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26387)

  **Форма вызова [`glms_vec3_center`](../../docs/core_catalog/bindings/math.lm2#L26387):**

  ```lm2
  math.linear\cglm\glms_vec3_center(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-755) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-755) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-749) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_120f9129ee425b8a).

  <a id="reading-method-capi_120f9129ee425b8a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L22118)

  **Форма вызова [`glms_vec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L22118):**

  ```lm2
  math.linear\cglm\glms_vec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-841) · [LMX adapter: math.lm2:22107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22107)

  Источник: [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-841) · [LMX adapter: math.lm2:22107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22107) · [vec3.h:836](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-836) · [LMX adapter: math.lm2:22107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22107)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_640795a74f8dcace).

  <a id="reading-method-capi_640795a74f8dcace"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26393)

  **Форма вызова [`glms_vec3_cross`](../../docs/core_catalog/bindings/math.lm2#L26393):**

  ```lm2
  math.linear\cglm\glms_vec3_cross(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-645) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-645) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:639](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-639) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa0160b6c55fd47a).

  <a id="reading-method-capi_fa0160b6c55fd47a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26401)

  **Форма вызова [`glms_vec3_crossn`](../../docs/core_catalog/bindings/math.lm2#L26401):**

  ```lm2
  math.linear\cglm\glms_vec3_crossn(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-660) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-660) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-654) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_724967542cf61c90).

  <a id="reading-method-capi_724967542cf61c90"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L26483)

  **Форма вызова [`glms_vec3_distance`](../../docs/core_catalog/bindings/math.lm2#L26483):**

  ```lm2
  math.linear\cglm\glms_vec3_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-770) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  Источник: [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-770) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461) · [vec3.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-764) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_961cbe84d96fb96a).

  <a id="reading-method-capi_961cbe84d96fb96a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L26491)

  **Форма вызова [`glms_vec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L26491):**

  ```lm2
  math.linear\cglm\glms_vec3_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-783) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  Источник: [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-783) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461) · [vec3.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-777) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e16dfcf331dc195).

  <a id="reading-method-capi_2e16dfcf331dc195"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26407)

  **Форма вызова [`glms_vec3_div`](../../docs/core_catalog/bindings/math.lm2#L26407):**

  ```lm2
  math.linear\cglm\glms_vec3_div(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-384) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-384) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:378](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-378) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_14dfac36459d4640).

  <a id="reading-method-capi_14dfac36459d4640"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L22022)

  **Форма вызова [`glms_vec3_divs`](../../docs/core_catalog/bindings/math.lm2#L22022):**

  ```lm2
  math.linear\cglm\glms_vec3_divs(input_a input_s)
  ```

  **Реализация в заголовке:** [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-399) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007)

  Источник: [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-399) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007) · [vec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-393) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b49517fc0b7d023).

  <a id="reading-method-capi_2b49517fc0b7d023"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L26499)

  **Форма вызова [`glms_vec3_dot`](../../docs/core_catalog/bindings/math.lm2#L26499):**

  ```lm2
  math.linear\cglm\glms_vec3_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-197) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  Источник: [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-197) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461) · [vec3.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-190) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d2765ee91a77e5d).

  <a id="reading-method-capi_8d2765ee91a77e5d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L22067)

  **Форма вызова [`glms_vec3_eq`](../../docs/core_catalog/bindings/math.lm2#L22067):**

  ```lm2
  math.linear\cglm\glms_vec3_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:22059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22059)

  Источник: [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:22059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22059) · [vec3-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-79) · [LMX adapter: math.lm2:22059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22059)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_759f5512c85df775).

  <a id="reading-method-capi_759f5512c85df775"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26982)

  **Форма вызова [`glms_vec3_eq_all`](../../docs/core_catalog/bindings/math.lm2#L26982):**

  ```lm2
  math.linear\cglm\glms_vec3_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976)

  Источник: [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976) · [vec3-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-103) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_700dacd478f41fb0).

  <a id="reading-method-capi_700dacd478f41fb0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22075)

  **Форма вызова [`glms_vec3_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22075):**

  ```lm2
  math.linear\cglm\glms_vec3_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:22059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22059)

  Источник: [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:22059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22059) · [vec3-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-91) · [LMX adapter: math.lm2:22059](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22059)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b989948a0c2cdad).

  <a id="reading-method-capi_1b989948a0c2cdad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L26449)

  **Форма вызова [`glms_vec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L26449):**

  ```lm2
  math.linear\cglm\glms_vec3_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:26441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26441)

  Источник: [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:26441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26441) · [vec3-ext.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-114) · [LMX adapter: math.lm2:26441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26441)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb89d349ea7e326b).

  <a id="reading-method-capi_fb89d349ea7e326b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L26457)

  **Форма вызова [`glms_vec3_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L26457):**

  ```lm2
  math.linear\cglm\glms_vec3_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:26441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26441)

  Источник: [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:26441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26441) · [vec3-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:26441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26441)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e3667479674c32d4).

  <a id="reading-method-capi_e3667479674c32d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L26882)

  **Форма вызова [`glms_vec3_faceforward`](../../docs/core_catalog/bindings/math.lm2#L26882):**

  ```lm2
  math.linear\cglm\glms_vec3_faceforward(input_n input_v input_nref)
  ```

  **Реализация в заголовке:** [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1091) · [LMX adapter: math.lm2:26872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26872)

  Источник: [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1091) · [LMX adapter: math.lm2:26872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26872) · [vec3.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1084) · [LMX adapter: math.lm2:26872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26872)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b03dd6e40d302667).

  <a id="reading-method-capi_b03dd6e40d302667"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L9749)

  **Форма вызова [`glms_vec3_fill`](../../docs/core_catalog/bindings/math.lm2#L9749):**

  ```lm2
  math.linear\cglm\glms_vec3_fill(input_val)
  ```

  **Реализация в заголовке:** [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:9739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9739)

  Источник: [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:9739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9739) · [vec3-ext.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-65) · [LMX adapter: math.lm2:9739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d0075b8edd381e7).

  <a id="reading-method-capi_7d0075b8edd381e7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L26924)

  **Форма вызова [`glms_vec3_flipsign`](../../docs/core_catalog/bindings/math.lm2#L26924):**

  ```lm2
  math.linear\cglm\glms_vec3_flipsign(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-605) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-605) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3.h:600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-600) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c2ef8bda19c8ad00).

  <a id="reading-method-capi_c2ef8bda19c8ad00"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26930)

  **Форма вызова [`glms_vec3_floor`](../../docs/core_catalog/bindings/math.lm2#L26930):**

  ```lm2
  math.linear\cglm\glms_vec3_floor(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3-ext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-240) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_22aa4d62ce82de7b).

  <a id="reading-method-capi_22aa4d62ce82de7b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26935)

  **Форма вызова [`glms_vec3_fract`](../../docs/core_catalog/bindings/math.lm2#L26935):**

  ```lm2
  math.linear\cglm\glms_vec3_fract(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-226) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5c74962a3cf112c).

  <a id="reading-method-capi_b5c74962a3cf112c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27007)

  **Форма вызова [`glms_vec3_hadd`](../../docs/core_catalog/bindings/math.lm2#L27007):**

  ```lm2
  math.linear\cglm\glms_vec3_hadd(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  Источник: [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002) · [vec3-ext.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-302) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9843a9355c69a216).

  <a id="reading-method-capi_9843a9355c69a216"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26987)

  **Форма вызова [`glms_vec3_isinf`](../../docs/core_catalog/bindings/math.lm2#L26987):**

  ```lm2
  math.linear\cglm\glms_vec3_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976)

  Источник: [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976) · [vec3-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-173) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_486e9bb8ce63947f).

  <a id="reading-method-capi_486e9bb8ce63947f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26992)

  **Форма вызова [`glms_vec3_isnan`](../../docs/core_catalog/bindings/math.lm2#L26992):**

  ```lm2
  math.linear\cglm\glms_vec3_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976)

  Источник: [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976) · [vec3-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-161) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d4d48192e07841a).

  <a id="reading-method-capi_6d4d48192e07841a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26998)

  **Форма вызова [`glms_vec3_isvalid`](../../docs/core_catalog/bindings/math.lm2#L26998):**

  ```lm2
  math.linear\cglm\glms_vec3_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976)

  Источник: [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976) · [vec3-ext.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-185) · [LMX adapter: math.lm2:26976](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26976)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e801ef0a6731c47).

  <a id="reading-method-capi_8e801ef0a6731c47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22333)

  **Форма вызова [`glms_vec3_lerp`](../../docs/core_catalog/bindings/math.lm2#L22333):**

  ```lm2
  math.linear\cglm\glms_vec3_lerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-858) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  Источник: [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-858) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325) · [vec3.h:851](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-851) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_603fd5e3e8592841).

  <a id="reading-method-capi_603fd5e3e8592841"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22343)

  **Форма вызова [`glms_vec3_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22343):**

  ```lm2
  math.linear\cglm\glms_vec3_lerpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-876) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  Источник: [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-876) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325) · [vec3.h:869](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-869) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9463c2c6df32010b).

  <a id="reading-method-capi_9463c2c6df32010b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L8768)

  **Форма вызова [`glms_vec3_make`](../../docs/core_catalog/bindings/math.lm2#L8768):**

  ```lm2
  math.linear\cglm\glms_vec3_make(input_src)
  ```

  **Реализация в заголовке:** [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1073) · [LMX adapter: math.lm2:8762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8762)

  Источник: [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1073) · [LMX adapter: math.lm2:8762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8762) · [vec3.h:1068](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1068) · [LMX adapter: math.lm2:8762](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8762)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4aa2c8918fe88c1a).

  <a id="reading-method-capi_4aa2c8918fe88c1a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27012)

  **Форма вызова [`glms_vec3_max`](../../docs/core_catalog/bindings/math.lm2#L27012):**

  ```lm2
  math.linear\cglm\glms_vec3_max(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  Источник: [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002) · [vec3-ext.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-138) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56b8bc3ed632cc2e).

  <a id="reading-method-capi_56b8bc3ed632cc2e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26307)

  **Форма вызова [`glms_vec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L26307):**

  ```lm2
  math.linear\cglm\glms_vec3_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-480) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-480) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-474) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_948406e9b939550e).

  <a id="reading-method-capi_948406e9b939550e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26315)

  **Форма вызова [`glms_vec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L26315):**

  ```lm2
  math.linear\cglm\glms_vec3_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-576) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-576) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:570](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-570) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_067adbe0b9800114).

  <a id="reading-method-capi_067adbe0b9800114"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26413)

  **Форма вызова [`glms_vec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L26413):**

  ```lm2
  math.linear\cglm\glms_vec3_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-796) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-796) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:790](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-790) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6dd1b0411a0f8d16).

  <a id="reading-method-capi_6dd1b0411a0f8d16"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27017)

  **Форма вызова [`glms_vec3_min`](../../docs/core_catalog/bindings/math.lm2#L27017):**

  ```lm2
  math.linear\cglm\glms_vec3_min(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  Источник: [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002) · [vec3-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-149) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2550161eb11a13a).

  <a id="reading-method-capi_b2550161eb11a13a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26323)

  **Форма вызова [`glms_vec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L26323):**

  ```lm2
  math.linear\cglm\glms_vec3_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-496) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-496) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-490) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6597c9c3da13fd5a).

  <a id="reading-method-capi_6597c9c3da13fd5a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26331)

  **Форма вызова [`glms_vec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L26331):**

  ```lm2
  math.linear\cglm\glms_vec3_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-592) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-592) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:586](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-586) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_181998fe3b5aeaf4).

  <a id="reading-method-capi_181998fe3b5aeaf4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26419)

  **Форма вызова [`glms_vec3_minv`](../../docs/core_catalog/bindings/math.lm2#L26419):**

  ```lm2
  math.linear\cglm\glms_vec3_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-811) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-811) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:805](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-805) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_03046bf8b525759a).

  <a id="reading-method-capi_03046bf8b525759a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22350)

  **Форма вызова [`glms_vec3_mix`](../../docs/core_catalog/bindings/math.lm2#L22350):**

  ```lm2
  math.linear\cglm\glms_vec3_mix(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-894) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  Источник: [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-894) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325) · [vec3.h:887](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-887) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aabc04b2afaaff26).

  <a id="reading-method-capi_aabc04b2afaaff26"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22360)

  **Форма вызова [`glms_vec3_mixc`](../../docs/core_catalog/bindings/math.lm2#L22360):**

  ```lm2
  math.linear\cglm\glms_vec3_mixc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-912) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  Источник: [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-912) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325) · [vec3.h:905](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-905) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4215b3dbae26f87).

  <a id="reading-method-capi_e4215b3dbae26f87"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L22087)

  **Форма вызова [`glms_vec3_mods`](../../docs/core_catalog/bindings/math.lm2#L22087):**

  ```lm2
  math.linear\cglm\glms_vec3_mods(input_v input_s)
  ```

  **Реализация в заголовке:** [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079)

  Источник: [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079) · [vec3-ext.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-255) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23e15f500d04a4ed).

  <a id="reading-method-capi_23e15f500d04a4ed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L26425)

  **Форма вызова [`glms_vec3_mul`](../../docs/core_catalog/bindings/math.lm2#L26425):**

  ```lm2
  math.linear\cglm\glms_vec3_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-339) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-339) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-333) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d33174bc64d1280).

  <a id="reading-method-capi_1d33174bc64d1280"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26339)

  **Форма вызова [`glms_vec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L26339):**

  ```lm2
  math.linear\cglm\glms_vec3_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-448) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-448) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:442](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-442) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50c48be4132804bc).

  <a id="reading-method-capi_50c48be4132804bc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L22134)

  **Форма вызова [`glms_vec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L22134):**

  ```lm2
  math.linear\cglm\glms_vec3_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-464) · [LMX adapter: math.lm2:22123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22123)

  Источник: [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-464) · [LMX adapter: math.lm2:22123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22123) · [vec3.h:458](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-458) · [LMX adapter: math.lm2:22123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_34f9417bd4c3ed84).

  <a id="reading-method-capi_34f9417bd4c3ed84"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26347)

  **Форма вызова [`glms_vec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L26347):**

  ```lm2
  math.linear\cglm\glms_vec3_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-544) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-544) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-538) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ddcca4c953aa3d3).

  <a id="reading-method-capi_8ddcca4c953aa3d3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22143)

  **Форма вызова [`glms_vec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22143):**

  ```lm2
  math.linear\cglm\glms_vec3_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-560) · [LMX adapter: math.lm2:22123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22123)

  Источник: [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-560) · [LMX adapter: math.lm2:22123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22123) · [vec3.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-554) · [LMX adapter: math.lm2:22123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_baa40c9b3c5f919f).

  <a id="reading-method-capi_baa40c9b3c5f919f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26940)

  **Форма вызова [`glms_vec3_negate`](../../docs/core_catalog/bindings/math.lm2#L26940):**

  ```lm2
  math.linear\cglm\glms_vec3_negate(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-618) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-618) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3.h:613](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-613) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d731c5adf682a2e).

  <a id="reading-method-capi_2d731c5adf682a2e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27022)

  **Форма вызова [`glms_vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L27022):**

  ```lm2
  math.linear\cglm\glms_vec3_norm(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-227) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  Источник: [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-227) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002) · [vec3.h:221](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-221) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fcdf0c42f11f6bb4).

  <a id="reading-method-capi_fcdf0c42f11f6bb4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27028)

  **Форма вызова [`glms_vec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L27028):**

  ```lm2
  math.linear\cglm\glms_vec3_norm2(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-214) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  Источник: [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-214) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002) · [vec3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-208) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c967c2f50ea74625).

  <a id="reading-method-capi_c967c2f50ea74625"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27034)

  **Форма вызова [`glms_vec3_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27034):**

  ```lm2
  math.linear\cglm\glms_vec3_norm_inf(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-266) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  Источник: [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-266) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002) · [vec3.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-260) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_11c27a1ccfc645d8).

  <a id="reading-method-capi_11c27a1ccfc645d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27040)

  **Форма вызова [`glms_vec3_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27040):**

  ```lm2
  math.linear\cglm\glms_vec3_norm_one(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  Источник: [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002) · [vec3.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-241) · [LMX adapter: math.lm2:27002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_447f2dc6aa913e21).

  <a id="reading-method-capi_447f2dc6aa913e21"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26945)

  **Форма вызова [`glms_vec3_normalize`](../../docs/core_catalog/bindings/math.lm2#L26945):**

  ```lm2
  math.linear\cglm\glms_vec3_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-631) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-631) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3.h:626](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-626) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80dfeaf4260e98a4).

  <a id="reading-method-capi_80dfeaf4260e98a4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L23929)

  **Форма вызова [`glms_vec3_one`](../../docs/core_catalog/bindings/math.lm2#L23929):**

  ```lm2
  math.linear\cglm\glms_vec3_one()
  ```

  **Реализация в заголовке:** [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-181) · [LMX adapter: math.lm2:23924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23924)

  Источник: [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-181) · [LMX adapter: math.lm2:23924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23924)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_acd7d0c799000898).

  <a id="reading-method-capi_acd7d0c799000898"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26951)

  **Форма вызова [`glms_vec3_ortho`](../../docs/core_catalog/bindings/math.lm2#L26951):**

  ```lm2
  math.linear\cglm\glms_vec3_ortho(input_v)
  ```

  **Реализация в заголовке:** [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-825) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-825) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3.h:820](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-820) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aa6d663e412c42b).

  <a id="reading-method-capi_9aa6d663e412c42b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L22002)

  **Форма вызова [`glms_vec3_pack`](../../docs/core_catalog/bindings/math.lm2#L22002):**

  ```lm2
  math.linear\cglm\glms_vec3_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-136) · [LMX adapter: math.lm2:21991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21991)

  Источник: [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-136) · [LMX adapter: math.lm2:21991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21991) · [vec3.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-130) · [LMX adapter: math.lm2:21991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21991)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b9bdef2c87f24b0).

  <a id="reading-method-capi_6b9bdef2c87f24b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L21827)

  **Форма вызова [`glms_vec3_print`](../../docs/core_catalog/bindings/math.lm2#L21827):**

  ```lm2
  math.linear\cglm\glms_vec3_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-63) · [LMX adapter: math.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21821)

  Источник: [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-63) · [LMX adapter: math.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21821) · [io.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-63) · [LMX adapter: math.lm2:21821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21821)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2593f727a7f0ba48).

  <a id="reading-method-capi_2593f727a7f0ba48"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26431)

  **Форма вызова [`glms_vec3_proj`](../../docs/core_catalog/bindings/math.lm2#L26431):**

  ```lm2
  math.linear\cglm\glms_vec3_proj(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-740) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-740) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-734) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be54926ecdb05255).

  <a id="reading-method-capi_be54926ecdb05255"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27068)

  **Форма вызова [`glms_vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L27068):**

  ```lm2
  math.linear\cglm\glms_vec3_reflect(input_v input_n)
  ```

  **Реализация в заголовке:** [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1106) · [LMX adapter: math.lm2:27062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27062)

  Источник: [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1106) · [LMX adapter: math.lm2:27062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27062) · [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1106) · [LMX adapter: math.lm2:27062](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27062)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6012c5d681390d3f).

  <a id="reading-method-capi_6012c5d681390d3f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22408)

  **Форма вызова [`glms_vec3_refract`](../../docs/core_catalog/bindings/math.lm2#L22408):**

  ```lm2
  math.linear\cglm\glms_vec3_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1128) · [LMX adapter: math.lm2:22394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22394)

  Источник: [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1128) · [LMX adapter: math.lm2:22394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22394) · [vec3.h:1122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1122) · [LMX adapter: math.lm2:22394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6465146e9f7c047f).

  <a id="reading-method-capi_6465146e9f7c047f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L22174)

  **Форма вызова [`glms_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L22174):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate(input_v input_angle input_axis)
  ```

  **Реализация в заголовке:** [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-690) · [LMX adapter: math.lm2:22162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22162)

  Источник: [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-690) · [LMX adapter: math.lm2:22162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22162) · [vec3.h:685](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-685) · [LMX adapter: math.lm2:22162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22162)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ca080b5dc2fc91b).

  <a id="reading-method-capi_8ca080b5dc2fc91b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16286)

  **Форма вызова [`glms_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16286):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate_m3(input_m input_v)
  ```

  **Реализация в заголовке:** [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-725) · [LMX adapter: math.lm2:16272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16272)

  Источник: [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-725) · [LMX adapter: math.lm2:16272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16272) · [vec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-719) · [LMX adapter: math.lm2:16272](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16272)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7d382ed94a702531).

  <a id="reading-method-capi_7d382ed94a702531"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18936)

  **Форма вызова [`glms_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18936):**

  ```lm2
  math.linear\cglm\glms_vec3_rotate_m4(input_m input_v)
  ```

  **Реализация в заголовке:** [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-710) · [LMX adapter: math.lm2:18929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18929)

  Источник: [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-710) · [LMX adapter: math.lm2:18929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18929) · [vec3.h:704](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-704) · [LMX adapter: math.lm2:18929](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18929)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_08ba83d415aa8263).

  <a id="reading-method-capi_08ba83d415aa8263"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L22094)

  **Форма вызова [`glms_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L22094):**

  ```lm2
  math.linear\cglm\glms_vec3_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-354) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079)

  Источник: [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-354) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079) · [vec3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-349) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db6f55636e4ba507).

  <a id="reading-method-capi_db6f55636e4ba507"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22102)

  **Форма вызова [`glms_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22102):**

  ```lm2
  math.linear\cglm\glms_vec3_scale_as(input_v input_s)
  ```

  **Реализация в заголовке:** [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-369) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079)

  Источник: [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-369) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079) · [vec3.h:364](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-364) · [LMX adapter: math.lm2:22079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22079)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a32456939283c54b).

  <a id="reading-method-capi_a32456939283c54b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26956)

  **Форма вызова [`glms_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26956):**

  ```lm2
  math.linear\cglm\glms_vec3_sign(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3-ext.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-198) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4892e614cd8911e9).

  <a id="reading-method-capi_4892e614cd8911e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22367)

  **Форма вызова [`glms_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22367):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothinterp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-977) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  Источник: [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-977) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325) · [vec3.h:970](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-970) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70eaabf6b9ff3238).

  <a id="reading-method-capi_70eaabf6b9ff3238"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22377)

  **Форма вызова [`glms_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22377):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothinterpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-995) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  Источник: [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-995) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325) · [vec3.h:988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-988) · [LMX adapter: math.lm2:22325](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63a42aaf2f26ef01).

  <a id="reading-method-capi_63a42aaf2f26ef01"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L26701)

  **Форма вызова [`glms_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L26701):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothstep(input_edge0 input_edge1 input_x)
  ```

  **Реализация в заголовке:** [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-959) · [LMX adapter: math.lm2:26691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26691)

  Источник: [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-959) · [LMX adapter: math.lm2:26691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26691) · [vec3.h:952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-952) · [LMX adapter: math.lm2:26691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26691)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1ca0db4eaead2d4).

  <a id="reading-method-capi_e1ca0db4eaead2d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13605)

  **Форма вызова [`glms_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13605):**

  ```lm2
  math.linear\cglm\glms_vec3_smoothstep_uni(input_edge0 input_edge1 input_x)
  ```

  **Реализация в заголовке:** [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-943) · [LMX adapter: math.lm2:13594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13594)

  Источник: [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-943) · [LMX adapter: math.lm2:13594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13594) · [vec3.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-936) · [LMX adapter: math.lm2:13594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aeb9bc2769a9f901).

  <a id="reading-method-capi_aeb9bc2769a9f901"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26961)

  **Форма вызова [`glms_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26961):**

  ```lm2
  math.linear\cglm\glms_vec3_sqrt(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-314) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5272e17235644426).

  <a id="reading-method-capi_5272e17235644426"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L26712)

  **Форма вызова [`glms_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L26712):**

  ```lm2
  math.linear\cglm\glms_vec3_step(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-927) · [LMX adapter: math.lm2:26705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26705)

  Источник: [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-927) · [LMX adapter: math.lm2:26705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26705) · [vec3.h:921](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-921) · [LMX adapter: math.lm2:26705](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26705)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97a66ca75c1085ea).

  <a id="reading-method-capi_97a66ca75c1085ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L22042)

  **Форма вызова [`glms_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L22042):**

  ```lm2
  math.linear\cglm\glms_vec3_stepr(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:22033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22033)

  Источник: [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:22033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22033) · [vec3-ext.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-286) · [LMX adapter: math.lm2:22033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22033)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0aee1d251a510cc8).

  <a id="reading-method-capi_0aee1d251a510cc8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14046)

  **Форма вызова [`glms_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14046):**

  ```lm2
  math.linear\cglm\glms_vec3_steps(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14037)

  Источник: [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14037) · [vec3-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-270) · [LMX adapter: math.lm2:14037](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14037)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1141915c61ce4ccd).

  <a id="reading-method-capi_1141915c61ce4ccd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26437)

  **Форма вызова [`glms_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26437):**

  ```lm2
  math.linear\cglm\glms_vec3_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-309) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-309) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:303](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-303) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f7478b4de59be2c7).

  <a id="reading-method-capi_f7478b4de59be2c7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26355)

  **Форма вызова [`glms_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26355):**

  ```lm2
  math.linear\cglm\glms_vec3_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-432) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-432) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:426](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-426) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f940d7137c01b67).

  <a id="reading-method-capi_1f940d7137c01b67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L22029)

  **Форма вызова [`glms_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L22029):**

  ```lm2
  math.linear\cglm\glms_vec3_subs(input_a input_s)
  ```

  **Реализация в заголовке:** [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007)

  Источник: [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007) · [vec3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-318) · [LMX adapter: math.lm2:22007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22007)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ece61445a085bd7).

  <a id="reading-method-capi_4ece61445a085bd7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26363)

  **Форма вызова [`glms_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26363):**

  ```lm2
  math.linear\cglm\glms_vec3_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-512) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  Источник: [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-512) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283) · [vec3.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-506) · [LMX adapter: math.lm2:26283](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83971dc735e5c96a).

  <a id="reading-method-capi_83971dc735e5c96a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22200)

  **Форма вызова [`glms_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22200):**

  ```lm2
  math.linear\cglm\glms_vec3_swizzle(input_v input_mask)
  ```

  **Реализация в заголовке:** [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1059) · [LMX adapter: math.lm2:22193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22193)

  Источник: [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1059) · [LMX adapter: math.lm2:22193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22193) · [vec3.h:1054](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1054) · [LMX adapter: math.lm2:22193](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_417d81c980cd9d3d).

  <a id="reading-method-capi_417d81c980cd9d3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L20396)

  **Форма вызова [`glms_vec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L20396):**

  ```lm2
  math.linear\cglm\glms_vec3_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-153) · [LMX adapter: math.lm2:20385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20385)

  Источник: [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-153) · [LMX adapter: math.lm2:20385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20385) · [vec3.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-147) · [LMX adapter: math.lm2:20385](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20385)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e23bc4d8c721dc66).

  <a id="reading-method-capi_e23bc4d8c721dc66"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L23934)

  **Форма вызова [`glms_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L23934):**

  ```lm2
  math.linear\cglm\glms_vec3_zero()
  ```

  **Реализация в заголовке:** [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-168) · [LMX adapter: math.lm2:23924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23924)

  Источник: [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-168) · [LMX adapter: math.lm2:23924](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23924)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7d2a6591338e2dc).

  <a id="reading-method-capi_b7d2a6591338e2dc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_add`](../../docs/core_catalog/bindings/math.lm2#L33529)

  **Форма вызова [`vec3_add`](../../docs/core_catalog/bindings/math.lm2#L33529):**

  ```lm2
  math.linear\linmath\vec3_add(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8837e9f7a560dfec).

  <a id="reading-method-capi_8837e9f7a560dfec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L33494)

  **Форма вызова [`vec3_dup`](../../docs/core_catalog/bindings/math.lm2#L33494):**

  ```lm2
  math.linear\linmath\vec3_dup(input_r input_src)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33488) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33488)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33488](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33488)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a86acfcb885e9437).

  <a id="reading-method-capi_a86acfcb885e9437"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_len`](../../docs/core_catalog/bindings/math.lm2#L33735)

  **Форма вызова [`vec3_len`](../../docs/core_catalog/bindings/math.lm2#L33735):**

  ```lm2
  math.linear\linmath\vec3_len(input_v)
  ```

  <a id="worked-capi_42d5cad74d4b3777"></a>
  **Пример на LMX · `vec3_len`**

  За две секунды объект сместился по трём осям на 2, 3 и 6 метров. Вектор shift хранит эти три числа.

  ```lm2
  float: metres := math.linear\linmath\vec3_len(shift), speed := metres / 2.0
  ```

  Длина перемещения равна 7 м. При прямолинейном движении средняя скорость равна 3,5 м/с.

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33730) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33730)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33730)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_42d5cad74d4b3777).

  <a id="reading-method-capi_42d5cad74d4b3777"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_max`](../../docs/core_catalog/bindings/math.lm2#L33536)

  **Форма вызова [`vec3_max`](../../docs/core_catalog/bindings/math.lm2#L33536):**

  ```lm2
  math.linear\linmath\vec3_max(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_125370c9e087d9bb).

  <a id="reading-method-capi_125370c9e087d9bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_min`](../../docs/core_catalog/bindings/math.lm2#L33543)

  **Форма вызова [`vec3_min`](../../docs/core_catalog/bindings/math.lm2#L33543):**

  ```lm2
  math.linear\linmath\vec3_min(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_cc37153428952ed4).

  <a id="reading-method-capi_cc37153428952ed4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L33550)

  **Форма вызова [`vec3_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L33550):**

  ```lm2
  math.linear\linmath\vec3_mul_cross(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-74) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

  Источник: [linmath.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-74) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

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
          Standard\assert(area > 0.0)
          math.linear\linmath\vec3_norm(normal cross)
          Standard\assert(area = 6.0)
          Standard\assert(normal[0] = 0.0)
          Standard\assert(normal[1] = 0.0)
          Standard\assert(normal[2] = 1.0)
          Standard\puts("area = 6; normal = (0, 0, 1)")
          return: 0
  ```

  Площадь равна 6, единичная нормаль направлена вдоль положительной оси Z: (0,0,1). Порядок вершин определяет знак нормали.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-triangle-normal.lm3&lang=ru&ref=main#line-1)

- [`math.linear\vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33726)

  **Форма вызова [`vec3_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33726):**

  ```lm2
  math.linear\linmath\vec3_mul_inner(input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33720) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33720)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33720](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33720)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_02d076ab6e28e8e5).

  <a id="reading-method-capi_02d076ab6e28e8e5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L33504)

  **Форма вызова [`vec3_norm`](../../docs/core_catalog/bindings/math.lm2#L33504):**

  ```lm2
  math.linear\linmath\vec3_norm(input_r input_v)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33498) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33498)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33498)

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
          Standard\assert(distance > 0.0)
          math.linear\linmath\vec3_norm(direction difference)
          math.linear\linmath\vec3_scale(step direction 2.0)
          Standard\assert(math.fabs(distance - 5.0) < 1e-6)
          Standard\assert(math.fabs(math.linear\vec3_len(direction) - 1.0) < 1e-6)
          Standard\assert(math.fabs(step[0] - 1.2) < 1e-6)
          Standard\assert(math.fabs(step[1] - 1.6) < 1e-6)
          Standard\puts("distance = 5; step = (1.2, 1.6, 0)")
          return: 0
  ```

  Расстояние до цели равно 5. Единичное направление — (0,6; 0,8; 0), а смещение на два метра — (1,2; 1,6; 0).

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-unit-direction.lm3&lang=ru&ref=main#line-1)

- [`math.linear\linmath\vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L33568)

  **Форма вызова [`vec3_reflect`](../../docs/core_catalog/bindings/math.lm2#L33568):**

  ```lm2
  math.linear\linmath\vec3_reflect(input_r input_v input_n)
  ```

  **Реализация в заголовке:** [linmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-81) · [LMX adapter: math.lm2:33561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33561)

  Источник: [linmath.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-81) · [LMX adapter: math.lm2:33561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33561)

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
          Standard\assert(reflected[0] = 3.0)
          Standard\assert(reflected[1] = 4.0)
          Standard\assert(reflected[2] = 0.0)
          Standard\assert(math.linear\vec3_len(reflected) = math.linear\vec3_len(incoming))
          Standard\puts("reflected velocity = (3, 4, 0); speed = 5")
          return: 0
  ```

  После отражения скорость равна (3,4,0): составляющая вдоль плоскости не меняется, перпендикулярная меняет знак. Модуль скорости остаётся равным 5.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-reflection.lm3&lang=ru&ref=main#line-1)

- [`math.linear\linmath\vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L33517)

  **Форма вызова [`vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L33517):**

  ```lm2
  math.linear\linmath\vec3_scale(input_r input_v input_s)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33509) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33509)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33509](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33509)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_47a40462dc5b626b).

  <a id="reading-method-capi_47a40462dc5b626b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L33557)

  **Форма вызова [`vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L33557):**

  ```lm2
  math.linear\linmath\vec3_sub(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:71 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

  Источник: [linmath.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-71) · [LMX adapter: math.lm2:33522](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33522)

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

- [`math.linear\glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L22055)

  инициализировать vec4 с помощью vec3

  **Результат:** пункт назначения

  **Форма вызова [`glms_vec4`](../../docs/core_catalog/bindings/math.lm2#L22055):**

  ```lm2
  math.linear\cglm\glms_vec4(input_v3 input_last)
  ```

  **Реализация в заголовке:** [vec4.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-105) · [LMX adapter: math.lm2:22046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22046)

  Источник: [vec4.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-96) · [LMX adapter: math.lm2:22046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22046) · [vec4.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-105) · [LMX adapter: math.lm2:22046](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22046)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_27f5c2b409eddfd1).

  <a id="reading-method-capi_27f5c2b409eddfd1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L8646)

  **Форма вызова [`glms_vec4_`](../../docs/core_catalog/bindings/math.lm2#L8646):**

  ```lm2
  math.linear\cglm\glms_vec4_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (76)</summary>

  - [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-117) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-119) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-133) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-149) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-164) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-181) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-196) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-209) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-242) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-255) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-275) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-307) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-322) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-337) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-352) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-367) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-382) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-397) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-412) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-427) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-444) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-460) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-476) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-492) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-508) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-524) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-540) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-556) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-572) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-588) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-604) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-620) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-633) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-646) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-660) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-673) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-686) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-701) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-717) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-734) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-752) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-770) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-788) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-803) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-819) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-835) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-853) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-871) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-885) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-902) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-916) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-931) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)
  - [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-957) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)

  </details>

  Источник: [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-117) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639) · [applesimd.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-117) · [LMX adapter: math.lm2:8639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8639)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54c8e81651d3b795).

  <a id="reading-method-capi_54c8e81651d3b795"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L28279)

  **Форма вызова [`glms_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L28279):**

  ```lm2
  math.linear\cglm\glms_vec4_abs(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-212) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d9ea45941771144).

  <a id="reading-method-capi_1d9ea45941771144"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L28112)

  **Форма вызова [`glms_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L28112):**

  ```lm2
  math.linear\cglm\glms_vec4_add(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-307) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  Источник: [vec4.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-307) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106) · [vec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-301) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_46655c46060f2799).

  <a id="reading-method-capi_46655c46060f2799"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L28030)

  **Форма вызова [`glms_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L28030):**

  ```lm2
  math.linear\cglm\glms_vec4_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-444) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-444) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-438) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01e4f302652ce405).

  <a id="reading-method-capi_01e4f302652ce405"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23151)

  **Форма вызова [`glms_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23151):**

  ```lm2
  math.linear\cglm\glms_vec4_adds(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-322) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  Источник: [vec4.h:322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-322) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143) · [vec4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-317) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13c146de46b41383).

  <a id="reading-method-capi_13c146de46b41383"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L28038)

  **Форма вызова [`glms_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L28038):**

  ```lm2
  math.linear\cglm\glms_vec4_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-556) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-556) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:550](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-550) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_427f29e8d8a301b4).

  <a id="reading-method-capi_427f29e8d8a301b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9758)

  **Форма вызова [`glms_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L9758):**

  ```lm2
  math.linear\cglm\glms_vec4_broadcast(input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:9753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9753)

  Источник: [vec4-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:9753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9753) · [vec4-ext.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-51) · [LMX adapter: math.lm2:9753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9753)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3eef1085c1f4019e).

  <a id="reading-method-capi_3eef1085c1f4019e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23203)

  **Форма вызова [`glms_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23203):**

  ```lm2
  math.linear\cglm\glms_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-717) · [LMX adapter: math.lm2:23192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23192)

  Источник: [vec4.h:717](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-717) · [LMX adapter: math.lm2:23192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23192) · [vec4.h:712](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-712) · [LMX adapter: math.lm2:23192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ac3660d5c4ae0bf).

  <a id="reading-method-capi_6ac3660d5c4ae0bf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L28284)

  **Форма вызова [`glms_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L28284):**

  ```lm2
  math.linear\cglm\glms_vec4_copy(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-133) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-133) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-128) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af10535fee7ffccb).

  <a id="reading-method-capi_af10535fee7ffccb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L28407)

  **Форма вызова [`glms_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L28407):**

  ```lm2
  math.linear\cglm\glms_vec4_copy3(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-119) · [LMX adapter: math.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28402)

  Источник: [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-119) · [LMX adapter: math.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28402) · [vec4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-114) · [LMX adapter: math.lm2:28402](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28402)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2beb2f9d652fe428).

  <a id="reading-method-capi_2beb2f9d652fe428"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9342)

  **Форма вызова [`glms_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L9342):**

  ```lm2
  math.linear\cglm\glms_vec4_cubic(input_s)
  ```

  **Реализация в заголовке:** [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-885) · [LMX adapter: math.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9336)

  Источник: [vec4.h:885](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-885) · [LMX adapter: math.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9336) · [vec4.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-880) · [LMX adapter: math.lm2:9336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9336)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d6116319278409f).

  <a id="reading-method-capi_0d6116319278409f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28174)

  **Форма вызова [`glms_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28174):**

  ```lm2
  math.linear\cglm\glms_vec4_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-660) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166)

  Источник: [vec4.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-660) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166) · [vec4.h:654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-654) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e63efaf7271d44c).

  <a id="reading-method-capi_8e63efaf7271d44c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28182)

  **Форма вызова [`glms_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28182):**

  ```lm2
  math.linear\cglm\glms_vec4_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-673) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166)

  Источник: [vec4.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-673) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166) · [vec4.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-667) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_294c93075f40bf2f).

  <a id="reading-method-capi_294c93075f40bf2f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L28118)

  **Форма вызова [`glms_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L28118):**

  ```lm2
  math.linear\cglm\glms_vec4_div(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-412) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  Источник: [vec4.h:412](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-412) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106) · [vec4.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-406) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d90e3323b77c1682).

  <a id="reading-method-capi_d90e3323b77c1682"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23158)

  **Форма вызова [`glms_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23158):**

  ```lm2
  math.linear\cglm\glms_vec4_divs(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-427) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  Источник: [vec4.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-427) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143) · [vec4.h:422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-422) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70977a8adeb5b6a6).

  <a id="reading-method-capi_70977a8adeb5b6a6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28190)

  **Форма вызова [`glms_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28190):**

  ```lm2
  math.linear\cglm\glms_vec4_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166)

  Источник: [vec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166) · [vec4.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-218) · [LMX adapter: math.lm2:28166](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28166)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6680cd0453d897).

  <a id="reading-method-capi_af6680cd0453d897"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23131)

  **Форма вызова [`glms_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23131):**

  ```lm2
  math.linear\cglm\glms_vec4_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23123)

  Источник: [vec4-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23123) · [vec4-ext.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-79) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c175fd04810136f9).

  <a id="reading-method-capi_c175fd04810136f9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28341)

  **Форма вызова [`glms_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28341):**

  ```lm2
  math.linear\cglm\glms_vec4_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335)

  Источник: [vec4-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335) · [vec4-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-103) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7733a4989a8db280).

  <a id="reading-method-capi_7733a4989a8db280"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23139)

  **Форма вызова [`glms_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23139):**

  ```lm2
  math.linear\cglm\glms_vec4_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23123)

  Источник: [vec4-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23123) · [vec4-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-91) · [LMX adapter: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b215170bf6120e62).

  <a id="reading-method-capi_b215170bf6120e62"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28154)

  **Форма вызова [`glms_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28154):**

  ```lm2
  math.linear\cglm\glms_vec4_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:28146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28146)

  Источник: [vec4-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:28146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28146) · [vec4-ext.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-114) · [LMX adapter: math.lm2:28146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28146)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_018fb35803797cc3).

  <a id="reading-method-capi_018fb35803797cc3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28162)

  **Форма вызова [`glms_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28162):**

  ```lm2
  math.linear\cglm\glms_vec4_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:28146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28146)

  Источник: [vec4-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:28146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28146) · [vec4-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:28146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28146)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b0185a5d109b64f).

  <a id="reading-method-capi_7b0185a5d109b64f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L9763)

  **Форма вызова [`glms_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L9763):**

  ```lm2
  math.linear\cglm\glms_vec4_fill(input_val)
  ```

  **Реализация в заголовке:** [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:9753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9753)

  Источник: [vec4-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:9753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9753) · [vec4-ext.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-65) · [LMX adapter: math.lm2:9753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9753)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9d4f1c6608f8c3d5).

  <a id="reading-method-capi_9d4f1c6608f8c3d5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28290)

  **Форма вызова [`glms_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28290):**

  ```lm2
  math.linear\cglm\glms_vec4_floor(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4-ext.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-240) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d5df7f7d5bf2b07).

  <a id="reading-method-capi_2d5df7f7d5bf2b07"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28295)

  **Форма вызова [`glms_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28295):**

  ```lm2
  math.linear\cglm\glms_vec4_fract(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4-ext.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-226) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f37d191e4f5840c).

  <a id="reading-method-capi_0f37d191e4f5840c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28366)

  **Форма вызова [`glms_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28366):**

  ```lm2
  math.linear\cglm\glms_vec4_hadd(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  Источник: [vec4-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361) · [vec4-ext.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-302) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2bcd7a61c374563d).

  <a id="reading-method-capi_2bcd7a61c374563d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28346)

  **Форма вызова [`glms_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28346):**

  ```lm2
  math.linear\cglm\glms_vec4_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335)

  Источник: [vec4-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335) · [vec4-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-173) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_55e814e3c32df070).

  <a id="reading-method-capi_55e814e3c32df070"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28351)

  **Форма вызова [`glms_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28351):**

  ```lm2
  math.linear\cglm\glms_vec4_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335)

  Источник: [vec4-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335) · [vec4-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-161) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a6c41a2d4f7ae72a).

  <a id="reading-method-capi_a6c41a2d4f7ae72a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28357)

  **Форма вызова [`glms_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28357):**

  ```lm2
  math.linear\cglm\glms_vec4_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335)

  Источник: [vec4-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335) · [vec4-ext.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-185) · [LMX adapter: math.lm2:28335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28335)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c662d0ad5233cc42).

  <a id="reading-method-capi_c662d0ad5233cc42"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23294)

  **Форма вызова [`glms_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23294):**

  ```lm2
  math.linear\cglm\glms_vec4_lerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-734) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  Источник: [vec4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-734) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286) · [vec4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-727) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8e851831a965a67).

  <a id="reading-method-capi_a8e851831a965a67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23304)

  **Форма вызова [`glms_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23304):**

  ```lm2
  math.linear\cglm\glms_vec4_lerpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-752) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  Источник: [vec4.h:752](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-752) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286) · [vec4.h:745](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-745) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4beb40d566cdf9da).

  <a id="reading-method-capi_4beb40d566cdf9da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L8778)

  **Форма вызова [`glms_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L8778):**

  ```lm2
  math.linear\cglm\glms_vec4_make(input_src)
  ```

  **Реализация в заголовке:** [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-916) · [LMX adapter: math.lm2:8772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8772)

  Источник: [vec4.h:916](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-916) · [LMX adapter: math.lm2:8772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8772) · [vec4.h:911](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-911) · [LMX adapter: math.lm2:8772](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8772)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56f8abcb73f745dd).

  <a id="reading-method-capi_56f8abcb73f745dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28371)

  **Форма вызова [`glms_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28371):**

  ```lm2
  math.linear\cglm\glms_vec4_max(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  Источник: [vec4-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361) · [vec4-ext.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-138) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_276a6c75f330d127).

  <a id="reading-method-capi_276a6c75f330d127"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28046)

  **Форма вызова [`glms_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L28046):**

  ```lm2
  math.linear\cglm\glms_vec4_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-508) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:508](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-508) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:502](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-502) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_916586b71e79405c).

  <a id="reading-method-capi_916586b71e79405c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28054)

  **Форма вызова [`glms_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L28054):**

  ```lm2
  math.linear\cglm\glms_vec4_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-604) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:604](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-604) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:598](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-598) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f11e6beb2287b50c).

  <a id="reading-method-capi_f11e6beb2287b50c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28124)

  **Форма вызова [`glms_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L28124):**

  ```lm2
  math.linear\cglm\glms_vec4_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-686) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  Источник: [vec4.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-686) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106) · [vec4.h:680](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-680) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4cbec78953bc1523).

  <a id="reading-method-capi_4cbec78953bc1523"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28376)

  **Форма вызова [`glms_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28376):**

  ```lm2
  math.linear\cglm\glms_vec4_min(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  Источник: [vec4-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361) · [vec4-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-149) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_daf2bb759f2534ee).

  <a id="reading-method-capi_daf2bb759f2534ee"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28062)

  **Форма вызова [`glms_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L28062):**

  ```lm2
  math.linear\cglm\glms_vec4_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-524) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:524](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-524) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:518](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-518) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8db9d0bc295315de).

  <a id="reading-method-capi_8db9d0bc295315de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28070)

  **Форма вызова [`glms_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L28070):**

  ```lm2
  math.linear\cglm\glms_vec4_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-620) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:620](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-620) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-614) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26f7bb65b5aad8d6).

  <a id="reading-method-capi_26f7bb65b5aad8d6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28130)

  **Форма вызова [`glms_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28130):**

  ```lm2
  math.linear\cglm\glms_vec4_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-701) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  Источник: [vec4.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-701) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106) · [vec4.h:695](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-695) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea14be68bb95ed8d).

  <a id="reading-method-capi_ea14be68bb95ed8d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23311)

  **Форма вызова [`glms_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23311):**

  ```lm2
  math.linear\cglm\glms_vec4_mix(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-770) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  Источник: [vec4.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-770) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286) · [vec4.h:763](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-763) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7043a5a1ddbec3).

  <a id="reading-method-capi_2c7043a5a1ddbec3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23321)

  **Форма вызова [`glms_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23321):**

  ```lm2
  math.linear\cglm\glms_vec4_mixc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-788) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  Источник: [vec4.h:788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-788) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286) · [vec4.h:781](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-781) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93eddd8b10d58cc5).

  <a id="reading-method-capi_93eddd8b10d58cc5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23165)

  **Форма вызова [`glms_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23165):**

  ```lm2
  math.linear\cglm\glms_vec4_mods(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  Источник: [vec4-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143) · [vec4-ext.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-255) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_671df23399ffb399).

  <a id="reading-method-capi_671df23399ffb399"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28136)

  **Форма вызова [`glms_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28136):**

  ```lm2
  math.linear\cglm\glms_vec4_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-367) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  Источник: [vec4.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-367) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106) · [vec4.h:361](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-361) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_662af5ca4fb8c527).

  <a id="reading-method-capi_662af5ca4fb8c527"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28078)

  **Форма вызова [`glms_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28078):**

  ```lm2
  math.linear\cglm\glms_vec4_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-476) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:476](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-476) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:470](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-470) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4f11735530f7b317).

  <a id="reading-method-capi_4f11735530f7b317"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23219)

  **Форма вызова [`glms_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23219):**

  ```lm2
  math.linear\cglm\glms_vec4_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-492) · [LMX adapter: math.lm2:23208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23208)

  Источник: [vec4.h:492](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-492) · [LMX adapter: math.lm2:23208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23208) · [vec4.h:486](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-486) · [LMX adapter: math.lm2:23208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_572e70987b978fcb).

  <a id="reading-method-capi_572e70987b978fcb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28086)

  **Форма вызова [`glms_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28086):**

  ```lm2
  math.linear\cglm\glms_vec4_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-572) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:572](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-572) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-566) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_408f3f818c620321).

  <a id="reading-method-capi_408f3f818c620321"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23228)

  **Форма вызова [`glms_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23228):**

  ```lm2
  math.linear\cglm\glms_vec4_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-588) · [LMX adapter: math.lm2:23208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23208)

  Источник: [vec4.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-588) · [LMX adapter: math.lm2:23208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23208) · [vec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-582) · [LMX adapter: math.lm2:23208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f6eb55bdb15a714).

  <a id="reading-method-capi_9f6eb55bdb15a714"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28300)

  **Форма вызова [`glms_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28300):**

  ```lm2
  math.linear\cglm\glms_vec4_negate(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-633) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-633) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-628) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_30c3dcb9f7dda435).

  <a id="reading-method-capi_30c3dcb9f7dda435"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28381)

  **Форма вызова [`glms_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28381):**

  ```lm2
  math.linear\cglm\glms_vec4_norm(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-255) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  Источник: [vec4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-255) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361) · [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-249) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_32f78ef6008d2a83).

  <a id="reading-method-capi_32f78ef6008d2a83"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28386)

  **Форма вызова [`glms_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28386):**

  ```lm2
  math.linear\cglm\glms_vec4_norm2(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-242) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  Источник: [vec4.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-242) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361) · [vec4.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-236) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_085409f124bbc9b2).

  <a id="reading-method-capi_085409f124bbc9b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28392)

  **Форма вызова [`glms_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28392):**

  ```lm2
  math.linear\cglm\glms_vec4_norm_inf(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  Источник: [vec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361) · [vec4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-288) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ff1bd9f338e226f).

  <a id="reading-method-capi_0ff1bd9f338e226f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28398)

  **Форма вызова [`glms_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28398):**

  ```lm2
  math.linear\cglm\glms_vec4_norm_one(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-275) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  Источник: [vec4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-275) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361) · [vec4.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-269) · [LMX adapter: math.lm2:28361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_616efaab7da033d8).

  <a id="reading-method-capi_616efaab7da033d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28305)

  **Форма вызова [`glms_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28305):**

  ```lm2
  math.linear\cglm\glms_vec4_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-646) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4.h:646](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-646) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4.h:641](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-641) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8a40ba7f65a12b92).

  <a id="reading-method-capi_8a40ba7f65a12b92"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L23942)

  **Форма вызова [`glms_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L23942):**

  ```lm2
  math.linear\cglm\glms_vec4_one()
  ```

  **Реализация в заголовке:** [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-209) · [LMX adapter: math.lm2:23937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23937)

  Источник: [vec4.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-209) · [LMX adapter: math.lm2:23937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23937)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01b5b0075fe5a9b1).

  <a id="reading-method-capi_01b5b0075fe5a9b1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L23105)

  **Форма вызова [`glms_vec4_pack`](../../docs/core_catalog/bindings/math.lm2#L23105):**

  ```lm2
  math.linear\cglm\glms_vec4_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-164) · [LMX adapter: math.lm2:23094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23094)

  Источник: [vec4.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-164) · [LMX adapter: math.lm2:23094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23094) · [vec4.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-158) · [LMX adapter: math.lm2:23094](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23094)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bdac9e16d24d1ade).

  <a id="reading-method-capi_bdac9e16d24d1ade"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23060)

  **Форма вызова [`glms_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23060):**

  ```lm2
  math.linear\cglm\glms_vec4_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-49) · [LMX adapter: math.lm2:23054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23054)

  Источник: [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-49) · [LMX adapter: math.lm2:23054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23054) · [io.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-49) · [LMX adapter: math.lm2:23054](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23054)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33d6f37709b8ea8c).

  <a id="reading-method-capi_33d6f37709b8ea8c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28419)

  **Форма вызова [`glms_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28419):**

  ```lm2
  math.linear\cglm\glms_vec4_reflect(input_v input_n)
  ```

  **Реализация в заголовке:** [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-931) · [LMX adapter: math.lm2:28411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28411)

  Источник: [vec4.h:931](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-931) · [LMX adapter: math.lm2:28411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28411) · [vec4.h:926](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-926) · [LMX adapter: math.lm2:28411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28411)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65bd5a8483d13b56).

  <a id="reading-method-capi_65bd5a8483d13b56"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23357)

  **Форма вызова [`glms_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23357):**

  ```lm2
  math.linear\cglm\glms_vec4_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-957) · [LMX adapter: math.lm2:23343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23343)

  Источник: [vec4.h:957](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-957) · [LMX adapter: math.lm2:23343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23343) · [vec4.h:951](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-951) · [LMX adapter: math.lm2:23343](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23343)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1c6d9f2d5d59a0a).

  <a id="reading-method-capi_a1c6d9f2d5d59a0a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23172)

  **Форма вызова [`glms_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23172):**

  ```lm2
  math.linear\cglm\glms_vec4_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-382) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  Источник: [vec4.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-382) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143) · [vec4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-377) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e02c443c1268995).

  <a id="reading-method-capi_8e02c443c1268995"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23180)

  **Форма вызова [`glms_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23180):**

  ```lm2
  math.linear\cglm\glms_vec4_scale_as(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-397) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  Источник: [vec4.h:397](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-397) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143) · [vec4.h:392](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-392) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8d060bcb2e21187).

  <a id="reading-method-capi_d8d060bcb2e21187"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28310)

  **Форма вызова [`glms_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28310):**

  ```lm2
  math.linear\cglm\glms_vec4_sign(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4-ext.h:198](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-198) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be421d73451d1514).

  <a id="reading-method-capi_be421d73451d1514"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23328)

  **Форма вызова [`glms_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23328):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothinterp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-853) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  Источник: [vec4.h:853](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-853) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286) · [vec4.h:846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-846) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_88157b742b830365).

  <a id="reading-method-capi_88157b742b830365"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23338)

  **Форма вызова [`glms_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23338):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothinterpc(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-871) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  Источник: [vec4.h:871](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-871) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286) · [vec4.h:864](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-864) · [LMX adapter: math.lm2:23286](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23286)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56c0384e006f3acc).

  <a id="reading-method-capi_56c0384e006f3acc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28204)

  **Форма вызова [`glms_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28204):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothstep(input_edge0 input_edge1 input_x)
  ```

  **Реализация в заголовке:** [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-835) · [LMX adapter: math.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28194)

  Источник: [vec4.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-835) · [LMX adapter: math.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28194) · [vec4.h:828](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-828) · [LMX adapter: math.lm2:28194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a5cfa6b01507fc8).

  <a id="reading-method-capi_5a5cfa6b01507fc8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13643)

  **Форма вызова [`glms_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13643):**

  ```lm2
  math.linear\cglm\glms_vec4_smoothstep_uni(input_edge0 input_edge1 input_x)
  ```

  **Реализация в заголовке:** [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-819) · [LMX adapter: math.lm2:13632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13632)

  Источник: [vec4.h:819](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-819) · [LMX adapter: math.lm2:13632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13632) · [vec4.h:812](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-812) · [LMX adapter: math.lm2:13632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b59f6f5fc43aa827).

  <a id="reading-method-capi_b59f6f5fc43aa827"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28315)

  **Форма вызова [`glms_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28315):**

  ```lm2
  math.linear\cglm\glms_vec4_sqrt(input_v)
  ```

  **Реализация в заголовке:** [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4-ext.h:314](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-314) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7b78e81fe02a142).

  <a id="reading-method-capi_e7b78e81fe02a142"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28215)

  **Форма вызова [`glms_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28215):**

  ```lm2
  math.linear\cglm\glms_vec4_step(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-803) · [LMX adapter: math.lm2:28208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28208)

  Источник: [vec4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-803) · [LMX adapter: math.lm2:28208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28208) · [vec4.h:797](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-797) · [LMX adapter: math.lm2:28208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fafafa361d2a9394).

  <a id="reading-method-capi_fafafa361d2a9394"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23119)

  **Форма вызова [`glms_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23119):**

  ```lm2
  math.linear\cglm\glms_vec4_stepr(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:23110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23110)

  Источник: [vec4-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:23110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23110) · [vec4-ext.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-286) · [LMX adapter: math.lm2:23110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23110)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_73cd35ed819b0ecf).

  <a id="reading-method-capi_73cd35ed819b0ecf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14115)

  **Форма вызова [`glms_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14115):**

  ```lm2
  math.linear\cglm\glms_vec4_steps(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:14106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14106)

  Источник: [vec4-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:14106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14106) · [vec4-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4-ext.h&lang=ru#line-270) · [LMX adapter: math.lm2:14106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b08e3e9703584bc7).

  <a id="reading-method-capi_b08e3e9703584bc7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28142)

  **Форма вызова [`glms_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28142):**

  ```lm2
  math.linear\cglm\glms_vec4_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-337) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  Источник: [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-337) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106) · [vec4.h:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-331) · [LMX adapter: math.lm2:28106](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28106)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c0281075c8b536e).

  <a id="reading-method-capi_5c0281075c8b536e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28094)

  **Форма вызова [`glms_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28094):**

  ```lm2
  math.linear\cglm\glms_vec4_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-460) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-460) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-454) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1978ffdb355d18ad).

  <a id="reading-method-capi_1978ffdb355d18ad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23187)

  **Форма вызова [`glms_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23187):**

  ```lm2
  math.linear\cglm\glms_vec4_subs(input_v input_s)
  ```

  **Реализация в заголовке:** [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-352) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  Источник: [vec4.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-352) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143) · [vec4.h:347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-347) · [LMX adapter: math.lm2:23143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3ffe915afe5a40a9).

  <a id="reading-method-capi_3ffe915afe5a40a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28102)

  **Форма вызова [`glms_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28102):**

  ```lm2
  math.linear\cglm\glms_vec4_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-540) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  Источник: [vec4.h:540](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-540) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022) · [vec4.h:534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-534) · [LMX adapter: math.lm2:28022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5bd7857894331b0c).

  <a id="reading-method-capi_5bd7857894331b0c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23240)

  **Форма вызова [`glms_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23240):**

  ```lm2
  math.linear\cglm\glms_vec4_swizzle(input_v input_mask)
  ```

  **Реализация в заголовке:** [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-902) · [LMX adapter: math.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23233)

  Источник: [vec4.h:902](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-902) · [LMX adapter: math.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23233) · [vec4.h:897](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-897) · [LMX adapter: math.lm2:23233](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23233)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b92470433789006).

  <a id="reading-method-capi_8b92470433789006"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28320)

  **Форма вызова [`glms_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28320):**

  ```lm2
  math.linear\cglm\glms_vec4_ucopy(input_v)
  ```

  **Реализация в заголовке:** [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-149) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  Источник: [vec4.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-149) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274) · [vec4.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-144) · [LMX adapter: math.lm2:28274](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28274)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aeb715f0006a3bd4).

  <a id="reading-method-capi_aeb715f0006a3bd4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L22542)

  **Форма вызова [`glms_vec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L22542):**

  ```lm2
  math.linear\cglm\glms_vec4_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-181) · [LMX adapter: math.lm2:22531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22531)

  Источник: [vec4.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-181) · [LMX adapter: math.lm2:22531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22531) · [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-175) · [LMX adapter: math.lm2:22531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22531)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_75ad7bcb0e66ab18).

  <a id="reading-method-capi_75ad7bcb0e66ab18"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L23947)

  **Форма вызова [`glms_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L23947):**

  ```lm2
  math.linear\cglm\glms_vec4_zero()
  ```

  **Реализация в заголовке:** [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-196) · [LMX adapter: math.lm2:23937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23937)

  Источник: [vec4.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec4.h&lang=ru#line-196) · [LMX adapter: math.lm2:23937](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23937)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b45158c3464b936e).

  <a id="reading-method-capi_b45158c3464b936e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_add`](../../docs/core_catalog/bindings/math.lm2#L33647)

  **Форма вызова [`vec4_add`](../../docs/core_catalog/bindings/math.lm2#L33647):**

  ```lm2
  math.linear\linmath\vec4_add(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_1054cdafabdcde67).

  <a id="reading-method-capi_1054cdafabdcde67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L33612)

  **Форма вызова [`vec4_dup`](../../docs/core_catalog/bindings/math.lm2#L33612):**

  ```lm2
  math.linear\linmath\vec4_dup(input_r input_src)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33606) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33606)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33606)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_592e2f3698f98abf).

  <a id="reading-method-capi_592e2f3698f98abf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_len`](../../docs/core_catalog/bindings/math.lm2#L33755)

  **Форма вызова [`vec4_len`](../../docs/core_catalog/bindings/math.lm2#L33755):**

  ```lm2
  math.linear\linmath\vec4_len(input_v)
  ```

  <a id="worked-capi_fb32102f2f826c46"></a>
  **Пример на LMX · `vec4_len`**

  Измерим отклонение результата `vec4_len` от опорного значения `reference`.

  ```lm2
  float: observed := math.linear\linmath\vec4_len(v), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33750) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33750)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33750](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33750)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_fb32102f2f826c46).

  <a id="reading-method-capi_fb32102f2f826c46"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_max`](../../docs/core_catalog/bindings/math.lm2#L33654)

  **Форма вызова [`vec4_max`](../../docs/core_catalog/bindings/math.lm2#L33654):**

  ```lm2
  math.linear\linmath\vec4_max(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_c2577f0dc927051e).

  <a id="reading-method-capi_c2577f0dc927051e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_min`](../../docs/core_catalog/bindings/math.lm2#L33661)

  **Форма вызова [`vec4_min`](../../docs/core_catalog/bindings/math.lm2#L33661):**

  ```lm2
  math.linear\linmath\vec4_min(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_390b861e222afb84).

  <a id="reading-method-capi_390b861e222afb84"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L33668)

  **Форма вызова [`vec4_mul_cross`](../../docs/core_catalog/bindings/math.lm2#L33668):**

  ```lm2
  math.linear\linmath\vec4_mul_cross(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-89) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  Источник: [linmath.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-89) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_2e7fc4260d3a971f).

  <a id="reading-method-capi_2e7fc4260d3a971f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33746)

  **Форма вызова [`vec4_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33746):**

  ```lm2
  math.linear\linmath\vec4_mul_inner(input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33740) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33740)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33740)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9b1fb88d351e0ac6).

  <a id="reading-method-capi_9b1fb88d351e0ac6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L33622)

  **Форма вызова [`vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L33622):**

  ```lm2
  math.linear\linmath\vec4_norm(input_r input_v)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33616) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33616)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33616)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9208b0b639fad5d1).

  <a id="reading-method-capi_9208b0b639fad5d1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L33686)

  **Форма вызова [`vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L33686):**

  ```lm2
  math.linear\linmath\vec4_reflect(input_r input_v input_n)
  ```

  **Реализация в заголовке:** [linmath.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-97) · [LMX adapter: math.lm2:33679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33679)

  Источник: [linmath.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-97) · [LMX adapter: math.lm2:33679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33679)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_842a6b2a5bc01aa4).

  <a id="reading-method-capi_842a6b2a5bc01aa4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L33635)

  **Форма вызова [`vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L33635):**

  ```lm2
  math.linear\linmath\vec4_scale(input_r input_v input_s)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33627) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33627)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33627)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7ad0cbf141e70f42).

  <a id="reading-method-capi_7ad0cbf141e70f42"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L33675)

  **Форма вызова [`vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L33675):**

  ```lm2
  math.linear\linmath\vec4_sub(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:72 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

  Источник: [linmath.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-72) · [LMX adapter: math.lm2:33640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33640)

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

- [`math.linear\v2d_add`](../../docs/core_catalog/bindings/math.lm2#L32779)

  Основная арифметика

  **Форма вызова [`v2d_add`](../../docs/core_catalog/bindings/math.lm2#L32779):**

  ```lm2
  math.linear\libfixmatrix\v2d_add(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:5](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-5)

  Источник: [fixvector2d.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-4) · [fixvector2d.h:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-13) · [LMX adapter: math.lm2:32771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32771)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_bb07c74937b31e4f).

  <a id="reading-method-capi_bb07c74937b31e4f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L32759)

  **Форма вызова [`v2d_div_s`](../../docs/core_catalog/bindings/math.lm2#L32759):**

  ```lm2
  math.linear\libfixmatrix\v2d_div_s(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-23)

  Источник: [fixvector2d.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-17) · [LMX adapter: math.lm2:32751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32751)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_fd8c7329fd804b48).

  <a id="reading-method-capi_fd8c7329fd804b48"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L32916)

  Скалярное произведение

  **Форма вызова [`v2d_dot`](../../docs/core_catalog/bindings/math.lm2#L32916):**

  ```lm2
  math.linear\libfixmatrix\v2d_dot(input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-41)

  Источник: [fixvector2d.c:40](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-40) · [fixvector2d.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-23) · [LMX adapter: math.lm2:32909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32909)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_0200870c1a405c7c).

  <a id="reading-method-capi_0200870c1a405c7c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32766)

  **Форма вызова [`v2d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32766):**

  ```lm2
  math.linear\libfixmatrix\v2d_mul_s(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-17)

  Источник: [fixvector2d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-16) · [LMX adapter: math.lm2:32751](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32751)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_cabe3f5691f8419f).

  <a id="reading-method-capi_cabe3f5691f8419f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L32905)

  Норма

  **Форма вызова [`v2d_norm`](../../docs/core_catalog/bindings/math.lm2#L32905):**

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

  Источник: [fixvector2d.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-29) · [fixvector2d.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-19) · [LMX adapter: math.lm2:32899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32899)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_116d8407d7e2e312).

  <a id="reading-method-capi_116d8407d7e2e312"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L32733)

  **Форма вызова [`v2d_normalize`](../../docs/core_catalog/bindings/math.lm2#L32733):**

  ```lm2
  math.linear\libfixmatrix\v2d_normalize(input_dest input_a)
  ```

  **Реализация C:** [fixvector2d.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-35)

  Источник: [fixvector2d.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-21) · [LMX adapter: math.lm2:32727](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32727)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_acaedb4ac69e43da).

  <a id="reading-method-capi_acaedb4ac69e43da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L32747)

  Вращение (положительное направление = против часовой стрелки, угол в радианах)

  **Форма вызова [`v2d_rotate`](../../docs/core_catalog/bindings/math.lm2#L32747):**

  ```lm2
  math.linear\libfixmatrix\v2d_rotate(input_dest input_a input_angle)
  ```

  **Реализация C:** [fixvector2d.c:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-47)

  Источник: [fixvector2d.c:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-46) · [fixvector2d.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-26) · [LMX adapter: math.lm2:32738](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32738)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8e0f0da3ab9f40da).

  <a id="reading-method-capi_8e0f0da3ab9f40da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L32786)

  **Форма вызова [`v2d_sub`](../../docs/core_catalog/bindings/math.lm2#L32786):**

  ```lm2
  math.linear\libfixmatrix\v2d_sub(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector2d.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.c&lang=ru#line-11)

  Источник: [fixvector2d.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector2d.h&lang=ru#line-15) · [LMX adapter: math.lm2:32771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32771)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_5c8c60e05182f6b8).

  <a id="reading-method-capi_5c8c60e05182f6b8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_add`](../../docs/core_catalog/bindings/math.lm2#L32855)

  Основная арифметика

  **Форма вызова [`v3d_add`](../../docs/core_catalog/bindings/math.lm2#L32855):**

  ```lm2
  math.linear\libfixmatrix\v3d_add(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-4)

  Источник: [fixvector3d.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-14) · [LMX adapter: math.lm2:32847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32847) · [fixvector3d.h:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-15) · [LMX adapter: math.lm2:32847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32847)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_001a2a64d8f1e3ef).

  <a id="reading-method-capi_001a2a64d8f1e3ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L32863)

  Перекрестное произведение

  **Форма вызова [`v3d_cross`](../../docs/core_catalog/bindings/math.lm2#L32863):**

  ```lm2
  math.linear\libfixmatrix\v3d_cross(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-50)

  Источник: [fixvector3d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-49) · [fixvector3d.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-27) · [LMX adapter: math.lm2:32847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32847)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_b0f9f67632c9f374).

  <a id="reading-method-capi_b0f9f67632c9f374"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L32835)

  **Форма вызова [`v3d_div_s`](../../docs/core_catalog/bindings/math.lm2#L32835):**

  ```lm2
  math.linear\libfixmatrix\v3d_div_s(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-25)

  Источник: [fixvector3d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-18) · [LMX adapter: math.lm2:32827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32827)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_ad09d934997d9760).

  <a id="reading-method-capi_ad09d934997d9760"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L32938)

  Скалярное произведение

  **Форма вызова [`v3d_dot`](../../docs/core_catalog/bindings/math.lm2#L32938):**

  ```lm2
  math.linear\libfixmatrix\v3d_dot(input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-44)

  Источник: [fixvector3d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-43) · [fixvector3d.h:24](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-24) · [LMX adapter: math.lm2:32931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32931)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_d2a7f51042d2c690).

  <a id="reading-method-capi_d2a7f51042d2c690"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32842)

  **Форма вызова [`v3d_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32842):**

  ```lm2
  math.linear\libfixmatrix\v3d_mul_s(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-18)

  Источник: [fixvector3d.h:17](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-17) · [LMX adapter: math.lm2:32827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32827)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_2eca95d81c0327c1).

  <a id="reading-method-capi_2eca95d81c0327c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L32927)

  Норма

  **Форма вызова [`v3d_norm`](../../docs/core_catalog/bindings/math.lm2#L32927):**

  ```lm2
  math.linear\libfixmatrix\v3d_norm(input_a)
  ```

  **Реализация C:** [fixvector3d.c:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-33)

  Источник: [fixvector3d.c:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-32) · [fixvector3d.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-20) · [LMX adapter: math.lm2:32921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32921)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_b0bf8822bf94a129).

  <a id="reading-method-capi_b0bf8822bf94a129"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L32822)

  **Форма вызова [`v3d_normalize`](../../docs/core_catalog/bindings/math.lm2#L32822):**

  ```lm2
  math.linear\libfixmatrix\v3d_normalize(input_dest input_a)
  ```

  **Реализация C:** [fixvector3d.c:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-38)

  Источник: [fixvector3d.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-22) · [LMX adapter: math.lm2:32816](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32816)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_41ba0c60e8b9e45e).

  <a id="reading-method-capi_41ba0c60e8b9e45e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L32870)

  **Форма вызова [`v3d_sub`](../../docs/core_catalog/bindings/math.lm2#L32870):**

  ```lm2
  math.linear\libfixmatrix\v3d_sub(input_dest input_a input_b)
  ```

  **Реализация C:** [fixvector3d.c:11](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.c&lang=ru#line-11)

  Источник: [fixvector3d.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixvector3d.h&lang=ru#line-16) · [LMX adapter: math.lm2:32847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32847)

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

- [`math.linear\linmath\vec2_add`](../../docs/core_catalog/bindings/math.lm2#L33449)

  **Форма вызова [`vec2_add`](../../docs/core_catalog/bindings/math.lm2#L33449):**

  ```lm2
  math.linear\linmath\vec2_add(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7c57a17e3e2a4640).

  <a id="reading-method-capi_7c57a17e3e2a4640"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L33414)

  **Форма вызова [`vec2_dup`](../../docs/core_catalog/bindings/math.lm2#L33414):**

  ```lm2
  math.linear\linmath\vec2_dup(input_r input_src)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33408) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33408)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33408)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_816ed4ecb7343a99).

  <a id="reading-method-capi_816ed4ecb7343a99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_len`](../../docs/core_catalog/bindings/math.lm2#L33715)

  **Форма вызова [`vec2_len`](../../docs/core_catalog/bindings/math.lm2#L33715):**

  ```lm2
  math.linear\linmath\vec2_len(input_v)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33710) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33710)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33710](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33710)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_5c0df10b87cda4a9).

  <a id="reading-method-capi_5c0df10b87cda4a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_max`](../../docs/core_catalog/bindings/math.lm2#L33456)

  **Форма вызова [`vec2_max`](../../docs/core_catalog/bindings/math.lm2#L33456):**

  ```lm2
  math.linear\linmath\vec2_max(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6fe99029c7aadc88).

  <a id="reading-method-capi_6fe99029c7aadc88"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_min`](../../docs/core_catalog/bindings/math.lm2#L33463)

  **Форма вызова [`vec2_min`](../../docs/core_catalog/bindings/math.lm2#L33463):**

  ```lm2
  math.linear\linmath\vec2_min(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_4526a73f6e67a342).

  <a id="reading-method-capi_4526a73f6e67a342"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33706)

  **Форма вызова [`vec2_mul_inner`](../../docs/core_catalog/bindings/math.lm2#L33706):**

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

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33700) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33700)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33700)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_bef171615258660d).

  <a id="reading-method-capi_bef171615258660d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L33424)

  **Форма вызова [`vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L33424):**

  ```lm2
  math.linear\linmath\vec2_norm(input_r input_v)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33418) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33418)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33418](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33418)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_36efb80671c9a764).

  <a id="reading-method-capi_36efb80671c9a764"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L33437)

  **Форма вызова [`vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L33437):**

  ```lm2
  math.linear\linmath\vec2_scale(input_r input_v input_s)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33429) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33429)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33429)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_39048a8e9f420dac).

  <a id="reading-method-capi_39048a8e9f420dac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\linmath\vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L33470)

  **Форма вызова [`vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L33470):**

  ```lm2
  math.linear\linmath\vec2_sub(input_r input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:70 (макрос)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442) · [тело макроса: linmath.h:14](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-14) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442)

  Источник: [linmath.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-70) · [LMX adapter: math.lm2:33442](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33442)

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
