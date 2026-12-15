# Векторы — 3

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8587) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-vectors"></a>
## Векторы

Компоненты векторов, арифметика, нормы, направления и произведения.


<a id="family-v3"></a>
### Векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v` | Входные векторы из 3 компонентов (`vec3`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `angle`, `axis` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L20562)

  **Форма вызова [`glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L20562):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate(input_v input_angle input_axis)
  ```

  **Реализация C:** [vec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-235)

  Источник: [vec3.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-174) · [LMX adapter: math.lm2:20554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20554) · [vec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_964137407eab76a3).

  <a id="reading-method-capi_964137407eab76a3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16078)

  **Форма вызова [`glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16078):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m3(input_m input_v input_dest)
  ```

  **Реализация C:** [vec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-247)

  Источник: [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-182) · [LMX adapter: math.lm2:16064](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16064) · [vec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fcc05bff28d8dd8b).

  <a id="reading-method-capi_fcc05bff28d8dd8b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L17984)

  **Форма вызова [`glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L17984):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m4(input_m input_v input_dest)
  ```

  **Реализация C:** [vec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-241)

  Источник: [vec3.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-178) · [LMX adapter: math.lm2:17977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17977) · [vec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ed622c3e0088806).

  <a id="reading-method-capi_4ed622c3e0088806"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L20596)

  **Форма вызова [`glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L20596):**

  ```lm2
  math\linear\cglm\glmc_vec3_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-121)

  Источник: [vec3.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-98) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20574) · [vec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_735e8dfb2745dae5).

  <a id="reading-method-capi_735e8dfb2745dae5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20603)

  **Форма вызова [`glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20603):**

  ```lm2
  math\linear\cglm\glmc_vec3_scale_as(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-127)

  Источник: [vec3.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-102) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20574) · [vec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81497592774d5bec).

  <a id="reading-method-capi_81497592774d5bec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L25986)

  **Форма вызова [`glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L25986):**

  ```lm2
  math\linear\cglm\glmc_vec3_sign(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-429)

  Источник: [vec3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-316) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945) · [vec3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-316) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2436e875cd71af0b).

  <a id="reading-method-capi_2436e875cd71af0b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21076)

  **Форма вызова [`glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21076):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec3.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-331)

  Источник: [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-250) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035) · [vec3.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-331)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09a80e002ee4a5cb).

  <a id="reading-method-capi_09a80e002ee4a5cb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21084)

  **Форма вызова [`glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21084):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec3.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-337)

  Источник: [vec3.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-254) · [LMX adapter: math.lm2:21035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21035) · [vec3.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-337)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d95072ebc15df79).

  <a id="reading-method-capi_8d95072ebc15df79"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L25868)

  **Форма вызова [`glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L25868):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация C:** [vec3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-325)

  Источник: [vec3.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-246) · [LMX adapter: math.lm2:25861](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25861) · [vec3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f31c9550d7777fd0).

  <a id="reading-method-capi_f31c9550d7777fd0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13580)

  **Форма вызова [`glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13580):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация C:** [vec3.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-319)

  Источник: [vec3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-242) · [LMX adapter: math.lm2:13572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13572) · [vec3.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-319)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8407edb77b5b75b9).

  <a id="reading-method-capi_8407edb77b5b75b9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25992)

  **Форма вызова [`glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25992):**

  ```lm2
  math\linear\cglm\glmc_vec3_sqrt(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-477)

  Источник: [vec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-348) · [LMX adapter: math.lm2:25945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25945) · [vec3.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76d5ac459b8ffab1).

  <a id="reading-method-capi_76d5ac459b8ffab1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L25887)

  **Форма вызова [`glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L25887):**

  ```lm2
  math\linear\cglm\glmc_vec3_step(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec3.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-313)

  Источник: [vec3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-238) · [LMX adapter: math.lm2:25881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25881) · [vec3.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_344bf0c75fc12e4c).

  <a id="reading-method-capi_344bf0c75fc12e4c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L20542)

  **Форма вызова [`glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L20542):**

  ```lm2
  math\linear\cglm\glmc_vec3_stepr(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec3.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-465)

  Источник: [vec3.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-340) · [LMX adapter: math.lm2:20534](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20534) · [vec3.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-465)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1042a9970e967c1e).

  <a id="reading-method-capi_1042a9970e967c1e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L13998)

  **Форма вызова [`glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L13998):**

  ```lm2
  math\linear\cglm\glmc_vec3_steps(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec3.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-459)

  Источник: [vec3.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-336) · [LMX adapter: math.lm2:13991](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13991) · [vec3.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-459)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7612204faf84174).

  <a id="reading-method-capi_a7612204faf84174"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L25523)

  **Форма вызова [`glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L25523):**

  ```lm2
  math\linear\cglm\glmc_vec3_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-103)

  Источник: [vec3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-86) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_288b7c39893b1cf3).

  <a id="reading-method-capi_288b7c39893b1cf3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L25530)

  **Форма вызова [`glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L25530):**

  ```lm2
  math\linear\cglm\glmc_vec3_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-151)

  Источник: [vec3.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-118) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87f2481e73a86c33).

  <a id="reading-method-capi_87f2481e73a86c33"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L20610)

  **Форма вызова [`glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L20610):**

  ```lm2
  math\linear\cglm\glmc_vec3_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-109)

  Источник: [vec3.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-90) · [LMX adapter: math.lm2:20574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20574) · [vec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_965923029aaf254d).

  <a id="reading-method-capi_965923029aaf254d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L25537)

  **Форма вызова [`glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L25537):**

  ```lm2
  math\linear\cglm\glmc_vec3_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-181)

  Источник: [vec3.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-138) · [LMX adapter: math.lm2:25405](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25405) · [vec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ef0175dd6b3adee).

  <a id="reading-method-capi_8ef0175dd6b3adee"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L25824)

  **Форма вызова [`glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L25824):**

  ```lm2
  math\linear\cglm\glmc_vec3_swap(input_a input_b)
  ```

  **Реализация C:** [vec3.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-507)

  Источник: [vec3.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-368) · [LMX adapter: math.lm2:25819](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25819) · [vec3.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-507)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ce9085f46df01ef).

  <a id="reading-method-capi_1ce9085f46df01ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20719)

  **Форма вызова [`glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L20719):**

  ```lm2
  math\linear\cglm\glmc_vec3_swizzle(input_v input_mask input_dest)
  ```

  **Реализация C:** [vec3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-343)

  Источник: [vec3.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-258) · [LMX adapter: math.lm2:20711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20711) · [vec3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-343)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c6be6c68a339fe57).

  <a id="reading-method-capi_c6be6c68a339fe57"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26248)

  **Форма вызова [`glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26248):**

  ```lm2
  math\linear\cglm\glmc_vec3_zero(input_v)
  ```

  **Реализация C:** [vec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-25)

  Источник: [vec3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-34) · [LMX adapter: math.lm2:26229](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26229) · [vec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9ba35fcde2634a75).

  <a id="reading-method-capi_9ba35fcde2634a75"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_cross`](../../docs/core_catalog/bindings/math.lm2#L26375)

  векторное произведение vec3

  **Результат:** пункт назначения

  **Форма вызова [`glms_cross`](../../docs/core_catalog/bindings/math.lm2#L26375):**

  ```lm2
  math\linear\cglm\glms_cross(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1012) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  Источник: [vec3.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1001) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367) · [vec3.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1012) · [LMX adapter: math.lm2:26367](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26367)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_171dfead5822f570).

  <a id="reading-method-capi_171dfead5822f570"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_dot`](../../docs/core_catalog/bindings/math.lm2#L26469)

  скалярное произведение vec3

  **Результат:** скалярное произведение

  **Форма вызова [`glms_dot`](../../docs/core_catalog/bindings/math.lm2#L26469):**

  ```lm2
  math\linear\cglm\glms_dot(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1029) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  Источник: [vec3.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1018) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461) · [vec3.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1029) · [LMX adapter: math.lm2:26461](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26461)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_30ae0ea4f7fa0edb).

  <a id="reading-method-capi_30ae0ea4f7fa0edb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L26914)

  нормализовать vec3 и сохранить результат в том же vec

  **Результат:** нормализованный вектор

  **Форма вызова [`glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L26914):**

  ```lm2
  math\linear\cglm\glms_normalize(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1043) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1033) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1043) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b91dd39bad6795c8).

  <a id="reading-method-capi_b91dd39bad6795c8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L26893)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L26893):**

  ```lm2
  math\linear\cglm\glms_perlin_vec3(input_point)
  ```

  **Реализация в заголовке:** [noise.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-41) · [LMX adapter: math.lm2:26886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26886)

  Источник: [noise.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-33) · [LMX adapter: math.lm2:26886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26886) · [noise.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-41) · [LMX adapter: math.lm2:26886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26886)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4b46fc31a5dac65).

  <a id="reading-method-capi_a4b46fc31a5dac65"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L28331)

  инициализировать vec3 с помощью vec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L28331):**

  ```lm2
  math\linear\cglm\glms_vec3(input_v4)
  ```

  <a id="worked-capi_ee95f5079bdaa764"></a>
  **Пример на LMX · `glms_vec3`**

  Соберём входные данные для `glms_vec3` в одном описании метода.

  ```lm2
  ReadGlmsVec3:
      v4 :math\linear\cglm\vec4s
      return: math\linear\cglm\vec3s
      run:
          return: math\linear\cglm\glms_vec3(v4)
  ```

  При вызове `run` получим значение типа `vec3s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-121) · [LMX adapter: math.lm2:28324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28324)

  Источник: [vec3.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-113) · [LMX adapter: math.lm2:28324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28324) · [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-121) · [LMX adapter: math.lm2:28324](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28324)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee95f5079bdaa764).

  <a id="reading-method-capi_ee95f5079bdaa764"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L8624)

  **Форма вызова [`glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L8624):**

  ```lm2
  math\linear\cglm\glms_vec3_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (83)</summary>

  - [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-118) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-56) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-70) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-84) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-96) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-107) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-119) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-131) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-142) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-153) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-177) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-189) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-203) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-231) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-245) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-292) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-307) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-136) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-153) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-168) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-181) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-197) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-214) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-227) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-266) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-279) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-294) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-309) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-339) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-354) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-369) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-384) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-399) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-416) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-432) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-448) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-464) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-480) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-496) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-512) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-528) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-544) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-560) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-576) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-592) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-605) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-618) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-631) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-645) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-660) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-676) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-690) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-710) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-725) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-740) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-755) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-770) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-783) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-796) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-811) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-825) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-841) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-858) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-876) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-894) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-912) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-927) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-943) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-959) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-977) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-995) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1059) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1073) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1091) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1106) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)
  - [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1128) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)

  </details>

  Источник: [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-118) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617) · [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-118) · [LMX adapter: math.lm2:8617](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8617)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb0e0e52f27d13e2).

  <a id="reading-method-capi_eb0e0e52f27d13e2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26919)

  **Форма вызова [`glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L26919):**

  ```lm2
  math\linear\cglm\glms_vec3_abs(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  Источник: [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-217) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907) · [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-212) · [LMX adapter: math.lm2:26907](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26907)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_457aef206fa9b61d).

  <a id="reading-method-capi_457aef206fa9b61d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-v4"></a>
### Векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 компонентов (`vec4`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge`, `edge0`, `edge1` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `mask` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L20672)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L20672):**

  ```lm2
  math\linear\cglm\glmc_vec4(input_v3 input_last input_dest)
  ```

  **Реализация C:** [vec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-13)

  Источник: [vec4.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-16) · [LMX adapter: math.lm2:20663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20663) · [vec4.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-27) · [LMX adapter: math.lm2:20663](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20663)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7abc67b1d9d5bdfe).

  <a id="reading-method-capi_7abc67b1d9d5bdfe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L27689)

  **Форма вызова [`glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L27689):**

  ```lm2
  math\linear\cglm\glmc_vec4_abs(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-399)

  Источник: [vec4.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-297) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7a370573d7036a3).

  <a id="reading-method-capi_b7a370573d7036a3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27217)

  **Форма вызова [`glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27217):**

  ```lm2
  math\linear\cglm\glmc_vec4_add(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-91)

  Источник: [vec4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-79) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb8f1c253eceeb05).

  <a id="reading-method-capi_eb8f1c253eceeb05"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27224)

  **Форма вызова [`glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27224):**

  ```lm2
  math\linear\cglm\glmc_vec4_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-145)

  Источник: [vec4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-115) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70b7c1060c9be319).

  <a id="reading-method-capi_70b7c1060c9be319"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L22701)

  **Форма вызова [`glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L22701):**

  ```lm2
  math\linear\cglm\glmc_vec4_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-97)

  Источник: [vec4.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-83) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7bcb48e265017aa).

  <a id="reading-method-capi_a7bcb48e265017aa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27231)

  **Форма вызова [`glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27231):**

  ```lm2
  math\linear\cglm\glmc_vec4_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-187)

  Источник: [vec4.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-143) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0612415b6a0c0534).

  <a id="reading-method-capi_0612415b6a0c0534"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14074)

  **Форма вызова [`glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14074):**

  ```lm2
  math\linear\cglm\glmc_vec4_broadcast(input_val input_d)
  ```

  **Реализация C:** [vec4.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-321)

  Источник: [vec4.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-245) · [LMX adapter: math.lm2:14068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14068) · [vec4.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a681f264ac3ddfe).

  <a id="reading-method-capi_4a681f264ac3ddfe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L22625)

  **Форма вызова [`glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L22625):**

  ```lm2
  math\linear\cglm\glmc_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [vec4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-253)

  Источник: [vec4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-187) · [LMX adapter: math.lm2:22618](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22618) · [vec4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_093785655921f3c1).

  <a id="reading-method-capi_093785655921f3c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L27695)

  **Форма вызова [`glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L27695):**

  ```lm2
  math\linear\cglm\glmc_vec4_copy(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-37)

  Источник: [vec4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-43) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf94e7c58306287c).

  <a id="reading-method-capi_bf94e7c58306287c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L22911)

  **Форма вызова [`glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L22911):**

  ```lm2
  math\linear\cglm\glmc_vec4_copy3(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-31)

  Источник: [vec4.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-39) · [LMX adapter: math.lm2:22905](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22905) · [vec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a3a672e6225e5b1).

  <a id="reading-method-capi_2a3a672e6225e5b1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14057)

  **Форма вызова [`glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14057):**

  ```lm2
  math\linear\cglm\glmc_vec4_cubic(input_s input_dest)
  ```

  **Реализация C:** [vec4.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-301)

  Источник: [vec4.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-231) · [LMX adapter: math.lm2:14051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14051) · [vec4.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-301)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28ce63fe2b4eb443).

  <a id="reading-method-capi_28ce63fe2b4eb443"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L27471)

  **Форма вызова [`glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L27471):**

  ```lm2
  math\linear\cglm\glmc_vec4_distance(input_a input_b)
  ```

  **Реализация C:** [vec4.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-229)

  Источник: [vec4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-171) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27465) · [vec4.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b8660890fe1ebab).

  <a id="reading-method-capi_6b8660890fe1ebab"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L27477)

  **Форма вызова [`glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L27477):**

  ```lm2
  math\linear\cglm\glmc_vec4_distance2(input_a input_b)
  ```

  **Реализация C:** [vec4.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-235)

  Источник: [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-175) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27465) · [vec4.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_654da458de57a833).

  <a id="reading-method-capi_654da458de57a833"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27238)

  **Форма вызова [`glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27238):**

  ```lm2
  math\linear\cglm\glmc_vec4_div(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-133)

  Источник: [vec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-107) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_872bf3768b6ef37a).

  <a id="reading-method-capi_872bf3768b6ef37a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L22708)

  **Форма вызова [`glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L22708):**

  ```lm2
  math\linear\cglm\glmc_vec4_divs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-139)

  Источник: [vec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-111) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c63d790a8e8c865).

  <a id="reading-method-capi_1c63d790a8e8c865"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L27483)

  **Форма вызова [`glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L27483):**

  ```lm2
  math\linear\cglm\glmc_vec4_dot(input_a input_b)
  ```

  **Реализация C:** [vec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-49)

  Источник: [vec4.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-51) · [LMX adapter: math.lm2:27465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27465) · [vec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_47a0e10dffdf4d3f).

  <a id="reading-method-capi_47a0e10dffdf4d3f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L22590)

  **Форма вызова [`glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L22590):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq(input_v input_val)
  ```

  **Реализация C:** [vec4.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-333)

  Источник: [vec4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-253) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22583) · [vec4.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9247743fad1448da).

  <a id="reading-method-capi_9247743fad1448da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27944)

  **Форма вызова [`glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L27944):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_all(input_v)
  ```

  **Реализация C:** [vec4.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-345)

  Источник: [vec4.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-261) · [LMX adapter: math.lm2:27939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27939) · [vec4.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df679d6c7ca2af79).

  <a id="reading-method-capi_df679d6c7ca2af79"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22596)

  **Форма вызова [`glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L22596):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_eps(input_v input_val)
  ```

  **Реализация C:** [vec4.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-339)

  Источник: [vec4.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-257) · [LMX adapter: math.lm2:22583](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22583) · [vec4.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-339)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_de05b05dd4737db1).

  <a id="reading-method-capi_de05b05dd4737db1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27517)

  **Форма вызова [`glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L27517):**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv(input_a input_b)
  ```

  **Реализация C:** [vec4.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-351)

  Источник: [vec4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-265) · [LMX adapter: math.lm2:27511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27511) · [vec4.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-351)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_753ce1edf96f2be2).

  <a id="reading-method-capi_753ce1edf96f2be2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27523)

  **Форма вызова [`glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L27523):**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv_eps(input_a input_b)
  ```

  **Реализация C:** [vec4.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-357)

  Источник: [vec4.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-269) · [LMX adapter: math.lm2:27511](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27511) · [vec4.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c0d13c571132bfa).

  <a id="reading-method-capi_3c0d13c571132bfa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22606)

  **Форма вызова [`glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L22606):**

  ```lm2
  math\linear\cglm\glmc_vec4_fill(input_v input_val)
  ```

  **Реализация C:** [vec4.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-327)

  Источник: [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-249) · [LMX adapter: math.lm2:22600](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22600) · [vec4.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ac50038683f8e7b).

  <a id="reading-method-capi_7ac50038683f8e7b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27701)

  **Форма вызова [`glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L27701):**

  ```lm2
  math\linear\cglm\glmc_vec4_floor(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-411)

  Источник: [vec4.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-305) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-411)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ef7e7102f70738d).

  <a id="reading-method-capi_7ef7e7102f70738d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27707)

  **Форма вызова [`glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L27707):**

  ```lm2
  math\linear\cglm\glmc_vec4_fract(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-405)

  Источник: [vec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-301) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-405)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d05777e907140571).

  <a id="reading-method-capi_d05777e907140571"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27855)

  **Форма вызова [`glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L27855):**

  ```lm2
  math\linear\cglm\glmc_vec4_hadd(input_v)
  ```

  **Реализация C:** [vec4.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-435)

  Источник: [vec4.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-321) · [LMX adapter: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_383f8d715e9ae223).

  <a id="reading-method-capi_383f8d715e9ae223"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27949)

  **Форма вызова [`glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L27949):**

  ```lm2
  math\linear\cglm\glmc_vec4_isinf(input_v)
  ```

  **Реализация C:** [vec4.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-381)

  Источник: [vec4.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-285) · [LMX adapter: math.lm2:27939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27939) · [vec4.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-381)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e084092172a529c).

  <a id="reading-method-capi_8e084092172a529c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27954)

  **Форма вызова [`glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L27954):**

  ```lm2
  math\linear\cglm\glmc_vec4_isnan(input_v)
  ```

  **Реализация C:** [vec4.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-375)

  Источник: [vec4.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-281) · [LMX adapter: math.lm2:27939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27939) · [vec4.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-375)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e57b22321bd2fbda).

  <a id="reading-method-capi_e57b22321bd2fbda"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27959)

  **Форма вызова [`glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L27959):**

  ```lm2
  math\linear\cglm\glmc_vec4_isvalid(input_v)
  ```

  <a id="worked-capi_d60e330e61617168"></a>
  **Пример на LMX · `glmc_vec4_isvalid`**

  Сохраним ответ `glmc_vec4_isvalid` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math\linear\cglm\glmc_vec4_isvalid(v)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [vec4.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-387)

  Источник: [vec4.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-289) · [LMX adapter: math.lm2:27939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27939) · [vec4.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d60e330e61617168).

  <a id="reading-method-capi_d60e330e61617168"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22925)

  **Форма вызова [`glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L22925):**

  ```lm2
  math\linear\cglm\glmc_vec4_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec4.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-259)

  Источник: [vec4.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-191) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-259)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5761f866583cb62).

  <a id="reading-method-capi_a5761f866583cb62"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22933)

  **Форма вызова [`glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L22933):**

  ```lm2
  math\linear\cglm\glmc_vec4_lerpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec4.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-265)

  Источник: [vec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-195) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3580faa2788ad989).

  <a id="reading-method-capi_3580faa2788ad989"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13009)

  **Форма вызова [`glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13009):**

  ```lm2
  math\linear\cglm\glmc_vec4_make(input_src input_dest)
  ```

  **Реализация C:** [vec4.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-447)

  Источник: [vec4.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-329) · [LMX adapter: math.lm2:13003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13003) · [vec4.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da30287bc14efbf0).

  <a id="reading-method-capi_da30287bc14efbf0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27860)

  **Форма вызова [`glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L27860):**

  ```lm2
  math\linear\cglm\glmc_vec4_max(input_v)
  ```

  **Реализация C:** [vec4.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-363)

  Источник: [vec4.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-273) · [LMX adapter: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35c9f5a8e265324c).

  <a id="reading-method-capi_35c9f5a8e265324c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27245)

  **Форма вызова [`glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27245):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-169)

  Источник: [vec4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-131) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dedafefc066bc40f).

  <a id="reading-method-capi_dedafefc066bc40f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27252)

  **Форма вызова [`glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27252):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-205)

  Источник: [vec4.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-155) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89511c50fdec2535).

  <a id="reading-method-capi_89511c50fdec2535"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27259)

  **Форма вызова [`glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27259):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-241)

  Источник: [vec4.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-179) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28ff990343845ef3).

  <a id="reading-method-capi_28ff990343845ef3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27865)

  **Форма вызова [`glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L27865):**

  ```lm2
  math\linear\cglm\glmc_vec4_min(input_v)
  ```

  **Реализация C:** [vec4.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-369)

  Источник: [vec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-277) · [LMX adapter: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9b62fdebe0beda5).

  <a id="reading-method-capi_e9b62fdebe0beda5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27266)

  **Форма вызова [`glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27266):**

  ```lm2
  math\linear\cglm\glmc_vec4_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-175)

  Источник: [vec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-135) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3beffdc7eb6e4e12).

  <a id="reading-method-capi_3beffdc7eb6e4e12"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27273)

  **Форма вызова [`glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27273):**

  ```lm2
  math\linear\cglm\glmc_vec4_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-211)

  Источник: [vec4.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-159) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b9d64131fcd64f3).

  <a id="reading-method-capi_4b9d64131fcd64f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27280)

  **Форма вызова [`glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L27280):**

  ```lm2
  math\linear\cglm\glmc_vec4_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-247)

  Источник: [vec4.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-183) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13293f96e3f00005).

  <a id="reading-method-capi_13293f96e3f00005"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22941)

  **Форма вызова [`glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L22941):**

  ```lm2
  math\linear\cglm\glmc_vec4_mix(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-199) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  Источник: [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-199) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-199) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e7755162fbe26d7).

  <a id="reading-method-capi_0e7755162fbe26d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L22949)

  **Форма вызова [`glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L22949):**

  ```lm2
  math\linear\cglm\glmc_vec4_mixc(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-205) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  Источник: [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-205) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-205) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9daeeaef6d273018).

  <a id="reading-method-capi_9daeeaef6d273018"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22715)

  **Форма вызова [`glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L22715):**

  ```lm2
  math\linear\cglm\glmc_vec4_mods(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-417)

  Источник: [vec4.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-309) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-417)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec50f2ab641d64cb).

  <a id="reading-method-capi_ec50f2ab641d64cb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27549)

  **Форма вызова [`glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L27549):**

  ```lm2
  math\linear\cglm\glmc_vec4_mul(input_a input_b input_d)
  ```

  **Реализация C:** [vec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-115)

  Источник: [vec4.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-95) · [LMX adapter: math.lm2:27543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27543) · [vec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ff313e58121f2b77).

  <a id="reading-method-capi_ff313e58121f2b77"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27287)

  **Форма вызова [`glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L27287):**

  ```lm2
  math\linear\cglm\glmc_vec4_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-157)

  Источник: [vec4.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-123) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa1221f6b1a4a580).

  <a id="reading-method-capi_fa1221f6b1a4a580"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22646)

  **Форма вызова [`glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L22646):**

  ```lm2
  math\linear\cglm\glmc_vec4_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [vec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-163)

  Источник: [vec4.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-127) · [LMX adapter: math.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22638) · [vec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe7346e73a5dd8d9).

  <a id="reading-method-capi_fe7346e73a5dd8d9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27294)

  **Форма вызова [`glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L27294):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-193)

  Источник: [vec4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-147) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7170537208da2085).

  <a id="reading-method-capi_7170537208da2085"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22653)

  **Форма вызова [`glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L22653):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [vec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-199)

  Источник: [vec4.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-151) · [LMX adapter: math.lm2:22638](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22638) · [vec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee3531dbdafa897f).

  <a id="reading-method-capi_ee3531dbdafa897f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L27557)

  доб.

  **Форма вызова [`glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L27557):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulv(input_a input_b input_d)
  ```

  **Реализация C:** [vec4.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-315)

  Источник: [vec4.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-311) · [vec4.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-237) · [LMX adapter: math.lm2:27543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27543)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b3d811911805cba).

  <a id="reading-method-capi_7b3d811911805cba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27978)

  **Форма вызова [`glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L27978):**

  ```lm2
  math\linear\cglm\glmc_vec4_negate(input_v)
  ```

  **Реализация C:** [vec4.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-217)

  Источник: [vec4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-163) · [LMX adapter: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974) · [vec4.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_062589d4f16cfa65).

  <a id="reading-method-capi_062589d4f16cfa65"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27713)

  **Форма вызова [`glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L27713):**

  ```lm2
  math\linear\cglm\glmc_vec4_negate_to(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-223)

  Источник: [vec4.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-167) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1d342b731dd817d).

  <a id="reading-method-capi_c1d342b731dd817d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27870)

  **Форма вызова [`glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L27870):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm(input_v)
  ```

  **Реализация C:** [vec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-55)

  Источник: [vec4.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-55) · [LMX adapter: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8bf9eddad400e29a).

  <a id="reading-method-capi_8bf9eddad400e29a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27875)

  **Форма вызова [`glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L27875):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm2(input_v)
  ```

  **Реализация C:** [vec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-73)

  Источник: [vec4.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-59) · [LMX adapter: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_185c16506eb04bec).

  <a id="reading-method-capi_185c16506eb04bec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27880)

  **Форма вызова [`glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L27880):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_inf(input_v)
  ```

  **Реализация C:** [vec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-85)

  Источник: [vec4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-67) · [LMX adapter: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd6c26a8b2f52a89).

  <a id="reading-method-capi_fd6c26a8b2f52a89"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27885)

  **Форма вызова [`glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L27885):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_one(input_v)
  ```

  **Реализация C:** [vec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-79)

  Источник: [vec4.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-63) · [LMX adapter: math.lm2:27850](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27850) · [vec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c95d9efc60a1e33).

  <a id="reading-method-capi_5c95d9efc60a1e33"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L27983)

  **Форма вызова [`glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L27983):**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize(input_v)
  ```

  **Реализация C:** [vec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-67)

  Источник: [vec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-75) · [LMX adapter: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974) · [vec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2bd0d138650146d).

  <a id="reading-method-capi_e2bd0d138650146d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27719)

  **Форма вызова [`glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L27719):**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize_to(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-61)

  Источник: [vec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-71) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd7bb17ff8a315d9).

  <a id="reading-method-capi_bd7bb17ff8a315d9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L27988)

  **Форма вызова [`glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L27988):**

  ```lm2
  math\linear\cglm\glmc_vec4_one(input_v)
  ```

  **Реализация C:** [vec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-25)

  Источник: [vec4.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-35) · [LMX adapter: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974) · [vec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10a25949cc0b395b).

  <a id="reading-method-capi_10a25949cc0b395b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22553)

  **Форма вызова [`glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L22553):**

  ```lm2
  math\linear\cglm\glmc_vec4_print(input_vec input_ostream)
  ```

  **Реализация C:** [io.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=ru#line-29)

  Источник: [io.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-30) · [LMX adapter: math.lm2:22547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22547) · [io.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-30) · [LMX adapter: math.lm2:22547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22547)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01817173fa9dc0d3).

  <a id="reading-method-capi_01817173fa9dc0d3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27810)

  **Форма вызова [`glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L27810):**

  ```lm2
  math\linear\cglm\glmc_vec4_reflect(input_v input_n input_dest)
  ```

  **Реализация C:** [vec4.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-453)

  Источник: [vec4.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-333) · [LMX adapter: math.lm2:27804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27804) · [vec4.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a065f13e1bd52d5).

  <a id="reading-method-capi_5a065f13e1bd52d5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23049)

  **Форма вызова [`glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23049):**

  ```lm2
  math\linear\cglm\glmc_vec4_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация C:** [vec4.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-459)

  Источник: [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-337) · [LMX adapter: math.lm2:23039](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23039) · [vec4.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-459)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_579c21bfb3b70999).

  <a id="reading-method-capi_579c21bfb3b70999"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22722)

  **Форма вызова [`glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L22722):**

  ```lm2
  math\linear\cglm\glmc_vec4_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-121)

  Источник: [vec4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-99) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4e2ab882f79caca6).

  <a id="reading-method-capi_4e2ab882f79caca6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22729)

  **Форма вызова [`glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L22729):**

  ```lm2
  math\linear\cglm\glmc_vec4_scale_as(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-127)

  Источник: [vec4.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-103) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1686c00d6674e51).

  <a id="reading-method-capi_e1686c00d6674e51"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27725)

  **Форма вызова [`glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L27725):**

  ```lm2
  math\linear\cglm\glmc_vec4_sign(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-393)

  Источник: [vec4.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-293) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-293) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97709c87fb4bc107).

  <a id="reading-method-capi_97709c87fb4bc107"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22957)

  **Форма вызова [`glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L22957):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec4.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-289)

  Источник: [vec4.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-223) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-289)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4b49599ccaa9800).

  <a id="reading-method-capi_a4b49599ccaa9800"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22965)

  **Форма вызова [`glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L22965):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-295)

  Источник: [vec4.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-227) · [LMX adapter: math.lm2:22916](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22916) · [vec4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-295)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20561a6fb5eb230f).

  <a id="reading-method-capi_20561a6fb5eb230f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27568)

  **Форма вызова [`glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L27568):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация C:** [vec4.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-283)

  Источник: [vec4.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-219) · [LMX adapter: math.lm2:27561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27561) · [vec4.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1641ef5cb9b02d10).

  <a id="reading-method-capi_1641ef5cb9b02d10"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13618)

  **Форма вызова [`glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L13618):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация C:** [vec4.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-277)

  Источник: [vec4.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-215) · [LMX adapter: math.lm2:13610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13610) · [vec4.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d50d945646880e16).

  <a id="reading-method-capi_d50d945646880e16"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27731)

  **Форма вызова [`glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L27731):**

  ```lm2
  math\linear\cglm\glmc_vec4_sqrt(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-441)

  Источник: [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-325) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-441)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b810d97b29be37d3).

  <a id="reading-method-capi_b810d97b29be37d3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27587)

  **Форма вызова [`glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L27587):**

  ```lm2
  math\linear\cglm\glmc_vec4_step(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec4.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-271)

  Источник: [vec4.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-211) · [LMX adapter: math.lm2:27581](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27581) · [vec4.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-271)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4657ec759c1b2d8b).

  <a id="reading-method-capi_4657ec759c1b2d8b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22681)

  **Форма вызова [`glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L22681):**

  ```lm2
  math\linear\cglm\glmc_vec4_stepr(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec4.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-429)

  Источник: [vec4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-317) · [LMX adapter: math.lm2:22673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22673) · [vec4.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a55f284599e472cf).

  <a id="reading-method-capi_a55f284599e472cf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14093)

  **Форма вызова [`glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14093):**

  ```lm2
  math\linear\cglm\glmc_vec4_steps(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-423)

  Источник: [vec4.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-313) · [LMX adapter: math.lm2:14086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14086) · [vec4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31b299ade369b05f).

  <a id="reading-method-capi_31b299ade369b05f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27301)

  **Форма вызова [`glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L27301):**

  ```lm2
  math\linear\cglm\glmc_vec4_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-103)

  Источник: [vec4.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-87) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06647fe36487f62e).

  <a id="reading-method-capi_06647fe36487f62e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27308)

  **Форма вызова [`glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L27308):**

  ```lm2
  math\linear\cglm\glmc_vec4_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-151)

  Источник: [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-119) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e3bd7d530605da).

  <a id="reading-method-capi_a0e3bd7d530605da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22736)

  **Форма вызова [`glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L22736):**

  ```lm2
  math\linear\cglm\glmc_vec4_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-109)

  Источник: [vec4.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-91) · [LMX adapter: math.lm2:22693](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22693) · [vec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_263acc641d3bf3ca).

  <a id="reading-method-capi_263acc641d3bf3ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27315)

  **Форма вызова [`glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L27315):**

  ```lm2
  math\linear\cglm\glmc_vec4_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-181)

  Источник: [vec4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-139) · [LMX adapter: math.lm2:27211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27211) · [vec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cab26d2e4f219397).

  <a id="reading-method-capi_cab26d2e4f219397"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27532)

  **Форма вызова [`glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L27532):**

  ```lm2
  math\linear\cglm\glmc_vec4_swap(input_a input_b)
  ```

  **Реализация C:** [vec4.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-465)

  Источник: [vec4.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-341) · [LMX adapter: math.lm2:27527](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27527) · [vec4.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-465)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_821563afe1916533).

  <a id="reading-method-capi_821563afe1916533"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22797)

  **Форма вызова [`glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L22797):**

  ```lm2
  math\linear\cglm\glmc_vec4_swizzle(input_v input_mask input_dest)
  ```

  **Реализация C:** [vec4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-307)

  Источник: [vec4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-235) · [LMX adapter: math.lm2:22789](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22789) · [vec4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_490d4bc32a314fc3).

  <a id="reading-method-capi_490d4bc32a314fc3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27737)

  **Форма вызова [`glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L27737):**

  ```lm2
  math\linear\cglm\glmc_vec4_ucopy(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-43)

  Источник: [vec4.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-47) · [LMX adapter: math.lm2:27684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27684) · [vec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0ebfb9678c0f564).

  <a id="reading-method-capi_a0ebfb9678c0f564"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L27993)

  **Форма вызова [`glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L27993):**

  ```lm2
  math\linear\cglm\glmc_vec4_zero(input_v)
  ```

  **Реализация C:** [vec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-19)

  Источник: [vec4.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-31) · [LMX adapter: math.lm2:27974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27974) · [vec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f72216fc6f39b60).

  <a id="reading-method-capi_0f72216fc6f39b60"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28237)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28237):**

  ```lm2
  math\linear\cglm\glms_perlin_vec4(input_point)
  ```

  **Реализация в заголовке:** [noise.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-29) · [LMX adapter: math.lm2:28230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28230)

  Источник: [noise.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-21) · [LMX adapter: math.lm2:28230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28230) · [noise.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-29) · [LMX adapter: math.lm2:28230](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28230)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_47e0082feda965bf).

  <a id="reading-method-capi_47e0082feda965bf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28226)

  нормализует самолет

  **Результат:** нормализованная плоскость

  **Форма вызова [`glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28226):**

  ```lm2
  math\linear\cglm\glms_plane_normalize(input_plane)
  ```

  **Реализация в заголовке:** [plane.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=ru#line-35) · [LMX adapter: math.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28219)

  Источник: [plane.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=ru#line-27) · [LMX adapter: math.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28219) · [plane.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=ru#line-35) · [LMX adapter: math.lm2:28219](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28219)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d4960171311af15a).

  <a id="reading-method-capi_d4960171311af15a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L9885)

  инициализировать ivec2, используя ivec3 или ivec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L9885):**

  ```lm2
  math\linear\cglm\glms_ivec2(input_v)
  ```

  <a id="worked-capi_813038b6eb65600d"></a>
  **Пример на LMX · `glms_ivec2`**

  Соберём входные данные для `glms_ivec2` в одном описании метода.

  ```lm2
  ReadGlmsIvec2:
      v :@int
      return: math\linear\cglm\ivec2s
      run:
          return: math\linear\cglm\glms_ivec2(v)
  ```

  При вызове `run` получим значение типа `ivec2s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-82) · [LMX adapter: math.lm2:9878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9878)

  Источник: [ivec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-74) · [LMX adapter: math.lm2:9878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9878) · [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-82) · [LMX adapter: math.lm2:9878](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9878)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_813038b6eb65600d).

  <a id="reading-method-capi_813038b6eb65600d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L23966)

  упаковать array ivec2 в array ivec2s

  **Форма вызова [`glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L23966):**

  ```lm2
  math\linear\cglm\glms_ivec2_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (40)</summary>

  - [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-97) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-114) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-129) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-142) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-158) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-174) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-187) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-202) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-217) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-232) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-247) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-262) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-277) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-292) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-307) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-325) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-342) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-359) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-376) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-393) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-410) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-427) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-444) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-461) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-478) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-495) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-512) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-529) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-546) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-563) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-580) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-594) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-607) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-619) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-633) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-645) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-658) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-673) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-689) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-702) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)

  </details>

  Источник: [ivec2.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-88) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960) · [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-97) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_438349d0c6cb00f8).

  <a id="reading-method-capi_438349d0c6cb00f8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10482)

  **Форма вызова [`glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10482):**

  ```lm2
  math\linear\cglm\glms_ivec2_abs(input_v)
  ```

  **Реализация в заголовке:** [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-702) · [LMX adapter: math.lm2:10477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10477)

  Источник: [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-702) · [LMX adapter: math.lm2:10477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10477) · [ivec2.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-697) · [LMX adapter: math.lm2:10477](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10477)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80ad61ca3ee96454).

  <a id="reading-method-capi_80ad61ca3ee96454"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10385)

  **Форма вызова [`glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10385):**

  ```lm2
  math\linear\cglm\glms_ivec2_add(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-187) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  Источник: [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-187) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379) · [ivec2.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-181) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56ec08dd59e2946b).

  <a id="reading-method-capi_56ec08dd59e2946b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10299)

  **Форма вызова [`glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10299):**

  ```lm2
  math\linear\cglm\glms_ivec2_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-325) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-325) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-318) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a6020b99d6f3833).

  <a id="reading-method-capi_1a6020b99d6f3833"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14487)

  **Форма вызова [`glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L14487):**

  ```lm2
  math\linear\cglm\glms_ivec2_addadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-342) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  Источник: [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-342) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476) · [ivec2.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-335) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec51f6bc7a165ca5).

  <a id="reading-method-capi_ec51f6bc7a165ca5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14434)

  **Форма вызова [`glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L14434):**

  ```lm2
  math\linear\cglm\glms_ivec2_adds(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-202) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426)

  Источник: [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-202) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426) · [ivec2.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-197) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ec57a150c8401d9).

  <a id="reading-method-capi_2ec57a150c8401d9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10308)

  **Форма вызова [`glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10308):**

  ```lm2
  math\linear\cglm\glms_ivec2_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-495) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-495) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-488) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5857271aa4084c5e).

  <a id="reading-method-capi_5857271aa4084c5e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14496)

  **Форма вызова [`glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14496):**

  ```lm2
  math\linear\cglm\glms_ivec2_addsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-512) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  Источник: [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-512) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476) · [ivec2.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-505) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1097ab0ae85b3c2b).

  <a id="reading-method-capi_1097ab0ae85b3c2b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14471)

  **Форма вызова [`glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L14471):**

  ```lm2
  math\linear\cglm\glms_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-689) · [LMX adapter: math.lm2:14460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14460)

  Источник: [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-689) · [LMX adapter: math.lm2:14460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14460) · [ivec2.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-684) · [LMX adapter: math.lm2:14460](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14460)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9af7ebd3e4a4442b).

  <a id="reading-method-capi_9af7ebd3e4a4442b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10457)

  **Форма вызова [`glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10457):**

  ```lm2
  math\linear\cglm\glms_ivec2_cross(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-174) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449)

  Источник: [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-174) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449) · [ivec2.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-167) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bede2ee9c3fc43b2).

  <a id="reading-method-capi_bede2ee9c3fc43b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10445)

  **Форма вызова [`glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10445):**

  ```lm2
  math\linear\cglm\glms_ivec2_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-607) · [LMX adapter: math.lm2:10437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10437)

  Источник: [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-607) · [LMX adapter: math.lm2:10437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10437) · [ivec2.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-601) · [LMX adapter: math.lm2:10437](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10437)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b72871360feb2e70).

  <a id="reading-method-capi_b72871360feb2e70"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10465)

  **Форма вызова [`glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10465):**

  ```lm2
  math\linear\cglm\glms_ivec2_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-594) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449)

  Источник: [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-594) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449) · [ivec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-588) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2c6ef968e5a03f9).

  <a id="reading-method-capi_e2c6ef968e5a03f9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10391)

  **Форма вызова [`glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10391):**

  ```lm2
  math\linear\cglm\glms_ivec2_div(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-277) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  Источник: [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-277) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379) · [ivec2.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-271) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd3dafd4f19f5b2c).

  <a id="reading-method-capi_dd3dafd4f19f5b2c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14441)

  **Форма вызова [`glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L14441):**

  ```lm2
  math\linear\cglm\glms_ivec2_divs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-292) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426)

  Источник: [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-292) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426) · [ivec2.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-287) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ed968fd0e2b526d).

  <a id="reading-method-capi_6ed968fd0e2b526d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10473)

  **Форма вызова [`glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10473):**

  ```lm2
  math\linear\cglm\glms_ivec2_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-158) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449)

  Источник: [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-158) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449) · [ivec2.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-151) · [LMX adapter: math.lm2:10449](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10449)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f0ebe09f10f19729).

  <a id="reading-method-capi_f0ebe09f10f19729"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14422)

  **Форма вызова [`glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14422):**

  ```lm2
  math\linear\cglm\glms_ivec2_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-633) · [LMX adapter: math.lm2:14414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14414)

  Источник: [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-633) · [LMX adapter: math.lm2:14414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14414) · [ivec2.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-628) · [LMX adapter: math.lm2:14414](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14414)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42fef36fe882a07a).

  <a id="reading-method-capi_42fef36fe882a07a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10433)

  **Форма вызова [`glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10433):**

  ```lm2
  math\linear\cglm\glms_ivec2_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-645) · [LMX adapter: math.lm2:10425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10425)

  Источник: [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-645) · [LMX adapter: math.lm2:10425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10425) · [ivec2.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-640) · [LMX adapter: math.lm2:10425](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10425)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b74f1f7b61daa4b).

  <a id="reading-method-capi_1b74f1f7b61daa4b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9853)

  **Форма вызова [`glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9853):**

  ```lm2
  math\linear\cglm\glms_ivec2_fill(input_val)
  ```

  **Реализация в заголовке:** [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-619) · [LMX adapter: math.lm2:9848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9848)

  Источник: [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-619) · [LMX adapter: math.lm2:9848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9848) · [ivec2.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-614) · [LMX adapter: math.lm2:9848](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9848)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25e9cd32caf94178).

  <a id="reading-method-capi_25e9cd32caf94178"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10316)

  **Форма вызова [`glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10316):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-427) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-427) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-420) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87d4bd8eba2bde78).

  <a id="reading-method-capi_87d4bd8eba2bde78"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10324)

  **Форма вызова [`glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10324):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-563) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-563) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-556) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5efd8d7508cd50d).

  <a id="reading-method-capi_b5efd8d7508cd50d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10397)

  **Форма вызова [`glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10397):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-658) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  Источник: [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-658) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379) · [ivec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-652) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9933cc105e534c89).

  <a id="reading-method-capi_9933cc105e534c89"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10332)

  **Форма вызова [`glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10332):**

  ```lm2
  math\linear\cglm\glms_ivec2_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-444) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-444) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-437) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6041d2b90cf8799).

  <a id="reading-method-capi_e6041d2b90cf8799"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10340)

  **Форма вызова [`glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10340):**

  ```lm2
  math\linear\cglm\glms_ivec2_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-580) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-580) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-573) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_64e615ff072a4287).

  <a id="reading-method-capi_64e615ff072a4287"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10403)

  **Форма вызова [`glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10403):**

  ```lm2
  math\linear\cglm\glms_ivec2_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-673) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  Источник: [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-673) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379) · [ivec2.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-667) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f7dc9b1bc8014b4).

  <a id="reading-method-capi_1f7dc9b1bc8014b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10409)

  **Форма вызова [`glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10409):**

  ```lm2
  math\linear\cglm\glms_ivec2_mod(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-307) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  Источник: [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-307) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379) · [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-301) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f18fe755afcf5de).

  <a id="reading-method-capi_2f18fe755afcf5de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10415)

  **Форма вызова [`glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10415):**

  ```lm2
  math\linear\cglm\glms_ivec2_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-247) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  Источник: [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-247) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379) · [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-241) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d653bb9bead227d7).

  <a id="reading-method-capi_d653bb9bead227d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10348)

  **Форма вызова [`glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10348):**

  ```lm2
  math\linear\cglm\glms_ivec2_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-393) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-393) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-386) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_554701327206b5ca).

  <a id="reading-method-capi_554701327206b5ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14505)

  **Форма вызова [`glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L14505):**

  ```lm2
  math\linear\cglm\glms_ivec2_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-410) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  Источник: [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-410) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476) · [ivec2.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-403) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_344f8d81e329f6fd).

  <a id="reading-method-capi_344f8d81e329f6fd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10357)

  **Форма вызова [`glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10357):**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-529) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-529) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-522) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35990844016726f0).

  <a id="reading-method-capi_35990844016726f0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14514)

  **Форма вызова [`glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14514):**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-546) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  Источник: [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-546) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476) · [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-539) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c51273c80bbc65f).

  <a id="reading-method-capi_8c51273c80bbc65f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L23790)

  **Форма вызова [`glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L23790):**

  ```lm2
  math\linear\cglm\glms_ivec2_one()
  ```

  **Реализация в заголовке:** [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-142) · [LMX adapter: math.lm2:23785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23785)

  Источник: [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-142) · [LMX adapter: math.lm2:23785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23785)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d213acac722be01f).

  <a id="reading-method-capi_d213acac722be01f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L14409)

  **Форма вызова [`glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L14409):**

  ```lm2
  math\linear\cglm\glms_ivec2_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-97) · [LMX adapter: math.lm2:14398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14398)

  Источник: [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-97) · [LMX adapter: math.lm2:14398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14398) · [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-91) · [LMX adapter: math.lm2:14398](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14398)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c70859e2783ae367).

  <a id="reading-method-capi_c70859e2783ae367"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14393)

  **Форма вызова [`glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14393):**

  ```lm2
  math\linear\cglm\glms_ivec2_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-84) · [LMX adapter: math.lm2:14387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14387)

  Источник: [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-84) · [LMX adapter: math.lm2:14387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14387) · [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-84) · [LMX adapter: math.lm2:14387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0605bcb56a5f5514).

  <a id="reading-method-capi_0605bcb56a5f5514"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14448)

  **Форма вызова [`glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L14448):**

  ```lm2
  math\linear\cglm\glms_ivec2_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-262) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426)

  Источник: [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-262) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426) · [ivec2.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-257) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d4e2ae255f58110e).

  <a id="reading-method-capi_d4e2ae255f58110e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10421)

  **Форма вызова [`glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10421):**

  ```lm2
  math\linear\cglm\glms_ivec2_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-217) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  Источник: [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-217) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379) · [ivec2.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-211) · [LMX adapter: math.lm2:10379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c08ae1e3b47f41d8).

  <a id="reading-method-capi_c08ae1e3b47f41d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10366)

  **Форма вызова [`glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10366):**

  ```lm2
  math\linear\cglm\glms_ivec2_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-359) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-359) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-352) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee932213ebff2538).

  <a id="reading-method-capi_ee932213ebff2538"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14523)

  **Форма вызова [`glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L14523):**

  ```lm2
  math\linear\cglm\glms_ivec2_subadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-376) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  Источник: [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-376) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476) · [ivec2.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-369) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b232892dcb172a24).

  <a id="reading-method-capi_b232892dcb172a24"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14455)

  **Форма вызова [`glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L14455):**

  ```lm2
  math\linear\cglm\glms_ivec2_subs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-232) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426)

  Источник: [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-232) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426) · [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-227) · [LMX adapter: math.lm2:14426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14426)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dccaf2880f1b2e79).

  <a id="reading-method-capi_dccaf2880f1b2e79"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10375)

  **Форма вызова [`glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10375):**

  ```lm2
  math\linear\cglm\glms_ivec2_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-461) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  Источник: [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-461) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291) · [ivec2.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-454) · [LMX adapter: math.lm2:10291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28e0babb24f63b57).

  <a id="reading-method-capi_28e0babb24f63b57"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14532)

  **Форма вызова [`glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14532):**

  ```lm2
  math\linear\cglm\glms_ivec2_subsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-478) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  Источник: [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-478) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476) · [ivec2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-471) · [LMX adapter: math.lm2:14476](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14476)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fe30fc36881df5c).

  <a id="reading-method-capi_4fe30fc36881df5c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L14149)

  **Форма вызова [`glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L14149):**

  ```lm2
  math\linear\cglm\glms_ivec2_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-114) · [LMX adapter: math.lm2:14138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14138)

  Источник: [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-114) · [LMX adapter: math.lm2:14138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14138) · [ivec2.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-108) · [LMX adapter: math.lm2:14138](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14138)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8544584ac4ec0cfa).

  <a id="reading-method-capi_8544584ac4ec0cfa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L23795)

  **Форма вызова [`glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L23795):**

  ```lm2
  math\linear\cglm\glms_ivec2_zero()
  ```

  **Реализация в заголовке:** [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-129) · [LMX adapter: math.lm2:23785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23785)

  Источник: [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-129) · [LMX adapter: math.lm2:23785](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23785)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e98b27b83d933802).

  <a id="reading-method-capi_e98b27b83d933802"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L11589)

  инициализировать ivec3 с помощью ivec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L11589):**

  ```lm2
  math\linear\cglm\glms_ivec3(input_v4)
  ```

  <a id="worked-capi_ccc0ce92f63c0623"></a>
  **Пример на LMX · `glms_ivec3`**

  Соберём входные данные для `glms_ivec3` в одном описании метода.

  ```lm2
  ReadGlmsIvec3:
      v4 :math\linear\cglm\ivec4s
      return: math\linear\cglm\ivec3s
      run:
          return: math\linear\cglm\glms_ivec3(v4)
  ```

  При вызове `run` получим значение типа `ivec3s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-82) · [LMX adapter: math.lm2:11582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11582)

  Источник: [ivec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-74) · [LMX adapter: math.lm2:11582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11582) · [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-82) · [LMX adapter: math.lm2:11582](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11582)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccc0ce92f63c0623).

  <a id="reading-method-capi_ccc0ce92f63c0623"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L23973)

  Упаковать array ivec3 в array ivec3s.

  **Форма вызова [`glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L23973):**

  ```lm2
  math\linear\cglm\glms_ivec3_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (41)</summary>

  - [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-97) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-114) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-129) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-142) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-158) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-175) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-189) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-202) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-217) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-232) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-262) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-277) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-292) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-307) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-342) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-359) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-376) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-393) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-410) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-427) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-444) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-461) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-478) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-495) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-512) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-529) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-546) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-563) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-580) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-597) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-611) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-624) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-636) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-650) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-662) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-675) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-690) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-706) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-719) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)

  </details>

  Источник: [ivec3.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-88) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960) · [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-97) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8de817da840f6000).

  <a id="reading-method-capi_8de817da840f6000"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11085)

  **Форма вызова [`glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11085):**

  ```lm2
  math\linear\cglm\glms_ivec3_abs(input_v)
  ```

  **Реализация в заголовке:** [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-719) · [LMX adapter: math.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11080)

  Источник: [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-719) · [LMX adapter: math.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11080) · [ivec3.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-714) · [LMX adapter: math.lm2:11080](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11080)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_504ae1572969a5f4).

  <a id="reading-method-capi_504ae1572969a5f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10996)

  **Форма вызова [`glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L10996):**

  ```lm2
  math\linear\cglm\glms_ivec3_add(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-202) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  Источник: [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-202) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990) · [ivec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-196) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63eb0a3163da92bb).

  <a id="reading-method-capi_63eb0a3163da92bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10910)

  **Форма вызова [`glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L10910):**

  ```lm2
  math\linear\cglm\glms_ivec3_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-342) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-342) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-335) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e224b8a6c612d92).

  <a id="reading-method-capi_6e224b8a6c612d92"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14920)

  **Форма вызова [`glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L14920):**

  ```lm2
  math\linear\cglm\glms_ivec3_addadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-359) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  Источник: [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-359) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909) · [ivec3.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-352) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e21e9df2e29dc43).

  <a id="reading-method-capi_6e21e9df2e29dc43"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14867)

  **Форма вызова [`glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L14867):**

  ```lm2
  math\linear\cglm\glms_ivec3_adds(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-217) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859)

  Источник: [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-217) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859) · [ivec3.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-212) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_68a2e7bdbaeb90b7).

  <a id="reading-method-capi_68a2e7bdbaeb90b7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10919)

  **Форма вызова [`glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L10919):**

  ```lm2
  math\linear\cglm\glms_ivec3_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-512) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-512) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-505) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0df256a5b224574a).

  <a id="reading-method-capi_0df256a5b224574a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14929)

  **Форма вызова [`glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L14929):**

  ```lm2
  math\linear\cglm\glms_ivec3_addsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-529) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  Источник: [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-529) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909) · [ivec3.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-522) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60f1214e5fd89ef8).

  <a id="reading-method-capi_60f1214e5fd89ef8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14904)

  **Форма вызова [`glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L14904):**

  ```lm2
  math\linear\cglm\glms_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-706) · [LMX adapter: math.lm2:14893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14893)

  Источник: [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-706) · [LMX adapter: math.lm2:14893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14893) · [ivec3.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-701) · [LMX adapter: math.lm2:14893](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14893)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbe01074bbeb0b9c).

  <a id="reading-method-capi_dbe01074bbeb0b9c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11056)

  **Форма вызова [`glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11056):**

  ```lm2
  math\linear\cglm\glms_ivec3_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-624) · [LMX adapter: math.lm2:11048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11048)

  Источник: [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-624) · [LMX adapter: math.lm2:11048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11048) · [ivec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-618) · [LMX adapter: math.lm2:11048](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11048)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec3a17f8aef0550b).

  <a id="reading-method-capi_ec3a17f8aef0550b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11068)

  **Форма вызова [`glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11068):**

  ```lm2
  math\linear\cglm\glms_ivec3_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-611) · [LMX adapter: math.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11060)

  Источник: [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-611) · [LMX adapter: math.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11060) · [ivec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-605) · [LMX adapter: math.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11060)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_574749e61a2a09e2).

  <a id="reading-method-capi_574749e61a2a09e2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11002)

  **Форма вызова [`glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11002):**

  ```lm2
  math\linear\cglm\glms_ivec3_div(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-292) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  Источник: [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-292) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990) · [ivec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-286) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b9396b5089d9d1c8).

  <a id="reading-method-capi_b9396b5089d9d1c8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14874)

  **Форма вызова [`glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L14874):**

  ```lm2
  math\linear\cglm\glms_ivec3_divs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-307) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859)

  Источник: [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-307) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859) · [ivec3.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-302) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ebfa8d3e8ac5656a).

  <a id="reading-method-capi_ebfa8d3e8ac5656a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11076)

  **Форма вызова [`glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11076):**

  ```lm2
  math\linear\cglm\glms_ivec3_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-158) · [LMX adapter: math.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11060)

  Источник: [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-158) · [LMX adapter: math.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11060) · [ivec3.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-151) · [LMX adapter: math.lm2:11060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11060)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e68deeff8750fa8a).

  <a id="reading-method-capi_e68deeff8750fa8a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14855)

  **Форма вызова [`glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L14855):**

  ```lm2
  math\linear\cglm\glms_ivec3_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-650) · [LMX adapter: math.lm2:14847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14847)

  Источник: [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-650) · [LMX adapter: math.lm2:14847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14847) · [ivec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-645) · [LMX adapter: math.lm2:14847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14847)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e94ec4ca15ddee30).

  <a id="reading-method-capi_e94ec4ca15ddee30"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11044)

  **Форма вызова [`glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11044):**

  ```lm2
  math\linear\cglm\glms_ivec3_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-662) · [LMX adapter: math.lm2:11036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11036)

  Источник: [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-662) · [LMX adapter: math.lm2:11036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11036) · [ivec3.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-657) · [LMX adapter: math.lm2:11036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_55e0dd213851bef7).

  <a id="reading-method-capi_55e0dd213851bef7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L9862)

  **Форма вызова [`glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L9862):**

  ```lm2
  math\linear\cglm\glms_ivec3_fill(input_val)
  ```

  **Реализация в заголовке:** [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-636) · [LMX adapter: math.lm2:9857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9857)

  Источник: [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-636) · [LMX adapter: math.lm2:9857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9857) · [ivec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-631) · [LMX adapter: math.lm2:9857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9857)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4156aa026a09644a).

  <a id="reading-method-capi_4156aa026a09644a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10927)

  **Форма вызова [`glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10927):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-444) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-444) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-437) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe77667afb46db98).

  <a id="reading-method-capi_fe77667afb46db98"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10935)

  **Форма вызова [`glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10935):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-580) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-580) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-573) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53ecfd876df7d6c6).

  <a id="reading-method-capi_53ecfd876df7d6c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11008)

  **Форма вызова [`glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11008):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-675) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  Источник: [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-675) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990) · [ivec3.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-669) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c608326292be055a).

  <a id="reading-method-capi_c608326292be055a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10943)

  **Форма вызова [`glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L10943):**

  ```lm2
  math\linear\cglm\glms_ivec3_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-461) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-461) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-454) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20e43de99aad01d4).

  <a id="reading-method-capi_20e43de99aad01d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10951)

  **Форма вызова [`glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L10951):**

  ```lm2
  math\linear\cglm\glms_ivec3_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-597) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-597) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-590) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87b2c09680dfc722).

  <a id="reading-method-capi_87b2c09680dfc722"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11014)

  **Форма вызова [`glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11014):**

  ```lm2
  math\linear\cglm\glms_ivec3_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-690) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  Источник: [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-690) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990) · [ivec3.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-684) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1df7cc5f98cc18e).

  <a id="reading-method-capi_b1df7cc5f98cc18e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11020)

  **Форма вызова [`glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11020):**

  ```lm2
  math\linear\cglm\glms_ivec3_mod(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  Источник: [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-324) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990) · [ivec3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-318) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c33ea2ef8d69271).

  <a id="reading-method-capi_4c33ea2ef8d69271"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11026)

  **Форма вызова [`glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11026):**

  ```lm2
  math\linear\cglm\glms_ivec3_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-262) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  Источник: [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-262) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990) · [ivec3.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-256) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9b4db4a4e8e286c3).

  <a id="reading-method-capi_9b4db4a4e8e286c3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10959)

  **Форма вызова [`glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L10959):**

  ```lm2
  math\linear\cglm\glms_ivec3_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-410) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-410) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-403) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_549fe0de1d5dd782).

  <a id="reading-method-capi_549fe0de1d5dd782"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14938)

  **Форма вызова [`glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L14938):**

  ```lm2
  math\linear\cglm\glms_ivec3_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-427) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  Источник: [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-427) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909) · [ivec3.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-420) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83b9734749f3b4e4).

  <a id="reading-method-capi_83b9734749f3b4e4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10968)

  **Форма вызова [`glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10968):**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-546) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-546) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-539) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9683c50655de9592).

  <a id="reading-method-capi_9683c50655de9592"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14947)

  **Форма вызова [`glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L14947):**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-563) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  Источник: [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-563) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909) · [ivec3.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-556) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_34ee37956730fc0f).

  <a id="reading-method-capi_34ee37956730fc0f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11094)

  **Форма вызова [`glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11094):**

  ```lm2
  math\linear\cglm\glms_ivec3_norm(input_v)
  ```

  **Реализация в заголовке:** [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-189) · [LMX adapter: math.lm2:11089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11089)

  Источник: [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-189) · [LMX adapter: math.lm2:11089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11089) · [ivec3.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-183) · [LMX adapter: math.lm2:11089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11089)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d32a0a5ae6fcebc).

  <a id="reading-method-capi_6d32a0a5ae6fcebc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11100)

  **Форма вызова [`glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11100):**

  ```lm2
  math\linear\cglm\glms_ivec3_norm2(input_v)
  ```

  **Реализация в заголовке:** [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-175) · [LMX adapter: math.lm2:11089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11089)

  Источник: [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-175) · [LMX adapter: math.lm2:11089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11089) · [ivec3.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-169) · [LMX adapter: math.lm2:11089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11089)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e3839883fc4909a7).

  <a id="reading-method-capi_e3839883fc4909a7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L23803)

  **Форма вызова [`glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L23803):**

  ```lm2
  math\linear\cglm\glms_ivec3_one()
  ```

  **Реализация в заголовке:** [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-142) · [LMX adapter: math.lm2:23798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23798)

  Источник: [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-142) · [LMX adapter: math.lm2:23798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23798)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1cd6f9987d7fd5d7).

  <a id="reading-method-capi_1cd6f9987d7fd5d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L14829)

  **Форма вызова [`glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L14829):**

  ```lm2
  math\linear\cglm\glms_ivec3_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-97) · [LMX adapter: math.lm2:14818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14818)

  Источник: [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-97) · [LMX adapter: math.lm2:14818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14818) · [ivec3.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-91) · [LMX adapter: math.lm2:14818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31ba2fd71c28ed02).

  <a id="reading-method-capi_31ba2fd71c28ed02"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L14813)

  **Форма вызова [`glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L14813):**

  ```lm2
  math\linear\cglm\glms_ivec3_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-70) · [LMX adapter: math.lm2:14807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14807)

  Источник: [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-70) · [LMX adapter: math.lm2:14807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14807) · [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-70) · [LMX adapter: math.lm2:14807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14807)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8ddb5be0ac3c7cf).

  <a id="reading-method-capi_d8ddb5be0ac3c7cf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14881)

  **Форма вызова [`glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L14881):**

  ```lm2
  math\linear\cglm\glms_ivec3_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-277) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859)

  Источник: [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-277) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859) · [ivec3.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-272) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54eb9903a5581250).

  <a id="reading-method-capi_54eb9903a5581250"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11032)

  **Форма вызова [`glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11032):**

  ```lm2
  math\linear\cglm\glms_ivec3_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-232) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  Источник: [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-232) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990) · [ivec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-226) · [LMX adapter: math.lm2:10990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d3055d4f7d7ad99).

  <a id="reading-method-capi_4d3055d4f7d7ad99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10977)

  **Форма вызова [`glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L10977):**

  ```lm2
  math\linear\cglm\glms_ivec3_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-376) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-376) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-369) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04590704e13869b5).

  <a id="reading-method-capi_04590704e13869b5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14956)

  **Форма вызова [`glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L14956):**

  ```lm2
  math\linear\cglm\glms_ivec3_subadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-393) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  Источник: [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-393) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909) · [ivec3.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-386) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24c6ee2bba2e17c1).

  <a id="reading-method-capi_24c6ee2bba2e17c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14888)

  **Форма вызова [`glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L14888):**

  ```lm2
  math\linear\cglm\glms_ivec3_subs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859)

  Источник: [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-247) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859) · [ivec3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-242) · [LMX adapter: math.lm2:14859](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14859)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7421cc0064257d7).

  <a id="reading-method-capi_e7421cc0064257d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10986)

  **Форма вызова [`glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L10986):**

  ```lm2
  math\linear\cglm\glms_ivec3_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-478) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  Источник: [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-478) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902) · [ivec3.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-471) · [LMX adapter: math.lm2:10902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16d277ba3bbc26f5).

  <a id="reading-method-capi_16d277ba3bbc26f5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14965)

  **Форма вызова [`glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L14965):**

  ```lm2
  math\linear\cglm\glms_ivec3_subsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-495) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  Источник: [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-495) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909) · [ivec3.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-488) · [LMX adapter: math.lm2:14909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14909)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f51b3a4eb14fe1fd).

  <a id="reading-method-capi_f51b3a4eb14fe1fd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L14548)

  **Форма вызова [`glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L14548):**

  ```lm2
  math\linear\cglm\glms_ivec3_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-114) · [LMX adapter: math.lm2:14537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14537)

  Источник: [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-114) · [LMX adapter: math.lm2:14537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14537) · [ivec3.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-108) · [LMX adapter: math.lm2:14537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14537)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_375ef378f51dbb9c).

  <a id="reading-method-capi_375ef378f51dbb9c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L23808)

  **Форма вызова [`glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L23808):**

  ```lm2
  math\linear\cglm\glms_ivec3_zero()
  ```

  **Реализация в заголовке:** [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-129) · [LMX adapter: math.lm2:23798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23798)

  Источник: [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-129) · [LMX adapter: math.lm2:23798](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23798)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17443aa362ded5c2).

  <a id="reading-method-capi_17443aa362ded5c2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14843)

  инициализировать ivec4 с помощью ivec3

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L14843):**

  ```lm2
  math\linear\cglm\glms_ivec4(input_v3 input_last)
  ```

  <a id="worked-capi_b6e7fd51febd3329"></a>
  **Пример на LMX · `glms_ivec4`**

  Соберём входные данные для `glms_ivec4` в одном описании метода.

  ```lm2
  ReadGlmsIvec4:
      v3 :math\linear\cglm\ivec3s
      last :int
      return: math\linear\cglm\ivec4s
      run:
          return: math\linear\cglm\glms_ivec4(v3 last)
  ```

  При вызове `run` получим значение типа `ivec4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [ivec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-75) · [LMX adapter: math.lm2:14834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14834)

  Источник: [ivec4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-66) · [LMX adapter: math.lm2:14834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14834) · [ivec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-75) · [LMX adapter: math.lm2:14834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14834)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6e7fd51febd3329).

  <a id="reading-method-capi_b6e7fd51febd3329"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L23980)

  Упаковать array ivec4 в array ivec4s

  **Форма вызова [`glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L23980):**

  ```lm2
  math\linear\cglm\glms_ivec4_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (32)</summary>

  - [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-90) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-107) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-122) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-135) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-150) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-165) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-180) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-195) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-210) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-243) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-260) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-277) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-311) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-328) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-345) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-362) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-379) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-396) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-413) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-430) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-447) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-464) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-481) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-498) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-512) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-525) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-538) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-553) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-569) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)
  - [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-582) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)

  </details>

  Источник: [ivec4.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-81) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960) · [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-90) · [LMX adapter: math.lm2:23960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb5145c17ad5307d).

  <a id="reading-method-capi_bb5145c17ad5307d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11578)

  **Форма вызова [`glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11578):**

  ```lm2
  math\linear\cglm\glms_ivec4_abs(input_v)
  ```

  **Реализация в заголовке:** [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-582) · [LMX adapter: math.lm2:11573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11573)

  Источник: [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-582) · [LMX adapter: math.lm2:11573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11573) · [ivec4.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-577) · [LMX adapter: math.lm2:11573](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11573)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7bd45b9b324170).

  <a id="reading-method-capi_2c7bd45b9b324170"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11521)

  **Форма вызова [`glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11521):**

  ```lm2
  math\linear\cglm\glms_ivec4_add(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-150) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  Источник: [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-150) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515) · [ivec4.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-144) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5702213a24b1ce2).

  <a id="reading-method-capi_e5702213a24b1ce2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11435)

  **Форма вызова [`glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11435):**

  ```lm2
  math\linear\cglm\glms_ivec4_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-243) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-243) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-236) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f690030ceddc690b).

  <a id="reading-method-capi_f690030ceddc690b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15262)

  **Форма вызова [`glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15262):**

  ```lm2
  math\linear\cglm\glms_ivec4_addadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-260) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  Источник: [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-260) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251) · [ivec4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-253) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c2d5edf65dcde89).

  <a id="reading-method-capi_2c2d5edf65dcde89"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15216)

  **Форма вызова [`glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15216):**

  ```lm2
  math\linear\cglm\glms_ivec4_adds(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-165) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208)

  Источник: [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-165) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208) · [ivec4.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-160) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_716106faa6929ea5).

  <a id="reading-method-capi_716106faa6929ea5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11444)

  **Форма вызова [`glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11444):**

  ```lm2
  math\linear\cglm\glms_ivec4_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-413) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-413) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-406) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_786bbd368522c6c5).

  <a id="reading-method-capi_786bbd368522c6c5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15271)

  **Форма вызова [`glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15271):**

  ```lm2
  math\linear\cglm\glms_ivec4_addsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-430) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  Источник: [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-430) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251) · [ivec4.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-423) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be12bedecf0a3c47).

  <a id="reading-method-capi_be12bedecf0a3c47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15246)

  **Форма вызова [`glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15246):**

  ```lm2
  math\linear\cglm\glms_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-569) · [LMX adapter: math.lm2:15235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15235)

  Источник: [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-569) · [LMX adapter: math.lm2:15235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15235) · [ivec4.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-564) · [LMX adapter: math.lm2:15235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9968aeb1b59c423b).

  <a id="reading-method-capi_9968aeb1b59c423b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11557)

  **Форма вызова [`glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11557):**

  ```lm2
  math\linear\cglm\glms_ivec4_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-525) · [LMX adapter: math.lm2:11549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11549)

  Источник: [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-525) · [LMX adapter: math.lm2:11549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11549) · [ivec4.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-519) · [LMX adapter: math.lm2:11549](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11549)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7578ed40e2e2bdb5).

  <a id="reading-method-capi_7578ed40e2e2bdb5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11569)

  **Форма вызова [`glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11569):**

  ```lm2
  math\linear\cglm\glms_ivec4_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-512) · [LMX adapter: math.lm2:11561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11561)

  Источник: [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-512) · [LMX adapter: math.lm2:11561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11561) · [ivec4.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-506) · [LMX adapter: math.lm2:11561](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11561)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a82c8f2ca133bf75).

  <a id="reading-method-capi_a82c8f2ca133bf75"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11452)

  **Форма вызова [`glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11452):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-345) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-345) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-338) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a9904c301a412de).

  <a id="reading-method-capi_9a9904c301a412de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11460)

  **Форма вызова [`glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11460):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-481) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-481) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-474) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_badebb3422fc47e7).

  <a id="reading-method-capi_badebb3422fc47e7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11527)

  **Форма вызова [`glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11527):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-538) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  Источник: [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-538) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515) · [ivec4.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-532) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6eed71288f0307d4).

  <a id="reading-method-capi_6eed71288f0307d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11468)

  **Форма вызова [`glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11468):**

  ```lm2
  math\linear\cglm\glms_ivec4_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-362) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-362) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-355) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3637e7448c3f0b69).

  <a id="reading-method-capi_3637e7448c3f0b69"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11476)

  **Форма вызова [`glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11476):**

  ```lm2
  math\linear\cglm\glms_ivec4_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-498) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-498) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-491) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ca6aedbbed4095b).

  <a id="reading-method-capi_1ca6aedbbed4095b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11533)

  **Форма вызова [`glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11533):**

  ```lm2
  math\linear\cglm\glms_ivec4_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-553) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  Источник: [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-553) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515) · [ivec4.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-547) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b514b53f019ca002).

  <a id="reading-method-capi_b514b53f019ca002"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11539)

  **Форма вызова [`glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11539):**

  ```lm2
  math\linear\cglm\glms_ivec4_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-210) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  Источник: [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-210) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515) · [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-204) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b8a7f2fc4ec93f09).

  <a id="reading-method-capi_b8a7f2fc4ec93f09"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11484)

  **Форма вызова [`glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11484):**

  ```lm2
  math\linear\cglm\glms_ivec4_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-311) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-311) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-304) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a7f404ba499fa82).

  <a id="reading-method-capi_0a7f404ba499fa82"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15280)

  **Форма вызова [`glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15280):**

  ```lm2
  math\linear\cglm\glms_ivec4_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-328) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  Источник: [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-328) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251) · [ivec4.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-321) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7698f12dd6b31dce).

  <a id="reading-method-capi_7698f12dd6b31dce"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11493)

  **Форма вызова [`glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11493):**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-447) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-447) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-440) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7adb909e89c13471).

  <a id="reading-method-capi_7adb909e89c13471"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15289)

  **Форма вызова [`glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15289):**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-464) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  Источник: [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-464) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251) · [ivec4.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-457) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_98948854cad31388).

  <a id="reading-method-capi_98948854cad31388"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L23816)

  **Форма вызова [`glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L23816):**

  ```lm2
  math\linear\cglm\glms_ivec4_one()
  ```

  **Реализация в заголовке:** [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-135) · [LMX adapter: math.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23811)

  Источник: [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-135) · [LMX adapter: math.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9de8ca8d56c67faf).

  <a id="reading-method-capi_9de8ca8d56c67faf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L15203)

  **Форма вызова [`glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L15203):**

  ```lm2
  math\linear\cglm\glms_ivec4_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-90) · [LMX adapter: math.lm2:15192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15192)

  Источник: [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-90) · [LMX adapter: math.lm2:15192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15192) · [ivec4.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-84) · [LMX adapter: math.lm2:15192](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15192)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d199febb71634391).

  <a id="reading-method-capi_d199febb71634391"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15187)

  **Форма вызова [`glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15187):**

  ```lm2
  math\linear\cglm\glms_ivec4_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-56) · [LMX adapter: math.lm2:15181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15181)

  Источник: [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-56) · [LMX adapter: math.lm2:15181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15181) · [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-56) · [LMX adapter: math.lm2:15181](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80afe3662856579e).

  <a id="reading-method-capi_80afe3662856579e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15223)

  **Форма вызова [`glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15223):**

  ```lm2
  math\linear\cglm\glms_ivec4_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208)

  Источник: [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-225) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208) · [ivec4.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-220) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04b2526c38b12994).

  <a id="reading-method-capi_04b2526c38b12994"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11545)

  **Форма вызова [`glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11545):**

  ```lm2
  math\linear\cglm\glms_ivec4_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-180) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  Источник: [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-180) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515) · [ivec4.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-174) · [LMX adapter: math.lm2:11515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11515)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53c278f0f54416ae).

  <a id="reading-method-capi_53c278f0f54416ae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11502)

  **Форма вызова [`glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11502):**

  ```lm2
  math\linear\cglm\glms_ivec4_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-277) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-277) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-270) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c39dd3244c8af110).

  <a id="reading-method-capi_c39dd3244c8af110"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15298)

  **Форма вызова [`glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15298):**

  ```lm2
  math\linear\cglm\glms_ivec4_subadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  Источник: [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-294) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251) · [ivec4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-287) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70d38c807958e3d2).

  <a id="reading-method-capi_70d38c807958e3d2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15230)

  **Форма вызова [`glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15230):**

  ```lm2
  math\linear\cglm\glms_ivec4_subs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-195) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208)

  Источник: [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-195) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208) · [ivec4.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-190) · [LMX adapter: math.lm2:15208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12917d86a2211145).

  <a id="reading-method-capi_12917d86a2211145"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11511)

  **Форма вызова [`glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11511):**

  ```lm2
  math\linear\cglm\glms_ivec4_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-379) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  Источник: [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-379) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427) · [ivec4.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-372) · [LMX adapter: math.lm2:11427](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11427)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99f9b24c5df7b1e9).

  <a id="reading-method-capi_99f9b24c5df7b1e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15307)

  **Форма вызова [`glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15307):**

  ```lm2
  math\linear\cglm\glms_ivec4_subsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-396) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  Источник: [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-396) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251) · [ivec4.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-389) · [LMX adapter: math.lm2:15251](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15251)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f22d54d2be3d6ff0).

  <a id="reading-method-capi_f22d54d2be3d6ff0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L14981)

  **Форма вызова [`glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L14981):**

  ```lm2
  math\linear\cglm\glms_ivec4_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-107) · [LMX adapter: math.lm2:14970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14970)

  Источник: [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-107) · [LMX adapter: math.lm2:14970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14970) · [ivec4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-101) · [LMX adapter: math.lm2:14970](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14970)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be7645672f5c410c).

  <a id="reading-method-capi_be7645672f5c410c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L23821)

  **Форма вызова [`glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L23821):**

  ```lm2
  math\linear\cglm\glms_ivec4_zero()
  ```

  **Реализация в заголовке:** [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-122) · [LMX adapter: math.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23811)

  Источник: [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-122) · [LMX adapter: math.lm2:23811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23811)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1d19ee99e4ea579).

  <a id="reading-method-capi_a1d19ee99e4ea579"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-v2"></a>
### Векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 компонентов (`vec2`). В массивных формах `normalize` и `clamp` изменяют вектор на месте; `glms_*` возвращает новое значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `from`, `to`, `t`, `edge` | Концы интерполяции и её параметр `t`; `edge`, `edge0`, `edge1` задают пороги функций `step`/`smoothstep`. |
| `n`, `eta`, `angle` | В отражении `n` — нормаль, в преломлении `eta` — отношение показателей преломления. `angle` измеряется в радианах; `axis` задаёт ось поворота. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25130)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25130):**

  ```lm2
  math\linear\cglm\glms_perlin_vec2(input_point)
  ```

  **Реализация в заголовке:** [noise.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-53) · [LMX adapter: math.lm2:25123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25123)

  Источник: [noise.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-45) · [LMX adapter: math.lm2:25123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25123) · [noise.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-53) · [LMX adapter: math.lm2:25123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7688779b84e8705).

  <a id="reading-method-capi_e7688779b84e8705"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L26972)

  инициализировать vec2 с помощью vec2

  **Результат:** пункт назначения

  **Форма вызова [`glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L26972):**

  ```lm2
  math\linear\cglm\glms_vec2(input_v3)
  ```

  <a id="worked-capi_66f80bdb67c7950a"></a>
  **Пример на LMX · `glms_vec2`**

  Соберём входные данные для `glms_vec2` в одном описании метода.

  ```lm2
  ReadGlmsVec2:
      v3 :math\linear\cglm\vec3s
      return: math\linear\cglm\vec2s
      run:
          return: math\linear\cglm\glms_vec2(v3)
  ```

  При вызове `run` получим значение типа `vec2s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [vec2.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-85) · [LMX adapter: math.lm2:26965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26965)

  Источник: [vec2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-77) · [LMX adapter: math.lm2:26965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26965) · [vec2.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-85) · [LMX adapter: math.lm2:26965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26965)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66f80bdb67c7950a).

  <a id="reading-method-capi_66f80bdb67c7950a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L8801)

  заполнить вектор указанным значением

  **Результат:** место назначения

  **Форма вызова [`glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L8801):**

  ```lm2
  math\linear\cglm\glms_vec2_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (63)</summary>

  - [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-54) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-68) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-80) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-91) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-103) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-115) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-149) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-161) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-187) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-201) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-215) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-229) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-244) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-290) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-305) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-332) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-100) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-117) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-132) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-145) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-161) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-177) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-194) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-207) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-220) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-235) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-250) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-265) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-280) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-295) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-310) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-325) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-340) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-357) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-373) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-389) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-405) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-421) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-437) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-453) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-469) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-485) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-501) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-517) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-533) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-546) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-559) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-573) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-588) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-603) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-616) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-629) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-644) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-660) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-677) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-692) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-706) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-721) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)
  - [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-743) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)

  </details>

  Источник: [vec2-ext.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-46) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793) · [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-54) · [LMX adapter: math.lm2:8793](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8793)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b9ad6f4297e968b4).

  <a id="reading-method-capi_b9ad6f4297e968b4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25139)

  **Форма вызова [`glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25139):**

  ```lm2
  math\linear\cglm\glms_vec2_abs(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-201) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  Источник: [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-201) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134) · [vec2-ext.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-196) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf7b55cc4bf30d9).

  <a id="reading-method-capi_9bf7b55cc4bf30d9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25016)

  **Форма вызова [`glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25016):**

  ```lm2
  math\linear\cglm\glms_vec2_add(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-220) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  Источник: [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-220) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010) · [vec2.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-214) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c63262bdfbd2df91).

  <a id="reading-method-capi_c63262bdfbd2df91"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24899)

  **Форма вызова [`glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L24899):**

  ```lm2
  math\linear\cglm\glms_vec2_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-357) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-357) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-351) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_29a3ca306e53fa43).

  <a id="reading-method-capi_29a3ca306e53fa43"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19829)

  **Форма вызова [`glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L19829):**

  ```lm2
  math\linear\cglm\glms_vec2_adds(input_a input_s)
  ```

  **Реализация в заголовке:** [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-235) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821)

  Источник: [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-235) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821) · [vec2.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-229) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b8e07de14a0ca3a6).

  <a id="reading-method-capi_b8e07de14a0ca3a6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24907)

  **Форма вызова [`glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L24907):**

  ```lm2
  math\linear\cglm\glms_vec2_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-469) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-469) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-463) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2853a040e2749551).

  <a id="reading-method-capi_2853a040e2749551"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25022)

  **Форма вызова [`glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25022):**

  ```lm2
  math\linear\cglm\glms_vec2_center(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-588) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  Источник: [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-588) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010) · [vec2.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-582) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_451211045032c1ad).

  <a id="reading-method-capi_451211045032c1ad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19931)

  **Форма вызова [`glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L19931):**

  ```lm2
  math\linear\cglm\glms_vec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-660) · [LMX adapter: math.lm2:19920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19920)

  Источник: [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-660) · [LMX adapter: math.lm2:19920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19920) · [vec2.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-655) · [LMX adapter: math.lm2:19920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19920)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7262b6b427ae35a).

  <a id="reading-method-capi_e7262b6b427ae35a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25006)

  **Форма вызова [`glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25006):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_conjugate(input_a input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-332) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24997)

  Источник: [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-332) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24997) · [vec2-ext.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-327) · [LMX adapter: math.lm2:24997](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24997)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_446a4b0a596caadd).

  <a id="reading-method-capi_446a4b0a596caadd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24918)

  **Форма вызова [`glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L24918):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_div(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-319) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2-ext.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-313) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b0cc0768307d6b9).

  <a id="reading-method-capi_8b0cc0768307d6b9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24929)

  **Форма вызова [`glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L24929):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-305) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-305) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2-ext.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-299) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2da922a1aed3167f).

  <a id="reading-method-capi_2da922a1aed3167f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25084)

  **Форма вызова [`glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25084):**

  ```lm2
  math\linear\cglm\glms_vec2_cross(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-177) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076)

  Источник: [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-177) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076) · [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-170) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a389e2953773a8c).

  <a id="reading-method-capi_7a389e2953773a8c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25092)

  **Форма вызова [`glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25092):**

  ```lm2
  math\linear\cglm\glms_vec2_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-603) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076)

  Источник: [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-603) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076) · [vec2.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-597) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_240adb1a3f987b6f).

  <a id="reading-method-capi_240adb1a3f987b6f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25100)

  **Форма вызова [`glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25100):**

  ```lm2
  math\linear\cglm\glms_vec2_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-616) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076)

  Источник: [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-616) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076) · [vec2.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-610) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e35a79950647b5dd).

  <a id="reading-method-capi_e35a79950647b5dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25028)

  **Форма вызова [`glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25028):**

  ```lm2
  math\linear\cglm\glms_vec2_div(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-325) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  Источник: [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-325) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010) · [vec2.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-319) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8c4a8ee6c5dacd4).

  <a id="reading-method-capi_a8c4a8ee6c5dacd4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19836)

  **Форма вызова [`glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L19836):**

  ```lm2
  math\linear\cglm\glms_vec2_divs(input_a input_s)
  ```

  **Реализация в заголовке:** [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-340) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821)

  Источник: [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-340) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821) · [vec2.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-334) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15916f463889a6ac).

  <a id="reading-method-capi_15916f463889a6ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25108)

  **Форма вызова [`glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25108):**

  ```lm2
  math\linear\cglm\glms_vec2_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-161) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076)

  Источник: [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-161) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076) · [vec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-154) · [LMX adapter: math.lm2:25076](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25076)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e98ac174b5f65d8).

  <a id="reading-method-capi_2e98ac174b5f65d8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19880)

  **Форма вызова [`glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L19880):**

  ```lm2
  math\linear\cglm\glms_vec2_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-68) · [LMX adapter: math.lm2:19872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19872)

  Источник: [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-68) · [LMX adapter: math.lm2:19872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19872) · [vec2-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-63) · [LMX adapter: math.lm2:19872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19872)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbd4f2cf5c5395e3).

  <a id="reading-method-capi_dbd4f2cf5c5395e3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25180)

  **Форма вызова [`glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25180):**

  ```lm2
  math\linear\cglm\glms_vec2_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-91) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174)

  Источник: [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-91) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174) · [vec2-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-87) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_844a65f983593474).

  <a id="reading-method-capi_844a65f983593474"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L19888)

  **Форма вызова [`glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L19888):**

  ```lm2
  math\linear\cglm\glms_vec2_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-80) · [LMX adapter: math.lm2:19872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19872)

  Источник: [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-80) · [LMX adapter: math.lm2:19872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19872) · [vec2-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-75) · [LMX adapter: math.lm2:19872](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19872)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f8df5c981747252).

  <a id="reading-method-capi_0f8df5c981747252"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25064)

  **Форма вызова [`glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25064):**

  ```lm2
  math\linear\cglm\glms_vec2_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-103) · [LMX adapter: math.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25056)

  Источник: [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-103) · [LMX adapter: math.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25056) · [vec2-ext.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-98) · [LMX adapter: math.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25056)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4be5fd895d588db).

  <a id="reading-method-capi_e4be5fd895d588db"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25072)

  **Форма вызова [`glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25072):**

  ```lm2
  math\linear\cglm\glms_vec2_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-115) · [LMX adapter: math.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25056)

  Источник: [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-115) · [LMX adapter: math.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25056) · [vec2-ext.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-110) · [LMX adapter: math.lm2:25056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25056)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8998b675f55f7c13).

  <a id="reading-method-capi_8998b675f55f7c13"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9735)

  **Форма вызова [`glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9735):**

  ```lm2
  math\linear\cglm\glms_vec2_fill(input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-54) · [LMX adapter: math.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9730)

  Источник: [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-54) · [LMX adapter: math.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9730) · [vec2-ext.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-49) · [LMX adapter: math.lm2:9730](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9730)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b0aed6727f075498).

  <a id="reading-method-capi_b0aed6727f075498"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25145)

  **Форма вызова [`glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25145):**

  ```lm2
  math\linear\cglm\glms_vec2_floor(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-229) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  Источник: [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-229) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134) · [vec2-ext.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-224) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_970663e5033b7e5d).

  <a id="reading-method-capi_970663e5033b7e5d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25150)

  **Форма вызова [`glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25150):**

  ```lm2
  math\linear\cglm\glms_vec2_fract(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-215) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  Источник: [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-215) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134) · [vec2-ext.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-210) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65452a45c072f512).

  <a id="reading-method-capi_65452a45c072f512"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25185)

  **Форма вызова [`glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25185):**

  ```lm2
  math\linear\cglm\glms_vec2_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-161) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174)

  Источник: [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-161) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174) · [vec2-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-157) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dcaa5e3aaceaef76).

  <a id="reading-method-capi_dcaa5e3aaceaef76"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25190)

  **Форма вызова [`glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25190):**

  ```lm2
  math\linear\cglm\glms_vec2_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-149) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174)

  Источник: [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-149) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174) · [vec2-ext.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-145) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6664421e77b8d10).

  <a id="reading-method-capi_d6664421e77b8d10"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25196)

  проверьте, все ли элементы действительны. Номер следует использовать только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25196):**

  ```lm2
  math\linear\cglm\glms_vec2_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-173) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174)

  Источник: [vec2-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-165) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174) · [vec2-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-173) · [LMX adapter: math.lm2:25174](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25174)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f298bb0f68aa142).

  <a id="reading-method-capi_2f298bb0f68aa142"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19985)

  **Форма вызова [`glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L19985):**

  ```lm2
  math\linear\cglm\glms_vec2_lerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-677) · [LMX adapter: math.lm2:19977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19977)

  Источник: [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-677) · [LMX adapter: math.lm2:19977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19977) · [vec2.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-670) · [LMX adapter: math.lm2:19977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19977)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f68f9bfab7dc3f3).

  <a id="reading-method-capi_5f68f9bfab7dc3f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L8758)

  **Форма вызова [`glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L8758):**

  ```lm2
  math\linear\cglm\glms_vec2_make(input_src)
  ```

  **Реализация в заголовке:** [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-706) · [LMX adapter: math.lm2:8752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8752)

  Источник: [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-706) · [LMX adapter: math.lm2:8752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8752) · [vec2.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-701) · [LMX adapter: math.lm2:8752](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8752)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d3d3f18eb7d7962).

  <a id="reading-method-capi_6d3d3f18eb7d7962"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25205)

  **Форма вызова [`glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25205):**

  ```lm2
  math\linear\cglm\glms_vec2_max(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200)

  Источник: [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-126) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200) · [vec2-ext.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-122) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02f65dd15da76318).

  <a id="reading-method-capi_02f65dd15da76318"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24937)

  **Форма вызова [`glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L24937):**

  ```lm2
  math\linear\cglm\glms_vec2_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-421) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-421) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-415) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96c19d69469293d3).

  <a id="reading-method-capi_96c19d69469293d3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24945)

  **Форма вызова [`glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L24945):**

  ```lm2
  math\linear\cglm\glms_vec2_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-517) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-517) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-511) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c00c4a50addf0df).

  <a id="reading-method-capi_2c00c4a50addf0df"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25034)

  **Форма вызова [`glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25034):**

  ```lm2
  math\linear\cglm\glms_vec2_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-629) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  Источник: [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-629) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010) · [vec2.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-623) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd2e188c3e1da98d).

  <a id="reading-method-capi_dd2e188c3e1da98d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25211)

  минимальное значение вектора

  **Форма вызова [`glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25211):**

  ```lm2
  math\linear\cglm\glms_vec2_min(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-137) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200)

  Источник: [vec2-ext.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-130) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200) · [vec2-ext.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-137) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1867a13ee3c830ec).

  <a id="reading-method-capi_1867a13ee3c830ec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24953)

  **Форма вызова [`glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L24953):**

  ```lm2
  math\linear\cglm\glms_vec2_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-437) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-437) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-431) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c09e6bb505ad1b81).

  <a id="reading-method-capi_c09e6bb505ad1b81"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24961)

  **Форма вызова [`glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L24961):**

  ```lm2
  math\linear\cglm\glms_vec2_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-533) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-533) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-527) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_379835b20a6816f4).

  <a id="reading-method-capi_379835b20a6816f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25040)

  **Форма вызова [`glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25040):**

  ```lm2
  math\linear\cglm\glms_vec2_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-644) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  Источник: [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-644) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010) · [vec2.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-638) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c04734d61a2e5ab).

  <a id="reading-method-capi_4c04734d61a2e5ab"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19900)

  **Форма вызова [`glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L19900):**

  ```lm2
  math\linear\cglm\glms_vec2_mods(input_v input_s)
  ```

  **Реализация в заголовке:** [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-244) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892)

  Источник: [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-244) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892) · [vec2-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-239) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6085eb278378135).

  <a id="reading-method-capi_d6085eb278378135"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25046)

  **Форма вызова [`glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25046):**

  ```lm2
  math\linear\cglm\glms_vec2_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-280) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  Источник: [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-280) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010) · [vec2.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-274) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9b2e5e684a940b83).

  <a id="reading-method-capi_9b2e5e684a940b83"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24969)

  **Форма вызова [`glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L24969):**

  ```lm2
  math\linear\cglm\glms_vec2_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-389) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-389) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-383) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a9e871aa1eb0468).

  <a id="reading-method-capi_2a9e871aa1eb0468"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19947)

  **Форма вызова [`glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L19947):**

  ```lm2
  math\linear\cglm\glms_vec2_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-405) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19936)

  Источник: [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-405) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19936) · [vec2.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-399) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19936)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2cf06b9cdde0a3e).

  <a id="reading-method-capi_a2cf06b9cdde0a3e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24977)

  **Форма вызова [`glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L24977):**

  ```lm2
  math\linear\cglm\glms_vec2_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-485) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-485) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-479) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ebe9c94a3203416).

  <a id="reading-method-capi_0ebe9c94a3203416"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19956)

  **Форма вызова [`glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L19956):**

  ```lm2
  math\linear\cglm\glms_vec2_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-501) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19936)

  Источник: [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-501) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19936) · [vec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-495) · [LMX adapter: math.lm2:19936](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19936)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb2718ce7d4af2bc).

  <a id="reading-method-capi_fb2718ce7d4af2bc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25155)

  **Форма вызова [`glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25155):**

  ```lm2
  math\linear\cglm\glms_vec2_negate(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-546) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  Источник: [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-546) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134) · [vec2.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-541) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7579391013c6b047).

  <a id="reading-method-capi_7579391013c6b047"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25216)

  **Форма вызова [`glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25216):**

  ```lm2
  math\linear\cglm\glms_vec2_norm(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-207) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200)

  Источник: [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-207) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200) · [vec2.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-201) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43d031813649a84e).

  <a id="reading-method-capi_43d031813649a84e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25222)

  **Форма вызова [`glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25222):**

  ```lm2
  math\linear\cglm\glms_vec2_norm2(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-194) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200)

  Источник: [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-194) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200) · [vec2.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-188) · [LMX adapter: math.lm2:25200](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25200)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ddda5006cd3f2be).

  <a id="reading-method-capi_5ddda5006cd3f2be"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25160)

  **Форма вызова [`glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25160):**

  ```lm2
  math\linear\cglm\glms_vec2_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-559) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  Источник: [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-559) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134) · [vec2.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-554) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d0738e2cd1deaeed).

  <a id="reading-method-capi_d0738e2cd1deaeed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L23916)

  **Форма вызова [`glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L23916):**

  ```lm2
  math\linear\cglm\glms_vec2_one()
  ```

  **Реализация в заголовке:** [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-145) · [LMX adapter: math.lm2:23911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23911)

  Источник: [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-145) · [LMX adapter: math.lm2:23911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23911)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b0143f4f2bbd4b6).

  <a id="reading-method-capi_0b0143f4f2bbd4b6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L19816)

  **Форма вызова [`glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L19816):**

  ```lm2
  math\linear\cglm\glms_vec2_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-100) · [LMX adapter: math.lm2:19805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19805)

  Источник: [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-100) · [LMX adapter: math.lm2:19805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19805) · [vec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-94) · [LMX adapter: math.lm2:19805](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19805)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6f4bf1c2fa4fd7).

  <a id="reading-method-capi_af6f4bf1c2fa4fd7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L19800)

  **Форма вызова [`glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L19800):**

  ```lm2
  math\linear\cglm\glms_vec2_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-77) · [LMX adapter: math.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19794)

  Источник: [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-77) · [LMX adapter: math.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19794) · [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-77) · [LMX adapter: math.lm2:19794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19794)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bce2e49332aeb36b).

  <a id="reading-method-capi_bce2e49332aeb36b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25250)

  **Форма вызова [`glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25250):**

  ```lm2
  math\linear\cglm\glms_vec2_reflect(input_v input_n)
  ```

  **Реализация в заголовке:** [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-721) · [LMX adapter: math.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25244)

  Источник: [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-721) · [LMX adapter: math.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25244) · [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-721) · [LMX adapter: math.lm2:25244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25244)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_150ee855018e3350).

  <a id="reading-method-capi_150ee855018e3350"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20004)

  **Форма вызова [`glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20004):**

  ```lm2
  math\linear\cglm\glms_vec2_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-743) · [LMX adapter: math.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19990)

  Источник: [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-743) · [LMX adapter: math.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19990) · [vec2.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-737) · [LMX adapter: math.lm2:19990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6bc7bfbeff5edf80).

  <a id="reading-method-capi_6bc7bfbeff5edf80"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19868)

  **Форма вызова [`glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L19868):**

  ```lm2
  math\linear\cglm\glms_vec2_rotate(input_v input_angle)
  ```

  **Реализация в заголовке:** [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-573) · [LMX adapter: math.lm2:19860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19860)

  Источник: [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-573) · [LMX adapter: math.lm2:19860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19860) · [vec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-568) · [LMX adapter: math.lm2:19860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19860)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_52b82817fa5f76cc).

  <a id="reading-method-capi_52b82817fa5f76cc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19907)

  **Форма вызова [`glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L19907):**

  ```lm2
  math\linear\cglm\glms_vec2_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-295) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892)

  Источник: [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-295) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892) · [vec2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-290) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc9ecc484b4667f8).

  <a id="reading-method-capi_bc9ecc484b4667f8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19915)

  **Форма вызова [`glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L19915):**

  ```lm2
  math\linear\cglm\glms_vec2_scale_as(input_v input_s)
  ```

  **Реализация в заголовке:** [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-310) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892)

  Источник: [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-310) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892) · [vec2.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-305) · [LMX adapter: math.lm2:19892](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19892)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c824c0b0a84a2f1e).

  <a id="reading-method-capi_c824c0b0a84a2f1e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25165)

  **Форма вызова [`glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25165):**

  ```lm2
  math\linear\cglm\glms_vec2_sign(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-187) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  Источник: [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-187) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134) · [vec2-ext.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-182) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aa3cd0b583f7371).

  <a id="reading-method-capi_9aa3cd0b583f7371"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25170)

  **Форма вызова [`glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25170):**

  ```lm2
  math\linear\cglm\glms_vec2_sqrt(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-290) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  Источник: [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-290) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134) · [vec2-ext.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-285) · [LMX adapter: math.lm2:25134](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25134)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c307186d531311fc).

  <a id="reading-method-capi_c307186d531311fc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25119)

  **Форма вызова [`glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25119):**

  ```lm2
  math\linear\cglm\glms_vec2_step(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-692) · [LMX adapter: math.lm2:25112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25112)

  Источник: [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-692) · [LMX adapter: math.lm2:25112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25112) · [vec2.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-686) · [LMX adapter: math.lm2:25112](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25112)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12317491c1846fe6).

  <a id="reading-method-capi_12317491c1846fe6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19856)

  **Форма вызова [`glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L19856):**

  ```lm2
  math\linear\cglm\glms_vec2_stepr(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:19847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19847)

  Источник: [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-276) · [LMX adapter: math.lm2:19847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19847) · [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-270) · [LMX adapter: math.lm2:19847](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19847)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a73e2f9c73a89bd).

  <a id="reading-method-capi_6a73e2f9c73a89bd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13968)

  **Форма вызова [`glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L13968):**

  ```lm2
  math\linear\cglm\glms_vec2_steps(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:13959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13959)

  Источник: [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-260) · [LMX adapter: math.lm2:13959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13959) · [vec2-ext.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-254) · [LMX adapter: math.lm2:13959](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13959)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81c0d7cb70619b4f).

  <a id="reading-method-capi_81c0d7cb70619b4f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25052)

  **Форма вызова [`glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25052):**

  ```lm2
  math\linear\cglm\glms_vec2_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-250) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  Источник: [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-250) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010) · [vec2.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-244) · [LMX adapter: math.lm2:25010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_319fbc87d2f7c946).

  <a id="reading-method-capi_319fbc87d2f7c946"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24985)

  **Форма вызова [`glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L24985):**

  ```lm2
  math\linear\cglm\glms_vec2_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-373) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-373) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-367) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_19a4351380e847c0).

  <a id="reading-method-capi_19a4351380e847c0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19843)

  **Форма вызова [`glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L19843):**

  ```lm2
  math\linear\cglm\glms_vec2_subs(input_a input_s)
  ```

  **Реализация в заголовке:** [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-265) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821)

  Источник: [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-265) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821) · [vec2.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-259) · [LMX adapter: math.lm2:19821](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19821)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b5851bf44a68274).

  <a id="reading-method-capi_2b5851bf44a68274"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24993)

  **Форма вызова [`glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L24993):**

  ```lm2
  math\linear\cglm\glms_vec2_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-453) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  Источник: [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-453) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891) · [vec2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-447) · [LMX adapter: math.lm2:24891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b845c40ba807418d).

  <a id="reading-method-capi_b845c40ba807418d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L19419)

  **Форма вызова [`glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L19419):**

  ```lm2
  math\linear\cglm\glms_vec2_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-117) · [LMX adapter: math.lm2:19408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19408)

  Источник: [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-117) · [LMX adapter: math.lm2:19408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19408) · [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-111) · [LMX adapter: math.lm2:19408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19408)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25b0be152f3f7409).

  <a id="reading-method-capi_25b0be152f3f7409"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math\linear\glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L23921)

  **Форма вызова [`glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L23921):**

  ```lm2
  math\linear\cglm\glms_vec2_zero()
  ```

  **Реализация в заголовке:** [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-132) · [LMX adapter: math.lm2:23911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23911)

  Источник: [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-132) · [LMX adapter: math.lm2:23911](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23911)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16ea3c649ce85359).

  <a id="reading-method-capi_16ea3c649ce85359"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
