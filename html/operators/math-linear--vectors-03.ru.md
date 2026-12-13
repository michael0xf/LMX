# Векторы — 3

Векторы — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Векторные операции сгруппированы по числу компонентов. `dot` возвращает скаляр; трёхмерный `cross` — векторное произведение, а двумерный — величину `a₀b₁ − a₁b₀`. Варианты `glm_`, `glmc_` и `glms_` предоставляют разные формы одного семейства интерфейсов.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8826) | Векторы, матрицы, кватернионы и преобразования для графики. |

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

- [`math\linear\glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L21138)

  **Форма вызова [`glmc_vec3_rotate`](../../docs/core_catalog/bindings/math.lm2#L21138):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate(input_v input_angle input_axis)
  ```

  **Реализация C:** [vec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-235)

  Источник: [vec3.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:21130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21130) · [vec3.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_964137407eab76a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:174 (cglm: glmc_vec3_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:21130](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21130)

- [`math\linear\glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16654)

  **Форма вызова [`glmc_vec3_rotate_m3`](../../docs/core_catalog/bindings/math.lm2#L16654):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m3(input_m input_v input_dest)
  ```

  **Реализация C:** [vec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-247)

  Источник: [vec3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-182) · [Адаптер LMX: math.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16640) · [vec3.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fcc05bff28d8dd8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:182 (cglm: glmc_vec3_rotate_m3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-182) · [Адаптер LMX: math.lm2:16640](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16640)

- [`math\linear\glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18560)

  **Форма вызова [`glmc_vec3_rotate_m4`](../../docs/core_catalog/bindings/math.lm2#L18560):**

  ```lm2
  math\linear\cglm\glmc_vec3_rotate_m4(input_m input_v input_dest)
  ```

  **Реализация C:** [vec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-241)

  Источник: [vec3.h:178](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:18553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18553) · [vec3.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ed622c3e0088806).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:178 (cglm: glmc_vec3_rotate_m4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-178) · [Адаптер LMX: math.lm2:18553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18553)

- [`math\linear\glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L21172)

  **Форма вызова [`glmc_vec3_scale`](../../docs/core_catalog/bindings/math.lm2#L21172):**

  ```lm2
  math\linear\cglm\glmc_vec3_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-121)

  Источник: [vec3.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21150) · [vec3.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_735e8dfb2745dae5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:98 (cglm: glmc_vec3_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21150)

- [`math\linear\glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L21179)

  **Форма вызова [`glmc_vec3_scale_as`](../../docs/core_catalog/bindings/math.lm2#L21179):**

  ```lm2
  math\linear\cglm\glmc_vec3_scale_as(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-127)

  Источник: [vec3.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21150) · [vec3.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81497592774d5bec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:102 (cglm: glmc_vec3_scale_as)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21150)

- [`math\linear\glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26682)

  **Форма вызова [`glmc_vec3_sign`](../../docs/core_catalog/bindings/math.lm2#L26682):**

  ```lm2
  math\linear\cglm\glmc_vec3_sign(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-429)

  Источник: [vec3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26641) · [vec3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26641)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2436e875cd71af0b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:316 (cglm: glmc_vec3_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-316) · [Адаптер LMX: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26641)

- [`math\linear\glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21652)

  **Форма вызова [`glmc_vec3_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L21652):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec3.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-331)

  Источник: [vec3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-250) · [Адаптер LMX: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21611) · [vec3.c:331](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-331)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_09a80e002ee4a5cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:250 (cglm: glmc_vec3_smoothinterp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-250) · [Адаптер LMX: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21611)

- [`math\linear\glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21660)

  **Форма вызова [`glmc_vec3_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L21660):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothinterpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec3.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-337)

  Источник: [vec3.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21611) · [vec3.c:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-337)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d95072ebc15df79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:254 (cglm: glmc_vec3_smoothinterpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:21611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21611)

- [`math\linear\glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L26564)

  **Форма вызова [`glmc_vec3_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L26564):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация C:** [vec3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-325)

  Источник: [vec3.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:26557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26557) · [vec3.c:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-325)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f31c9550d7777fd0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:246 (cglm: glmc_vec3_smoothstep)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:26557](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26557)

- [`math\linear\glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14156)

  **Форма вызова [`glmc_vec3_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14156):**

  ```lm2
  math\linear\cglm\glmc_vec3_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация C:** [vec3.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-319)

  Источник: [vec3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:14148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14148) · [vec3.c:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-319)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8407edb77b5b75b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:242 (cglm: glmc_vec3_smoothstep_uni)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:14148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14148)

- [`math\linear\glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26688)

  **Форма вызова [`glmc_vec3_sqrt`](../../docs/core_catalog/bindings/math.lm2#L26688):**

  ```lm2
  math\linear\cglm\glmc_vec3_sqrt(input_v input_dest)
  ```

  **Реализация C:** [vec3.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-477)

  Источник: [vec3.h:348](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-348) · [Адаптер LMX: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26641) · [vec3.c:477](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-477)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_76d5ac459b8ffab1).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:348 (cglm: glmc_vec3_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-348) · [Адаптер LMX: math.lm2:26641](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26641)

- [`math\linear\glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L26583)

  **Форма вызова [`glmc_vec3_step`](../../docs/core_catalog/bindings/math.lm2#L26583):**

  ```lm2
  math\linear\cglm\glmc_vec3_step(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec3.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-313)

  Источник: [vec3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:26577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26577) · [vec3.c:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-313)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_344bf0c75fc12e4c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:238 (cglm: glmc_vec3_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-238) · [Адаптер LMX: math.lm2:26577](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26577)

- [`math\linear\glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L21118)

  **Форма вызова [`glmc_vec3_stepr`](../../docs/core_catalog/bindings/math.lm2#L21118):**

  ```lm2
  math\linear\cglm\glmc_vec3_stepr(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec3.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-465)

  Источник: [vec3.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-340) · [Адаптер LMX: math.lm2:21110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21110) · [vec3.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-465)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1042a9970e967c1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:340 (cglm: glmc_vec3_stepr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-340) · [Адаптер LMX: math.lm2:21110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21110)

- [`math\linear\glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14574)

  **Форма вызова [`glmc_vec3_steps`](../../docs/core_catalog/bindings/math.lm2#L14574):**

  ```lm2
  math\linear\cglm\glmc_vec3_steps(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec3.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-459)

  Источник: [vec3.h:336](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-336) · [Адаптер LMX: math.lm2:14567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14567) · [vec3.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-459)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7612204faf84174).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:336 (cglm: glmc_vec3_steps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-336) · [Адаптер LMX: math.lm2:14567](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14567)

- [`math\linear\glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26219)

  **Форма вызова [`glmc_vec3_sub`](../../docs/core_catalog/bindings/math.lm2#L26219):**

  ```lm2
  math\linear\cglm\glmc_vec3_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-103)

  Источник: [vec3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26101) · [vec3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_288b7c39893b1cf3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:86 (cglm: glmc_vec3_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26101)

- [`math\linear\glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26226)

  **Форма вызова [`glmc_vec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L26226):**

  ```lm2
  math\linear\cglm\glmc_vec3_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-151)

  Источник: [vec3.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26101) · [vec3.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87f2481e73a86c33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:118 (cglm: glmc_vec3_subadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26101)

- [`math\linear\glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L21186)

  **Форма вызова [`glmc_vec3_subs`](../../docs/core_catalog/bindings/math.lm2#L21186):**

  ```lm2
  math\linear\cglm\glmc_vec3_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-109)

  Источник: [vec3.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21150) · [vec3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_965923029aaf254d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:90 (cglm: glmc_vec3_subs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:21150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21150)

- [`math\linear\glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26233)

  **Форма вызова [`glmc_vec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L26233):**

  ```lm2
  math\linear\cglm\glmc_vec3_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-181)

  Источник: [vec3.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26101) · [vec3.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ef0175dd6b3adee).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:138 (cglm: glmc_vec3_subsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:26101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26101)

- [`math\linear\glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L26520)

  **Форма вызова [`glmc_vec3_swap`](../../docs/core_catalog/bindings/math.lm2#L26520):**

  ```lm2
  math\linear\cglm\glmc_vec3_swap(input_a input_b)
  ```

  **Реализация C:** [vec3.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-507)

  Источник: [vec3.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-368) · [Адаптер LMX: math.lm2:26515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26515) · [vec3.c:507](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-507)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ce9085f46df01ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:368 (cglm: glmc_vec3_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-368) · [Адаптер LMX: math.lm2:26515](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26515)

- [`math\linear\glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L21295)

  **Форма вызова [`glmc_vec3_swizzle`](../../docs/core_catalog/bindings/math.lm2#L21295):**

  ```lm2
  math\linear\cglm\glmc_vec3_swizzle(input_v input_mask input_dest)
  ```

  **Реализация C:** [vec3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-343)

  Источник: [vec3.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-258) · [Адаптер LMX: math.lm2:21287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21287) · [vec3.c:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-343)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c6be6c68a339fe57).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:258 (cglm: glmc_vec3_swizzle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-258) · [Адаптер LMX: math.lm2:21287](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21287)

- [`math\linear\glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26944)

  **Форма вызова [`glmc_vec3_zero`](../../docs/core_catalog/bindings/math.lm2#L26944):**

  ```lm2
  math\linear\cglm\glmc_vec3_zero(input_v)
  ```

  **Реализация C:** [vec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-25)

  Источник: [vec3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26925) · [vec3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec3.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9ba35fcde2634a75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec3.h:34 (cglm: glmc_vec3_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec3.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:26925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26925)

- [`math\linear\glms_cross`](../../docs/core_catalog/bindings/math.lm2#L27083)

  векторное произведение vec3

  **Результат:** пункт назначения

  **Форма вызова [`glms_cross`](../../docs/core_catalog/bindings/math.lm2#L27083):**

  ```lm2
  math\linear\cglm\glms_cross(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1012) · [Адаптер LMX: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27075)

  Источник: [vec3.h:1001](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1001) · [Адаптер LMX: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27075) · [vec3.h:1012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1012) · [Адаптер LMX: math.lm2:27075](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27075)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_171dfead5822f570).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_dot`](../../docs/core_catalog/bindings/math.lm2#L27177)

  скалярное произведение vec3

  **Результат:** скалярное произведение

  **Форма вызова [`glms_dot`](../../docs/core_catalog/bindings/math.lm2#L27177):**

  ```lm2
  math\linear\cglm\glms_dot(input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1029) · [Адаптер LMX: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27169)

  Источник: [vec3.h:1018](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1018) · [Адаптер LMX: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27169) · [vec3.h:1029](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1029) · [Адаптер LMX: math.lm2:27169](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_30ae0ea4f7fa0edb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L27622)

  нормализовать vec3 и сохранить результат в том же vec

  **Результат:** нормализованный вектор

  **Форма вызова [`glms_normalize`](../../docs/core_catalog/bindings/math.lm2#L27622):**

  ```lm2
  math\linear\cglm\glms_normalize(input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это просто удобная обертка

  </details>

  **Реализация в заголовке:** [vec3.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1043) · [Адаптер LMX: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27615)

  Источник: [vec3.h:1033](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1033) · [Адаптер LMX: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27615) · [vec3.h:1043](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1043) · [Адаптер LMX: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27615)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b91dd39bad6795c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L27601)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec3`](../../docs/core_catalog/bindings/math.lm2#L27601):**

  ```lm2
  math\linear\cglm\glms_perlin_vec3(input_point)
  ```

  **Реализация в заголовке:** [noise.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:27594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27594)

  Источник: [noise.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:27594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27594) · [noise.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:27594](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27594)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4b46fc31a5dac65).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L29063)

  инициализировать vec3 с помощью vec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_vec3`](../../docs/core_catalog/bindings/math.lm2#L29063):**

  ```lm2
  math\linear\cglm\glms_vec3(input_v4)
  ```

  <a id="worked-capi_ee95f5079bdaa764"></a>
  **Пример на LMX · `glms_vec3`**

  Соберём входные данные для `glms_vec3` в одном описании метода.

  ```lm2
  ReadGlmsVec3:
      math\linear\cglm\vec4s: v4
      return: math\linear\cglm\vec3s
      run:
          return: math\linear\cglm\glms_vec3(v4)
  ```

  При вызове `run` получим значение типа `vec3s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:29056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-29056)

  Источник: [vec3.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:29056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-29056) · [vec3.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:29056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-29056)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee95f5079bdaa764).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L8864)

  **Форма вызова [`glms_vec3_`](../../docs/core_catalog/bindings/math.lm2#L8864):**

  ```lm2
  math\linear\cglm\glms_vec3_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (83)</summary>

  - [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-96) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:203](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-203) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-245) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-168) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-181) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-279) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-339) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-354) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-369) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-384) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-399) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-416) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-432) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-448) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-464) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-480) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:496](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-496) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:528](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-528) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:544](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-544) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:560](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-560) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-576) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-592) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-605) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-618) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-631) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-645) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-660) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:676](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-676) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-690) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:710](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-710) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-725) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:740](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-740) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-755) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-770) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-783) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-796) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:811](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-811) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:825](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-825) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:841](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-841) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-858) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:876](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-876) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-894) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:912](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-912) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:927](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-927) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:943](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-943) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:959](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-959) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:977](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-977) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:995](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-995) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:1059](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1059) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:1073](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1073) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:1091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1091) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:1106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1106) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)
  - [vec3.h:1128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3.h&lang=ru#line-1128) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)

  </details>

  Источник: [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857) · [applesimd.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:8857](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8857)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb0e0e52f27d13e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L27627)

  **Форма вызова [`glms_vec3_abs`](../../docs/core_catalog/bindings/math.lm2#L27627):**

  ```lm2
  math\linear\cglm\glms_vec3_abs(input_v)
  ```

  **Реализация в заголовке:** [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27615)

  Источник: [vec3-ext.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27615) · [vec3-ext.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec3-ext.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:27615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27615)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_457aef206fa9b61d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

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

- [`math\linear\glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L21248)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_vec4`](../../docs/core_catalog/bindings/math.lm2#L21248):**

  ```lm2
  math\linear\cglm\glmc_vec4(input_v3 input_last input_dest)
  ```

  **Реализация C:** [vec4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-13)

  Источник: [vec4.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:21239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21239) · [vec4.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:21239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21239)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7abc67b1d9d5bdfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:27 (cglm: glmc_vec4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:21239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21239)

- [`math\linear\glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L28409)

  **Форма вызова [`glmc_vec4_abs`](../../docs/core_catalog/bindings/math.lm2#L28409):**

  ```lm2
  math\linear\cglm\glmc_vec4_abs(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-399)

  Источник: [vec4.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.c:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-399)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7a370573d7036a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:297 (cglm: glmc_vec4_abs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27937)

  **Форма вызова [`glmc_vec4_add`](../../docs/core_catalog/bindings/math.lm2#L27937):**

  ```lm2
  math\linear\cglm\glmc_vec4_add(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-91)

  Источник: [vec4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-79) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eb8f1c253eceeb05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:79 (cglm: glmc_vec4_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-79) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27944)

  **Форма вызова [`glmc_vec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L27944):**

  ```lm2
  math\linear\cglm\glmc_vec4_addadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-145)

  Источник: [vec4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70b7c1060c9be319).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:115 (cglm: glmc_vec4_addadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23277)

  **Форма вызова [`glmc_vec4_adds`](../../docs/core_catalog/bindings/math.lm2#L23277):**

  ```lm2
  math\linear\cglm\glmc_vec4_adds(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-97)

  Источник: [vec4.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269) · [vec4.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7bcb48e265017aa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:83 (cglm: glmc_vec4_adds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269)

- [`math\linear\glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27951)

  **Форма вызова [`glmc_vec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L27951):**

  ```lm2
  math\linear\cglm\glmc_vec4_addsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-187)

  Источник: [vec4.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0612415b6a0c0534).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:143 (cglm: glmc_vec4_addsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14650)

  **Форма вызова [`glmc_vec4_broadcast`](../../docs/core_catalog/bindings/math.lm2#L14650):**

  ```lm2
  math\linear\cglm\glmc_vec4_broadcast(input_val input_d)
  ```

  **Реализация C:** [vec4.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-321)

  Источник: [vec4.h:245](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-245) · [Адаптер LMX: math.lm2:14644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14644) · [vec4.c:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-321)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a681f264ac3ddfe).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:245 (cglm: glmc_vec4_broadcast)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-245) · [Адаптер LMX: math.lm2:14644](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14644)

- [`math\linear\glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23201)

  **Форма вызова [`glmc_vec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L23201):**

  ```lm2
  math\linear\cglm\glmc_vec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация C:** [vec4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-253)

  Источник: [vec4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:23194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23194) · [vec4.c:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_093785655921f3c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:187 (cglm: glmc_vec4_clamp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:23194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23194)

- [`math\linear\glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L28415)

  **Форма вызова [`glmc_vec4_copy`](../../docs/core_catalog/bindings/math.lm2#L28415):**

  ```lm2
  math\linear\cglm\glmc_vec4_copy(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-37)

  Источник: [vec4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf94e7c58306287c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:43 (cglm: glmc_vec4_copy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L23487)

  **Форма вызова [`glmc_vec4_copy3`](../../docs/core_catalog/bindings/math.lm2#L23487):**

  ```lm2
  math\linear\cglm\glmc_vec4_copy3(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-31)

  Источник: [vec4.h:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23481) · [vec4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a3a672e6225e5b1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:39 (cglm: glmc_vec4_copy3)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-39) · [Адаптер LMX: math.lm2:23481](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23481)

- [`math\linear\glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14633)

  **Форма вызова [`glmc_vec4_cubic`](../../docs/core_catalog/bindings/math.lm2#L14633):**

  ```lm2
  math\linear\cglm\glmc_vec4_cubic(input_s input_dest)
  ```

  **Реализация C:** [vec4.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-301)

  Источник: [vec4.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:14627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14627) · [vec4.c:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-301)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28ce63fe2b4eb443).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:231 (cglm: glmc_vec4_cubic)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-231) · [Адаптер LMX: math.lm2:14627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14627)

- [`math\linear\glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28191)

  **Форма вызова [`glmc_vec4_distance`](../../docs/core_catalog/bindings/math.lm2#L28191):**

  ```lm2
  math\linear\cglm\glmc_vec4_distance(input_a input_b)
  ```

  **Реализация C:** [vec4.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-229)

  Источник: [vec4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-171) · [Адаптер LMX: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28185) · [vec4.c:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-229)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b8660890fe1ebab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:171 (cglm: glmc_vec4_distance)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-171) · [Адаптер LMX: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28185)

- [`math\linear\glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28197)

  **Форма вызова [`glmc_vec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L28197):**

  ```lm2
  math\linear\cglm\glmc_vec4_distance2(input_a input_b)
  ```

  **Реализация C:** [vec4.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-235)

  Источник: [vec4.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28185) · [vec4.c:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-235)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_654da458de57a833).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:175 (cglm: glmc_vec4_distance2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28185)

- [`math\linear\glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27958)

  **Форма вызова [`glmc_vec4_div`](../../docs/core_catalog/bindings/math.lm2#L27958):**

  ```lm2
  math\linear\cglm\glmc_vec4_div(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-133)

  Источник: [vec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_872bf3768b6ef37a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:107 (cglm: glmc_vec4_div)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23284)

  **Форма вызова [`glmc_vec4_divs`](../../docs/core_catalog/bindings/math.lm2#L23284):**

  ```lm2
  math\linear\cglm\glmc_vec4_divs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-139)

  Источник: [vec4.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269) · [vec4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-139)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c63d790a8e8c865).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:111 (cglm: glmc_vec4_divs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269)

- [`math\linear\glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28203)

  **Форма вызова [`glmc_vec4_dot`](../../docs/core_catalog/bindings/math.lm2#L28203):**

  ```lm2
  math\linear\cglm\glmc_vec4_dot(input_a input_b)
  ```

  **Реализация C:** [vec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-49)

  Источник: [vec4.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28185) · [vec4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_47a0e10dffdf4d3f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:51 (cglm: glmc_vec4_dot)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-51) · [Адаптер LMX: math.lm2:28185](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28185)

- [`math\linear\glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23166)

  **Форма вызова [`glmc_vec4_eq`](../../docs/core_catalog/bindings/math.lm2#L23166):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq(input_v input_val)
  ```

  **Реализация C:** [vec4.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-333)

  Источник: [vec4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:23159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23159) · [vec4.c:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-333)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9247743fad1448da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:253 (cglm: glmc_vec4_eq)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:23159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23159)

- [`math\linear\glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28664)

  **Форма вызова [`glmc_vec4_eq_all`](../../docs/core_catalog/bindings/math.lm2#L28664):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_all(input_v)
  ```

  **Реализация C:** [vec4.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-345)

  Источник: [vec4.h:261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28659) · [vec4.c:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-345)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df679d6c7ca2af79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:261 (cglm: glmc_vec4_eq_all)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-261) · [Адаптер LMX: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28659)

- [`math\linear\glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23172)

  **Форма вызова [`glmc_vec4_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L23172):**

  ```lm2
  math\linear\cglm\glmc_vec4_eq_eps(input_v input_val)
  ```

  **Реализация C:** [vec4.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-339)

  Источник: [vec4.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-257) · [Адаптер LMX: math.lm2:23159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23159) · [vec4.c:339](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-339)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_de05b05dd4737db1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:257 (cglm: glmc_vec4_eq_eps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-257) · [Адаптер LMX: math.lm2:23159](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23159)

- [`math\linear\glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28237)

  **Форма вызова [`glmc_vec4_eqv`](../../docs/core_catalog/bindings/math.lm2#L28237):**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv(input_a input_b)
  ```

  **Реализация C:** [vec4.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-351)

  Источник: [vec4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28231) · [vec4.c:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-351)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_753ce1edf96f2be2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:265 (cglm: glmc_vec4_eqv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28231)

- [`math\linear\glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28243)

  **Форма вызова [`glmc_vec4_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L28243):**

  ```lm2
  math\linear\cglm\glmc_vec4_eqv_eps(input_a input_b)
  ```

  **Реализация C:** [vec4.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-357)

  Источник: [vec4.h:269](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28231) · [vec4.c:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-357)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c0d13c571132bfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:269 (cglm: glmc_vec4_eqv_eps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-269) · [Адаптер LMX: math.lm2:28231](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28231)

- [`math\linear\glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L23182)

  **Форма вызова [`glmc_vec4_fill`](../../docs/core_catalog/bindings/math.lm2#L23182):**

  ```lm2
  math\linear\cglm\glmc_vec4_fill(input_v input_val)
  ```

  **Реализация C:** [vec4.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-327)

  Источник: [vec4.h:249](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-249) · [Адаптер LMX: math.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23176) · [vec4.c:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-327)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ac50038683f8e7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:249 (cglm: glmc_vec4_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-249) · [Адаптер LMX: math.lm2:23176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23176)

- [`math\linear\glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28421)

  **Форма вызова [`glmc_vec4_floor`](../../docs/core_catalog/bindings/math.lm2#L28421):**

  ```lm2
  math\linear\cglm\glmc_vec4_floor(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-411)

  Источник: [vec4.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.c:411](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-411)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7ef7e7102f70738d).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:305 (cglm: glmc_vec4_floor)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28427)

  **Форма вызова [`glmc_vec4_fract`](../../docs/core_catalog/bindings/math.lm2#L28427):**

  ```lm2
  math\linear\cglm\glmc_vec4_fract(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-405)

  Источник: [vec4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-301) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.c:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-405)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d05777e907140571).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:301 (cglm: glmc_vec4_fract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-301) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28575)

  **Форма вызова [`glmc_vec4_hadd`](../../docs/core_catalog/bindings/math.lm2#L28575):**

  ```lm2
  math\linear\cglm\glmc_vec4_hadd(input_v)
  ```

  **Реализация C:** [vec4.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-435)

  Источник: [vec4.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-321) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570) · [vec4.c:435](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_383f8d715e9ae223).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:321 (cglm: glmc_vec4_hadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-321) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570)

- [`math\linear\glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28669)

  **Форма вызова [`glmc_vec4_isinf`](../../docs/core_catalog/bindings/math.lm2#L28669):**

  ```lm2
  math\linear\cglm\glmc_vec4_isinf(input_v)
  ```

  **Реализация C:** [vec4.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-381)

  Источник: [vec4.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28659) · [vec4.c:381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-381)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e084092172a529c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:285 (cglm: glmc_vec4_isinf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28659)

- [`math\linear\glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28674)

  **Форма вызова [`glmc_vec4_isnan`](../../docs/core_catalog/bindings/math.lm2#L28674):**

  ```lm2
  math\linear\cglm\glmc_vec4_isnan(input_v)
  ```

  **Реализация C:** [vec4.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-375)

  Источник: [vec4.h:281](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28659) · [vec4.c:375](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-375)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e57b22321bd2fbda).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:281 (cglm: glmc_vec4_isnan)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-281) · [Адаптер LMX: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28659)

- [`math\linear\glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28679)

  **Форма вызова [`glmc_vec4_isvalid`](../../docs/core_catalog/bindings/math.lm2#L28679):**

  ```lm2
  math\linear\cglm\glmc_vec4_isvalid(input_v)
  ```

  <a id="worked-capi_d60e330e61617168"></a>
  **Пример на LMX · `glmc_vec4_isvalid`**

  Сохраним ответ `glmc_vec4_isvalid` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := math\linear\cglm\glmc_vec4_isvalid(v)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [vec4.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-387)

  Источник: [vec4.h:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28659) · [vec4.c:387](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d60e330e61617168).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:289 (cglm: glmc_vec4_isvalid)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-289) · [Адаптер LMX: math.lm2:28659](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28659)

- [`math\linear\glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23501)

  **Форма вызова [`glmc_vec4_lerp`](../../docs/core_catalog/bindings/math.lm2#L23501):**

  ```lm2
  math\linear\cglm\glmc_vec4_lerp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec4.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-259)

  Источник: [vec4.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-191) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492) · [vec4.c:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-259)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5761f866583cb62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:191 (cglm: glmc_vec4_lerp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-191) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

- [`math\linear\glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23509)

  **Форма вызова [`glmc_vec4_lerpc`](../../docs/core_catalog/bindings/math.lm2#L23509):**

  ```lm2
  math\linear\cglm\glmc_vec4_lerpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec4.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-265)

  Источник: [vec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492) · [vec4.c:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-265)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3580faa2788ad989).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:195 (cglm: glmc_vec4_lerpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

- [`math\linear\glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13585)

  **Форма вызова [`glmc_vec4_make`](../../docs/core_catalog/bindings/math.lm2#L13585):**

  ```lm2
  math\linear\cglm\glmc_vec4_make(input_src input_dest)
  ```

  **Реализация C:** [vec4.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-447)

  Источник: [vec4.h:329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-329) · [Адаптер LMX: math.lm2:13579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13579) · [vec4.c:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-447)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_da30287bc14efbf0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:329 (cglm: glmc_vec4_make)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-329) · [Адаптер LMX: math.lm2:13579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13579)

- [`math\linear\glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28580)

  **Форма вызова [`glmc_vec4_max`](../../docs/core_catalog/bindings/math.lm2#L28580):**

  ```lm2
  math\linear\cglm\glmc_vec4_max(input_v)
  ```

  **Реализация C:** [vec4.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-363)

  Источник: [vec4.h:273](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570) · [vec4.c:363](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-363)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35c9f5a8e265324c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:273 (cglm: glmc_vec4_max)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-273) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570)

- [`math\linear\glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27965)

  **Форма вызова [`glmc_vec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L27965):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-169)

  Источник: [vec4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dedafefc066bc40f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:131 (cglm: glmc_vec4_maxadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27972)

  **Форма вызова [`glmc_vec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L27972):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-205)

  Источник: [vec4.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-155) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_89511c50fdec2535).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:155 (cglm: glmc_vec4_maxsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-155) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27979)

  **Форма вызова [`glmc_vec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L27979):**

  ```lm2
  math\linear\cglm\glmc_vec4_maxv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-241)

  Источник: [vec4.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-241)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28ff990343845ef3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:179 (cglm: glmc_vec4_maxv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28585)

  **Форма вызова [`glmc_vec4_min`](../../docs/core_catalog/bindings/math.lm2#L28585):**

  ```lm2
  math\linear\cglm\glmc_vec4_min(input_v)
  ```

  **Реализация C:** [vec4.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-369)

  Источник: [vec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570) · [vec4.c:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-369)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e9b62fdebe0beda5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:277 (cglm: glmc_vec4_min)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570)

- [`math\linear\glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27986)

  **Форма вызова [`glmc_vec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L27986):**

  ```lm2
  math\linear\cglm\glmc_vec4_minadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-175)

  Источник: [vec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3beffdc7eb6e4e12).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:135 (cglm: glmc_vec4_minadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27993)

  **Форма вызова [`glmc_vec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L27993):**

  ```lm2
  math\linear\cglm\glmc_vec4_minsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-211)

  Источник: [vec4.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-159) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-211)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b9d64131fcd64f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:159 (cglm: glmc_vec4_minsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-159) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28000)

  **Форма вызова [`glmc_vec4_minv`](../../docs/core_catalog/bindings/math.lm2#L28000):**

  ```lm2
  math\linear\cglm\glmc_vec4_minv(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-247)

  Источник: [vec4.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13293f96e3f00005).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:183 (cglm: glmc_vec4_minv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23517)

  **Форма вызова [`glmc_vec4_mix`](../../docs/core_catalog/bindings/math.lm2#L23517):**

  ```lm2
  math\linear\cglm\glmc_vec4_mix(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-199) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

  Источник: [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-199) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492) · [vec4.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-199) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e7755162fbe26d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:199 (cglm: glmc_vec4_mix)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-199) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

- [`math\linear\glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23525)

  **Форма вызова [`glmc_vec4_mixc`](../../docs/core_catalog/bindings/math.lm2#L23525):**

  ```lm2
  math\linear\cglm\glmc_vec4_mixc(input_from input_to input_t input_dest)
  ```

  **Реализация в заголовке:** [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

  Источник: [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492) · [vec4.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9daeeaef6d273018).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:205 (cglm: glmc_vec4_mixc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-205) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

- [`math\linear\glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23291)

  **Форма вызова [`glmc_vec4_mods`](../../docs/core_catalog/bindings/math.lm2#L23291):**

  ```lm2
  math\linear\cglm\glmc_vec4_mods(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-417)

  Источник: [vec4.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269) · [vec4.c:417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-417)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec50f2ab641d64cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:309 (cglm: glmc_vec4_mods)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-309) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269)

- [`math\linear\glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28269)

  **Форма вызова [`glmc_vec4_mul`](../../docs/core_catalog/bindings/math.lm2#L28269):**

  ```lm2
  math\linear\cglm\glmc_vec4_mul(input_a input_b input_d)
  ```

  **Реализация C:** [vec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-115)

  Источник: [vec4.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-95) · [Адаптер LMX: math.lm2:28263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28263) · [vec4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ff313e58121f2b77).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:95 (cglm: glmc_vec4_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-95) · [Адаптер LMX: math.lm2:28263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28263)

- [`math\linear\glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28007)

  **Форма вызова [`glmc_vec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L28007):**

  ```lm2
  math\linear\cglm\glmc_vec4_muladd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-157)

  Источник: [vec4.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fa1221f6b1a4a580).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:123 (cglm: glmc_vec4_muladd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23222)

  **Форма вызова [`glmc_vec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L23222):**

  ```lm2
  math\linear\cglm\glmc_vec4_muladds(input_a input_s input_dest)
  ```

  **Реализация C:** [vec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-163)

  Источник: [vec4.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-127) · [Адаптер LMX: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23214) · [vec4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe7346e73a5dd8d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:127 (cglm: glmc_vec4_muladds)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-127) · [Адаптер LMX: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23214)

- [`math\linear\glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28014)

  **Форма вызова [`glmc_vec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L28014):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-193)

  Источник: [vec4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7170537208da2085).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:147 (cglm: glmc_vec4_mulsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23229)

  **Форма вызова [`glmc_vec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L23229):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulsubs(input_a input_s input_dest)
  ```

  **Реализация C:** [vec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-199)

  Источник: [vec4.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23214) · [vec4.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee3531dbdafa897f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:151 (cglm: glmc_vec4_mulsubs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:23214](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23214)

- [`math\linear\glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L28277)

  доб.

  **Форма вызова [`glmc_vec4_mulv`](../../docs/core_catalog/bindings/math.lm2#L28277):**

  ```lm2
  math\linear\cglm\glmc_vec4_mulv(input_a input_b input_d)
  ```

  **Реализация C:** [vec4.c:315](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-315)

  Источник: [vec4.c:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-311) · [vec4.h:237](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-237) · [Адаптер LMX: math.lm2:28263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28263)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7b3d811911805cba).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:241 (cglm: glmc_vec4_mulv)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:28263](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28263)

- [`math\linear\glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28698)

  **Форма вызова [`glmc_vec4_negate`](../../docs/core_catalog/bindings/math.lm2#L28698):**

  ```lm2
  math\linear\cglm\glmc_vec4_negate(input_v)
  ```

  **Реализация C:** [vec4.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-217)

  Источник: [vec4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28694) · [vec4.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_062589d4f16cfa65).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:163 (cglm: glmc_vec4_negate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28694)

- [`math\linear\glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L28433)

  **Форма вызова [`glmc_vec4_negate_to`](../../docs/core_catalog/bindings/math.lm2#L28433):**

  ```lm2
  math\linear\cglm\glmc_vec4_negate_to(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-223)

  Источник: [vec4.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c1d342b731dd817d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:167 (cglm: glmc_vec4_negate_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28590)

  **Форма вызова [`glmc_vec4_norm`](../../docs/core_catalog/bindings/math.lm2#L28590):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm(input_v)
  ```

  **Реализация C:** [vec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-55)

  Источник: [vec4.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570) · [vec4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8bf9eddad400e29a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:55 (cglm: glmc_vec4_norm)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570)

- [`math\linear\glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28595)

  **Форма вызова [`glmc_vec4_norm2`](../../docs/core_catalog/bindings/math.lm2#L28595):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm2(input_v)
  ```

  **Реализация C:** [vec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-73)

  Источник: [vec4.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570) · [vec4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_185c16506eb04bec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:59 (cglm: glmc_vec4_norm2)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570)

- [`math\linear\glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28600)

  **Форма вызова [`glmc_vec4_norm_inf`](../../docs/core_catalog/bindings/math.lm2#L28600):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_inf(input_v)
  ```

  **Реализация C:** [vec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-85)

  Источник: [vec4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570) · [vec4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd6c26a8b2f52a89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:67 (cglm: glmc_vec4_norm_inf)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570)

- [`math\linear\glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28605)

  **Форма вызова [`glmc_vec4_norm_one`](../../docs/core_catalog/bindings/math.lm2#L28605):**

  ```lm2
  math\linear\cglm\glmc_vec4_norm_one(input_v)
  ```

  **Реализация C:** [vec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-79)

  Источник: [vec4.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570) · [vec4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c95d9efc60a1e33).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:63 (cglm: glmc_vec4_norm_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:28570](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28570)

- [`math\linear\glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28703)

  **Форма вызова [`glmc_vec4_normalize`](../../docs/core_catalog/bindings/math.lm2#L28703):**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize(input_v)
  ```

  **Реализация C:** [vec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-67)

  Источник: [vec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28694) · [vec4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2bd0d138650146d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:75 (cglm: glmc_vec4_normalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28694)

- [`math\linear\glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28439)

  **Форма вызова [`glmc_vec4_normalize_to`](../../docs/core_catalog/bindings/math.lm2#L28439):**

  ```lm2
  math\linear\cglm\glmc_vec4_normalize_to(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-61)

  Источник: [vec4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd7bb17ff8a315d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:71 (cglm: glmc_vec4_normalize_to)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28708)

  **Форма вызова [`glmc_vec4_one`](../../docs/core_catalog/bindings/math.lm2#L28708):**

  ```lm2
  math\linear\cglm\glmc_vec4_one(input_v)
  ```

  **Реализация C:** [vec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-25)

  Источник: [vec4.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28694) · [vec4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_10a25949cc0b395b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:35 (cglm: glmc_vec4_one)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28694)

- [`math\linear\glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23129)

  **Форма вызова [`glmc_vec4_print`](../../docs/core_catalog/bindings/math.lm2#L23129):**

  ```lm2
  math\linear\cglm\glmc_vec4_print(input_vec input_ostream)
  ```

  **Реализация C:** [io.c:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=ru#line-29)

  Источник: [io.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23123) · [io.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:23123](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23123)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01817173fa9dc0d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28530)

  **Форма вызова [`glmc_vec4_reflect`](../../docs/core_catalog/bindings/math.lm2#L28530):**

  ```lm2
  math\linear\cglm\glmc_vec4_reflect(input_v input_n input_dest)
  ```

  **Реализация C:** [vec4.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-453)

  Источник: [vec4.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:28524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28524) · [vec4.c:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-453)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5a065f13e1bd52d5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:333 (cglm: glmc_vec4_reflect)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-333) · [Адаптер LMX: math.lm2:28524](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28524)

- [`math\linear\glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23625)

  **Форма вызова [`glmc_vec4_refract`](../../docs/core_catalog/bindings/math.lm2#L23625):**

  ```lm2
  math\linear\cglm\glmc_vec4_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация C:** [vec4.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-459)

  Источник: [vec4.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-337) · [Адаптер LMX: math.lm2:23615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23615) · [vec4.c:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-459)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_579c21bfb3b70999).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:337 (cglm: glmc_vec4_refract)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-337) · [Адаптер LMX: math.lm2:23615](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23615)

- [`math\linear\glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23298)

  **Форма вызова [`glmc_vec4_scale`](../../docs/core_catalog/bindings/math.lm2#L23298):**

  ```lm2
  math\linear\cglm\glmc_vec4_scale(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-121)

  Источник: [vec4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269) · [vec4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4e2ab882f79caca6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:99 (cglm: glmc_vec4_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269)

- [`math\linear\glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23305)

  **Форма вызова [`glmc_vec4_scale_as`](../../docs/core_catalog/bindings/math.lm2#L23305):**

  ```lm2
  math\linear\cglm\glmc_vec4_scale_as(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-127)

  Источник: [vec4.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269) · [vec4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e1686c00d6674e51).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:103 (cglm: glmc_vec4_scale_as)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269)

- [`math\linear\glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28445)

  **Форма вызова [`glmc_vec4_sign`](../../docs/core_catalog/bindings/math.lm2#L28445):**

  ```lm2
  math\linear\cglm\glmc_vec4_sign(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-393)

  Источник: [vec4.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_97709c87fb4bc107).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:293 (cglm: glmc_vec4_sign)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-293) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23533)

  **Форма вызова [`glmc_vec4_smoothinterp`](../../docs/core_catalog/bindings/math.lm2#L23533):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterp(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec4.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-289)

  Источник: [vec4.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492) · [vec4.c:289](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-289)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4b49599ccaa9800).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:223 (cglm: glmc_vec4_smoothinterp)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-223) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

- [`math\linear\glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23541)

  **Форма вызова [`glmc_vec4_smoothinterpc`](../../docs/core_catalog/bindings/math.lm2#L23541):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothinterpc(input_from input_to input_t input_dest)
  ```

  **Реализация C:** [vec4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-295)

  Источник: [vec4.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492) · [vec4.c:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-295)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20561a6fb5eb230f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:227 (cglm: glmc_vec4_smoothinterpc)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:23492](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23492)

- [`math\linear\glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28288)

  **Форма вызова [`glmc_vec4_smoothstep`](../../docs/core_catalog/bindings/math.lm2#L28288):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация C:** [vec4.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-283)

  Источник: [vec4.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:28281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28281) · [vec4.c:283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-283)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1641ef5cb9b02d10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:219 (cglm: glmc_vec4_smoothstep)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:28281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28281)

- [`math\linear\glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14194)

  **Форма вызова [`glmc_vec4_smoothstep_uni`](../../docs/core_catalog/bindings/math.lm2#L14194):**

  ```lm2
  math\linear\cglm\glmc_vec4_smoothstep_uni(input_edge0 input_edge1 input_x input_dest)
  ```

  **Реализация C:** [vec4.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-277)

  Источник: [vec4.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14186) · [vec4.c:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-277)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d50d945646880e16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:215 (cglm: glmc_vec4_smoothstep_uni)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:14186](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14186)

- [`math\linear\glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28451)

  **Форма вызова [`glmc_vec4_sqrt`](../../docs/core_catalog/bindings/math.lm2#L28451):**

  ```lm2
  math\linear\cglm\glmc_vec4_sqrt(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-441)

  Источник: [vec4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.c:441](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-441)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b810d97b29be37d3).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:325 (cglm: glmc_vec4_sqrt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28307)

  **Форма вызова [`glmc_vec4_step`](../../docs/core_catalog/bindings/math.lm2#L28307):**

  ```lm2
  math\linear\cglm\glmc_vec4_step(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec4.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-271)

  Источник: [vec4.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-211) · [Адаптер LMX: math.lm2:28301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28301) · [vec4.c:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-271)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4657ec759c1b2d8b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:211 (cglm: glmc_vec4_step)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-211) · [Адаптер LMX: math.lm2:28301](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28301)

- [`math\linear\glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23257)

  **Форма вызова [`glmc_vec4_stepr`](../../docs/core_catalog/bindings/math.lm2#L23257):**

  ```lm2
  math\linear\cglm\glmc_vec4_stepr(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec4.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-429)

  Источник: [vec4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-317) · [Адаптер LMX: math.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23249) · [vec4.c:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a55f284599e472cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:317 (cglm: glmc_vec4_stepr)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-317) · [Адаптер LMX: math.lm2:23249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23249)

- [`math\linear\glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14669)

  **Форма вызова [`glmc_vec4_steps`](../../docs/core_catalog/bindings/math.lm2#L14669):**

  ```lm2
  math\linear\cglm\glmc_vec4_steps(input_edge input_x input_dest)
  ```

  **Реализация C:** [vec4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-423)

  Источник: [vec4.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-313) · [Адаптер LMX: math.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14662) · [vec4.c:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31b299ade369b05f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:313 (cglm: glmc_vec4_steps)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-313) · [Адаптер LMX: math.lm2:14662](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14662)

- [`math\linear\glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28021)

  **Форма вызова [`glmc_vec4_sub`](../../docs/core_catalog/bindings/math.lm2#L28021):**

  ```lm2
  math\linear\cglm\glmc_vec4_sub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-103)

  Источник: [vec4.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-87) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_06647fe36487f62e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:87 (cglm: glmc_vec4_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-87) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28028)

  **Форма вызова [`glmc_vec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L28028):**

  ```lm2
  math\linear\cglm\glmc_vec4_subadd(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-151)

  Источник: [vec4.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0e3bd7d530605da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:119 (cglm: glmc_vec4_subadd)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23312)

  **Форма вызова [`glmc_vec4_subs`](../../docs/core_catalog/bindings/math.lm2#L23312):**

  ```lm2
  math\linear\cglm\glmc_vec4_subs(input_v input_s input_dest)
  ```

  **Реализация C:** [vec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-109)

  Источник: [vec4.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269) · [vec4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_263acc641d3bf3ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:91 (cglm: glmc_vec4_subs)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:23269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23269)

- [`math\linear\glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28035)

  **Форма вызова [`glmc_vec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L28035):**

  ```lm2
  math\linear\cglm\glmc_vec4_subsub(input_a input_b input_dest)
  ```

  **Реализация C:** [vec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-181)

  Источник: [vec4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931) · [vec4.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cab26d2e4f219397).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:139 (cglm: glmc_vec4_subsub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:27931](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27931)

- [`math\linear\glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L28252)

  **Форма вызова [`glmc_vec4_swap`](../../docs/core_catalog/bindings/math.lm2#L28252):**

  ```lm2
  math\linear\cglm\glmc_vec4_swap(input_a input_b)
  ```

  **Реализация C:** [vec4.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-465)

  Источник: [vec4.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-341) · [Адаптер LMX: math.lm2:28247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28247) · [vec4.c:465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-465)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_821563afe1916533).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:341 (cglm: glmc_vec4_swap)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-341) · [Адаптер LMX: math.lm2:28247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28247)

- [`math\linear\glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23373)

  **Форма вызова [`glmc_vec4_swizzle`](../../docs/core_catalog/bindings/math.lm2#L23373):**

  ```lm2
  math\linear\cglm\glmc_vec4_swizzle(input_v input_mask input_dest)
  ```

  **Реализация C:** [vec4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-307)

  Источник: [vec4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:23365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23365) · [vec4.c:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-307)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_490d4bc32a314fc3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:235 (cglm: glmc_vec4_swizzle)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:23365](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23365)

- [`math\linear\glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28457)

  **Форма вызова [`glmc_vec4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L28457):**

  ```lm2
  math\linear\cglm\glmc_vec4_ucopy(input_v input_dest)
  ```

  **Реализация C:** [vec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-43)

  Источник: [vec4.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404) · [vec4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0ebfb9678c0f564).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:47 (cglm: glmc_vec4_ucopy)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:28404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28404)

- [`math\linear\glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28713)

  **Форма вызова [`glmc_vec4_zero`](../../docs/core_catalog/bindings/math.lm2#L28713):**

  ```lm2
  math\linear\cglm\glmc_vec4_zero(input_v)
  ```

  **Реализация C:** [vec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-19)

  Источник: [vec4.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28694) · [vec4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fvec4.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f72216fc6f39b60).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: vec4.h:31 (cglm: glmc_vec4_zero)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fvec4.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:28694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28694)

- [`math\linear\glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28969)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec4`](../../docs/core_catalog/bindings/math.lm2#L28969):**

  ```lm2
  math\linear\cglm\glms_perlin_vec4(input_point)
  ```

  **Реализация в заголовке:** [noise.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:28962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28962)

  Источник: [noise.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-21) · [Адаптер LMX: math.lm2:28962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28962) · [noise.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-29) · [Адаптер LMX: math.lm2:28962](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28962)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_47e0082feda965bf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28958)

  нормализует самолет

  **Результат:** нормализованная плоскость

  **Форма вызова [`glms_plane_normalize`](../../docs/core_catalog/bindings/math.lm2#L28958):**

  ```lm2
  math\linear\cglm\glms_plane_normalize(input_plane)
  ```

  **Реализация в заголовке:** [plane.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:28951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28951)

  Источник: [plane.h:27](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=ru#line-27) · [Адаптер LMX: math.lm2:28951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28951) · [plane.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fplane.h&lang=ru#line-35) · [Адаптер LMX: math.lm2:28951](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28951)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d4960171311af15a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-iv2"></a>
### Целочисленные векторы из двух компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 2 целочисленных компонентов (`ivec2`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L10161)

  инициализировать ivec2, используя ivec3 или ivec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec2`](../../docs/core_catalog/bindings/math.lm2#L10161):**

  ```lm2
  math\linear\cglm\glms_ivec2(input_v)
  ```

  <a id="worked-capi_813038b6eb65600d"></a>
  **Пример на LMX · `glms_ivec2`**

  Соберём входные данные для `glms_ivec2` в одном описании метода.

  ```lm2
  ReadGlmsIvec2:
      @int: v
      return: math\linear\cglm\ivec2s
      run:
          return: math\linear\cglm\glms_ivec2(v)
  ```

  При вызове `run` получим значение типа `ivec2s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:10154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10154)

  Источник: [ivec2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:10154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10154) · [ivec2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:10154](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10154)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_813038b6eb65600d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L24554)

  упаковать array ivec2 в array ivec2s

  **Форма вызова [`glms_ivec2_`](../../docs/core_catalog/bindings/math.lm2#L24554):**

  ```lm2
  math\linear\cglm\glms_ivec2_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (40)</summary>

  - [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-393) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-427) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-444) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-461) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-478) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-529) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-580) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-594) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-607) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-619) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-633) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-645) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-658) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-673) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-689) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-702) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)

  </details>

  Источник: [ivec2.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548) · [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_438349d0c6cb00f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10782)

  **Форма вызова [`glms_ivec2_abs`](../../docs/core_catalog/bindings/math.lm2#L10782):**

  ```lm2
  math\linear\cglm\glms_ivec2_abs(input_v)
  ```

  **Реализация в заголовке:** [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-702) · [Адаптер LMX: math.lm2:10777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10777)

  Источник: [ivec2.h:702](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-702) · [Адаптер LMX: math.lm2:10777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10777) · [ivec2.h:697](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-697) · [Адаптер LMX: math.lm2:10777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10777)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80ad61ca3ee96454).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10685)

  **Форма вызова [`glms_ivec2_add`](../../docs/core_catalog/bindings/math.lm2#L10685):**

  ```lm2
  math\linear\cglm\glms_ivec2_add(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  Источник: [ivec2.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679) · [ivec2.h:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-181) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_56ec08dd59e2946b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10599)

  **Форма вызова [`glms_ivec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L10599):**

  ```lm2
  math\linear\cglm\glms_ivec2_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-318) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1a6020b99d6f3833).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L15063)

  **Форма вызова [`glms_ivec2_addadds`](../../docs/core_catalog/bindings/math.lm2#L15063):**

  ```lm2
  math\linear\cglm\glms_ivec2_addadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  Источник: [ivec2.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052) · [ivec2.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-335) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec51f6bc7a165ca5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L15010)

  **Форма вызова [`glms_ivec2_adds`](../../docs/core_catalog/bindings/math.lm2#L15010):**

  ```lm2
  math\linear\cglm\glms_ivec2_adds(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002)

  Источник: [ivec2.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002) · [ivec2.h:197](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-197) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ec57a150c8401d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10608)

  **Форма вызова [`glms_ivec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L10608):**

  ```lm2
  math\linear\cglm\glms_ivec2_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-488) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5857271aa4084c5e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15072)

  **Форма вызова [`glms_ivec2_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15072):**

  ```lm2
  math\linear\cglm\glms_ivec2_addsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  Источник: [ivec2.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052) · [ivec2.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-505) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1097ab0ae85b3c2b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L15047)

  **Форма вызова [`glms_ivec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L15047):**

  ```lm2
  math\linear\cglm\glms_ivec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-689) · [Адаптер LMX: math.lm2:15036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15036)

  Источник: [ivec2.h:689](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-689) · [Адаптер LMX: math.lm2:15036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15036) · [ivec2.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-684) · [Адаптер LMX: math.lm2:15036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9af7ebd3e4a4442b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10757)

  **Форма вызова [`glms_ivec2_cross`](../../docs/core_catalog/bindings/math.lm2#L10757):**

  ```lm2
  math\linear\cglm\glms_ivec2_cross(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749)

  Источник: [ivec2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749) · [ivec2.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bede2ee9c3fc43b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10745)

  **Форма вызова [`glms_ivec2_distance`](../../docs/core_catalog/bindings/math.lm2#L10745):**

  ```lm2
  math\linear\cglm\glms_ivec2_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-607) · [Адаптер LMX: math.lm2:10737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10737)

  Источник: [ivec2.h:607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-607) · [Адаптер LMX: math.lm2:10737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10737) · [ivec2.h:601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-601) · [Адаптер LMX: math.lm2:10737](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10737)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b72871360feb2e70).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10765)

  **Форма вызова [`glms_ivec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L10765):**

  ```lm2
  math\linear\cglm\glms_ivec2_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-594) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749)

  Источник: [ivec2.h:594](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-594) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749) · [ivec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-588) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2c6ef968e5a03f9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10691)

  **Форма вызова [`glms_ivec2_div`](../../docs/core_catalog/bindings/math.lm2#L10691):**

  ```lm2
  math\linear\cglm\glms_ivec2_div(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  Источник: [ivec2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679) · [ivec2.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-271) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd3dafd4f19f5b2c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L15017)

  **Форма вызова [`glms_ivec2_divs`](../../docs/core_catalog/bindings/math.lm2#L15017):**

  ```lm2
  math\linear\cglm\glms_ivec2_divs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002)

  Источник: [ivec2.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002) · [ivec2.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ed968fd0e2b526d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10773)

  **Форма вызова [`glms_ivec2_dot`](../../docs/core_catalog/bindings/math.lm2#L10773):**

  ```lm2
  math\linear\cglm\glms_ivec2_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749)

  Источник: [ivec2.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749) · [ivec2.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:10749](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10749)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f0ebe09f10f19729).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14998)

  **Форма вызова [`glms_ivec2_eq`](../../docs/core_catalog/bindings/math.lm2#L14998):**

  ```lm2
  math\linear\cglm\glms_ivec2_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-633) · [Адаптер LMX: math.lm2:14990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14990)

  Источник: [ivec2.h:633](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-633) · [Адаптер LMX: math.lm2:14990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14990) · [ivec2.h:628](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-628) · [Адаптер LMX: math.lm2:14990](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14990)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_42fef36fe882a07a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10733)

  **Форма вызова [`glms_ivec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L10733):**

  ```lm2
  math\linear\cglm\glms_ivec2_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-645) · [Адаптер LMX: math.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10725)

  Источник: [ivec2.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-645) · [Адаптер LMX: math.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10725) · [ivec2.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-640) · [Адаптер LMX: math.lm2:10725](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10725)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1b74f1f7b61daa4b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L10129)

  **Форма вызова [`glms_ivec2_fill`](../../docs/core_catalog/bindings/math.lm2#L10129):**

  ```lm2
  math\linear\cglm\glms_ivec2_fill(input_val)
  ```

  **Реализация в заголовке:** [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-619) · [Адаптер LMX: math.lm2:10124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10124)

  Источник: [ivec2.h:619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-619) · [Адаптер LMX: math.lm2:10124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10124) · [ivec2.h:614](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-614) · [Адаптер LMX: math.lm2:10124](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10124)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25e9cd32caf94178).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10616)

  **Форма вызова [`glms_ivec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L10616):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-427) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-427) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87d4bd8eba2bde78).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10624)

  **Форма вызова [`glms_ivec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L10624):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-556) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b5efd8d7508cd50d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10697)

  **Форма вызова [`glms_ivec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L10697):**

  ```lm2
  math\linear\cglm\glms_ivec2_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-658) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  Источник: [ivec2.h:658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-658) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679) · [ivec2.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-652) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9933cc105e534c89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10632)

  **Форма вызова [`glms_ivec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L10632):**

  ```lm2
  math\linear\cglm\glms_ivec2_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-444) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-444) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-437) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e6041d2b90cf8799).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10640)

  **Форма вызова [`glms_ivec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L10640):**

  ```lm2
  math\linear\cglm\glms_ivec2_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-580) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-580) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_64e615ff072a4287).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10703)

  **Форма вызова [`glms_ivec2_minv`](../../docs/core_catalog/bindings/math.lm2#L10703):**

  ```lm2
  math\linear\cglm\glms_ivec2_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-673) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  Источник: [ivec2.h:673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-673) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679) · [ivec2.h:667](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-667) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f7dc9b1bc8014b4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10709)

  **Форма вызова [`glms_ivec2_mod`](../../docs/core_catalog/bindings/math.lm2#L10709):**

  ```lm2
  math\linear\cglm\glms_ivec2_mod(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  Источник: [ivec2.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679) · [ivec2.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-301) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f18fe755afcf5de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10715)

  **Форма вызова [`glms_ivec2_mul`](../../docs/core_catalog/bindings/math.lm2#L10715):**

  ```lm2
  math\linear\cglm\glms_ivec2_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  Источник: [ivec2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679) · [ivec2.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d653bb9bead227d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10648)

  **Форма вызова [`glms_ivec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L10648):**

  ```lm2
  math\linear\cglm\glms_ivec2_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-393) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-393) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_554701327206b5ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L15081)

  **Форма вызова [`glms_ivec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L15081):**

  ```lm2
  math\linear\cglm\glms_ivec2_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  Источник: [ivec2.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052) · [ivec2.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-403) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_344f8d81e329f6fd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10657)

  **Форма вызова [`glms_ivec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L10657):**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-529) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-529) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-522) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_35990844016726f0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15090)

  **Форма вызова [`glms_ivec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15090):**

  ```lm2
  math\linear\cglm\glms_ivec2_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  Источник: [ivec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052) · [ivec2.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-539) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c51273c80bbc65f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L24366)

  **Форма вызова [`glms_ivec2_one`](../../docs/core_catalog/bindings/math.lm2#L24366):**

  ```lm2
  math\linear\cglm\glms_ivec2_one()
  ```

  **Реализация в заголовке:** [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:24361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24361)

  Источник: [ivec2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:24361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d213acac722be01f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L14985)

  **Форма вызова [`glms_ivec2_pack`](../../docs/core_catalog/bindings/math.lm2#L14985):**

  ```lm2
  math\linear\cglm\glms_ivec2_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:14974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14974)

  Источник: [ivec2.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:14974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14974) · [ivec2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:14974](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14974)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c70859e2783ae367).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14969)

  **Форма вызова [`glms_ivec2_print`](../../docs/core_catalog/bindings/math.lm2#L14969):**

  ```lm2
  math\linear\cglm\glms_ivec2_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:14963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14963)

  Источник: [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:14963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14963) · [io.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:14963](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14963)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0605bcb56a5f5514).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L15024)

  **Форма вызова [`glms_ivec2_scale`](../../docs/core_catalog/bindings/math.lm2#L15024):**

  ```lm2
  math\linear\cglm\glms_ivec2_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002)

  Источник: [ivec2.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002) · [ivec2.h:257](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-257) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d4e2ae255f58110e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10721)

  **Форма вызова [`glms_ivec2_sub`](../../docs/core_catalog/bindings/math.lm2#L10721):**

  ```lm2
  math\linear\cglm\glms_ivec2_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  Источник: [ivec2.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679) · [ivec2.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-211) · [Адаптер LMX: math.lm2:10679](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10679)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c08ae1e3b47f41d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10666)

  **Форма вызова [`glms_ivec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L10666):**

  ```lm2
  math\linear\cglm\glms_ivec2_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-352) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee932213ebff2538).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L15099)

  **Форма вызова [`glms_ivec2_subadds`](../../docs/core_catalog/bindings/math.lm2#L15099):**

  ```lm2
  math\linear\cglm\glms_ivec2_subadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  Источник: [ivec2.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052) · [ivec2.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-369) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b232892dcb172a24).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L15031)

  **Форма вызова [`glms_ivec2_subs`](../../docs/core_catalog/bindings/math.lm2#L15031):**

  ```lm2
  math\linear\cglm\glms_ivec2_subs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002)

  Источник: [ivec2.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002) · [ivec2.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:15002](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15002)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dccaf2880f1b2e79).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10675)

  **Форма вызова [`glms_ivec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L10675):**

  ```lm2
  math\linear\cglm\glms_ivec2_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-461) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  Источник: [ivec2.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-461) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591) · [ivec2.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-454) · [Адаптер LMX: math.lm2:10591](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10591)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_28e0babb24f63b57).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15108)

  **Форма вызова [`glms_ivec2_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15108):**

  ```lm2
  math\linear\cglm\glms_ivec2_subsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-478) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  Источник: [ivec2.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-478) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052) · [ivec2.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-471) · [Адаптер LMX: math.lm2:15052](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15052)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fe30fc36881df5c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L14725)

  **Форма вызова [`glms_ivec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L14725):**

  ```lm2
  math\linear\cglm\glms_ivec2_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14714)

  Источник: [ivec2.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14714) · [ivec2.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:14714](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14714)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8544584ac4ec0cfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24371)

  **Форма вызова [`glms_ivec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24371):**

  ```lm2
  math\linear\cglm\glms_ivec2_zero()
  ```

  **Реализация в заголовке:** [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:24361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24361)

  Источник: [ivec2.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec2.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:24361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24361)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e98b27b83d933802).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-iv3"></a>
### Целочисленные векторы из трёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 3 целочисленных компонентов (`ivec3`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `val`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L11937)

  инициализировать ivec3 с помощью ivec4

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec3`](../../docs/core_catalog/bindings/math.lm2#L11937):**

  ```lm2
  math\linear\cglm\glms_ivec3(input_v4)
  ```

  <a id="worked-capi_ccc0ce92f63c0623"></a>
  **Пример на LMX · `glms_ivec3`**

  Соберём входные данные для `glms_ivec3` в одном описании метода.

  ```lm2
  ReadGlmsIvec3:
      math\linear\cglm\ivec4s: v4
      return: math\linear\cglm\ivec3s
      run:
          return: math\linear\cglm\glms_ivec3(v4)
  ```

  При вызове `run` получим значение типа `ivec3s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11930)

  Источник: [ivec3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11930) · [ivec3.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:11930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11930)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccc0ce92f63c0623).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L24561)

  Упаковать array ivec3 в array ivec3s.

  **Форма вызова [`glms_ivec3_`](../../docs/core_catalog/bindings/math.lm2#L24561):**

  ```lm2
  math\linear\cglm\glms_ivec3_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (41)</summary>

  - [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-393) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-427) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-444) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-461) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-478) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-529) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-580) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-597) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-611) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-624) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-636) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-650) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-662) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-675) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-690) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-706) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-719) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)

  </details>

  Источник: [ivec3.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548) · [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8de817da840f6000).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11409)

  **Форма вызова [`glms_ivec3_abs`](../../docs/core_catalog/bindings/math.lm2#L11409):**

  ```lm2
  math\linear\cglm\glms_ivec3_abs(input_v)
  ```

  **Реализация в заголовке:** [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-719) · [Адаптер LMX: math.lm2:11404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11404)

  Источник: [ivec3.h:719](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-719) · [Адаптер LMX: math.lm2:11404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11404) · [ivec3.h:714](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-714) · [Адаптер LMX: math.lm2:11404](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11404)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_504ae1572969a5f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L11320)

  **Форма вызова [`glms_ivec3_add`](../../docs/core_catalog/bindings/math.lm2#L11320):**

  ```lm2
  math\linear\cglm\glms_ivec3_add(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  Источник: [ivec3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314) · [ivec3.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63eb0a3163da92bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L11234)

  **Форма вызова [`glms_ivec3_addadd`](../../docs/core_catalog/bindings/math.lm2#L11234):**

  ```lm2
  math\linear\cglm\glms_ivec3_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-335) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e224b8a6c612d92).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15496)

  **Форма вызова [`glms_ivec3_addadds`](../../docs/core_catalog/bindings/math.lm2#L15496):**

  ```lm2
  math\linear\cglm\glms_ivec3_addadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  Источник: [ivec3.h:359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-359) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485) · [ivec3.h:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-352) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e21e9df2e29dc43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15443)

  **Форма вызова [`glms_ivec3_adds`](../../docs/core_catalog/bindings/math.lm2#L15443):**

  ```lm2
  math\linear\cglm\glms_ivec3_adds(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435)

  Источник: [ivec3.h:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-217) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435) · [ivec3.h:212](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-212) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_68a2e7bdbaeb90b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L11243)

  **Форма вызова [`glms_ivec3_addsub`](../../docs/core_catalog/bindings/math.lm2#L11243):**

  ```lm2
  math\linear\cglm\glms_ivec3_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:505](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-505) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0df256a5b224574a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15505)

  **Форма вызова [`glms_ivec3_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15505):**

  ```lm2
  math\linear\cglm\glms_ivec3_addsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-529) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  Источник: [ivec3.h:529](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-529) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485) · [ivec3.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-522) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60f1214e5fd89ef8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15480)

  **Форма вызова [`glms_ivec3_clamp`](../../docs/core_catalog/bindings/math.lm2#L15480):**

  ```lm2
  math\linear\cglm\glms_ivec3_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-706) · [Адаптер LMX: math.lm2:15469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15469)

  Источник: [ivec3.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-706) · [Адаптер LMX: math.lm2:15469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15469) · [ivec3.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-701) · [Адаптер LMX: math.lm2:15469](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15469)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbe01074bbeb0b9c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11380)

  **Форма вызова [`glms_ivec3_distance`](../../docs/core_catalog/bindings/math.lm2#L11380):**

  ```lm2
  math\linear\cglm\glms_ivec3_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-624) · [Адаптер LMX: math.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11372)

  Источник: [ivec3.h:624](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-624) · [Адаптер LMX: math.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11372) · [ivec3.h:618](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-618) · [Адаптер LMX: math.lm2:11372](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11372)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec3a17f8aef0550b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11392)

  **Форма вызова [`glms_ivec3_distance2`](../../docs/core_catalog/bindings/math.lm2#L11392):**

  ```lm2
  math\linear\cglm\glms_ivec3_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-611) · [Адаптер LMX: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384)

  Источник: [ivec3.h:611](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-611) · [Адаптер LMX: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384) · [ivec3.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-605) · [Адаптер LMX: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_574749e61a2a09e2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11326)

  **Форма вызова [`glms_ivec3_div`](../../docs/core_catalog/bindings/math.lm2#L11326):**

  ```lm2
  math\linear\cglm\glms_ivec3_div(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  Источник: [ivec3.h:292](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-292) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314) · [ivec3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-286) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b9396b5089d9d1c8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15450)

  **Форма вызова [`glms_ivec3_divs`](../../docs/core_catalog/bindings/math.lm2#L15450):**

  ```lm2
  math\linear\cglm\glms_ivec3_divs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435)

  Источник: [ivec3.h:307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-307) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435) · [ivec3.h:302](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-302) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ebfa8d3e8ac5656a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11400)

  **Форма вызова [`glms_ivec3_dot`](../../docs/core_catalog/bindings/math.lm2#L11400):**

  ```lm2
  math\linear\cglm\glms_ivec3_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384)

  Источник: [ivec3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384) · [ivec3.h:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-151) · [Адаптер LMX: math.lm2:11384](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11384)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e68deeff8750fa8a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15431)

  **Форма вызова [`glms_ivec3_eq`](../../docs/core_catalog/bindings/math.lm2#L15431):**

  ```lm2
  math\linear\cglm\glms_ivec3_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-650) · [Адаптер LMX: math.lm2:15423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15423)

  Источник: [ivec3.h:650](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-650) · [Адаптер LMX: math.lm2:15423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15423) · [ivec3.h:645](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-645) · [Адаптер LMX: math.lm2:15423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e94ec4ca15ddee30).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11368)

  **Форма вызова [`glms_ivec3_eqv`](../../docs/core_catalog/bindings/math.lm2#L11368):**

  ```lm2
  math\linear\cglm\glms_ivec3_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-662) · [Адаптер LMX: math.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11360)

  Источник: [ivec3.h:662](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-662) · [Адаптер LMX: math.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11360) · [ivec3.h:657](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-657) · [Адаптер LMX: math.lm2:11360](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11360)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_55e0dd213851bef7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10138)

  **Форма вызова [`glms_ivec3_fill`](../../docs/core_catalog/bindings/math.lm2#L10138):**

  ```lm2
  math\linear\cglm\glms_ivec3_fill(input_val)
  ```

  **Реализация в заголовке:** [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-636) · [Адаптер LMX: math.lm2:10133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10133)

  Источник: [ivec3.h:636](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-636) · [Адаптер LMX: math.lm2:10133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10133) · [ivec3.h:631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-631) · [Адаптер LMX: math.lm2:10133](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4156aa026a09644a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11251)

  **Форма вызова [`glms_ivec3_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11251):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-444) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:444](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-444) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-437) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe77667afb46db98).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11259)

  **Форма вызова [`glms_ivec3_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11259):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-580) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-580) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53ecfd876df7d6c6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11332)

  **Форма вызова [`glms_ivec3_maxv`](../../docs/core_catalog/bindings/math.lm2#L11332):**

  ```lm2
  math\linear\cglm\glms_ivec3_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-675) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  Источник: [ivec3.h:675](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-675) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314) · [ivec3.h:669](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-669) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c608326292be055a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L11267)

  **Форма вызова [`glms_ivec3_minadd`](../../docs/core_catalog/bindings/math.lm2#L11267):**

  ```lm2
  math\linear\cglm\glms_ivec3_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-461) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:461](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-461) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-454) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_20e43de99aad01d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L11275)

  **Форма вызова [`glms_ivec3_minsub`](../../docs/core_catalog/bindings/math.lm2#L11275):**

  ```lm2
  math\linear\cglm\glms_ivec3_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-597) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-597) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:590](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-590) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_87b2c09680dfc722).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11338)

  **Форма вызова [`glms_ivec3_minv`](../../docs/core_catalog/bindings/math.lm2#L11338):**

  ```lm2
  math\linear\cglm\glms_ivec3_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-690) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  Источник: [ivec3.h:690](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-690) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314) · [ivec3.h:684](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-684) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1df7cc5f98cc18e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11344)

  **Форма вызова [`glms_ivec3_mod`](../../docs/core_catalog/bindings/math.lm2#L11344):**

  ```lm2
  math\linear\cglm\glms_ivec3_mod(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  Источник: [ivec3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-324) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314) · [ivec3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-318) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c33ea2ef8d69271).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11350)

  **Форма вызова [`glms_ivec3_mul`](../../docs/core_catalog/bindings/math.lm2#L11350):**

  ```lm2
  math\linear\cglm\glms_ivec3_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  Источник: [ivec3.h:262](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-262) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314) · [ivec3.h:256](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-256) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9b4db4a4e8e286c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L11283)

  **Форма вызова [`glms_ivec3_muladd`](../../docs/core_catalog/bindings/math.lm2#L11283):**

  ```lm2
  math\linear\cglm\glms_ivec3_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-410) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-403) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_549fe0de1d5dd782).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15514)

  **Форма вызова [`glms_ivec3_muladds`](../../docs/core_catalog/bindings/math.lm2#L15514):**

  ```lm2
  math\linear\cglm\glms_ivec3_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-427) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  Источник: [ivec3.h:427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-427) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485) · [ivec3.h:420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-420) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83b9734749f3b4e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11292)

  **Форма вызова [`glms_ivec3_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11292):**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:539](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-539) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9683c50655de9592).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15523)

  **Форма вызова [`glms_ivec3_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15523):**

  ```lm2
  math\linear\cglm\glms_ivec3_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  Источник: [ivec3.h:563](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-563) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485) · [ivec3.h:556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-556) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_34ee37956730fc0f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11418)

  **Форма вызова [`glms_ivec3_norm`](../../docs/core_catalog/bindings/math.lm2#L11418):**

  ```lm2
  math\linear\cglm\glms_ivec3_norm(input_v)
  ```

  **Реализация в заголовке:** [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11413)

  Источник: [ivec3.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-189) · [Адаптер LMX: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11413) · [ivec3.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11413)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d32a0a5ae6fcebc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11424)

  **Форма вызова [`glms_ivec3_norm2`](../../docs/core_catalog/bindings/math.lm2#L11424):**

  ```lm2
  math\linear\cglm\glms_ivec3_norm2(input_v)
  ```

  **Реализация в заголовке:** [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11413)

  Источник: [ivec3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11413) · [ivec3.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:11413](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11413)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e3839883fc4909a7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L24379)

  **Форма вызова [`glms_ivec3_one`](../../docs/core_catalog/bindings/math.lm2#L24379):**

  ```lm2
  math\linear\cglm\glms_ivec3_one()
  ```

  **Реализация в заголовке:** [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:24374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24374)

  Источник: [ivec3.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-142) · [Адаптер LMX: math.lm2:24374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24374)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1cd6f9987d7fd5d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L15405)

  **Форма вызова [`glms_ivec3_pack`](../../docs/core_catalog/bindings/math.lm2#L15405):**

  ```lm2
  math\linear\cglm\glms_ivec3_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:15394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15394)

  Источник: [ivec3.h:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-97) · [Адаптер LMX: math.lm2:15394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15394) · [ivec3.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:15394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_31ba2fd71c28ed02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L15389)

  **Форма вызова [`glms_ivec3_print`](../../docs/core_catalog/bindings/math.lm2#L15389):**

  ```lm2
  math\linear\cglm\glms_ivec3_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:15383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15383)

  Источник: [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:15383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15383) · [io.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:15383](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15383)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8ddb5be0ac3c7cf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15457)

  **Форма вызова [`glms_ivec3_scale`](../../docs/core_catalog/bindings/math.lm2#L15457):**

  ```lm2
  math\linear\cglm\glms_ivec3_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435)

  Источник: [ivec3.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435) · [ivec3.h:272](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-272) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54eb9903a5581250).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11356)

  **Форма вызова [`glms_ivec3_sub`](../../docs/core_catalog/bindings/math.lm2#L11356):**

  ```lm2
  math\linear\cglm\glms_ivec3_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  Источник: [ivec3.h:232](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-232) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314) · [ivec3.h:226](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-226) · [Адаптер LMX: math.lm2:11314](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11314)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d3055d4f7d7ad99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L11301)

  **Форма вызова [`glms_ivec3_subadd`](../../docs/core_catalog/bindings/math.lm2#L11301):**

  ```lm2
  math\linear\cglm\glms_ivec3_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-376) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-369) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04590704e13869b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15532)

  **Форма вызова [`glms_ivec3_subadds`](../../docs/core_catalog/bindings/math.lm2#L15532):**

  ```lm2
  math\linear\cglm\glms_ivec3_subadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-393) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  Источник: [ivec3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-393) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485) · [ivec3.h:386](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-386) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24c6ee2bba2e17c1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15464)

  **Форма вызова [`glms_ivec3_subs`](../../docs/core_catalog/bindings/math.lm2#L15464):**

  ```lm2
  math\linear\cglm\glms_ivec3_subs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435)

  Источник: [ivec3.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-247) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435) · [ivec3.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:15435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15435)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7421cc0064257d7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L11310)

  **Форма вызова [`glms_ivec3_subsub`](../../docs/core_catalog/bindings/math.lm2#L11310):**

  ```lm2
  math\linear\cglm\glms_ivec3_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-478) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  Источник: [ivec3.h:478](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-478) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226) · [ivec3.h:471](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-471) · [Адаптер LMX: math.lm2:11226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16d277ba3bbc26f5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15541)

  **Форма вызова [`glms_ivec3_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15541):**

  ```lm2
  math\linear\cglm\glms_ivec3_subsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  Источник: [ivec3.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485) · [ivec3.h:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-488) · [Адаптер LMX: math.lm2:15485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15485)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f51b3a4eb14fe1fd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L15124)

  **Форма вызова [`glms_ivec3_unpack`](../../docs/core_catalog/bindings/math.lm2#L15124):**

  ```lm2
  math\linear\cglm\glms_ivec3_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:15113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15113)

  Источник: [ivec3.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:15113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15113) · [ivec3.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:15113](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15113)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_375ef378f51dbb9c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L24384)

  **Форма вызова [`glms_ivec3_zero`](../../docs/core_catalog/bindings/math.lm2#L24384):**

  ```lm2
  math\linear\cglm\glms_ivec3_zero()
  ```

  **Реализация в заголовке:** [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:24374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24374)

  Источник: [ivec3.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec3.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:24374](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24374)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17443aa362ded5c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-iv4"></a>
### Целочисленные векторы из четырёх компонентов

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `v`, `src` | Входные векторы из 4 целочисленных компонентов (`ivec4`); массивная форма `clamp` меняет его на месте, `glms_*` возвращает значение. |
| `dest` | Результат записывается в этот вектор; накопительные формы `addadd`, `muladd` используют и его прежнее значение. У `glms_*` вектор-структура возвращается значением. |
| `s`, `minVal`, `maxVal` | Скаляр для арифметики или заполнения; `minVal`/`maxVal` (либо `minval`/`maxval`) ограничивают каждый компонент. |
| `dst`, `len` | `pack`/`unpack` преобразуют `len` векторов между массивами и структурами, записывая `dst`; `mask` выбирает компоненты для `swizzle`. |

- [`math\linear\glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15419)

  инициализировать ivec4 с помощью ivec3

  **Результат:** пункт назначения

  **Форма вызова [`glms_ivec4`](../../docs/core_catalog/bindings/math.lm2#L15419):**

  ```lm2
  math\linear\cglm\glms_ivec4(input_v3 input_last)
  ```

  <a id="worked-capi_b6e7fd51febd3329"></a>
  **Пример на LMX · `glms_ivec4`**

  Соберём входные данные для `glms_ivec4` в одном описании метода.

  ```lm2
  ReadGlmsIvec4:
      math\linear\cglm\ivec3s: v3
      int: last
      return: math\linear\cglm\ivec4s
      run:
          return: math\linear\cglm\glms_ivec4(v3 last)
  ```

  При вызове `run` получим значение типа `ivec4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [ivec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15410)

  Источник: [ivec4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15410) · [ivec4.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:15410](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15410)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b6e7fd51febd3329).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L24568)

  Упаковать array ivec4 в array ivec4s

  **Форма вызова [`glms_ivec4_`](../../docs/core_catalog/bindings/math.lm2#L24568):**

  ```lm2
  math\linear\cglm\glms_ivec4_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (32)</summary>

  - [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-225) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-243) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-328) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-345) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-362) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-379) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-396) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-413) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-447) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-464) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-481) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-498) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-525) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-538) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-553) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-569) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)
  - [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-582) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)

  </details>

  Источник: [ivec4.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548) · [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:24548](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24548)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb5145c17ad5307d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11926)

  **Форма вызова [`glms_ivec4_abs`](../../docs/core_catalog/bindings/math.lm2#L11926):**

  ```lm2
  math\linear\cglm\glms_ivec4_abs(input_v)
  ```

  **Реализация в заголовке:** [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-582) · [Адаптер LMX: math.lm2:11921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11921)

  Источник: [ivec4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-582) · [Адаптер LMX: math.lm2:11921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11921) · [ivec4.h:577](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-577) · [Адаптер LMX: math.lm2:11921](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11921)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7bd45b9b324170).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11869)

  **Форма вызова [`glms_ivec4_add`](../../docs/core_catalog/bindings/math.lm2#L11869):**

  ```lm2
  math\linear\cglm\glms_ivec4_add(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  Источник: [ivec4.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863) · [ivec4.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5702213a24b1ce2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11783)

  **Форма вызова [`glms_ivec4_addadd`](../../docs/core_catalog/bindings/math.lm2#L11783):**

  ```lm2
  math\linear\cglm\glms_ivec4_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-243) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:243](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-243) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-236) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f690030ceddc690b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15838)

  **Форма вызова [`glms_ivec4_addadds`](../../docs/core_catalog/bindings/math.lm2#L15838):**

  ```lm2
  math\linear\cglm\glms_ivec4_addadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  Источник: [ivec4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827) · [ivec4.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c2d5edf65dcde89).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15792)

  **Форма вызова [`glms_ivec4_adds`](../../docs/core_catalog/bindings/math.lm2#L15792):**

  ```lm2
  math\linear\cglm\glms_ivec4_adds(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784)

  Источник: [ivec4.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784) · [ivec4.h:160](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-160) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_716106faa6929ea5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11792)

  **Форма вызова [`glms_ivec4_addsub`](../../docs/core_catalog/bindings/math.lm2#L11792):**

  ```lm2
  math\linear\cglm\glms_ivec4_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-413) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:413](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-413) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-406) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_786bbd368522c6c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15847)

  **Форма вызова [`glms_ivec4_addsubs`](../../docs/core_catalog/bindings/math.lm2#L15847):**

  ```lm2
  math\linear\cglm\glms_ivec4_addsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  Источник: [ivec4.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-430) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827) · [ivec4.h:423](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-423) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be12bedecf0a3c47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15822)

  **Форма вызова [`glms_ivec4_clamp`](../../docs/core_catalog/bindings/math.lm2#L15822):**

  ```lm2
  math\linear\cglm\glms_ivec4_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-569) · [Адаптер LMX: math.lm2:15811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15811)

  Источник: [ivec4.h:569](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-569) · [Адаптер LMX: math.lm2:15811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15811) · [ivec4.h:564](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-564) · [Адаптер LMX: math.lm2:15811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15811)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9968aeb1b59c423b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11905)

  **Форма вызова [`glms_ivec4_distance`](../../docs/core_catalog/bindings/math.lm2#L11905):**

  ```lm2
  math\linear\cglm\glms_ivec4_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-525) · [Адаптер LMX: math.lm2:11897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11897)

  Источник: [ivec4.h:525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-525) · [Адаптер LMX: math.lm2:11897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11897) · [ivec4.h:519](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-519) · [Адаптер LMX: math.lm2:11897](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11897)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7578ed40e2e2bdb5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11917)

  **Форма вызова [`glms_ivec4_distance2`](../../docs/core_catalog/bindings/math.lm2#L11917):**

  ```lm2
  math\linear\cglm\glms_ivec4_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:11909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11909)

  Источник: [ivec4.h:512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-512) · [Адаптер LMX: math.lm2:11909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11909) · [ivec4.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-506) · [Адаптер LMX: math.lm2:11909](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11909)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a82c8f2ca133bf75).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11800)

  **Форма вызова [`glms_ivec4_maxadd`](../../docs/core_catalog/bindings/math.lm2#L11800):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-345) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-345) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:338](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-338) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a9904c301a412de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11808)

  **Форма вызова [`glms_ivec4_maxsub`](../../docs/core_catalog/bindings/math.lm2#L11808):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-481) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:481](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-481) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:474](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-474) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_badebb3422fc47e7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11875)

  **Форма вызова [`glms_ivec4_maxv`](../../docs/core_catalog/bindings/math.lm2#L11875):**

  ```lm2
  math\linear\cglm\glms_ivec4_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-538) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  Источник: [ivec4.h:538](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-538) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863) · [ivec4.h:532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-532) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6eed71288f0307d4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11816)

  **Форма вызова [`glms_ivec4_minadd`](../../docs/core_catalog/bindings/math.lm2#L11816):**

  ```lm2
  math\linear\cglm\glms_ivec4_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-362) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-362) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:355](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-355) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3637e7448c3f0b69).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11824)

  **Форма вызова [`glms_ivec4_minsub`](../../docs/core_catalog/bindings/math.lm2#L11824):**

  ```lm2
  math\linear\cglm\glms_ivec4_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-498) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:498](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-498) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-491) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ca6aedbbed4095b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11881)

  **Форма вызова [`glms_ivec4_minv`](../../docs/core_catalog/bindings/math.lm2#L11881):**

  ```lm2
  math\linear\cglm\glms_ivec4_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-553) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  Источник: [ivec4.h:553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-553) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863) · [ivec4.h:547](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-547) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b514b53f019ca002).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11887)

  **Форма вызова [`glms_ivec4_mul`](../../docs/core_catalog/bindings/math.lm2#L11887):**

  ```lm2
  math\linear\cglm\glms_ivec4_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  Источник: [ivec4.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863) · [ivec4.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-204) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b8a7f2fc4ec93f09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11832)

  **Форма вызова [`glms_ivec4_muladd`](../../docs/core_catalog/bindings/math.lm2#L11832):**

  ```lm2
  math\linear\cglm\glms_ivec4_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-311) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:304](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-304) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a7f404ba499fa82).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15856)

  **Форма вызова [`glms_ivec4_muladds`](../../docs/core_catalog/bindings/math.lm2#L15856):**

  ```lm2
  math\linear\cglm\glms_ivec4_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-328) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  Источник: [ivec4.h:328](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-328) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827) · [ivec4.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-321) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7698f12dd6b31dce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11841)

  **Форма вызова [`glms_ivec4_mulsub`](../../docs/core_catalog/bindings/math.lm2#L11841):**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-447) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-447) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-440) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7adb909e89c13471).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15865)

  **Форма вызова [`glms_ivec4_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L15865):**

  ```lm2
  math\linear\cglm\glms_ivec4_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-464) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  Источник: [ivec4.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-464) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827) · [ivec4.h:457](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-457) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_98948854cad31388).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L24392)

  **Форма вызова [`glms_ivec4_one`](../../docs/core_catalog/bindings/math.lm2#L24392):**

  ```lm2
  math\linear\cglm\glms_ivec4_one()
  ```

  **Реализация в заголовке:** [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24387)

  Источник: [ivec4.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9de8ca8d56c67faf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L15779)

  **Форма вызова [`glms_ivec4_pack`](../../docs/core_catalog/bindings/math.lm2#L15779):**

  ```lm2
  math\linear\cglm\glms_ivec4_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:15768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15768)

  Источник: [ivec4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:15768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15768) · [ivec4.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:15768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15768)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d199febb71634391).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15763)

  **Форма вызова [`glms_ivec4_print`](../../docs/core_catalog/bindings/math.lm2#L15763):**

  ```lm2
  math\linear\cglm\glms_ivec4_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:15757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15757)

  Источник: [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:15757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15757) · [io.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:15757](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15757)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80afe3662856579e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15799)

  **Форма вызова [`glms_ivec4_scale`](../../docs/core_catalog/bindings/math.lm2#L15799):**

  ```lm2
  math\linear\cglm\glms_ivec4_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-225) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784)

  Источник: [ivec4.h:225](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-225) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784) · [ivec4.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04b2526c38b12994).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11893)

  **Форма вызова [`glms_ivec4_sub`](../../docs/core_catalog/bindings/math.lm2#L11893):**

  ```lm2
  math\linear\cglm\glms_ivec4_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  Источник: [ivec4.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863) · [ivec4.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:11863](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11863)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53c278f0f54416ae).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11850)

  **Форма вызова [`glms_ivec4_subadd`](../../docs/core_catalog/bindings/math.lm2#L11850):**

  ```lm2
  math\linear\cglm\glms_ivec4_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-277) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-270) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c39dd3244c8af110).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15874)

  **Форма вызова [`glms_ivec4_subadds`](../../docs/core_catalog/bindings/math.lm2#L15874):**

  ```lm2
  math\linear\cglm\glms_ivec4_subadds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  Источник: [ivec4.h:294](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-294) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827) · [ivec4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-287) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70d38c807958e3d2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15806)

  **Форма вызова [`glms_ivec4_subs`](../../docs/core_catalog/bindings/math.lm2#L15806):**

  ```lm2
  math\linear\cglm\glms_ivec4_subs(input_v input_s)
  ```

  **Реализация в заголовке:** [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784)

  Источник: [ivec4.h:195](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-195) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784) · [ivec4.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:15784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15784)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12917d86a2211145).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11859)

  **Форма вызова [`glms_ivec4_subsub`](../../docs/core_catalog/bindings/math.lm2#L11859):**

  ```lm2
  math\linear\cglm\glms_ivec4_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-379) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  Источник: [ivec4.h:379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-379) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775) · [ivec4.h:372](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-372) · [Адаптер LMX: math.lm2:11775](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11775)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_99f9b24c5df7b1e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15883)

  **Форма вызова [`glms_ivec4_subsubs`](../../docs/core_catalog/bindings/math.lm2#L15883):**

  ```lm2
  math\linear\cglm\glms_ivec4_subsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-396) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  Источник: [ivec4.h:396](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-396) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827) · [ivec4.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-389) · [Адаптер LMX: math.lm2:15827](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15827)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f22d54d2be3d6ff0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L15557)

  **Форма вызова [`glms_ivec4_unpack`](../../docs/core_catalog/bindings/math.lm2#L15557):**

  ```lm2
  math\linear\cglm\glms_ivec4_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:15546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15546)

  Источник: [ivec4.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:15546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15546) · [ivec4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-101) · [Адаптер LMX: math.lm2:15546](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15546)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_be7645672f5c410c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L24397)

  **Форма вызова [`glms_ivec4_zero`](../../docs/core_catalog/bindings/math.lm2#L24397):**

  ```lm2
  math\linear\cglm\glms_ivec4_zero()
  ```

  **Реализация в заголовке:** [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24387)

  Источник: [ivec4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fivec4.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:24387](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24387)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a1d19ee99e4ea579).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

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

- [`math\linear\glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25814)

  Классический шум Перлина

  **Результат:** значение шума Перлина

  **Форма вызова [`glms_perlin_vec2`](../../docs/core_catalog/bindings/math.lm2#L25814):**

  ```lm2
  math\linear\cglm\glms_perlin_vec2(input_point)
  ```

  **Реализация в заголовке:** [noise.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:25807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25807)

  Источник: [noise.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:25807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25807) · [noise.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fnoise.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:25807](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25807)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7688779b84e8705).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L27680)

  инициализировать vec2 с помощью vec2

  **Результат:** пункт назначения

  **Форма вызова [`glms_vec2`](../../docs/core_catalog/bindings/math.lm2#L27680):**

  ```lm2
  math\linear\cglm\glms_vec2(input_v3)
  ```

  <a id="worked-capi_66f80bdb67c7950a"></a>
  **Пример на LMX · `glms_vec2`**

  Соберём входные данные для `glms_vec2` в одном описании метода.

  ```lm2
  ReadGlmsVec2:
      math\linear\cglm\vec3s: v3
      return: math\linear\cglm\vec2s
      run:
          return: math\linear\cglm\glms_vec2(v3)
  ```

  При вызове `run` получим значение типа `vec2s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [vec2.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-85) · [Адаптер LMX: math.lm2:27673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27673)

  Источник: [vec2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:27673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27673) · [vec2.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-85) · [Адаптер LMX: math.lm2:27673](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27673)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66f80bdb67c7950a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L9053)

  заполнить вектор указанным значением

  **Результат:** место назначения

  **Форма вызова [`glms_vec2_`](../../docs/core_catalog/bindings/math.lm2#L9053):**

  ```lm2
  math\linear\cglm\glms_vec2_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (63)</summary>

  - [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-244) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-290) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-332) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-207) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-250) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-340) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-357) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-373) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-389) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-405) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-421) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-437) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-453) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-469) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-485) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-501) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-517) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-533) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-559) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-588) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-603) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-616) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-629) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-644) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-660) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-677) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-692) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-706) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-721) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)
  - [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-743) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)

  </details>

  Источник: [vec2-ext.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045) · [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:9045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9045)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b9ad6f4297e968b4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25823)

  **Форма вызова [`glms_vec2_abs`](../../docs/core_catalog/bindings/math.lm2#L25823):**

  ```lm2
  math\linear\cglm\glms_vec2_abs(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  Источник: [vec2-ext.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818) · [vec2-ext.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-196) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf7b55cc4bf30d9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25700)

  **Форма вызова [`glms_vec2_add`](../../docs/core_catalog/bindings/math.lm2#L25700):**

  ```lm2
  math\linear\cglm\glms_vec2_add(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  Источник: [vec2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694) · [vec2.h:214](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-214) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c63262bdfbd2df91).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L25583)

  **Форма вызова [`glms_vec2_addadd`](../../docs/core_catalog/bindings/math.lm2#L25583):**

  ```lm2
  math\linear\cglm\glms_vec2_addadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-357) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-357) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-351) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_29a3ca306e53fa43).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20405)

  **Форма вызова [`glms_vec2_adds`](../../docs/core_catalog/bindings/math.lm2#L20405):**

  ```lm2
  math\linear\cglm\glms_vec2_adds(input_a input_s)
  ```

  **Реализация в заголовке:** [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397)

  Источник: [vec2.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-235) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397) · [vec2.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b8e07de14a0ca3a6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L25591)

  **Форма вызова [`glms_vec2_addsub`](../../docs/core_catalog/bindings/math.lm2#L25591):**

  ```lm2
  math\linear\cglm\glms_vec2_addsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-469) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:469](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-469) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-463) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2853a040e2749551).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25706)

  **Форма вызова [`glms_vec2_center`](../../docs/core_catalog/bindings/math.lm2#L25706):**

  ```lm2
  math\linear\cglm\glms_vec2_center(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-588) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  Источник: [vec2.h:588](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-588) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694) · [vec2.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-582) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_451211045032c1ad).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20507)

  **Форма вызова [`glms_vec2_clamp`](../../docs/core_catalog/bindings/math.lm2#L20507):**

  ```lm2
  math\linear\cglm\glms_vec2_clamp(input_v input_minVal input_maxVal)
  ```

  **Реализация в заголовке:** [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-660) · [Адаптер LMX: math.lm2:20496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20496)

  Источник: [vec2.h:660](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-660) · [Адаптер LMX: math.lm2:20496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20496) · [vec2.h:655](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-655) · [Адаптер LMX: math.lm2:20496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20496)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7262b6b427ae35a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25690)

  **Форма вызова [`glms_vec2_complex_conjugate`](../../docs/core_catalog/bindings/math.lm2#L25690):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_conjugate(input_a input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-332) · [Адаптер LMX: math.lm2:25681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25681)

  Источник: [vec2-ext.h:332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-332) · [Адаптер LMX: math.lm2:25681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25681) · [vec2-ext.h:327](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-327) · [Адаптер LMX: math.lm2:25681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_446a4b0a596caadd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L25602)

  **Форма вызова [`glms_vec2_complex_div`](../../docs/core_catalog/bindings/math.lm2#L25602):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_div(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2-ext.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2-ext.h:313](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-313) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b0cc0768307d6b9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L25613)

  **Форма вызова [`glms_vec2_complex_mul`](../../docs/core_catalog/bindings/math.lm2#L25613):**

  ```lm2
  math\linear\cglm\glms_vec2_complex_mul(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2-ext.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2-ext.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-299) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2da922a1aed3167f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25768)

  **Форма вызова [`glms_vec2_cross`](../../docs/core_catalog/bindings/math.lm2#L25768):**

  ```lm2
  math\linear\cglm\glms_vec2_cross(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760)

  Источник: [vec2.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-177) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760) · [vec2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-170) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7a389e2953773a8c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Векторное произведение](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25776)

  **Форма вызова [`glms_vec2_distance`](../../docs/core_catalog/bindings/math.lm2#L25776):**

  ```lm2
  math\linear\cglm\glms_vec2_distance(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-603) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760)

  Источник: [vec2.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-603) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760) · [vec2.h:597](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-597) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_240adb1a3f987b6f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25784)

  **Форма вызова [`glms_vec2_distance2`](../../docs/core_catalog/bindings/math.lm2#L25784):**

  ```lm2
  math\linear\cglm\glms_vec2_distance2(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-616) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760)

  Источник: [vec2.h:616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-616) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760) · [vec2.h:610](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-610) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e35a79950647b5dd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Евклидова метрика](https://ru.wikipedia.org/wiki/%D0%95%D0%B2%D0%BA%D0%BB%D0%B8%D0%B4%D0%BE%D0%B2%D0%B0_%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D0%BA%D0%B0) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25712)

  **Форма вызова [`glms_vec2_div`](../../docs/core_catalog/bindings/math.lm2#L25712):**

  ```lm2
  math\linear\cglm\glms_vec2_div(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  Источник: [vec2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-325) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694) · [vec2.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8c4a8ee6c5dacd4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20412)

  **Форма вызова [`glms_vec2_divs`](../../docs/core_catalog/bindings/math.lm2#L20412):**

  ```lm2
  math\linear\cglm\glms_vec2_divs(input_a input_s)
  ```

  **Реализация в заголовке:** [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-340) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397)

  Источник: [vec2.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-340) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397) · [vec2.h:334](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-334) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_15916f463889a6ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25792)

  **Форма вызова [`glms_vec2_dot`](../../docs/core_catalog/bindings/math.lm2#L25792):**

  ```lm2
  math\linear\cglm\glms_vec2_dot(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760)

  Источник: [vec2.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760) · [vec2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:25760](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25760)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e98ac174b5f65d8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Скалярное произведение](https://ru.wikipedia.org/wiki/%D0%A1%D0%BA%D0%B0%D0%BB%D1%8F%D1%80%D0%BD%D0%BE%D0%B5_%D0%BF%D1%80%D0%BE%D0%B8%D0%B7%D0%B2%D0%B5%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20456)

  **Форма вызова [`glms_vec2_eq`](../../docs/core_catalog/bindings/math.lm2#L20456):**

  ```lm2
  math\linear\cglm\glms_vec2_eq(input_v input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20448)

  Источник: [vec2-ext.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20448) · [vec2-ext.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20448)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dbd4f2cf5c5395e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25864)

  **Форма вызова [`glms_vec2_eq_all`](../../docs/core_catalog/bindings/math.lm2#L25864):**

  ```lm2
  math\linear\cglm\glms_vec2_eq_all(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858)

  Источник: [vec2-ext.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858) · [vec2-ext.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-87) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_844a65f983593474).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20464)

  **Форма вызова [`glms_vec2_eq_eps`](../../docs/core_catalog/bindings/math.lm2#L20464):**

  ```lm2
  math\linear\cglm\glms_vec2_eq_eps(input_v input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20448)

  Источник: [vec2-ext.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20448) · [vec2-ext.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:20448](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20448)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f8df5c981747252).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25748)

  **Форма вызова [`glms_vec2_eqv`](../../docs/core_catalog/bindings/math.lm2#L25748):**

  ```lm2
  math\linear\cglm\glms_vec2_eqv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25740)

  Источник: [vec2-ext.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25740) · [vec2-ext.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25740)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4be5fd895d588db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25756)

  **Форма вызова [`glms_vec2_eqv_eps`](../../docs/core_catalog/bindings/math.lm2#L25756):**

  ```lm2
  math\linear\cglm\glms_vec2_eqv_eps(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25740)

  Источник: [vec2-ext.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25740) · [vec2-ext.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-110) · [Адаптер LMX: math.lm2:25740](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25740)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8998b675f55f7c13).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9987)

  **Форма вызова [`glms_vec2_fill`](../../docs/core_catalog/bindings/math.lm2#L9987):**

  ```lm2
  math\linear\cglm\glms_vec2_fill(input_val)
  ```

  **Реализация в заголовке:** [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:9982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9982)

  Источник: [vec2-ext.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:9982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9982) · [vec2-ext.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:9982](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9982)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b0aed6727f075498).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25829)

  **Форма вызова [`glms_vec2_floor`](../../docs/core_catalog/bindings/math.lm2#L25829):**

  ```lm2
  math\linear\cglm\glms_vec2_floor(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  Источник: [vec2-ext.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-229) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818) · [vec2-ext.h:224](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-224) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_970663e5033b7e5d).

  **По теме:** [DevDocs: floor (связанная операция C)](https://devdocs.io/c/numeric/math/floor) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25834)

  **Форма вызова [`glms_vec2_fract`](../../docs/core_catalog/bindings/math.lm2#L25834):**

  ```lm2
  math\linear\cglm\glms_vec2_fract(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  Источник: [vec2-ext.h:215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-215) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818) · [vec2-ext.h:210](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-210) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65452a45c072f512).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25869)

  **Форма вызова [`glms_vec2_isinf`](../../docs/core_catalog/bindings/math.lm2#L25869):**

  ```lm2
  math\linear\cglm\glms_vec2_isinf(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858)

  Источник: [vec2-ext.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-161) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858) · [vec2-ext.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-157) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dcaa5e3aaceaef76).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25874)

  **Форма вызова [`glms_vec2_isnan`](../../docs/core_catalog/bindings/math.lm2#L25874):**

  ```lm2
  math\linear\cglm\glms_vec2_isnan(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858)

  Источник: [vec2-ext.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858) · [vec2-ext.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6664421e77b8d10).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25880)

  проверьте, все ли элементы действительны. Номер следует использовать только в режиме DEBUG или при очень критических утверждениях.

  **Форма вызова [`glms_vec2_isvalid`](../../docs/core_catalog/bindings/math.lm2#L25880):**

  ```lm2
  math\linear\cglm\glms_vec2_isvalid(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-173) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858)

  Источник: [vec2-ext.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858) · [vec2-ext.h:173](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-173) · [Адаптер LMX: math.lm2:25858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f298bb0f68aa142).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20561)

  **Форма вызова [`glms_vec2_lerp`](../../docs/core_catalog/bindings/math.lm2#L20561):**

  ```lm2
  math\linear\cglm\glms_vec2_lerp(input_from input_to input_t)
  ```

  **Реализация в заголовке:** [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-677) · [Адаптер LMX: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20553)

  Источник: [vec2.h:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-677) · [Адаптер LMX: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20553) · [vec2.h:670](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-670) · [Адаптер LMX: math.lm2:20553](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20553)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f68f9bfab7dc3f3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L8998)

  **Форма вызова [`glms_vec2_make`](../../docs/core_catalog/bindings/math.lm2#L8998):**

  ```lm2
  math\linear\cglm\glms_vec2_make(input_src)
  ```

  **Реализация в заголовке:** [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-706) · [Адаптер LMX: math.lm2:8992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8992)

  Источник: [vec2.h:706](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-706) · [Адаптер LMX: math.lm2:8992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8992) · [vec2.h:701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-701) · [Адаптер LMX: math.lm2:8992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8992)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d3d3f18eb7d7962).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25889)

  **Форма вызова [`glms_vec2_max`](../../docs/core_catalog/bindings/math.lm2#L25889):**

  ```lm2
  math\linear\cglm\glms_vec2_max(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884)

  Источник: [vec2-ext.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-126) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884) · [vec2-ext.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_02f65dd15da76318).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25621)

  **Форма вызова [`glms_vec2_maxadd`](../../docs/core_catalog/bindings/math.lm2#L25621):**

  ```lm2
  math\linear\cglm\glms_vec2_maxadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-421) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:421](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-421) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:415](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-415) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96c19d69469293d3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25629)

  **Форма вызова [`glms_vec2_maxsub`](../../docs/core_catalog/bindings/math.lm2#L25629):**

  ```lm2
  math\linear\cglm\glms_vec2_maxsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-517) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:517](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-517) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-511) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c00c4a50addf0df).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25718)

  **Форма вызова [`glms_vec2_maxv`](../../docs/core_catalog/bindings/math.lm2#L25718):**

  ```lm2
  math\linear\cglm\glms_vec2_maxv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-629) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  Источник: [vec2.h:629](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-629) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694) · [vec2.h:623](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-623) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd2e188c3e1da98d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25895)

  минимальное значение вектора

  **Форма вызова [`glms_vec2_min`](../../docs/core_catalog/bindings/math.lm2#L25895):**

  ```lm2
  math\linear\cglm\glms_vec2_min(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884)

  Источник: [vec2-ext.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884) · [vec2-ext.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1867a13ee3c830ec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L25637)

  **Форма вызова [`glms_vec2_minadd`](../../docs/core_catalog/bindings/math.lm2#L25637):**

  ```lm2
  math\linear\cglm\glms_vec2_minadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-437) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:437](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-437) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:431](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-431) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c09e6bb505ad1b81).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L25645)

  **Форма вызова [`glms_vec2_minsub`](../../docs/core_catalog/bindings/math.lm2#L25645):**

  ```lm2
  math\linear\cglm\glms_vec2_minsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-533) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:533](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-533) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:527](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-527) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_379835b20a6816f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25724)

  **Форма вызова [`glms_vec2_minv`](../../docs/core_catalog/bindings/math.lm2#L25724):**

  ```lm2
  math\linear\cglm\glms_vec2_minv(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-644) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  Источник: [vec2.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-644) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694) · [vec2.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-638) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c04734d61a2e5ab).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20476)

  **Форма вызова [`glms_vec2_mods`](../../docs/core_catalog/bindings/math.lm2#L20476):**

  ```lm2
  math\linear\cglm\glms_vec2_mods(input_v input_s)
  ```

  **Реализация в заголовке:** [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-244) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468)

  Источник: [vec2-ext.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-244) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468) · [vec2-ext.h:239](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-239) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d6085eb278378135).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25730)

  **Форма вызова [`glms_vec2_mul`](../../docs/core_catalog/bindings/math.lm2#L25730):**

  ```lm2
  math\linear\cglm\glms_vec2_mul(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  Источник: [vec2.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-280) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694) · [vec2.h:274](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-274) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9b2e5e684a940b83).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L25653)

  **Форма вызова [`glms_vec2_muladd`](../../docs/core_catalog/bindings/math.lm2#L25653):**

  ```lm2
  math\linear\cglm\glms_vec2_muladd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-389) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:389](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-389) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-383) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2a9e871aa1eb0468).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20523)

  **Форма вызова [`glms_vec2_muladds`](../../docs/core_catalog/bindings/math.lm2#L20523):**

  ```lm2
  math\linear\cglm\glms_vec2_muladds(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-405) · [Адаптер LMX: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20512)

  Источник: [vec2.h:405](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-405) · [Адаптер LMX: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20512) · [vec2.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-399) · [Адаптер LMX: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2cf06b9cdde0a3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25661)

  **Форма вызова [`glms_vec2_mulsub`](../../docs/core_catalog/bindings/math.lm2#L25661):**

  ```lm2
  math\linear\cglm\glms_vec2_mulsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-485) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:485](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-485) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-479) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ebe9c94a3203416).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20532)

  **Форма вызова [`glms_vec2_mulsubs`](../../docs/core_catalog/bindings/math.lm2#L20532):**

  ```lm2
  math\linear\cglm\glms_vec2_mulsubs(input_a input_s input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-501) · [Адаптер LMX: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20512)

  Источник: [vec2.h:501](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-501) · [Адаптер LMX: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20512) · [vec2.h:495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-495) · [Адаптер LMX: math.lm2:20512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb2718ce7d4af2bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25839)

  **Форма вызова [`glms_vec2_negate`](../../docs/core_catalog/bindings/math.lm2#L25839):**

  ```lm2
  math\linear\cglm\glms_vec2_negate(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  Источник: [vec2.h:546](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-546) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818) · [vec2.h:541](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-541) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7579391013c6b047).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25900)

  **Форма вызова [`glms_vec2_norm`](../../docs/core_catalog/bindings/math.lm2#L25900):**

  ```lm2
  math\linear\cglm\glms_vec2_norm(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-207) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884)

  Источник: [vec2.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-207) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884) · [vec2.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_43d031813649a84e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25906)

  **Форма вызова [`glms_vec2_norm2`](../../docs/core_catalog/bindings/math.lm2#L25906):**

  ```lm2
  math\linear\cglm\glms_vec2_norm2(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884)

  Источник: [vec2.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884) · [vec2.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-188) · [Адаптер LMX: math.lm2:25884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25884)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5ddda5006cd3f2be).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25844)

  **Форма вызова [`glms_vec2_normalize`](../../docs/core_catalog/bindings/math.lm2#L25844):**

  ```lm2
  math\linear\cglm\glms_vec2_normalize(input_v)
  ```

  **Реализация в заголовке:** [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-559) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  Источник: [vec2.h:559](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-559) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818) · [vec2.h:554](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-554) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d0738e2cd1deaeed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24492)

  **Форма вызова [`glms_vec2_one`](../../docs/core_catalog/bindings/math.lm2#L24492):**

  ```lm2
  math\linear\cglm\glms_vec2_one()
  ```

  **Реализация в заголовке:** [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:24487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24487)

  Источник: [vec2.h:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-145) · [Адаптер LMX: math.lm2:24487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0b0143f4f2bbd4b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L20392)

  **Форма вызова [`glms_vec2_pack`](../../docs/core_catalog/bindings/math.lm2#L20392):**

  ```lm2
  math\linear\cglm\glms_vec2_pack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20381)

  Источник: [vec2.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20381) · [vec2.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:20381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20381)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af6f4bf1c2fa4fd7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L20376)

  **Форма вызова [`glms_vec2_print`](../../docs/core_catalog/bindings/math.lm2#L20376):**

  ```lm2
  math\linear\cglm\glms_vec2_print(input_vec input_ostream)
  ```

  **Реализация в заголовке:** [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:20370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20370)

  Источник: [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:20370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20370) · [io.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:20370](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20370)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bce2e49332aeb36b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25934)

  **Форма вызова [`glms_vec2_reflect`](../../docs/core_catalog/bindings/math.lm2#L25934):**

  ```lm2
  math\linear\cglm\glms_vec2_reflect(input_v input_n)
  ```

  **Реализация в заголовке:** [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-721) · [Адаптер LMX: math.lm2:25928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25928)

  Источник: [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-721) · [Адаптер LMX: math.lm2:25928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25928) · [vec2.h:721](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-721) · [Адаптер LMX: math.lm2:25928](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25928)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_150ee855018e3350).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20580)

  **Форма вызова [`glms_vec2_refract`](../../docs/core_catalog/bindings/math.lm2#L20580):**

  ```lm2
  math\linear\cglm\glms_vec2_refract(input_v input_n input_eta input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-743) · [Адаптер LMX: math.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20566)

  Источник: [vec2.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-743) · [Адаптер LMX: math.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20566) · [vec2.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-737) · [Адаптер LMX: math.lm2:20566](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20566)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6bc7bfbeff5edf80).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20444)

  **Форма вызова [`glms_vec2_rotate`](../../docs/core_catalog/bindings/math.lm2#L20444):**

  ```lm2
  math\linear\cglm\glms_vec2_rotate(input_v input_angle)
  ```

  **Реализация в заголовке:** [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20436)

  Источник: [vec2.h:573](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-573) · [Адаптер LMX: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20436) · [vec2.h:568](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-568) · [Адаптер LMX: math.lm2:20436](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20436)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_52b82817fa5f76cc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20483)

  **Форма вызова [`glms_vec2_scale`](../../docs/core_catalog/bindings/math.lm2#L20483):**

  ```lm2
  math\linear\cglm\glms_vec2_scale(input_v input_s)
  ```

  **Реализация в заголовке:** [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468)

  Источник: [vec2.h:295](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-295) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468) · [vec2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-290) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bc9ecc484b4667f8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20491)

  **Форма вызова [`glms_vec2_scale_as`](../../docs/core_catalog/bindings/math.lm2#L20491):**

  ```lm2
  math\linear\cglm\glms_vec2_scale_as(input_v input_s)
  ```

  **Реализация в заголовке:** [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468)

  Источник: [vec2.h:310](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-310) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468) · [vec2.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:20468](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20468)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c824c0b0a84a2f1e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25849)

  **Форма вызова [`glms_vec2_sign`](../../docs/core_catalog/bindings/math.lm2#L25849):**

  ```lm2
  math\linear\cglm\glms_vec2_sign(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  Источник: [vec2-ext.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-187) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818) · [vec2-ext.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-182) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aa3cd0b583f7371).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25854)

  **Форма вызова [`glms_vec2_sqrt`](../../docs/core_catalog/bindings/math.lm2#L25854):**

  ```lm2
  math\linear\cglm\glms_vec2_sqrt(input_v)
  ```

  **Реализация в заголовке:** [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-290) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  Источник: [vec2-ext.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-290) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818) · [vec2-ext.h:285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-285) · [Адаптер LMX: math.lm2:25818](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25818)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c307186d531311fc).

  **По теме:** [DevDocs: sqrt (связанная операция C)](https://devdocs.io/c/numeric/math/sqrt) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25803)

  **Форма вызова [`glms_vec2_step`](../../docs/core_catalog/bindings/math.lm2#L25803):**

  ```lm2
  math\linear\cglm\glms_vec2_step(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-692) · [Адаптер LMX: math.lm2:25796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25796)

  Источник: [vec2.h:692](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-692) · [Адаптер LMX: math.lm2:25796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25796) · [vec2.h:686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-686) · [Адаптер LMX: math.lm2:25796](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25796)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12317491c1846fe6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20432)

  **Форма вызова [`glms_vec2_stepr`](../../docs/core_catalog/bindings/math.lm2#L20432):**

  ```lm2
  math\linear\cglm\glms_vec2_stepr(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:20423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20423)

  Источник: [vec2-ext.h:276](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-276) · [Адаптер LMX: math.lm2:20423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20423) · [vec2-ext.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-270) · [Адаптер LMX: math.lm2:20423](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20423)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a73e2f9c73a89bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14544)

  **Форма вызова [`glms_vec2_steps`](../../docs/core_catalog/bindings/math.lm2#L14544):**

  ```lm2
  math\linear\cglm\glms_vec2_steps(input_edge input_x)
  ```

  **Реализация в заголовке:** [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:14535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14535)

  Источник: [vec2-ext.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-260) · [Адаптер LMX: math.lm2:14535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14535) · [vec2-ext.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2-ext.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:14535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14535)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81c0d7cb70619b4f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25736)

  **Форма вызова [`glms_vec2_sub`](../../docs/core_catalog/bindings/math.lm2#L25736):**

  ```lm2
  math\linear\cglm\glms_vec2_sub(input_a input_b)
  ```

  **Реализация в заголовке:** [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-250) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  Источник: [vec2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-250) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694) · [vec2.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-244) · [Адаптер LMX: math.lm2:25694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25694)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_319fbc87d2f7c946).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25669)

  **Форма вызова [`glms_vec2_subadd`](../../docs/core_catalog/bindings/math.lm2#L25669):**

  ```lm2
  math\linear\cglm\glms_vec2_subadd(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-373) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-373) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-367) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_19a4351380e847c0).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20419)

  **Форма вызова [`glms_vec2_subs`](../../docs/core_catalog/bindings/math.lm2#L20419):**

  ```lm2
  math\linear\cglm\glms_vec2_subs(input_a input_s)
  ```

  **Реализация в заголовке:** [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397)

  Источник: [vec2.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-265) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397) · [vec2.h:259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-259) · [Адаптер LMX: math.lm2:20397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2b5851bf44a68274).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25677)

  **Форма вызова [`glms_vec2_subsub`](../../docs/core_catalog/bindings/math.lm2#L25677):**

  ```lm2
  math\linear\cglm\glms_vec2_subsub(input_a input_b input_dest)
  ```

  **Реализация в заголовке:** [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-453) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  Источник: [vec2.h:453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-453) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575) · [vec2.h:447](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-447) · [Адаптер LMX: math.lm2:25575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b845c40ba807418d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L19995)

  **Форма вызова [`glms_vec2_unpack`](../../docs/core_catalog/bindings/math.lm2#L19995):**

  ```lm2
  math\linear\cglm\glms_vec2_unpack(input_dst input_src input_len)
  ```

  **Реализация в заголовке:** [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19984)

  Источник: [vec2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19984) · [vec2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-111) · [Адаптер LMX: math.lm2:19984](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19984)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25b0be152f3f7409).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24497)

  **Форма вызова [`glms_vec2_zero`](../../docs/core_catalog/bindings/math.lm2#L24497):**

  ```lm2
  math\linear\cglm\glms_vec2_zero()
  ```

  **Реализация в заголовке:** [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:24487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24487)

  Источник: [vec2.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fvec2.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:24487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24487)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16ea3c649ce85359).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Вектор (геометрия)](https://ru.wikipedia.org/wiki/%D0%92%D0%B5%D0%BA%D1%82%D0%BE%D1%80_%28%D0%B3%D0%B5%D0%BE%D0%BC%D0%B5%D1%82%D1%80%D0%B8%D1%8F%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
