# Перенос, поворот и масштаб

Перенос, поворот и масштаб — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Перенос, поворот и масштаб строят или изменяют матрицу преобразования. Операции с суффиксом `_to` записывают результат в отдельное назначение. При составлении преобразований порядок умножения определяет конечное положение точки.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-transforms"></a>
## Перенос, поворот и масштаб

Аффинные преобразования и разложение преобразования на перенос, поворот и масштаб.


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Исходная матрица преобразования 4 × 4. |
| `t`, `r`, `s` | Выходные компоненты разложения: перенос, поворот и масштаб; `s` содержит три коэффициента масштаба. |

- [`math.linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L18043)

  разложить аффинное преобразование, TODO: извлечь коэффициенты сдвига. DON'T передает проецируемую матрицу здесь

  **Форма вызова [`glm_decompose`](../../docs/core_catalog/bindings/math.lm2#L18043):**

  ```lm2
  math.linear\cglm\decompose(input_m input_t input_r input_s)
  ```

  **Реализация в заголовке:** [affine.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-230) · [LMX adapter: math.lm2:18032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18032)

  Источник: [affine.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-219) · [LMX adapter: math.lm2:18032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18032) · [affine.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-230) · [LMX adapter: math.lm2:18032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18032)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee4e3350297a7afc).

  <a id="reading-method-capi_ee4e3350297a7afc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L17688)

  разложить матрицу вращения (mat4) и масштабный вектор [Sx, Sy, Sz] DON'T передать здесь проецируемую матрицу

  **Форма вызова [`glm_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L17688):**

  ```lm2
  math.linear\cglm\decompose_rs(input_m input_r input_s)
  ```

  **Реализация в заголовке:** [affine.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-190) · [LMX adapter: math.lm2:17680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17680)

  Источник: [affine.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-180) · [LMX adapter: math.lm2:17680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17680) · [affine.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-190) · [LMX adapter: math.lm2:17680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17680)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0750098ddcf7d710).

  <a id="reading-method-capi_0750098ddcf7d710"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L17763)

  разложить масштабный вектор

  **Форма вызова [`glm_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L17763):**

  ```lm2
  math.linear\cglm\decompose_scalev(input_m input_s)
  ```

  **Реализация в заголовке:** [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-158) · [LMX adapter: math.lm2:17756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17756)

  Источник: [affine.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-150) · [LMX adapter: math.lm2:17756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17756) · [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-158) · [LMX adapter: math.lm2:17756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17756)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_765c65b6bb15f26e).

  <a id="reading-method-capi_765c65b6bb15f26e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L18051)

  **Форма вызова [`glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L18051):**

  ```lm2
  math.linear\cglm\glmc_decompose(input_m input_t input_r input_s)
  ```

  **Реализация C:** [affine.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-205)

  Источник: [affine.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-102) · [LMX adapter: math.lm2:18032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18032) · [affine.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3236caa3369e151c).

  <a id="reading-method-capi_3236caa3369e151c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L17695)

  **Форма вызова [`glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L17695):**

  ```lm2
  math.linear\cglm\glmc_decompose_rs(input_m input_r input_s)
  ```

  **Реализация C:** [affine.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-133)

  Источник: [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-98) · [LMX adapter: math.lm2:17680](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17680) · [affine.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_98925863688f663d).

  <a id="reading-method-capi_98925863688f663d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L17769)

  **Форма вызова [`glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L17769):**

  ```lm2
  math.linear\cglm\glmc_decompose_scalev(input_m input_s)
  ```

  **Реализация C:** [affine.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-121)

  Источник: [affine.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-90) · [LMX adapter: math.lm2:17756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17756) · [affine.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf7337b30664a723).

  <a id="reading-method-capi_cf7337b30664a723"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L19033)

  разложить аффинное преобразование, TODO: извлечь коэффициенты сдвига. DON'T передает проецируемую матрицу здесь

  **Форма вызова [`glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L19033):**

  ```lm2
  math.linear\cglm\glms_decompose(input_m input_t input_r input_s)
  ```

  **Реализация в заголовке:** [affine.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-194) · [LMX adapter: math.lm2:19022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19022)

  Источник: [affine.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-183) · [LMX adapter: math.lm2:19022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19022) · [affine.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-194) · [LMX adapter: math.lm2:19022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3966b093b128b866).

  <a id="reading-method-capi_3966b093b128b866"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18869)

  разложить матрицу вращения (mat4) и масштабный вектор [Sx, Sy, Sz] DON'T передать здесь проецируемую матрицу

  **Форма вызова [`glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18869):**

  ```lm2
  math.linear\cglm\glms_decompose_rs(input_m input_r input_s)
  ```

  **Реализация в заголовке:** [affine.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-179) · [LMX adapter: math.lm2:18860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18860)

  Источник: [affine.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-169) · [LMX adapter: math.lm2:18860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18860) · [affine.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-179) · [LMX adapter: math.lm2:18860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18860)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c354b7e8d10cf671).

  <a id="reading-method-capi_c354b7e8d10cf671"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L12586)

  разложить масштабный вектор

  **Результат:** масштабный вектор (Sx, Sy, Sz)

  **Форма вызова [`glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L12586):**

  ```lm2
  math.linear\cglm\glms_decompose_scalev(input_m)
  ```

  <a id="worked-capi_b88a7bfc8221aa22"></a>
  **Пример на LMX · `glms_decompose_scalev`**

  Соберём входные данные для `glms_decompose_scalev` в одном описании метода.

  ```lm2
  ReadGlmsDecomposeScalev:
      m :math.linear\cglm\mat4s
      return: math.linear\cglm\vec3s
      run:
          return: math.linear\cglm\glms_decompose_scalev(m)
  ```

  При вызове `run` получим значение типа `vec3s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [affine.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-149) · [LMX adapter: math.lm2:12579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12579)

  Источник: [affine.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-141) · [LMX adapter: math.lm2:12579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12579) · [affine.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-149) · [LMX adapter: math.lm2:12579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12579)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b88a7bfc8221aa22).

  <a id="reading-method-capi_b88a7bfc8221aa22"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (для `rotate2d` — 3 × 3). В формах без отдельного назначения поворот меняет её на месте. |
| `angle`, `rad`, `angles` | Угол или три угла Euler в радианах. |
| `axis`, `pivot` | Трёхкомпонентная ось и центр поворота. |
| `ord` | Порядок осей Euler для операции с явным выбором порядка. |
| `dest` | Место для результирующей матрицы; `glms_*` возвращает её значением. |

- [`math.linear\euler`](../../docs/core_catalog/bindings/math.lm2#L20761)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler`](../../docs/core_catalog/bindings/math.lm2#L20761):**

  ```lm2
  math.linear\cglm\euler(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-176) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  Источник: [euler.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-168) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-176) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b5a142f8a83dc26).

  <a id="reading-method-capi_5b5a142f8a83dc26"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17746)

  извлечь углы Эйлера (в радианах), используя порядок xyz

  **Форма вызова [`glm_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17746):**

  ```lm2
  math.linear\cglm\euler_angles(input_m input_dest)
  ```

  **Реализация в заголовке:** [euler.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-100) · [LMX adapter: math.lm2:17739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17739)

  Источник: [euler.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-92) · [LMX adapter: math.lm2:17739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17739) · [euler.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-100) · [LMX adapter: math.lm2:17739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17739)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e2bac74ff3f0483).

  <a id="reading-method-capi_6e2bac74ff3f0483"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L20705)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L20705):**

  ```lm2
  math.linear\cglm\euler_by_order(input_angles input_ord input_dest)
  ```

  **Реализация в заголовке:** [euler.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-382) · [LMX adapter: math.lm2:20696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20696)

  Источник: [euler.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-373) · [LMX adapter: math.lm2:20696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20696) · [euler.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-382) · [LMX adapter: math.lm2:20696](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20696)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25b0fb5a8eeaa8f2).

  <a id="reading-method-capi_25b0fb5a8eeaa8f2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L9872)

  type: перечисление glm_euler_seq

  **Форма вызова [`glm_euler_order`](../../docs/core_catalog/bindings/math.lm2#L9872):**

  ```lm2
  math.linear\cglm\euler_order(input_ord)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function:
  CGLM_INLINE glm_euler_seq glm_euler_order(int newOrder[3]);
  CGLM_INLINE void glm_euler_angles(mat4 m, vec3 dest); CGLM_INLINE void glm_euler(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_xyz(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_zyx(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_zxy(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_xzy(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_yzx(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_yxz(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_by_order(vec3 углы, glm_euler_seq ord, mat4 dest); CGLM_INLINE void glm_euler_xyz_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_xzy_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_yxz_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_yzx_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_zxy_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_zyx_quat(vec3 углы, версия);

  </details>

  **Реализация в заголовке:** [euler.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-88) · [LMX adapter: math.lm2:9866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9866)

  Источник: [euler.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-16) · [LMX adapter: math.lm2:9866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9866) · [euler.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-88) · [LMX adapter: math.lm2:9866](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9866)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2367eaea45e994ce).

  <a id="reading-method-capi_2367eaea45e994ce"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L20768)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L20768):**

  ```lm2
  math.linear\cglm\euler_xyz(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-138) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  Источник: [euler.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-130) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-138) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd73a15c2f8d075c).

  <a id="reading-method-capi_cd73a15c2f8d075c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L20775)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L20775):**

  ```lm2
  math.linear\cglm\euler_xzy(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-188) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  Источник: [euler.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-180) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-188) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3151f28edabae23f).

  <a id="reading-method-capi_3151f28edabae23f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L20782)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L20782):**

  ```lm2
  math.linear\cglm\euler_yxz(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-227) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  Источник: [euler.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-219) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-227) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d61e19178f28b2ac).

  <a id="reading-method-capi_d61e19178f28b2ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L20789)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L20789):**

  ```lm2
  math.linear\cglm\euler_yzx(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-266) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  Источник: [euler.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-258) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-266) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f12ffc562ae2e325).

  <a id="reading-method-capi_f12ffc562ae2e325"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L20796)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L20796):**

  ```lm2
  math.linear\cglm\euler_zxy(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-305) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  Источник: [euler.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-297) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-305) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_134aadb293e1d4c4).

  <a id="reading-method-capi_134aadb293e1d4c4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L20803)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L20803):**

  ```lm2
  math.linear\cglm\euler_zyx(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-343) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  Источник: [euler.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-335) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-343) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3d5f2c6009e708c3).

  <a id="reading-method-capi_3d5f2c6009e708c3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L17488)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол ORIGIN (0,0,0)

  **Форма вызова [`glm_rotate`](../../docs/core_catalog/bindings/math.lm2#L17488):**

  ```lm2
  math.linear\cglm\rotate(input_m input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **❗️важно ❗️**

  Если вам нужно повернуть object вокруг себя, например. центре object или в какой-то точке [object], то `glm_rotate_at()` будет лучшим выбором для этого.

  Даже если преобразование модели object является идентичным, вращение может не происходить вокруг центра object, если object не располагается идеально в ORIGIN.

  Использование `glm_rotate_at()` с центром ограничивающей формы ( AABB, Sphere ... ) было бы простым вариантом вращения вокруг object, если object не находится в начале координат.

  Еще один вариант вращения вокруг себя в любой точке — `glm_spin()`, который идеально подходит, если требуется только вращение вокруг положения модели, например. не конкретная точка модели, например центр геометрии или центр масс, опять же, если геометрия не идеально центрирована в начале координат при тождественном преобразовании, вращение может не происходить вокруг геометрии.

  </details>

  **Реализация в заголовке:** [affine-pre.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-236) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  Источник: [affine-pre.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-209) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine-pre.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-236) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_674e797456f0faf7).

  <a id="reading-method-capi_674e797456f0faf7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L15752)

  повернуть существующую матрицу 2D-преобразования вокруг оси Z на угол и сохранить результат в той же матрице

  **Форма вызова [`glm_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L15752):**

  ```lm2
  math.linear\cglm\rotate2d(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine2d.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-218) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733)

  Источник: [affine2d.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-209) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733) · [affine2d.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-218) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f9961a304b5c67f7).

  <a id="reading-method-capi_f9961a304b5c67f7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L15759)

  создает матрицу вращения NEW на угол вокруг оси Z

  **Форма вызова [`glm_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L15759):**

  ```lm2
  math.linear\cglm\rotate2d_make(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine2d.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-190) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733)

  Источник: [affine2d.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-182) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733) · [affine2d.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-190) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3010c38543d4eac7).

  <a id="reading-method-capi_3010c38543d4eac7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L15876)

  повернуть существующую матрицу 2D-преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L15876):**

  ```lm2
  math.linear\cglm\rotate2d_to(input_m input_angle input_dest)
  ```

  **Реализация в заголовке:** [affine2d.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-246) · [LMX adapter: math.lm2:15860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15860)

  Источник: [affine2d.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-236) · [LMX adapter: math.lm2:15860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15860) · [affine2d.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-246) · [LMX adapter: math.lm2:15860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15860)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca370cce394b41f2).

  <a id="reading-method-capi_ca370cce394b41f2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L17879)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Форма вызова [`glm_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L17879):**

  ```lm2
  math.linear\cglm\rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-253) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844)

  Источник: [affine-pre.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-242) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844) · [affine-pre.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-253) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_260c78ee7f12c095).

  <a id="reading-method-capi_260c78ee7f12c095"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L17888)

  создает матрицу вращения NEW по углу и оси в заданной точке

  **Форма вызова [`glm_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L17888):**

  ```lm2
  math.linear\cglm\rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это создает матрицу вращения, предполагается, что у вас нет матрицы

  это должно работать быстрее, чем glm_rotate_at, поскольку уменьшает один glm_translate.

  </details>

  **Реализация в заголовке:** [affine-pre.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-278) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844)

  Источник: [affine-pre.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-263) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844) · [affine-pre.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-278) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_994e77361ae3db02).

  <a id="reading-method-capi_994e77361ae3db02"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L17496)

  создает матрицу вращения NEW по углу и оси

  **Форма вызова [`glm_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L17496):**

  ```lm2
  math.linear\cglm\rotate_make(input_m input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ось будет нормализована, поэтому вам не нужно ее нормализовать

  </details>

  **Реализация в заголовке:** [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-128) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  Источник: [affine.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-117) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-128) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1ec7a8aa41339ef).

  <a id="reading-method-capi_b1ec7a8aa41339ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L16858)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L16858):**

  ```lm2
  math.linear\cglm\rotate_x(input_m input_angle input_dest)
  ```

  **Реализация в заголовке:** [affine-pre.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-144) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  Источник: [affine-pre.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-134) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine-pre.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-144) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e8c1251aace1671).

  <a id="reading-method-capi_8e8c1251aace1671"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L16866)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L16866):**

  ```lm2
  math.linear\cglm\rotate_y(input_m input_angle input_dest)
  ```

  **Реализация в заголовке:** [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-169) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  Источник: [affine-pre.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-159) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-169) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45dfe06757905527).

  <a id="reading-method-capi_45dfe06757905527"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L16874)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L16874):**

  ```lm2
  math.linear\cglm\rotate_z(input_m input_angle input_dest)
  ```

  **Реализация в заголовке:** [affine-pre.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-194) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  Источник: [affine-pre.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-184) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine-pre.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-194) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b7f12150a81bf3d).

  <a id="reading-method-capi_4b7f12150a81bf3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L17504)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Форма вызова [`glm_rotated`](../../docs/core_catalog/bindings/math.lm2#L17504):**

  ```lm2
  math.linear\cglm\rotated(input_m input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-201) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  Источник: [affine-post.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-190) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine-post.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-201) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_848fc83c8915ade9).

  <a id="reading-method-capi_848fc83c8915ade9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L15766)

  повернуть существующую матрицу преобразования на угол

  **Форма вызова [`glm_rotated2d`](../../docs/core_catalog/bindings/math.lm2#L15766):**

  ```lm2
  math.linear\cglm\rotated2d(input_m input_angle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-76) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733)

  Источник: [affine2d-post.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-66) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733) · [affine2d-post.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-76) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_604e23129874b13a).

  <a id="reading-method-capi_604e23129874b13a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L17897)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Форма вызова [`glm_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L17897):**

  ```lm2
  math.linear\cglm\rotated_at(input_m input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-220) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844)

  Источник: [affine-post.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-207) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844) · [affine-post.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-220) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8cd8e0db8076921).

  <a id="reading-method-capi_c8cd8e0db8076921"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L16882)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L16882):**

  ```lm2
  math.linear\cglm\rotated_x(input_m input_angle input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-121) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  Источник: [affine-post.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-109) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-121) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ced4a3765ba1660c).

  <a id="reading-method-capi_ced4a3765ba1660c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L16890)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L16890):**

  ```lm2
  math.linear\cglm\rotated_y(input_m input_angle input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-148) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  Источник: [affine-post.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-136) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine-post.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-148) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c082ad52be71356).

  <a id="reading-method-capi_4c082ad52be71356"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L16898)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L16898):**

  ```lm2
  math.linear\cglm\rotated_z(input_m input_angle input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-175) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  Источник: [affine-post.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-163) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine-post.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-175) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7c3f3854b4b6eec).

  <a id="reading-method-capi_e7c3f3854b4b6eec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\spin`](../../docs/core_catalog/bindings/math.lm2#L17512)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Форма вызова [`glm_spin`](../../docs/core_catalog/bindings/math.lm2#L17512):**

  ```lm2
  math.linear\cglm\spin(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-298) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  Источник: [affine-pre.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-288) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine-pre.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-298) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f188d36ef0d6a7e4).

  <a id="reading-method-capi_f188d36ef0d6a7e4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L17520)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Форма вызова [`glm_spinned`](../../docs/core_catalog/bindings/math.lm2#L17520):**

  ```lm2
  math.linear\cglm\spinned(input_m input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-241) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  Источник: [affine-post.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-230) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine-post.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-241) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79f97dce923f2325).

  <a id="reading-method-capi_79f97dce923f2325"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L20809)

  **Форма вызова [`glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L20809):**

  ```lm2
  math.linear\cglm\glmc_euler(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-19)

  Источник: [euler.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-22) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24490ebfaa3b79b8).

  <a id="reading-method-capi_24490ebfaa3b79b8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17752)

  **Форма вызова [`glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L17752):**

  ```lm2
  math.linear\cglm\glmc_euler_angles(input_m input_dest)
  ```

  **Реализация C:** [euler.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-13)

  Источник: [euler.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-18) · [LMX adapter: math.lm2:17739](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17739) · [euler.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7bb82a22e4078e6d).

  <a id="reading-method-capi_7bb82a22e4078e6d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L20692)

  **Форма вызова [`glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L20692):**

  ```lm2
  math.linear\cglm\glmc_euler_by_order(input_angles input_axis input_dest)
  ```

  **Реализация C:** [euler.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-61)

  Источник: [euler.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-50) · [LMX adapter: math.lm2:20684](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20684) · [euler.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13687b33e6dd1e01).

  <a id="reading-method-capi_13687b33e6dd1e01"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L20815)

  **Форма вызова [`glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L20815):**

  ```lm2
  math.linear\cglm\glmc_euler_xyz(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-25)

  Источник: [euler.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-26) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b94690fd3109323).

  <a id="reading-method-capi_3b94690fd3109323"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L20821)

  **Форма вызова [`glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L20821):**

  ```lm2
  math.linear\cglm\glmc_euler_xzy(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-43)

  Источник: [euler.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-38) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cf29b3cc93f5966).

  <a id="reading-method-capi_7cf29b3cc93f5966"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L20827)

  **Форма вызова [`glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L20827):**

  ```lm2
  math.linear\cglm\glmc_euler_yxz(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-55)

  Источник: [euler.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-46) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_089e817ecfbdadfd).

  <a id="reading-method-capi_089e817ecfbdadfd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L20833)

  **Форма вызова [`glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L20833):**

  ```lm2
  math.linear\cglm\glmc_euler_yzx(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-49)

  Источник: [euler.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-42) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e5c23f59835ffd5).

  <a id="reading-method-capi_7e5c23f59835ffd5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L20839)

  **Форма вызова [`glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L20839):**

  ```lm2
  math.linear\cglm\glmc_euler_zxy(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-37)

  Источник: [euler.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-34) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c9743ec23174a74f).

  <a id="reading-method-capi_c9743ec23174a74f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L20845)

  **Форма вызова [`glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L20845):**

  ```lm2
  math.linear\cglm\glmc_euler_zyx(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-31)

  Источник: [euler.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-30) · [LMX adapter: math.lm2:20754](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20754) · [euler.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_687f287b1d6a5af8).

  <a id="reading-method-capi_687f287b1d6a5af8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L17452)

  **Форма вызова [`glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L17452):**

  ```lm2
  math.linear\cglm\glmc_rotate(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-97)

  Источник: [affine.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-74) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_504c959727116bc2).

  <a id="reading-method-capi_504c959727116bc2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L15739)

  **Форма вызова [`glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L15739):**

  ```lm2
  math.linear\cglm\glmc_rotate2d(input_m input_angle)
  ```

  **Реализация C:** [affine2d.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-73)

  Источник: [affine2d.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-58) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733) · [affine2d.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7fde0eb18d3f0bd).

  <a id="reading-method-capi_b7fde0eb18d3f0bd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L15745)

  **Форма вызова [`glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L15745):**

  ```lm2
  math.linear\cglm\glmc_rotate2d_make(input_m input_angle)
  ```

  **Реализация C:** [affine2d.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-67)

  Источник: [affine2d.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-54) · [LMX adapter: math.lm2:15733](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15733) · [affine2d.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c8bcac42bcc748a).

  <a id="reading-method-capi_9c8bcac42bcc748a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L15868)

  **Форма вызова [`glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L15868):**

  ```lm2
  math.linear\cglm\glmc_rotate2d_to(input_m input_angle input_dest)
  ```

  **Реализация C:** [affine2d.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-79)

  Источник: [affine2d.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-62) · [LMX adapter: math.lm2:15860](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15860) · [affine2d.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d229b74c5f2ac8a3).

  <a id="reading-method-capi_d229b74c5f2ac8a3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L17854)

  **Форма вызова [`glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L17854):**

  ```lm2
  math.linear\cglm\glmc_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация C:** [affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-103)

  Источник: [affine.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-78) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844) · [affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_808010da50ff98e3).

  <a id="reading-method-capi_808010da50ff98e3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L17862)

  **Форма вызова [`glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L17862):**

  ```lm2
  math.linear\cglm\glmc_rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  **Реализация C:** [affine.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-109)

  Источник: [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-82) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844) · [affine.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e9a2e88d2151de5).

  <a id="reading-method-capi_6e9a2e88d2151de5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L17459)

  **Форма вызова [`glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L17459):**

  ```lm2
  math.linear\cglm\glmc_rotate_make(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-91)

  Источник: [affine.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-70) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1963a26a41ea9ba4).

  <a id="reading-method-capi_1963a26a41ea9ba4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L16910)

  **Форма вызова [`glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L16910):**

  ```lm2
  math.linear\cglm\glmc_rotate_x(input_m input_rad input_dest)
  ```

  **Реализация C:** [affine.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-73)

  Источник: [affine.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-58) · [LMX adapter: math.lm2:16902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16902) · [affine.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3e1eb07abd48f16).

  <a id="reading-method-capi_f3e1eb07abd48f16"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L16917)

  **Форма вызова [`glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L16917):**

  ```lm2
  math.linear\cglm\glmc_rotate_y(input_m input_rad input_dest)
  ```

  **Реализация C:** [affine.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-79)

  Источник: [affine.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-62) · [LMX adapter: math.lm2:16902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16902) · [affine.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c57e5bc4feafa26).

  <a id="reading-method-capi_0c57e5bc4feafa26"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L16924)

  **Форма вызова [`glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L16924):**

  ```lm2
  math.linear\cglm\glmc_rotate_z(input_m input_rad input_dest)
  ```

  **Реализация C:** [affine.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-85)

  Источник: [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-66) · [LMX adapter: math.lm2:16902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16902) · [affine.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_448f311b0c170f38).

  <a id="reading-method-capi_448f311b0c170f38"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L17466)

  **Форма вызова [`glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L17466):**

  ```lm2
  math.linear\cglm\glmc_rotated(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-187)

  Источник: [affine.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-140) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d7ee7b4be4a50c5).

  <a id="reading-method-capi_2d7ee7b4be4a50c5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L17870)

  **Форма вызова [`glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L17870):**

  ```lm2
  math.linear\cglm\glmc_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация C:** [affine.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-193)

  Источник: [affine.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-144) · [LMX adapter: math.lm2:17844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17844) · [affine.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7bc5e0d695c0cb).

  <a id="reading-method-capi_2c7bc5e0d695c0cb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L16836)

  **Форма вызова [`glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L16836):**

  ```lm2
  math.linear\cglm\glmc_rotated_x(input_m input_angle input_dest)
  ```

  **Реализация C:** [affine.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-169)

  Источник: [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-128) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7f55c5a33a8f718).

  <a id="reading-method-capi_e7f55c5a33a8f718"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L16843)

  **Форма вызова [`glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L16843):**

  ```lm2
  math.linear\cglm\glmc_rotated_y(input_m input_angle input_dest)
  ```

  **Реализация C:** [affine.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-175)

  Источник: [affine.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-132) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1131a1cd357db59a).

  <a id="reading-method-capi_1131a1cd357db59a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L16850)

  **Форма вызова [`glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L16850):**

  ```lm2
  math.linear\cglm\glmc_rotated_z(input_m input_angle input_dest)
  ```

  **Реализация C:** [affine.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-181)

  Источник: [affine.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-136) · [LMX adapter: math.lm2:16828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16828) · [affine.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_faa3770f45edd9cc).

  <a id="reading-method-capi_faa3770f45edd9cc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L17473)

  **Форма вызова [`glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L17473):**

  ```lm2
  math.linear\cglm\glmc_spin(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-115)

  Источник: [affine.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-86) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53088fc0066ffbd7).

  <a id="reading-method-capi_53088fc0066ffbd7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L17480)

  **Форма вызова [`glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L17480):**

  ```lm2
  math.linear\cglm\glmc_spinned(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-199)

  Источник: [affine.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-148) · [LMX adapter: math.lm2:17444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17444) · [affine.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00ba0b6d639fe725).

  <a id="reading-method-capi_00ba0b6d639fe725"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L12593)

  извлечь углы Эйлера (в радианах), используя порядок xyz

  **Результат:** вектор углов [x, y, z]

  **Форма вызова [`glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L12593):**

  ```lm2
  math.linear\cglm\glms_euler_angles(input_m)
  ```

  **Реализация в заголовке:** [euler.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-52) · [LMX adapter: math.lm2:12579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12579)

  Источник: [euler.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-44) · [LMX adapter: math.lm2:12579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12579) · [euler.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-52) · [LMX adapter: math.lm2:12579](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12579)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_03bd77ff589b850d).

  <a id="reading-method-capi_03bd77ff589b850d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L22187)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L22187):**

  ```lm2
  math.linear\cglm\glms_euler_by_order(input_angles input_ord)
  ```

  **Реализация в заголовке:** [euler.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-152) · [LMX adapter: math.lm2:22178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22178)

  Источник: [euler.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-143) · [LMX adapter: math.lm2:22178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22178) · [euler.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-152) · [LMX adapter: math.lm2:22178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22178)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1e22124add70ee9).

  <a id="reading-method-capi_f1e22124add70ee9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L26521)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L26521):**

  ```lm2
  math.linear\cglm\glms_euler_xyz(input_angles)
  ```

  <a id="worked-capi_8aa101906f5ff035"></a>
  **Пример на LMX · `glms_euler_xyz`**

  Соберём входные данные для `glms_euler_xyz` в одном описании метода.

  ```lm2
  ReadGlmsEulerXyz:
      angles :math.linear\cglm\vec3s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_euler_xyz(angles)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-66) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  Источник: [euler.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-58) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514) · [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-66) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8aa101906f5ff035).

  <a id="reading-method-capi_8aa101906f5ff035"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L26528)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L26528):**

  ```lm2
  math.linear\cglm\glms_euler_xzy(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-80) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  Источник: [euler.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-72) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514) · [euler.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-80) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_487f4d552ff46034).

  <a id="reading-method-capi_487f4d552ff46034"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L26535)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L26535):**

  ```lm2
  math.linear\cglm\glms_euler_yxz(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-95) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  Источник: [euler.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-87) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514) · [euler.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-95) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_404231bc66f827bc).

  <a id="reading-method-capi_404231bc66f827bc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L26542)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L26542):**

  ```lm2
  math.linear\cglm\glms_euler_yzx(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-109) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  Источник: [euler.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-101) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514) · [euler.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-109) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f5e3d9d504a6c62).

  <a id="reading-method-capi_2f5e3d9d504a6c62"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L26549)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L26549):**

  ```lm2
  math.linear\cglm\glms_euler_zxy(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-123) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  Источник: [euler.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-115) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514) · [euler.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-123) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d25f7221f4843e6).

  <a id="reading-method-capi_1d25f7221f4843e6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L26556)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L26556):**

  ```lm2
  math.linear\cglm\glms_euler_zyx(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-137) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  Источник: [euler.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-129) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514) · [euler.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-137) · [LMX adapter: math.lm2:26514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26514)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4dca3d499e2d8e29).

  <a id="reading-method-capi_4dca3d499e2d8e29"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L18799)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L18799):**

  ```lm2
  math.linear\cglm\glms_rotate(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-147) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788)

  Источник: [affine-pre.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-137) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788) · [affine-pre.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-147) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79c1de3a9c9c3825).

  <a id="reading-method-capi_79c1de3a9c9c3825"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16136)

  повернуть существующую матрицу 2D-преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16136):**

  ```lm2
  math.linear\cglm\glms_rotate2d(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine2d.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-158) · [LMX adapter: math.lm2:16127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16127)

  Источник: [affine2d.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-149) · [LMX adapter: math.lm2:16127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16127) · [affine2d.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-158) · [LMX adapter: math.lm2:16127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1761efb7885599e9).

  <a id="reading-method-capi_1761efb7885599e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L8841)

  создает NEW 2d матрицу вращения по углу и оси

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L8841):**

  ```lm2
  math.linear\cglm\glms_rotate2d_make(input_angle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ось будет нормализована, поэтому вам не нужно ее нормализовать

  </details>

  **Реализация в заголовке:** [affine2d.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-143) · [LMX adapter: math.lm2:8834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8834)

  Источник: [affine2d.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-133) · [LMX adapter: math.lm2:8834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8834) · [affine2d.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-143) · [LMX adapter: math.lm2:8834](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8834)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3acabfab1c23df1f).

  <a id="reading-method-capi_3acabfab1c23df1f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16144)

  повернуть существующую матрицу 2D-преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16144):**

  ```lm2
  math.linear\cglm\glms_rotate2d_to(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-172) · [LMX adapter: math.lm2:16127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16127)

  Источник: [affine2d.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-163) · [LMX adapter: math.lm2:16127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16127) · [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-172) · [LMX adapter: math.lm2:16127](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d3c88112b76ab2d).

  <a id="reading-method-capi_0d3c88112b76ab2d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18970)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18970):**

  ```lm2
  math.linear\cglm\glms_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-164) · [LMX adapter: math.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18957)

  Источник: [affine-pre.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-152) · [LMX adapter: math.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18957) · [affine-pre.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-164) · [LMX adapter: math.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18957)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d1bf53f7ceb2572).

  <a id="reading-method-capi_6d1bf53f7ceb2572"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L22157)

  создает матрицу вращения NEW по углу и оси в заданной точке

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L22157):**

  ```lm2
  math.linear\cglm\glms_rotate_atm(input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это создает матрицу вращения, предполагается, что у вас нет матрицы

  это должно работать быстрее, чем glm_rotate_at, поскольку уменьшает один glm_translate.

  </details>

  **Реализация в заголовке:** [affine.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-135) · [LMX adapter: math.lm2:22146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22146)

  Источник: [affine.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-120) · [LMX adapter: math.lm2:22146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22146) · [affine.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-135) · [LMX adapter: math.lm2:22146](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22146)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d03a608364ab0b2).

  <a id="reading-method-capi_8d03a608364ab0b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L14019)

  создает матрицу вращения NEW по углу и оси

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L14019):**

  ```lm2
  math.linear\cglm\glms_rotate_make(input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ось будет нормализована, поэтому вам не нужно ее нормализовать

  </details>

  **Реализация в заголовке:** [affine.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-114) · [LMX adapter: math.lm2:14010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14010)

  Источник: [affine.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-103) · [LMX adapter: math.lm2:14010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14010) · [affine.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-114) · [LMX adapter: math.lm2:14010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_abc30726c7edb673).

  <a id="reading-method-capi_abc30726c7edb673"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L18180)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L18180):**

  ```lm2
  math.linear\cglm\glms_rotate_x(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-pre.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-99) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  Источник: [affine-pre.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-89) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171) · [affine-pre.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-99) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_640cac6493bc0d69).

  <a id="reading-method-capi_640cac6493bc0d69"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L18188)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L18188):**

  ```lm2
  math.linear\cglm\glms_rotate_y(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-pre.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-115) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  Источник: [affine-pre.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-105) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171) · [affine-pre.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-115) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ad2dadf2660013d).

  <a id="reading-method-capi_4ad2dadf2660013d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L18196)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L18196):**

  ```lm2
  math.linear\cglm\glms_rotate_z(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-pre.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-131) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  Источник: [affine-pre.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-121) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171) · [affine-pre.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-131) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7dce83d7b211f764).

  <a id="reading-method-capi_7dce83d7b211f764"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L18808)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L18808):**

  ```lm2
  math.linear\cglm\glms_rotated(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-post.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-147) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788)

  Источник: [affine-post.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-137) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788) · [affine-post.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-147) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f4738b9e1ffee8c).

  <a id="reading-method-capi_5f4738b9e1ffee8c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18980)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18980):**

  ```lm2
  math.linear\cglm\glms_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-post.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-164) · [LMX adapter: math.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18957)

  Источник: [affine-post.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-152) · [LMX adapter: math.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18957) · [affine-post.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-164) · [LMX adapter: math.lm2:18957](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18957)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f78dacd289a42016).

  <a id="reading-method-capi_f78dacd289a42016"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L18204)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L18204):**

  ```lm2
  math.linear\cglm\glms_rotated_x(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-post.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-99) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  Источник: [affine-post.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-89) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171) · [affine-post.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-99) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95cb96c9ffc1b0a5).

  <a id="reading-method-capi_95cb96c9ffc1b0a5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L18212)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L18212):**

  ```lm2
  math.linear\cglm\glms_rotated_y(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-post.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-115) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  Источник: [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-105) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171) · [affine-post.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-115) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fccbb0076ad6baf4).

  <a id="reading-method-capi_fccbb0076ad6baf4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L18220)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L18220):**

  ```lm2
  math.linear\cglm\glms_rotated_z(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-post.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-131) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  Источник: [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-121) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171) · [affine-post.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-131) · [LMX adapter: math.lm2:18171](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18171)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e3d114dbc78b828).

  <a id="reading-method-capi_7e3d114dbc78b828"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L18817)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_spin`](../../docs/core_catalog/bindings/math.lm2#L18817):**

  ```lm2
  math.linear\cglm\glms_spin(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-179) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788)

  Источник: [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-169) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788) · [affine-pre.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-179) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26a958d89488bff9).

  <a id="reading-method-capi_26a958d89488bff9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L18826)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L18826):**

  ```lm2
  math.linear\cglm\glms_spinned(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-post.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-179) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788)

  Источник: [affine-post.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-169) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788) · [affine-post.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-179) · [LMX adapter: math.lm2:18788](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18788)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0071dd236521fa80).

  <a id="reading-method-capi_0071dd236521fa80"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-composition"></a>
### Составление и обращение преобразований

| Аргументы | Назначение и использование |
| --- | --- |
| `m1`, `m2` | Матрицы преобразований 4 × 4, перемножаемые в порядке `m1 × m2`. |
| `dest` | Матрица результата; `glms_*` возвращает структуру значением. |
| `mat`, `m` | Матрица для обращения на месте. Быстрые формы для жёсткого преобразования рассчитаны на поворот и перенос. |

- [`math.linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12376)

  обратное ортонормированное вращение + матрица перевода (ridig-body)

  **Пример из документации:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  **Форма вызова [`glm_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12376):**

  ```lm2
  math.linear\cglm\inv_tr(input_mat)
  ```

  **Реализация в заголовке:** [affine-mat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-167) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356)

  Источник: [affine-mat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-155) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356) · [affine-mat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-167) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_19e57f9925f5bc06).

  <a id="reading-method-capi_19e57f9925f5bc06"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mul`](../../docs/core_catalog/bindings/math.lm2#L12179)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Форма вызова [`glm_mul`](../../docs/core_catalog/bindings/math.lm2#L12179):**

  ```lm2
  math.linear\cglm\mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  format матрицы должен быть:
  Р Р Р X Р Р Р Й Р Р Р Z 0  0  0  W

  это уменьшает некоторые умножения. Он должен быть быстрее, чем mat4_mul.
  если вы не уверены в format матрицы, то DON НЕ используйте это! используйте mat4_mul

  </details>

  **Реализация в заголовке:** [affine-mat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-56) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142)

  Источник: [affine-mat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-38) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142) · [affine-mat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-56) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_abb128b2e2eccbd4).

  <a id="reading-method-capi_abb128b2e2eccbd4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12187)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Форма вызова [`glm_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12187):**

  ```lm2
  math.linear\cglm\mul_rot(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Правильный format матрицы должен быть:
  R R R 0 R R R 0 R R R 0
  0  0  0  1

  это уменьшает некоторые умножения. Он должен быть быстрее, чем mat4_mul.
  если вы не уверены в format матрицы, то DON НЕ используйте это! используйте mat4_mul

  </details>

  **Реализация в заголовке:** [affine-mat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-116) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142)

  Источник: [affine-mat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-98) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142) · [affine-mat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-116) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b22350a52c100b7).

  <a id="reading-method-capi_8b22350a52c100b7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12360)

  **Форма вызова [`glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12360):**

  ```lm2
  math.linear\cglm\glmc_inv_tr(input_mat)
  ```

  **Реализация C:** [affine.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-223)

  Источник: [affine.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-162) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356) · [affine.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0b5fd4429197724).

  <a id="reading-method-capi_a0b5fd4429197724"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L12156)

  аффинный мат

  **Форма вызова [`glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L12156):**

  ```lm2
  math.linear\cglm\glmc_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [affine.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-211)

  Источник: [affine.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-150) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142) · [affine.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-154) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_467db865ea87fa70).

  <a id="reading-method-capi_467db865ea87fa70"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12163)

  **Форма вызова [`glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12163):**

  ```lm2
  math.linear\cglm\glmc_mul_rot(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [affine.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-217)

  Источник: [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-158) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142) · [affine.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d60c1167076b0276).

  <a id="reading-method-capi_d60c1167076b0276"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12519)

  обратное ортонормированное вращение + матрица перевода (ridig-body)

  **Результат:** матрица назначения

  **Пример из документации:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  **Форма вызова [`glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L12519):**

  ```lm2
  math.linear\cglm\glms_inv_tr(input_m)
  ```

  <a id="worked-capi_4d67d01b3093a633"></a>
  **Пример на LMX · `glms_inv_tr`**

  Соберём входные данные для `glms_inv_tr` в одном описании метода.

  ```lm2
  ReadGlmsInvTr:
      m :math.linear\cglm\mat4s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_inv_tr(m)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [affine-mat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-86) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12512)

  Источник: [affine-mat.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-73) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12512) · [affine-mat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-86) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d67d01b3093a633).

  <a id="reading-method-capi_4d67d01b3093a633"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L12542)

  это похоже на glms_mat4_mul, но специализировано для аффинного преобразования.

  **Результат:** матрица назначения

  **Форма вызова [`glms_mul`](../../docs/core_catalog/bindings/math.lm2#L12542):**

  ```lm2
  math.linear\cglm\glms_mul(input_m1 input_m2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  format матрицы должен быть:
  Р Р Р X Р Р Р Й Р Р Р Z 0  0  0  W

  это уменьшает некоторые умножения. Он должен быть быстрее, чем mat4_mul.
  если вы не уверены в format матрицы, то DON НЕ используйте это! используйте mat4_mul

  </details>

  **Реализация в заголовке:** [affine-mat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-43) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528)

  Источник: [affine-mat.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-25) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528) · [affine-mat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-43) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3d8c2fae79ca6db).

  <a id="reading-method-capi_b3d8c2fae79ca6db"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12550)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Результат:** матрица назначения

  **Форма вызова [`glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12550):**

  ```lm2
  math.linear\cglm\glms_mul_rot(input_m1 input_m2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Правильный format матрицы должен быть:
  R R R 0 R R R 0 R R R 0
  0  0  0  1

  это уменьшает некоторые умножения. Он должен быть быстрее, чем mat4_mul.
  если вы не уверены в format матрицы, то DON НЕ используйте это! используйте mat4_mul

  </details>

  **Реализация в заголовке:** [affine-mat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-67) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528)

  Источник: [affine-mat.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-49) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528) · [affine-mat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-67) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9694c76070b73a7d).

  <a id="reading-method-capi_9694c76070b73a7d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-scaling"></a>
### Масштаб

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица преобразования; `scale` меняет её на месте, `scale_make` строит матрицу масштаба. |
| `v`, `s` | `v` задаёт масштаб по осям (два или три компонента), `s` — одинаковый масштаб по всем осям. |
| `dest` | Отдельная матрица результата в формах `_to`; `glms_*` возвращает матрицу значением. |

- [`math.linear\scale`](../../docs/core_catalog/bindings/math.lm2#L17811)

  масштабирует существующую матрицу преобразования по вектору v и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale`](../../docs/core_catalog/bindings/math.lm2#L17811):**

  ```lm2
  math.linear\cglm\scale(input_m input_v)
  ```

  **Реализация в заголовке:** [affine.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-99) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  Источник: [affine.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-90) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-99) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53c148b2166e98da).

  <a id="reading-method-capi_53c148b2166e98da"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L15987)

  масштабирует существующую матрицу двумерного преобразования по вектору v и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale2d`](../../docs/core_catalog/bindings/math.lm2#L15987):**

  ```lm2
  math.linear\cglm\scale2d(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-153) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  Источник: [affine2d.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-144) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-153) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af764a2fede23380).

  <a id="reading-method-capi_af764a2fede23380"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L15994)

  создает матрицу двумерного масштаба NEW по вектору v

  **Форма вызова [`glm_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L15994):**

  ```lm2
  math.linear\cglm\scale2d_make(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-138) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  Источник: [affine2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-130) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-138) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f612b2ae40f1dfd9).

  <a id="reading-method-capi_f612b2ae40f1dfd9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16050)

  масштабировать существующую матрицу 2D-преобразования с помощью вектора v и сохранять результат в dest

  **Форма вызова [`glm_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16050):**

  ```lm2
  math.linear\cglm\scale2d_to(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [affine2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-116) · [LMX adapter: math.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16027)

  Источник: [affine2d.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-106) · [LMX adapter: math.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16027) · [affine2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-116) · [LMX adapter: math.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16027)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_644c881e932eb184).

  <a id="reading-method-capi_644c881e932eb184"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L15812)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s] и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L15812):**

  ```lm2
  math.linear\cglm\scale2d_uni(input_m input_s)
  ```

  **Реализация в заголовке:** [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-172) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786)

  Источник: [affine2d.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-163) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786) · [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-172) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a02c47a1c0722a2).

  <a id="reading-method-capi_9a02c47a1c0722a2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L17818)

  создает матрицу масштаба NEW по вектору v

  **Форма вызова [`glm_scale_make`](../../docs/core_catalog/bindings/math.lm2#L17818):**

  ```lm2
  math.linear\cglm\scale_make(input_m input_v)
  ```

  **Реализация в заголовке:** [affine.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-83) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  Источник: [affine.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-75) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-83) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1806d00676d6abb3).

  <a id="reading-method-capi_1806d00676d6abb3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L17955)

  масштабировать существующую матрицу преобразования вектором v и сохранять результат в dest

  **Форма вызова [`glm_scale_to`](../../docs/core_catalog/bindings/math.lm2#L17955):**

  ```lm2
  math.linear\cglm\scale_to(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [affine.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-67) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925)

  Источник: [affine.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-57) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925) · [affine.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-67) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa01f282a4e5bb3d).

  <a id="reading-method-capi_aa01f282a4e5bb3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L16604)

  применяет единый масштаб к существующей матрице преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L16604):**

  ```lm2
  math.linear\cglm\scale_uni(input_m input_s)
  ```

  **Реализация в заголовке:** [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-112) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565)

  Источник: [affine.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-103) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565) · [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-112) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d9e31e8b46e60768).

  <a id="reading-method-capi_d9e31e8b46e60768"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L16001)

  масштабировать существующую матрицу двумерного преобразования с помощью вектора v

  **Форма вызова [`glm_scaled2d`](../../docs/core_catalog/bindings/math.lm2#L16001):**

  ```lm2
  math.linear\cglm\scaled2d(input_m input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-102) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  Источник: [affine2d-post.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-92) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d-post.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-102) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_61f65cd24444f256).

  <a id="reading-method-capi_61f65cd24444f256"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L15819)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s]

  **Форма вызова [`glm_scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L15819):**

  ```lm2
  math.linear\cglm\scaled2d_uni(input_m input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-122) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786)

  Источник: [affine2d-post.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-112) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786) · [affine2d-post.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-122) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e36ea5fbefbd1031).

  <a id="reading-method-capi_e36ea5fbefbd1031"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12214)

  возвращает true, если матрица имеет равномерный масштаб. Это полезно для создания нормальной матрицы.

  **Результат:** boolean значение

  **Форма вызова [`glm_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12214):**

  ```lm2
  math.linear\cglm\uniscaled(input_m)
  ```

  **Реализация в заголовке:** [affine.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-174) · [LMX adapter: math.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12207)

  Источник: [affine.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-164) · [LMX adapter: math.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12207) · [affine.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-174) · [LMX adapter: math.lm2:12207](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12207)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7929aedc1cfbbc4a).

  <a id="reading-method-capi_7929aedc1cfbbc4a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L17779)

  **Форма вызова [`glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L17779):**

  ```lm2
  math.linear\cglm\glmc_scale(input_m input_v)
  ```

  **Реализация C:** [affine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-61)

  Источник: [affine.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-50) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a432ef5d8e387e80).

  <a id="reading-method-capi_a432ef5d8e387e80"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L15962)

  **Форма вызова [`glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L15962):**

  ```lm2
  math.linear\cglm\glmc_scale2d(input_m input_v)
  ```

  **Реализация C:** [affine2d.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-55)

  Источник: [affine2d.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-46) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81f8ab0a30082520).

  <a id="reading-method-capi_81f8ab0a30082520"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L15968)

  **Форма вызова [`glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L15968):**

  ```lm2
  math.linear\cglm\glmc_scale2d_make(input_m input_v)
  ```

  **Реализация C:** [affine2d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-49)

  Источник: [affine2d.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-42) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c9ed47d4995d312).

  <a id="reading-method-capi_2c9ed47d4995d312"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16035)

  **Форма вызова [`glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16035):**

  ```lm2
  math.linear\cglm\glmc_scale2d_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-43)

  Источник: [affine2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-38) · [LMX adapter: math.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16027) · [affine2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ebec7ec98570fd7).

  <a id="reading-method-capi_0ebec7ec98570fd7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L15798)

  **Форма вызова [`glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L15798):**

  ```lm2
  math.linear\cglm\glmc_scale2d_uni(input_m input_s)
  ```

  **Реализация C:** [affine2d.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-61)

  Источник: [affine2d.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-50) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786) · [affine2d.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0236246fc67a950c).

  <a id="reading-method-capi_0236246fc67a950c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L17785)

  **Форма вызова [`glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L17785):**

  ```lm2
  math.linear\cglm\glmc_scale_make(input_m input_v)
  ```

  **Реализация C:** [affine.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-49)

  Источник: [affine.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-42) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24ef697dae90c37c).

  <a id="reading-method-capi_24ef697dae90c37c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L17933)

  **Форма вызова [`glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L17933):**

  ```lm2
  math.linear\cglm\glmc_scale_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-55)

  Источник: [affine.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-46) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925) · [affine.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe216667d0ac2873).

  <a id="reading-method-capi_fe216667d0ac2873"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L16583)

  **Форма вызова [`glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L16583):**

  ```lm2
  math.linear\cglm\glmc_scale_uni(input_m input_s)
  ```

  **Реализация C:** [affine.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-67)

  Источник: [affine.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-54) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565) · [affine.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a472e6c47cfed6bd).

  <a id="reading-method-capi_a472e6c47cfed6bd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12249)

  **Форма вызова [`glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12249):**

  ```lm2
  math.linear\cglm\glmc_uniscaled(input_m)
  ```

  <a id="worked-capi_195f22cde9da583d"></a>
  **Пример на LMX · `glmc_uniscaled`**

  Сохраним ответ `glmc_uniscaled` и отметим его в счётчике истинных ответов.

  ```lm2
  matches :int 0
  flag :native_bool math.linear\cglm\glmc_uniscaled(m)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [affine.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-127)

  Источник: [affine.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-94) · [LMX adapter: math.lm2:12244](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12244) · [affine.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_195f22cde9da583d).

  <a id="reading-method-capi_195f22cde9da583d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L18908)

  масштабирует существующую матрицу преобразования по вектору v и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale`](../../docs/core_catalog/bindings/math.lm2#L18908):**

  ```lm2
  math.linear\cglm\glms_scale(input_m input_v)
  ```

  **Реализация в заголовке:** [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-82) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899)

  Источник: [affine.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-72) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899) · [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-82) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fed5eb83a6784dbf).

  <a id="reading-method-capi_fed5eb83a6784dbf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16258)

  масштабирует существующую матрицу двумерного преобразования по вектору v и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16258):**

  ```lm2
  math.linear\cglm\glms_scale2d(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-112) · [LMX adapter: math.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16249)

  Источник: [affine2d.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-102) · [LMX adapter: math.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16249) · [affine2d.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-112) · [LMX adapter: math.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16249)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_82d880d21bb4516a).

  <a id="reading-method-capi_82d880d21bb4516a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L25232)

  создает матрицу двумерного масштаба NEW по вектору v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L25232):**

  ```lm2
  math.linear\cglm\glms_scale2d_make(input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-96) · [LMX adapter: math.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25225)

  Источник: [affine2d.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-88) · [LMX adapter: math.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25225) · [affine2d.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-96) · [LMX adapter: math.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f04a5aa719e6c3c2).

  <a id="reading-method-capi_f04a5aa719e6c3c2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16163)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16163):**

  ```lm2
  math.linear\cglm\glms_scale2d_uni(input_m input_s)
  ```

  **Реализация в заголовке:** [affine2d.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-128) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16148)

  Источник: [affine2d.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-118) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16148) · [affine2d.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-128) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85a6d8baf3b65bf6).

  <a id="reading-method-capi_85a6d8baf3b65bf6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L27050)

  создает матрицу масштаба NEW по вектору v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L27050):**

  ```lm2
  math.linear\cglm\glms_scale_make(input_v)
  ```

  **Реализация в заголовке:** [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-66) · [LMX adapter: math.lm2:27043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27043)

  Источник: [affine.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-58) · [LMX adapter: math.lm2:27043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27043) · [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-66) · [LMX adapter: math.lm2:27043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27043)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f169d768f25403c).

  <a id="reading-method-capi_5f169d768f25403c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L18245)

  применяет единый масштаб к существующей матрице преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L18245):**

  ```lm2
  math.linear\cglm\glms_scale_uni(input_m input_s)
  ```

  **Реализация в заголовке:** [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-98) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224)

  Источник: [affine.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-88) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224) · [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-98) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04121f8d10bfe9b5).

  <a id="reading-method-capi_04121f8d10bfe9b5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12561)

  возвращает true, если матрица имеет равномерный масштаб. Это полезно для создания нормальной матрицы.

  **Результат:** boolean значение

  **Форма вызова [`glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12561):**

  ```lm2
  math.linear\cglm\glms_uniscaled(input_m)
  ```

  **Реализация в заголовке:** [affine.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-165) · [LMX adapter: math.lm2:12554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12554)

  Источник: [affine.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-155) · [LMX adapter: math.lm2:12554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12554) · [affine.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-165) · [LMX adapter: math.lm2:12554](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12554)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0cfef64aeab8a4a4).

  <a id="reading-method-capi_0cfef64aeab8a4a4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-translation"></a>
### Перенос

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (3 × 3 для двухмерных форм), которую дополняют переносом или заполняют в `_make`. |
| `v`, `x`, `y`, `z` | Вектор смещения либо его компонент по указанной оси. |
| `dest`, `to` | Отдельная матрица результата. У форм без назначения меняется `m`; `glms_*` возвращает матрицу значением. |

- [`math.linear\translate`](../../docs/core_catalog/bindings/math.lm2#L17825)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translate`](../../docs/core_catalog/bindings/math.lm2#L17825):**

  ```lm2
  math.linear\cglm\translate(input_m input_v)
  ```

  **Реализация в заголовке:** [affine-pre.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-43) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  Источник: [affine-pre.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-34) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine-pre.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-43) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d6eba2295d625e1).

  <a id="reading-method-capi_6d6eba2295d625e1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L16008)

  перевести существующую матрицу 2D-преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16008):**

  ```lm2
  math.linear\cglm\translate2d(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-41) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  Источник: [affine2d.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-32) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-41) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf53858322cb7a59).

  <a id="reading-method-capi_bf53858322cb7a59"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16015)

  создает NEW, переводит матрицу двумерного преобразования с помощью вектора v

  **Форма вызова [`glm_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16015):**

  ```lm2
  math.linear\cglm\translate2d_make(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-100) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  Источник: [affine2d.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-92) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-100) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c32cb9303e1c645a).

  <a id="reading-method-capi_c32cb9303e1c645a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16058)

  перевести существующую матрицу двумерного преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16058):**

  ```lm2
  math.linear\cglm\translate2d_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  исходная матрица останется прежней

  </details>

  **Реализация в заголовке:** [affine2d.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-59) · [LMX adapter: math.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16027)

  Источник: [affine2d.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-47) · [LMX adapter: math.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16027) · [affine2d.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-59) · [LMX adapter: math.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16027)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2f67c42317f5a28).

  <a id="reading-method-capi_e2f67c42317f5a28"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L15830)

  перевести существующую матрицу 2D-преобразования на коэффициент x

  **Форма вызова [`glm_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L15830):**

  ```lm2
  math.linear\cglm\translate2d_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-72) · [LMX adapter: math.lm2:15823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15823)

  Источник: [affine2d.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-64) · [LMX adapter: math.lm2:15823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15823) · [affine2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-72) · [LMX adapter: math.lm2:15823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15823)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12a1f0b3e72f4dd9).

  <a id="reading-method-capi_12a1f0b3e72f4dd9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L15848)

  перевести существующую матрицу 2D-преобразования на коэффициент y

  **Форма вызова [`glm_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L15848):**

  ```lm2
  math.linear\cglm\translate2d_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine2d.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-86) · [LMX adapter: math.lm2:15841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15841)

  Источник: [affine2d.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-78) · [LMX adapter: math.lm2:15841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15841) · [affine2d.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-86) · [LMX adapter: math.lm2:15841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15841)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ab024df03c027cd9).

  <a id="reading-method-capi_ab024df03c027cd9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L17832)

  создает матрицу преобразования NEW с помощью вектора v

  **Форма вызова [`glm_translate_make`](../../docs/core_catalog/bindings/math.lm2#L17832):**

  ```lm2
  math.linear\cglm\translate_make(input_m input_v)
  ```

  **Реализация в заголовке:** [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-52) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  Источник: [affine.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-44) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-52) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_269d58050d17e405).

  <a id="reading-method-capi_269d58050d17e405"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L17963)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translate_to`](../../docs/core_catalog/bindings/math.lm2#L17963):**

  ```lm2
  math.linear\cglm\translate_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  исходная матрица останется прежней

  </details>

  **Реализация в заголовке:** [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-75) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925)

  Источник: [affine-pre.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-63) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925) · [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-75) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5905c7f19f905f37).

  <a id="reading-method-capi_5905c7f19f905f37"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L16621)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translate_x`](../../docs/core_catalog/bindings/math.lm2#L16621):**

  ```lm2
  math.linear\cglm\translate_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine-pre.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-88) · [LMX adapter: math.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16608)

  Источник: [affine-pre.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-80) · [LMX adapter: math.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16608) · [affine-pre.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-88) · [LMX adapter: math.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16608)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96053cbb0178f46e).

  <a id="reading-method-capi_96053cbb0178f46e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L16645)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translate_y`](../../docs/core_catalog/bindings/math.lm2#L16645):**

  ```lm2
  math.linear\cglm\translate_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine-pre.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-106) · [LMX adapter: math.lm2:16632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16632)

  Источник: [affine-pre.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-98) · [LMX adapter: math.lm2:16632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16632) · [affine-pre.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-106) · [LMX adapter: math.lm2:16632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0309d1552b5e9b6).

  <a id="reading-method-capi_e0309d1552b5e9b6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L16669)

  перевести существующую матрицу преобразования на коэффициент z

  **Форма вызова [`glm_translate_z`](../../docs/core_catalog/bindings/math.lm2#L16669):**

  ```lm2
  math.linear\cglm\translate_z(input_m input_z)
  ```

  **Реализация в заголовке:** [affine-pre.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-124) · [LMX adapter: math.lm2:16656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16656)

  Источник: [affine-pre.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-116) · [LMX adapter: math.lm2:16656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16656) · [affine-pre.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-124) · [LMX adapter: math.lm2:16656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16656)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_869f8c2fa412b8ac).

  <a id="reading-method-capi_869f8c2fa412b8ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translated`](../../docs/core_catalog/bindings/math.lm2#L17839)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translated`](../../docs/core_catalog/bindings/math.lm2#L17839):**

  ```lm2
  math.linear\cglm\translated(input_m input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-44) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  Источник: [affine-post.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-33) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine-post.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-44) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b77c48ea2eda439).

  <a id="reading-method-capi_8b77c48ea2eda439"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L16022)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translated2d`](../../docs/core_catalog/bindings/math.lm2#L16022):**

  ```lm2
  math.linear\cglm\translated2d(input_m input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-34) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  Источник: [affine2d-post.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-23) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d-post.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-34) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_622923ed467b06ed).

  <a id="reading-method-capi_622923ed467b06ed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L15837)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L15837):**

  ```lm2
  math.linear\cglm\translated2d_x(input_m input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-48) · [LMX adapter: math.lm2:15823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15823)

  Источник: [affine2d-post.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-38) · [LMX adapter: math.lm2:15823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15823) · [affine2d-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-48) · [LMX adapter: math.lm2:15823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15823)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7bc28884ff3271e9).

  <a id="reading-method-capi_7bc28884ff3271e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L15855)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L15855):**

  ```lm2
  math.linear\cglm\translated2d_y(input_m input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-62) · [LMX adapter: math.lm2:15841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15841)

  Источник: [affine2d-post.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-52) · [LMX adapter: math.lm2:15841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15841) · [affine2d-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-62) · [LMX adapter: math.lm2:15841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15841)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f31467360826740e).

  <a id="reading-method-capi_f31467360826740e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L17971)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translated_to`](../../docs/core_catalog/bindings/math.lm2#L17971):**

  ```lm2
  math.linear\cglm\translated_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  исходная матрица останется прежней

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-62) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925)

  Источник: [affine-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-48) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925) · [affine-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-62) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2879d0e2e9fb865).

  <a id="reading-method-capi_a2879d0e2e9fb865"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L16628)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translated_x`](../../docs/core_catalog/bindings/math.lm2#L16628):**

  ```lm2
  math.linear\cglm\translated_x(input_m input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-77) · [LMX adapter: math.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16608)

  Источник: [affine-post.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-67) · [LMX adapter: math.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16608) · [affine-post.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-77) · [LMX adapter: math.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16608)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf8e2fbdadb74f6c).

  <a id="reading-method-capi_cf8e2fbdadb74f6c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L16652)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translated_y`](../../docs/core_catalog/bindings/math.lm2#L16652):**

  ```lm2
  math.linear\cglm\translated_y(input_m input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-91) · [LMX adapter: math.lm2:16632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16632)

  Источник: [affine-post.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-81) · [LMX adapter: math.lm2:16632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16632) · [affine-post.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-91) · [LMX adapter: math.lm2:16632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16632)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa5a1f8259f59dff).

  <a id="reading-method-capi_aa5a1f8259f59dff"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L16676)

  перевести существующую матрицу преобразования на коэффициент z

  **Форма вызова [`glm_translated_z`](../../docs/core_catalog/bindings/math.lm2#L16676):**

  ```lm2
  math.linear\cglm\translated_z(input_m input_z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-105) · [LMX adapter: math.lm2:16656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16656)

  Источник: [affine-post.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-95) · [LMX adapter: math.lm2:16656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16656) · [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-105) · [LMX adapter: math.lm2:16656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16656)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aaacc16b130be81d).

  <a id="reading-method-capi_aaacc16b130be81d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L17791)

  **Форма вызова [`glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L17791):**

  ```lm2
  math.linear\cglm\glmc_translate(input_m input_v)
  ```

  **Реализация C:** [affine.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-25)

  Источник: [affine.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-26) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cc07e9b43767bd3e).

  <a id="reading-method-capi_cc07e9b43767bd3e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L15974)

  **Форма вызова [`glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L15974):**

  ```lm2
  math.linear\cglm\glmc_translate2d(input_m input_v)
  ```

  **Реализация C:** [affine2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-25)

  Источник: [affine2d.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-26) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1edda1cfe74a2ec9).

  <a id="reading-method-capi_1edda1cfe74a2ec9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L15980)

  **Форма вызова [`glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L15980):**

  ```lm2
  math.linear\cglm\glmc_translate2d_make(input_m input_v)
  ```

  **Реализация C:** [affine2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-13)

  Источник: [affine2d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-18) · [LMX adapter: math.lm2:15956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15956) · [affine2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e57098fa87b3d7c).

  <a id="reading-method-capi_9e57098fa87b3d7c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16042)

  **Форма вызова [`glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16042):**

  ```lm2
  math.linear\cglm\glmc_translate2d_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-19)

  Источник: [affine2d.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-22) · [LMX adapter: math.lm2:16027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16027) · [affine2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2448c015c737cf0d).

  <a id="reading-method-capi_2448c015c737cf0d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L15776)

  **Форма вызова [`glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L15776):**

  ```lm2
  math.linear\cglm\glmc_translate2d_x(input_m input_to)
  ```

  **Реализация C:** [affine2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-31)

  Источник: [affine2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-30) · [LMX adapter: math.lm2:15770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15770) · [affine2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1abaf2af04240436).

  <a id="reading-method-capi_1abaf2af04240436"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L15782)

  **Форма вызова [`glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L15782):**

  ```lm2
  math.linear\cglm\glmc_translate2d_y(input_m input_to)
  ```

  **Реализация C:** [affine2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-37)

  Источник: [affine2d.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-34) · [LMX adapter: math.lm2:15770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15770) · [affine2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3650a98de0db1ae2).

  <a id="reading-method-capi_3650a98de0db1ae2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L17797)

  **Форма вызова [`glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L17797):**

  ```lm2
  math.linear\cglm\glmc_translate_make(input_m input_v)
  ```

  **Реализация C:** [affine.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-13)

  Источник: [affine.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-18) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c06d15c43334fa7b).

  <a id="reading-method-capi_c06d15c43334fa7b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L17940)

  **Форма вызова [`glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L17940):**

  ```lm2
  math.linear\cglm\glmc_translate_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-19)

  Источник: [affine.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-22) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925) · [affine.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c44fcfa634d90e3).

  <a id="reading-method-capi_2c44fcfa634d90e3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L16549)

  **Форма вызова [`glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L16549):**

  ```lm2
  math.linear\cglm\glmc_translate_x(input_m input_to)
  ```

  **Реализация C:** [affine.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-31)

  Источник: [affine.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-30) · [LMX adapter: math.lm2:16543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16543) · [affine.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a269feda1b43e05).

  <a id="reading-method-capi_9a269feda1b43e05"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L16555)

  **Форма вызова [`glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L16555):**

  ```lm2
  math.linear\cglm\glmc_translate_y(input_m input_to)
  ```

  **Реализация C:** [affine.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-37)

  Источник: [affine.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-34) · [LMX adapter: math.lm2:16543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16543) · [affine.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93989e2951d06c47).

  <a id="reading-method-capi_93989e2951d06c47"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L16561)

  **Форма вызова [`glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L16561):**

  ```lm2
  math.linear\cglm\glmc_translate_z(input_m input_to)
  ```

  **Реализация C:** [affine.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-43)

  Источник: [affine.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-38) · [LMX adapter: math.lm2:16543](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16543) · [affine.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9ee71809b0b329ca).

  <a id="reading-method-capi_9ee71809b0b329ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L17804)

  аффинная почта

  **Форма вызова [`glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L17804):**

  ```lm2
  math.linear\cglm\glmc_translated(input_m input_v)
  ```

  **Реализация C:** [affine.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-139)

  Источник: [affine.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-104) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773) · [affine.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-108) · [LMX adapter: math.lm2:17773](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17773)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1e6670757ec7485a).

  <a id="reading-method-capi_1e6670757ec7485a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L17947)

  **Форма вызова [`glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L17947):**

  ```lm2
  math.linear\cglm\glmc_translated_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-145)

  Источник: [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-112) · [LMX adapter: math.lm2:17925](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17925) · [affine.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c99153b3189874a9).

  <a id="reading-method-capi_c99153b3189874a9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L16614)

  **Форма вызова [`glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L16614):**

  ```lm2
  math.linear\cglm\glmc_translated_x(input_m input_x)
  ```

  **Реализация C:** [affine.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-151)

  Источник: [affine.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-116) · [LMX adapter: math.lm2:16608](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16608) · [affine.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3d8a343d7b275064).

  <a id="reading-method-capi_3d8a343d7b275064"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L16638)

  **Форма вызова [`glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L16638):**

  ```lm2
  math.linear\cglm\glmc_translated_y(input_m input_y)
  ```

  **Реализация C:** [affine.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-157)

  Источник: [affine.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-120) · [LMX adapter: math.lm2:16632](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16632) · [affine.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c543366b2ec1334c).

  <a id="reading-method-capi_c543366b2ec1334c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L16662)

  **Форма вызова [`glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L16662):**

  ```lm2
  math.linear\cglm\glmc_translated_z(input_m input_z)
  ```

  **Реализация C:** [affine.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-163)

  Источник: [affine.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-124) · [LMX adapter: math.lm2:16656](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16656) · [affine.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_153af0186915b98a).

  <a id="reading-method-capi_153af0186915b98a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L18916)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate`](../../docs/core_catalog/bindings/math.lm2#L18916):**

  ```lm2
  math.linear\cglm\glms_translate(input_m input_v)
  ```

  **Реализация в заголовке:** [affine-pre.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-42) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899)

  Источник: [affine-pre.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-32) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899) · [affine-pre.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-42) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d01a2e10164b7ff6).

  <a id="reading-method-capi_d01a2e10164b7ff6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16266)

  перевести существующую матрицу 2D-преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16266):**

  ```lm2
  math.linear\cglm\glms_translate2d(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-41) · [LMX adapter: math.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16249)

  Источник: [affine2d.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-31) · [LMX adapter: math.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16249) · [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-41) · [LMX adapter: math.lm2:16249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16249)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_86988cb2dbcd8703).

  <a id="reading-method-capi_86988cb2dbcd8703"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L25239)

  создает NEW, переводит матрицу двумерного преобразования с помощью вектора v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L25239):**

  ```lm2
  math.linear\cglm\glms_translate2d_make(input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-82) · [LMX adapter: math.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25225)

  Источник: [affine2d.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-74) · [LMX adapter: math.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25225) · [affine2d.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-82) · [LMX adapter: math.lm2:25225](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-25225)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c62b9eb5c544293).

  <a id="reading-method-capi_5c62b9eb5c544293"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16176)

  перевести существующую матрицу 2D-преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16176):**

  ```lm2
  math.linear\cglm\glms_translate2d_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine2d.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-55) · [LMX adapter: math.lm2:16167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16167)

  Источник: [affine2d.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-46) · [LMX adapter: math.lm2:16167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16167) · [affine2d.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-55) · [LMX adapter: math.lm2:16167](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16167)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e55aa34951ca891d).

  <a id="reading-method-capi_e55aa34951ca891d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16189)

  перевести существующую матрицу 2D-преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16189):**

  ```lm2
  math.linear\cglm\glms_translate2d_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-69) · [LMX adapter: math.lm2:16180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16180)

  Источник: [affine2d.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-60) · [LMX adapter: math.lm2:16180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16180) · [affine2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-69) · [LMX adapter: math.lm2:16180](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16180)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cbeaf44c40af8181).

  <a id="reading-method-capi_cbeaf44c40af8181"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L27057)

  создает матрицу преобразования NEW с помощью вектора v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L27057):**

  ```lm2
  math.linear\cglm\glms_translate_make(input_v)
  ```

  <a id="worked-capi_e49c93bffbd907de"></a>
  **Пример на LMX · `glms_translate_make`**

  Соберём входные данные для `glms_translate_make` в одном описании метода.

  ```lm2
  ReadGlmsTranslateMake:
      v :math.linear\cglm\vec3s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_translate_make(v)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-52) · [LMX adapter: math.lm2:27043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27043)

  Источник: [affine.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-44) · [LMX adapter: math.lm2:27043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27043) · [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-52) · [LMX adapter: math.lm2:27043](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27043)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e49c93bffbd907de).

  <a id="reading-method-capi_e49c93bffbd907de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L18258)

  перевести существующую матрицу преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L18258):**

  ```lm2
  math.linear\cglm\glms_translate_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine-pre.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-56) · [LMX adapter: math.lm2:18249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18249)

  Источник: [affine-pre.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-47) · [LMX adapter: math.lm2:18249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18249) · [affine-pre.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-56) · [LMX adapter: math.lm2:18249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18249)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_243df55e019c91d6).

  <a id="reading-method-capi_243df55e019c91d6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L18279)

  перевести существующую матрицу преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L18279):**

  ```lm2
  math.linear\cglm\glms_translate_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine-pre.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-70) · [LMX adapter: math.lm2:18270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18270)

  Источник: [affine-pre.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-61) · [LMX adapter: math.lm2:18270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18270) · [affine-pre.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-70) · [LMX adapter: math.lm2:18270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18270)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_129aaeb9b483c224).

  <a id="reading-method-capi_129aaeb9b483c224"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L18300)

  перевести существующую матрицу преобразования на коэффициент z

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L18300):**

  ```lm2
  math.linear\cglm\glms_translate_z(input_m input_z)
  ```

  **Реализация в заголовке:** [affine-pre.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-84) · [LMX adapter: math.lm2:18291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18291)

  Источник: [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-75) · [LMX adapter: math.lm2:18291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18291) · [affine-pre.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-84) · [LMX adapter: math.lm2:18291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85193743e88f4089).

  <a id="reading-method-capi_85193743e88f4089"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L18924)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated`](../../docs/core_catalog/bindings/math.lm2#L18924):**

  ```lm2
  math.linear\cglm\glms_translated(input_m input_v)
  ```

  **Реализация в заголовке:** [affine-post.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-42) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899)

  Источник: [affine-post.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-32) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899) · [affine-post.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-42) · [LMX adapter: math.lm2:18899](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18899)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e26d4ad76d05854).

  <a id="reading-method-capi_6e26d4ad76d05854"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L18266)

  перевести существующую матрицу преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L18266):**

  ```lm2
  math.linear\cglm\glms_translated_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine-post.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-56) · [LMX adapter: math.lm2:18249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18249)

  Источник: [affine-post.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-47) · [LMX adapter: math.lm2:18249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18249) · [affine-post.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-56) · [LMX adapter: math.lm2:18249](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18249)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a54bd45f8d4f5004).

  <a id="reading-method-capi_a54bd45f8d4f5004"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L18287)

  перевести существующую матрицу преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L18287):**

  ```lm2
  math.linear\cglm\glms_translated_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine-post.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-70) · [LMX adapter: math.lm2:18270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18270)

  Источник: [affine-post.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-61) · [LMX adapter: math.lm2:18270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18270) · [affine-post.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-70) · [LMX adapter: math.lm2:18270](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18270)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57c8221e2cd33fb9).

  <a id="reading-method-capi_57c8221e2cd33fb9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L18308)

  перевести существующую матрицу преобразования на коэффициент z

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L18308):**

  ```lm2
  math.linear\cglm\glms_translated_z(input_m input_z)
  ```

  **Реализация в заголовке:** [affine-post.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-84) · [LMX adapter: math.lm2:18291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18291)

  Источник: [affine-post.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-75) · [LMX adapter: math.lm2:18291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18291) · [affine-post.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-84) · [LMX adapter: math.lm2:18291](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18291)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7783bbbafc73ef7).

  <a id="reading-method-capi_b7783bbbafc73ef7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
