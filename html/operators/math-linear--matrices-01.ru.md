# Матрицы и системы уравнений — 1

Матрицы и системы уравнений — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-matrices"></a>
## Матрицы и системы уравнений

Построение и преобразование матриц, матричная арифметика и решение линейных систем.


<a id="family-matrix2"></a>
### Матрицы 2 × 2

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |
| `mats`, `count` | Массив матриц и число матриц для пакетной инициализации или последовательного умножения. |
| `col1`, `col2`, `row1`, `row2` | Индексы переставляемых столбцов или строк, начиная с нуля. |
| `r`, `c` | В `rmc` — входные векторы строки и столбца: возвращается скаляр `r × m × c`. |

- [`math.linear\mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L11712)

  Скопируйте mat2 (mat) в mat2 (dest).

  **Форма вызова [`glm_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L11712):**

  ```lm2
  math.linear\cglm\mat2_copy(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-82) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688)

  Источник: [mat2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-74) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688) · [mat2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-82) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6f3ba3187ad62da8).

  <a id="reading-method-capi_6f3ba3187ad62da8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11641)

  Возвращает определитель mat2.

  **Результат:** [out] определитель mat2 (float)

  **Форма вызова [`glm_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11641):**

  ```lm2
  math.linear\cglm\mat2_det(input_m)
  ```

  <a id="worked-capi_fc312f325503e453"></a>
  **Пример на LMX · `glm_mat2_det`**

  Измерим отклонение результата `mat2_det` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\mat2_det(m), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [mat2.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-321) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11624)

  Источник: [mat2.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-312) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11624) · [mat2.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-321) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fc312f325503e453).

  <a id="reading-method-capi_fc312f325503e453"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L11672)

  Скопируйте идентификатор mat2 в mat2 (m) или сделайте mat2 (m) идентификатором.

  **Пример из документации:**

  ```c
  glm_mat2_copy(GLM_MAT2_IDENTITY, mat); // C only

  // or
  mat2 mat = GLM_MAT2_IDENTITY_INIT;
  ```

  **Форма вызова [`glm_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L11672):**

  ```lm2
  math.linear\cglm\mat2_identity(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  То же самое можно достичь с помощью любого из следующих method, но с помощью этой функции это проще сделать, особенно для member, например. glm_mat2_identity(aStruct->aMatrix);

  </details>

  **Реализация в заголовке:** [mat2.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-104) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652)

  Источник: [mat2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-86) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652) · [mat2.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-104) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c3f3e38929f839a).

  <a id="reading-method-capi_9c3f3e38929f839a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15392)

  Учитывая array mat2 (матов), сделайте каждую матрицу единичной матрицей.

  **Форма вызова [`glm_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15392):**

  ```lm2
  math.linear\cglm\mat2_identity_array(input_mats input_count)
  ```

  **Реализация в заголовке:** [mat2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-117) · [LMX adapter: math.lm2:15379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15379)

  Источник: [mat2.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-109) · [LMX adapter: math.lm2:15379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15379) · [mat2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-117) · [LMX adapter: math.lm2:15379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15379)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2324c107c4a6d6c).

  <a id="reading-method-capi_b2324c107c4a6d6c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11719)

  Инвертируйте mat2 (mat) и сохраните в mat2 (dest).

  **Форма вызова [`glm_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11719):**

  ```lm2
  math.linear\cglm\mat2_inv(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-255) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688)

  Источник: [mat2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-247) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688) · [mat2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-255) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dddcf16b32c43759).

  <a id="reading-method-capi_dddcf16b32c43759"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_make`](../../docs/core_catalog/bindings/math.lm2#L12817)

  Создайте mat2 (dest) из pointer (src).

  **Форма вызова [`glm_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L12817):**

  ```lm2
  math.linear\cglm\mat2_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-67) · [LMX adapter: math.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12804)

  Источник: [mat2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-59) · [LMX adapter: math.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12804) · [mat2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-67) · [LMX adapter: math.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12804)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f99e2c1c4d89a026).

  <a id="reading-method-capi_f99e2c1c4d89a026"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11620)

  Умножьте mat2 (m1) на mat2 (m2) и сохраните в mat2 (dest).

  **Пример из документации:**

  ```c
  mat2 m = GLM_MAT2_IDENTITY_INIT;
  glm_mat2_mul(m, m, m);
  ```

  **Форма вызова [`glm_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11620):**

  ```lm2
  math.linear\cglm\mat2_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Матрицы m1, m2 и dest могут быть одной и той же матрицей, можно написать так:

  </details>

  **Реализация в заголовке:** [mat2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-154) · [LMX adapter: math.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11606)

  Источник: [mat2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-138) · [LMX adapter: math.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11606) · [mat2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-154) · [LMX adapter: math.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11606)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4a8802fe7ec36935).

  <a id="reading-method-capi_4a8802fe7ec36935"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15412)

  Умножьте mat2 (m) на vec2 (v) и сохраните в vec2 (dest).

  **Форма вызова [`glm_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15412):**

  ```lm2
  math.linear\cglm\mat2_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-183) · [LMX adapter: math.lm2:15397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15397)

  Источник: [mat2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-174) · [LMX adapter: math.lm2:15397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15397) · [mat2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-183) · [LMX adapter: math.lm2:15397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15397)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58911dee7d4762f3).

  <a id="reading-method-capi_58911dee7d4762f3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_print`](../../docs/core_catalog/bindings/math.lm2#L15317)

  **Форма вызова [`glm_mat2_print`](../../docs/core_catalog/bindings/math.lm2#L15317):**

  ```lm2
  math.linear\cglm\mat2_print(input_matrix input_ostream)
  ```

  **Реализация в заголовке:** [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-205) · [LMX adapter: math.lm2:15311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15311)

  Источник: [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-205) · [LMX adapter: math.lm2:15311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15311) · [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-205) · [LMX adapter: math.lm2:15311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15311)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c614710fd9d2732c).

  <a id="reading-method-capi_c614710fd9d2732c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19712)

  Помощник для R (вектор-строка) * M (матрица) * C (вектор-столбец)

  **Результат:** [out] Скалярное значение (float, 1x1)

  **Форма вызова [`glm_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19712):**

  ```lm2
  math.linear\cglm\mat2_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  rmc означает Строка * Матрица * Столбец.

  результат является скалярным, поскольку M * C = ResC (1x2, вектор-столбец), тогда если вы возьмете dot_product(R (2x1), ResC (1x2)) = скалярное значение.

  </details>

  **Реализация в заголовке:** [mat2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-357) · [LMX adapter: math.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19694)

  Источник: [mat2.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-341) · [LMX adapter: math.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19694) · [mat2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-357) · [LMX adapter: math.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19694)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_634e72baf195f76a).

  <a id="reading-method-capi_634e72baf195f76a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15335)

  Умножьте mat2 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15335):**

  ```lm2
  math.linear\cglm\mat2_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat2.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-231) · [LMX adapter: math.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15322)

  Источник: [mat2.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-223) · [LMX adapter: math.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15322) · [mat2.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-231) · [LMX adapter: math.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15322)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91ebbcd728aceeef).

  <a id="reading-method-capi_91ebbcd728aceeef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15355)

  Поменяйте местами два столбца в mat2 (mat) и сохраните в той же матрице.

  **Форма вызова [`glm_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15355):**

  ```lm2
  math.linear\cglm\mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация в заголовке:** [mat2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-277) · [LMX adapter: math.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15340)

  Источник: [mat2.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-268) · [LMX adapter: math.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15340) · [mat2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-277) · [LMX adapter: math.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15340)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_50e23d03ca4ba551).

  <a id="reading-method-capi_50e23d03ca4ba551"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15374)

  Поменяйте местами две строки в mat2 (mat) и сохраните в той же матрице.

  **Форма вызова [`glm_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15374):**

  ```lm2
  math.linear\cglm\mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация в заголовке:** [mat2.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-299) · [LMX adapter: math.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15359)

  Источник: [mat2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-290) · [LMX adapter: math.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15359) · [mat2.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-299) · [LMX adapter: math.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15359)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9f63c908e34a042).

  <a id="reading-method-capi_a9f63c908e34a042"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11648)

  Возвращает трассировку матрицы. Что такое:

  **Результат:** [out] трассировка mat2 (float)

  **Форма вызова [`glm_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11648):**

  ```lm2
  math.linear\cglm\mat2_trace(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Сумма элементов главной диагонали от верхнего левого угла до нижнего правого угла.

  </details>

  **Реализация в заголовке:** [mat2.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-337) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11624)

  Источник: [mat2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-325) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11624) · [mat2.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-337) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11624)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93825e947b21246f).

  <a id="reading-method-capi_93825e947b21246f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11678)

  Транспонируйте mat2 (m) и сохраните результат в той же матрице.

  **Форма вызова [`glm_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11678):**

  ```lm2
  math.linear\cglm\mat2_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat2.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-216) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652)

  Источник: [mat2.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-209) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652) · [mat2.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-216) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_417a4aa4f556ebce).

  <a id="reading-method-capi_417a4aa4f556ebce"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11726)

  Транспонируйте mat2 (mat) и сохраните в mat2 (dest).

  **Форма вызова [`glm_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11726):**

  ```lm2
  math.linear\cglm\mat2_transpose_to(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-196) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688)

  Источник: [mat2.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-188) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688) · [mat2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-196) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6da6653c48598bc3).

  <a id="reading-method-capi_6da6653c48598bc3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L11684)

  Обнулите mat2 (м).

  **Форма вызова [`glm_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L11684):**

  ```lm2
  math.linear\cglm\mat2_zero(input_m)
  ```

  **Реализация в заголовке:** [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-133) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652)

  Источник: [mat2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-126) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652) · [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=ru#line-133) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e4f19bf58330250b).

  <a id="reading-method-capi_e4f19bf58330250b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L11693)

  **Форма вызова [`glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L11693):**

  ```lm2
  math.linear\cglm\glmc_mat2_copy(input_mat input_dest)
  ```

  **Реализация C:** [mat2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-19)

  Источник: [mat2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-22) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688) · [mat2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7bd561aa40736ac).

  <a id="reading-method-capi_b7bd561aa40736ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11629)

  **Форма вызова [`glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11629):**

  ```lm2
  math.linear\cglm\glmc_mat2_det(input_m)
  ```

  **Реализация C:** [mat2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-91)

  Источник: [mat2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-74) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11624) · [mat2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af4afefffc387157).

  <a id="reading-method-capi_af4afefffc387157"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L11656)

  **Форма вызова [`glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L11656):**

  ```lm2
  math.linear\cglm\glmc_mat2_identity(input_m)
  ```

  **Реализация C:** [mat2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-25)

  Источник: [mat2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-26) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652) · [mat2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_adeac3dd48300e22).

  <a id="reading-method-capi_adeac3dd48300e22"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15385)

  **Форма вызова [`glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15385):**

  ```lm2
  math.linear\cglm\glmc_mat2_identity_array(input_mats input_count)
  ```

  **Реализация C:** [mat2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-31)

  Источник: [mat2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-30) · [LMX adapter: math.lm2:15379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15379) · [mat2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_83f9238c645af402).

  <a id="reading-method-capi_83f9238c645af402"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11699)

  **Форма вызова [`glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11699):**

  ```lm2
  math.linear\cglm\glmc_mat2_inv(input_mat input_dest)
  ```

  **Реализация C:** [mat2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-73)

  Источник: [mat2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-58) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688) · [mat2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_874ac504dc20b2d7).

  <a id="reading-method-capi_874ac504dc20b2d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L12810)

  **Форма вызова [`glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L12810):**

  ```lm2
  math.linear\cglm\glmc_mat2_make(input_src input_dest)
  ```

  **Реализация C:** [mat2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-13)

  Источник: [mat2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-18) · [LMX adapter: math.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12804) · [mat2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a3a5e692150c5595).

  <a id="reading-method-capi_a3a5e692150c5595"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11612)

  **Форма вызова [`glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11612):**

  ```lm2
  math.linear\cglm\glmc_mat2_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-43)

  Источник: [mat2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-38) · [LMX adapter: math.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11606) · [mat2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_438a6c54540ced63).

  <a id="reading-method-capi_438a6c54540ced63"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15404)

  **Форма вызова [`glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15404):**

  ```lm2
  math.linear\cglm\glmc_mat2_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-49)

  Источник: [mat2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-42) · [LMX adapter: math.lm2:15397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15397) · [mat2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93990afef9a656a3).

  <a id="reading-method-capi_93990afef9a656a3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19703)

  **Форма вызова [`glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19703):**

  ```lm2
  math.linear\cglm\glmc_mat2_rmc(input_r input_m input_c)
  ```

  **Реализация C:** [mat2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-103)

  Источник: [mat2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-78) · [LMX adapter: math.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19694) · [mat2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9be60d9dea4dafb3).

  <a id="reading-method-capi_9be60d9dea4dafb3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15328)

  **Форма вызова [`glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15328):**

  ```lm2
  math.linear\cglm\glmc_mat2_scale(input_m input_s)
  ```

  **Реализация C:** [mat2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-67)

  Источник: [mat2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-54) · [LMX adapter: math.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15322) · [mat2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0eaec5229288133e).

  <a id="reading-method-capi_0eaec5229288133e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15347)

  **Форма вызова [`glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15347):**

  ```lm2
  math.linear\cglm\glmc_mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация C:** [mat2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-79)

  Источник: [mat2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-62) · [LMX adapter: math.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15340) · [mat2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36b586c2af6f5616).

  <a id="reading-method-capi_36b586c2af6f5616"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15366)

  **Форма вызова [`glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15366):**

  ```lm2
  math.linear\cglm\glmc_mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация C:** [mat2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-85)

  Источник: [mat2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-66) · [LMX adapter: math.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15359) · [mat2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a52d6324415fd947).

  <a id="reading-method-capi_a52d6324415fd947"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11634)

  **Форма вызова [`glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11634):**

  ```lm2
  math.linear\cglm\glmc_mat2_trace(input_m)
  ```

  **Реализация C:** [mat2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-97)

  Источник: [mat2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-70) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11624) · [mat2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aefa6e6f419d2bf).

  <a id="reading-method-capi_9aefa6e6f419d2bf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11661)

  **Форма вызова [`glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11661):**

  ```lm2
  math.linear\cglm\glmc_mat2_transpose(input_m)
  ```

  **Реализация C:** [mat2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-61)

  Источник: [mat2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-50) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652) · [mat2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0494805f5214cfd3).

  <a id="reading-method-capi_0494805f5214cfd3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11705)

  **Форма вызова [`glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11705):**

  ```lm2
  math.linear\cglm\glmc_mat2_transpose_to(input_mat input_dest)
  ```

  **Реализация C:** [mat2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-55)

  Источник: [mat2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-46) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11688) · [mat2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d1a203f86ec8e9d).

  <a id="reading-method-capi_8d1a203f86ec8e9d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L11666)

  **Форма вызова [`glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L11666):**

  ```lm2
  math.linear\cglm\glmc_mat2_zero(input_m)
  ```

  **Реализация C:** [mat2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-37)

  Источник: [mat2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=ru#line-34) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11652) · [mat2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25fefc31a227158f).

  <a id="reading-method-capi_25fefc31a227158f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L11601)

  Возвращает mat2s(r) из pointer (src).

  **Результат:** [out] r — mat2s, созданный из raw pointer.

  **Форма вызова [`glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L11601):**

  ```lm2
  math.linear\cglm\glms_mat2_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (14)</summary>

  - [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-57) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-81) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-95) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-111) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-133) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-148) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-162) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-176) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-189) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-205) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-220) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-234) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-250) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)
  - [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-270) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)

  </details>

  Источник: [mat2.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-49) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593) · [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-57) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11593)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b59347749de576ef).

  <a id="reading-method-capi_b59347749de576ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11760)

  **Форма вызова [`glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11760):**

  ```lm2
  math.linear\cglm\glms_mat2_det(input_m)
  ```

  **Реализация в заголовке:** [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-234) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11755)

  Источник: [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-234) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11755) · [mat2.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-228) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11755)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c0cfff768c4a8079).

  <a id="reading-method-capi_c0cfff768c4a8079"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L23828)

  **Форма вызова [`glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L23828):**

  ```lm2
  math.linear\cglm\glms_mat2_identity()
  ```

  **Реализация в заголовке:** [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-81) · [LMX adapter: math.lm2:23823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23823)

  Источник: [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-81) · [LMX adapter: math.lm2:23823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23823)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0942bffae92199d7).

  <a id="reading-method-capi_0942bffae92199d7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15462)

  **Форма вызова [`glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15462):**

  ```lm2
  math.linear\cglm\glms_mat2_identity_array(input_mats input_count)
  ```

  **Реализация в заголовке:** [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-95) · [LMX adapter: math.lm2:15454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15454)

  Источник: [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-95) · [LMX adapter: math.lm2:15454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15454) · [mat2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-91) · [LMX adapter: math.lm2:15454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15454)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b80bc6bdb72d3021).

  <a id="reading-method-capi_b80bc6bdb72d3021"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11736)

  **Форма вызова [`glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11736):**

  ```lm2
  math.linear\cglm\glms_mat2_inv(input_m)
  ```

  **Реализация в заголовке:** [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-189) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11731)

  Источник: [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-189) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11731) · [mat2.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-184) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11731)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f10b30359ae66aa1).

  <a id="reading-method-capi_f10b30359ae66aa1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L8667)

  **Форма вызова [`glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L8667):**

  ```lm2
  math.linear\cglm\glms_mat2_make(input_src)
  ```

  **Реализация в заголовке:** [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-57) · [LMX adapter: math.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8661)

  Источник: [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-57) · [LMX adapter: math.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8661) · [mat2.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-52) · [LMX adapter: math.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8661)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a8ccfbc01c91d9ac).

  <a id="reading-method-capi_a8ccfbc01c91d9ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11751)

  **Форма вызова [`glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11751):**

  ```lm2
  math.linear\cglm\glms_mat2_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-133) · [LMX adapter: math.lm2:11745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11745)

  Источник: [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-133) · [LMX adapter: math.lm2:11745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11745) · [mat2.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-127) · [LMX adapter: math.lm2:11745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11745)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c79adfab5cd4d3f2).

  <a id="reading-method-capi_c79adfab5cd4d3f2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15475)

  **Форма вызова [`glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15475):**

  ```lm2
  math.linear\cglm\glms_mat2_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-148) · [LMX adapter: math.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15467)

  Источник: [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-148) · [LMX adapter: math.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15467) · [mat2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-142) · [LMX adapter: math.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15467)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9aeb644e7b519a05).

  <a id="reading-method-capi_9aeb644e7b519a05"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19971)

  **Форма вызова [`glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19971):**

  ```lm2
  math.linear\cglm\glms_mat2_rmc(input_r input_m input_c)
  ```

  **Реализация в заголовке:** [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-270) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19960)

  Источник: [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-270) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19960) · [mat2.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-264) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19960)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aef56ae6006b93bb).

  <a id="reading-method-capi_aef56ae6006b93bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15424)

  **Форма вызова [`glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15424):**

  ```lm2
  math.linear\cglm\glms_mat2_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-176) · [LMX adapter: math.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15417)

  Источник: [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-176) · [LMX adapter: math.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15417) · [mat2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-170) · [LMX adapter: math.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15417)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3e496a98d01c783).

  <a id="reading-method-capi_f3e496a98d01c783"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15437)

  **Форма вызова [`glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15437):**

  ```lm2
  math.linear\cglm\glms_mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация в заголовке:** [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-205) · [LMX adapter: math.lm2:15429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15429)

  Источник: [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-205) · [LMX adapter: math.lm2:15429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15429) · [mat2.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-199) · [LMX adapter: math.lm2:15429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15429)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f62c04dd8d9e8721).

  <a id="reading-method-capi_f62c04dd8d9e8721"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15449)

  **Форма вызова [`glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15449):**

  ```lm2
  math.linear\cglm\glms_mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация в заголовке:** [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-220) · [LMX adapter: math.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15441)

  Источник: [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-220) · [LMX adapter: math.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15441) · [mat2.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-213) · [LMX adapter: math.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15441)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5fbf08b23d9bcb94).

  <a id="reading-method-capi_5fbf08b23d9bcb94"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11765)

  **Форма вызова [`glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11765):**

  ```lm2
  math.linear\cglm\glms_mat2_trace(input_m)
  ```

  **Реализация в заголовке:** [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-250) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11755)

  Источник: [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-250) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11755) · [mat2.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-244) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11755)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1f48a405ab94c12).

  <a id="reading-method-capi_b1f48a405ab94c12"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11741)

  **Форма вызова [`glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11741):**

  ```lm2
  math.linear\cglm\glms_mat2_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-162) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11731)

  Источник: [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-162) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11731) · [mat2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-157) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11731)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7f60f74d1b29d98d).

  <a id="reading-method-capi_7f60f74d1b29d98d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L23833)

  **Форма вызова [`glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L23833):**

  ```lm2
  math.linear\cglm\glms_mat2_zero()
  ```

  **Реализация в заголовке:** [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-111) · [LMX adapter: math.lm2:23823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23823)

  Источник: [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=ru#line-111) · [LMX adapter: math.lm2:23823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23823)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bd7873c62219cc3e).

  <a id="reading-method-capi_bd7873c62219cc3e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-rectangular"></a>
### Прямоугольные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |

- [`math.linear\mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11796)

  Скопируйте mat2x3 (src) в mat2x3 (dest).

  **Форма вызова [`glm_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11796):**

  ```lm2
  math.linear\cglm\mat2x3_copy(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat2x3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-41) · [LMX adapter: math.lm2:11784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11784)

  Источник: [mat2x3.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-33) · [LMX adapter: math.lm2:11784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11784) · [mat2x3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-41) · [LMX adapter: math.lm2:11784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11784)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cc26f4f38d5d23d).

  <a id="reading-method-capi_7cc26f4f38d5d23d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L12835)

  Создайте mat2x3 (dest) из pointer (src).

  **Форма вызова [`glm_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L12835):**

  ```lm2
  math.linear\cglm\mat2x3_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat2x3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-66) · [LMX adapter: math.lm2:12822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12822)

  Источник: [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-58) · [LMX adapter: math.lm2:12822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12822) · [mat2x3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-66) · [LMX adapter: math.lm2:12822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12822)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00d63175fe8b9701).

  <a id="reading-method-capi_00d63175fe8b9701"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15532)

  Умножьте mat2x3 (m1) на mat3x2 (m2) и сохраните в mat3 (dest).

  **Пример из документации:**

  ```c
  glm_mat2x3_mul(mat2x3, mat3x2, mat3);
  ```

  **Форма вызова [`glm_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15532):**

  ```lm2
  math.linear\cglm\mat2x3_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация в заголовке:** [mat2x3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-89) · [LMX adapter: math.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15516)

  Источник: [mat2x3.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-76) · [LMX adapter: math.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15516) · [mat2x3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-89) · [LMX adapter: math.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15516)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0fab656baeaa16c6).

  <a id="reading-method-capi_0fab656baeaa16c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15553)

  Умножьте mat2x3 (m) на vec2 (v) и сохраните в vec3 (dest).

  **Форма вызова [`glm_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15553):**

  ```lm2
  math.linear\cglm\mat2x3_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat2x3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-119) · [LMX adapter: math.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15537)

  Источник: [mat2x3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-110) · [LMX adapter: math.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15537) · [mat2x3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-119) · [LMX adapter: math.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15537)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7fbd0e718f30184).

  <a id="reading-method-capi_b7fbd0e718f30184"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15493)

  Умножьте mat2x3 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15493):**

  ```lm2
  math.linear\cglm\mat2x3_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat2x3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-149) · [LMX adapter: math.lm2:15480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15480)

  Источник: [mat2x3.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-141) · [LMX adapter: math.lm2:15480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15480) · [mat2x3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-149) · [LMX adapter: math.lm2:15480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15480)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c86efd9320dfe1ed).

  <a id="reading-method-capi_c86efd9320dfe1ed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L15511)

  Транспонируйте mat2x3 (src) и сохраните в mat3x2 (dest).

  **Форма вызова [`glm_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L15511):**

  ```lm2
  math.linear\cglm\mat2x3_transpose(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat2x3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-135) · [LMX adapter: math.lm2:15498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15498)

  Источник: [mat2x3.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-127) · [LMX adapter: math.lm2:15498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15498) · [mat2x3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-135) · [LMX adapter: math.lm2:15498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15498)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aacbab178783b73e).

  <a id="reading-method-capi_aacbab178783b73e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11780)

  Обнулить mat2x3 (m).

  **Форма вызова [`glm_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11780):**

  ```lm2
  math.linear\cglm\mat2x3_zero(input_m)
  ```

  **Реализация в заголовке:** [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-53) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11770)

  Источник: [mat2x3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-46) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11770) · [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=ru#line-53) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11770)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_395fc787ae547083).

  <a id="reading-method-capi_395fc787ae547083"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L11837)

  Скопируйте mat2x4 (src) в mat2x4 (dest).

  **Форма вызова [`glm_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L11837):**

  ```lm2
  math.linear\cglm\mat2x4_copy(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-42) · [LMX adapter: math.lm2:11825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11825)

  Источник: [mat2x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-34) · [LMX adapter: math.lm2:11825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11825) · [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-42) · [LMX adapter: math.lm2:11825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11825)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_869965dbef194194).

  <a id="reading-method-capi_869965dbef194194"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L12853)

  Создайте mat2x4 (dest) из pointer (src).

  **Форма вызова [`glm_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L12853):**

  ```lm2
  math.linear\cglm\mat2x4_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat2x4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-67) · [LMX adapter: math.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12840)

  Источник: [mat2x4.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-59) · [LMX adapter: math.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12840) · [mat2x4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-67) · [LMX adapter: math.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12840)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_63e37dea0c3b288f).

  <a id="reading-method-capi_63e37dea0c3b288f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15650)

  Умножьте mat2x4 (m1) на mat4x2 (m2) и сохраните в mat4 (dest).

  **Пример из документации:**

  ```c
  glm_mat2x4_mul(mat2x4, mat4x2, mat4);
  ```

  **Форма вызова [`glm_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15650):**

  ```lm2
  math.linear\cglm\mat2x4_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация в заголовке:** [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-92) · [LMX adapter: math.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15634)

  Источник: [mat2x4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-79) · [LMX adapter: math.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15634) · [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-92) · [LMX adapter: math.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15634)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1cef7bab150ea43c).

  <a id="reading-method-capi_1cef7bab150ea43c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15671)

  Умножьте mat2x4 (m) на vec2 (v) и сохраните в vec4 (dest).

  **Форма вызова [`glm_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15671):**

  ```lm2
  math.linear\cglm\mat2x4_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat2x4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-131) · [LMX adapter: math.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15655)

  Источник: [mat2x4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-122) · [LMX adapter: math.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15655) · [mat2x4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-131) · [LMX adapter: math.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15655)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8cdf0a3cc5a8a11).

  <a id="reading-method-capi_c8cdf0a3cc5a8a11"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15611)

  Умножьте mat2x4 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15611):**

  ```lm2
  math.linear\cglm\mat2x4_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat2x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-163) · [LMX adapter: math.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15598)

  Источник: [mat2x4.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-155) · [LMX adapter: math.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15598) · [mat2x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-163) · [LMX adapter: math.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15598)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0a8b65f7a27230f0).

  <a id="reading-method-capi_0a8b65f7a27230f0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L15629)

  Транспонируйте mat2x4 (src) и сохраните в mat4x2 (dest).

  **Форма вызова [`glm_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L15629):**

  ```lm2
  math.linear\cglm\mat2x4_transpose(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat2x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-148) · [LMX adapter: math.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15616)

  Источник: [mat2x4.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-140) · [LMX adapter: math.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15616) · [mat2x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-148) · [LMX adapter: math.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15616)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e832cbec0397df7).

  <a id="reading-method-capi_2e832cbec0397df7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L11821)

  Обнулить mat2x4 (m).

  **Форма вызова [`glm_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L11821):**

  ```lm2
  math.linear\cglm\mat2x4_zero(input_m)
  ```

  **Реализация в заголовке:** [mat2x4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-54) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11811)

  Источник: [mat2x4.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-47) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11811) · [mat2x4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=ru#line-54) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11811)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a45618ea874ad5ea).

  <a id="reading-method-capi_a45618ea874ad5ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12086)

  Скопируйте mat3x2 (src) в mat3x2 (dest).

  **Форма вызова [`glm_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12086):**

  ```lm2
  math.linear\cglm\mat3x2_copy(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat3x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-41) · [LMX adapter: math.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12074)

  Источник: [mat3x2.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-33) · [LMX adapter: math.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12074) · [mat3x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-41) · [LMX adapter: math.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12074)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c15e5a293fd5fea9).

  <a id="reading-method-capi_c15e5a293fd5fea9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L12889)

  Создайте mat3x2 (dest) из pointer (src).

  **Форма вызова [`glm_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L12889):**

  ```lm2
  math.linear\cglm\mat3x2_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat3x2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-67) · [LMX adapter: math.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12876)

  Источник: [mat3x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-59) · [LMX adapter: math.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12876) · [mat3x2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-67) · [LMX adapter: math.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12876)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fd2ca841b95b3ad1).

  <a id="reading-method-capi_fd2ca841b95b3ad1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16342)

  Умножьте mat3x2 (m1) на mat2x3 (m2) и сохраните в mat2 (dest).

  **Пример из документации:**

  ```c
  glm_mat3x2_mul(mat3x2, mat2x3, mat2);
  ```

  **Форма вызова [`glm_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16342):**

  ```lm2
  math.linear\cglm\mat3x2_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация в заголовке:** [mat3x2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-91) · [LMX adapter: math.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16326)

  Источник: [mat3x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-78) · [LMX adapter: math.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16326) · [mat3x2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-91) · [LMX adapter: math.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16326)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4e42a53e227ec464).

  <a id="reading-method-capi_4e42a53e227ec464"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16363)

  Умножьте mat3x2 (m) на vec3 (v) и сохраните в vec2 (dest).

  **Форма вызова [`glm_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16363):**

  ```lm2
  math.linear\cglm\mat3x2_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-115) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16347)

  Источник: [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-106) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16347) · [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-115) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16347)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3eaa33fd789add7c).

  <a id="reading-method-capi_3eaa33fd789add7c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16303)

  Умножьте mat3x2 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16303):**

  ```lm2
  math.linear\cglm\mat3x2_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat3x2.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-143) · [LMX adapter: math.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16290)

  Источник: [mat3x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-135) · [LMX adapter: math.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16290) · [mat3x2.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-143) · [LMX adapter: math.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16290)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_18c603244b1e8e81).

  <a id="reading-method-capi_18c603244b1e8e81"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16321)

  Транспонируйте mat3x2 (src) и сохраните в mat2x3 (dest).

  **Форма вызова [`glm_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16321):**

  ```lm2
  math.linear\cglm\mat3x2_transpose(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat3x2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-130) · [LMX adapter: math.lm2:16308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16308)

  Источник: [mat3x2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-122) · [LMX adapter: math.lm2:16308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16308) · [mat3x2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-130) · [LMX adapter: math.lm2:16308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16308)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91ebee91f687a369).

  <a id="reading-method-capi_91ebee91f687a369"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12070)

  Обнулите mat3x2 (м).

  **Форма вызова [`glm_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12070):**

  ```lm2
  math.linear\cglm\mat3x2_zero(input_m)
  ```

  **Реализация в заголовке:** [mat3x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-54) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12060)

  Источник: [mat3x2.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-47) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12060) · [mat3x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=ru#line-54) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12060)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91b9951f82e50e3d).

  <a id="reading-method-capi_91b9951f82e50e3d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12127)

  Скопируйте mat3x4 (src) в mat3x4 (dest).

  **Форма вызова [`glm_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12127):**

  ```lm2
  math.linear\cglm\mat3x4_copy(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat3x4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-43) · [LMX adapter: math.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12115)

  Источник: [mat3x4.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-35) · [LMX adapter: math.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12115) · [mat3x4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-43) · [LMX adapter: math.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54a95d67d2df790f).

  <a id="reading-method-capi_54a95d67d2df790f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L12907)

  Создайте mat3x4 (dest) из pointer (src).

  **Форма вызова [`glm_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L12907):**

  ```lm2
  math.linear\cglm\mat3x4_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat3x4.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-69) · [LMX adapter: math.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12894)

  Источник: [mat3x4.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-61) · [LMX adapter: math.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12894) · [mat3x4.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-69) · [LMX adapter: math.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12894)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_077fd918ec3c7545).

  <a id="reading-method-capi_077fd918ec3c7545"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16460)

  Умножьте mat3x4 (m1) на mat4x3 (m2) и сохраните в mat4 (dest).

  **Пример из документации:**

  ```c
  glm_mat3x4_mul(mat3x4, mat4x3, mat4);
  ```

  **Форма вызова [`glm_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16460):**

  ```lm2
  math.linear\cglm\mat3x4_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация в заголовке:** [mat3x4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-99) · [LMX adapter: math.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16444)

  Источник: [mat3x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-86) · [LMX adapter: math.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16444) · [mat3x4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-99) · [LMX adapter: math.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16444)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_758ee3a8a1f096e3).

  <a id="reading-method-capi_758ee3a8a1f096e3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16481)

  Умножьте mat3x4 (m) на vec3 (v) и сохраните в vec4 (dest).

  **Форма вызова [`glm_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16481):**

  ```lm2
  math.linear\cglm\mat3x4_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat3x4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-139) · [LMX adapter: math.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16465)

  Источник: [mat3x4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-130) · [LMX adapter: math.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16465) · [mat3x4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-139) · [LMX adapter: math.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16465)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_54f06cf25474b22b).

  <a id="reading-method-capi_54f06cf25474b22b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16421)

  Умножьте mat3x4 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16421):**

  ```lm2
  math.linear\cglm\mat3x4_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat3x4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-171) · [LMX adapter: math.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16408)

  Источник: [mat3x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-163) · [LMX adapter: math.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16408) · [mat3x4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-171) · [LMX adapter: math.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16408)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66d66bfd0db850cb).

  <a id="reading-method-capi_66d66bfd0db850cb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16439)

  Транспонируйте mat3x4 (src) и сохраните в mat4x3 (dest).

  **Форма вызова [`glm_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16439):**

  ```lm2
  math.linear\cglm\mat3x4_transpose(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat3x4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-156) · [LMX adapter: math.lm2:16426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16426)

  Источник: [mat3x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-148) · [LMX adapter: math.lm2:16426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16426) · [mat3x4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-156) · [LMX adapter: math.lm2:16426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16426)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9bf341b899f730c8).

  <a id="reading-method-capi_9bf341b899f730c8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12111)

  Обнулите mat3x4 (m).

  **Форма вызова [`glm_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12111):**

  ```lm2
  math.linear\cglm\mat3x4_zero(input_m)
  ```

  **Реализация в заголовке:** [mat3x4.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-56) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12101)

  Источник: [mat3x4.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-49) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12101) · [mat3x4.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=ru#line-56) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12101)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ec1da40543064d67).

  <a id="reading-method-capi_ec1da40543064d67"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12748)

  Скопируйте mat4x2 (src) в mat4x2 (dest).

  **Форма вызова [`glm_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12748):**

  ```lm2
  math.linear\cglm\mat4x2_copy(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat4x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-41) · [LMX adapter: math.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12736)

  Источник: [mat4x2.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-33) · [LMX adapter: math.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12736) · [mat4x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-41) · [LMX adapter: math.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12736)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b88cdb54d7bed9d).

  <a id="reading-method-capi_5b88cdb54d7bed9d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L12943)

  Создайте mat4x2 (dest) из pointer (src).

  **Форма вызова [`glm_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L12943):**

  ```lm2
  math.linear\cglm\mat4x2_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat4x2.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-68) · [LMX adapter: math.lm2:12930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12930)

  Источник: [mat4x2.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-60) · [LMX adapter: math.lm2:12930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12930) · [mat4x2.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-68) · [LMX adapter: math.lm2:12930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12930)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5d4357ff05246cad).

  <a id="reading-method-capi_5d4357ff05246cad"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19124)

  Умножьте mat4x2 (m1) на mat2x4 (m2) и сохраните в mat2 (dest).

  **Пример из документации:**

  ```c
  glm_mat4x2_mul(mat4x2, mat2x4, mat2);
  ```

  **Форма вызова [`glm_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19124):**

  ```lm2
  math.linear\cglm\mat4x2_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация в заголовке:** [mat4x2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-95) · [LMX adapter: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108)

  Источник: [mat4x2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-82) · [LMX adapter: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108) · [mat4x2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-95) · [LMX adapter: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_291e523f41d01abf).

  <a id="reading-method-capi_291e523f41d01abf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19145)

  Умножьте mat4x2 (m) на vec4 (v) и сохраните в vec2 (dest).

  **Форма вызова [`glm_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19145):**

  ```lm2
  math.linear\cglm\mat4x2_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat4x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-120) · [LMX adapter: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129)

  Источник: [mat4x2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-111) · [LMX adapter: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129) · [mat4x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-120) · [LMX adapter: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4fa55b78f0157dc8).

  <a id="reading-method-capi_4fa55b78f0157dc8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19081)

  Умножьте mat4x2 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19081):**

  ```lm2
  math.linear\cglm\mat4x2_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat4x2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-148) · [LMX adapter: math.lm2:19068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19068)

  Источник: [mat4x2.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-140) · [LMX adapter: math.lm2:19068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19068) · [mat4x2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-148) · [LMX adapter: math.lm2:19068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19068)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_21c4411e6101f384).

  <a id="reading-method-capi_21c4411e6101f384"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19093)

  Транспонируйте mat4x2 (src) и сохраните в mat2x4 (dest).

  **Форма вызова [`glm_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19093):**

  ```lm2
  math.linear\cglm\mat4x2_transpose(input_m input_dest)
  ```

  **Реализация в заголовке:** [mat4x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-135) · [LMX adapter: math.lm2:19086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19086)

  Источник: [mat4x2.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-127) · [LMX adapter: math.lm2:19086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19086) · [mat4x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-135) · [LMX adapter: math.lm2:19086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19086)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd9049287cd943c3).

  <a id="reading-method-capi_dd9049287cd943c3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12732)

  Обнулите mat4x2 (м).

  **Форма вызова [`glm_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12732):**

  ```lm2
  math.linear\cglm\mat4x2_zero(input_m)
  ```

  **Реализация в заголовке:** [mat4x2.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-55) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12722)

  Источник: [mat4x2.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-48) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12722) · [mat4x2.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=ru#line-55) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12722)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57c81069eca5413e).

  <a id="reading-method-capi_57c81069eca5413e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12789)

  Скопируйте mat4x3 (src) в mat4x3 (dest).

  **Форма вызова [`glm_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12789):**

  ```lm2
  math.linear\cglm\mat4x3_copy(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-42) · [LMX adapter: math.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12777)

  Источник: [mat4x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-34) · [LMX adapter: math.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12777) · [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-42) · [LMX adapter: math.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12777)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d893df9b900af85c).

  <a id="reading-method-capi_d893df9b900af85c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L12961)

  Создайте mat4x3 (dest) из pointer (src).

  **Форма вызова [`glm_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L12961):**

  ```lm2
  math.linear\cglm\mat4x3_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat4x3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-69) · [LMX adapter: math.lm2:12948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12948)

  Источник: [mat4x3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-61) · [LMX adapter: math.lm2:12948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12948) · [mat4x3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-69) · [LMX adapter: math.lm2:12948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12948)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d7d74ae6dd7d88bd).

  <a id="reading-method-capi_d7d74ae6dd7d88bd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19242)

  Умножьте mat4x3 (m1) на mat3x4 (m2) и сохраните в mat3 (dest).

  **Пример из документации:**

  ```c
  glm_mat4x3_mul(mat4x3, mat3x4, mat3);
  ```

  **Форма вызова [`glm_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19242):**

  ```lm2
  math.linear\cglm\mat4x3_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация в заголовке:** [mat4x3.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-100) · [LMX adapter: math.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19226)

  Источник: [mat4x3.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-87) · [LMX adapter: math.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19226) · [mat4x3.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-100) · [LMX adapter: math.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19226)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed22010a4e210767).

  <a id="reading-method-capi_ed22010a4e210767"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19263)

  Умножьте mat4x3 (m) на vec4 (v) и сохраните в vec3 (dest).

  **Форма вызова [`glm_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19263):**

  ```lm2
  math.linear\cglm\mat4x3_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat4x3.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-132) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  Источник: [mat4x3.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-123) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247) · [mat4x3.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-132) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a7ee84123b7a17a).

  <a id="reading-method-capi_6a7ee84123b7a17a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19203)

  Умножьте mat4x3 (m) на скалярную константу (s).

  **Форма вызова [`glm_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19203):**

  ```lm2
  math.linear\cglm\mat4x3_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat4x3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-162) · [LMX adapter: math.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19190)

  Источник: [mat4x3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-154) · [LMX adapter: math.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19190) · [mat4x3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-162) · [LMX adapter: math.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19190)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8cce4fac7dbcd63).

  <a id="reading-method-capi_c8cce4fac7dbcd63"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19221)

  Транспонируйте mat4x3 (src) и сохраните в mat3x4 (dest).

  **Форма вызова [`glm_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19221):**

  ```lm2
  math.linear\cglm\mat4x3_transpose(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat4x3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-148) · [LMX adapter: math.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19208)

  Источник: [mat4x3.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-140) · [LMX adapter: math.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19208) · [mat4x3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-148) · [LMX adapter: math.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a55863dd00667228).

  <a id="reading-method-capi_a55863dd00667228"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12773)

  Обнулите mat4x3 (м).

  **Форма вызова [`glm_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12773):**

  ```lm2
  math.linear\cglm\mat4x3_zero(input_m)
  ```

  **Реализация в заголовке:** [mat4x3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-56) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12763)

  Источник: [mat4x3.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-49) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12763) · [mat4x3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=ru#line-56) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12763)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_59ccb4fad49c69d4).

  <a id="reading-method-capi_59ccb4fad49c69d4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11789)

  **Форма вызова [`glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11789):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_copy(input_src input_dest)
  ```

  **Реализация C:** [mat2x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-13)

  Источник: [mat2x3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=ru#line-18) · [LMX adapter: math.lm2:11784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11784) · [mat2x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_671769b4484fe302).

  <a id="reading-method-capi_671769b4484fe302"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L12828)

  **Форма вызова [`glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L12828):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_make(input_src input_dest)
  ```

  **Реализация C:** [mat2x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-25)

  Источник: [mat2x3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=ru#line-26) · [LMX adapter: math.lm2:12822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12822) · [mat2x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_91512155a8df7e99).

  <a id="reading-method-capi_91512155a8df7e99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15524)

  **Форма вызова [`glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15524):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat2x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-31)

  Источник: [mat2x3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=ru#line-30) · [LMX adapter: math.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15516) · [mat2x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e746da63cc56c528).

  <a id="reading-method-capi_e746da63cc56c528"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15545)

  **Форма вызова [`glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15545):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat2x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-37)

  Источник: [mat2x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=ru#line-34) · [LMX adapter: math.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15537) · [mat2x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dcec8ccb272f8df4).

  <a id="reading-method-capi_dcec8ccb272f8df4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15486)

  **Форма вызова [`glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15486):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_scale(input_m input_s)
  ```

  **Реализация C:** [mat2x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-49)

  Источник: [mat2x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=ru#line-42) · [LMX adapter: math.lm2:15480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15480) · [mat2x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d4880231784e246e).

  <a id="reading-method-capi_d4880231784e246e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L15504)

  **Форма вызова [`glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L15504):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_transpose(input_src input_dest)
  ```

  **Реализация C:** [mat2x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-43)

  Источник: [mat2x3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=ru#line-38) · [LMX adapter: math.lm2:15498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15498) · [mat2x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c965d24fddeb85e).

  <a id="reading-method-capi_8c965d24fddeb85e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11774)

  **Форма вызова [`glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11774):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_zero(input_m)
  ```

  **Реализация C:** [mat2x3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=ru#line-19)

  Источник: [mat2x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=ru#line-22) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11770) · [mat2x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=ru#line-22) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11770)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_eaeaad4fbcda885f).

  <a id="reading-method-capi_eaeaad4fbcda885f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L11830)

  **Форма вызова [`glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L11830):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_copy(input_src input_dest)
  ```

  **Реализация C:** [mat2x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-13)

  Источник: [mat2x4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=ru#line-18) · [LMX adapter: math.lm2:11825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11825) · [mat2x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa5ebbcaa355c663).

  <a id="reading-method-capi_aa5ebbcaa355c663"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L12846)

  **Форма вызова [`glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L12846):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_make(input_src input_dest)
  ```

  **Реализация C:** [mat2x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-25)

  Источник: [mat2x4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=ru#line-26) · [LMX adapter: math.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12840) · [mat2x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2e4523752bef6a3c).

  <a id="reading-method-capi_2e4523752bef6a3c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15642)

  **Форма вызова [`glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15642):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat2x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-31)

  Источник: [mat2x4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=ru#line-30) · [LMX adapter: math.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15634) · [mat2x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e5d6bb7d84f4cc6).

  <a id="reading-method-capi_5e5d6bb7d84f4cc6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15663)

  **Форма вызова [`glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15663):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat2x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-37)

  Источник: [mat2x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=ru#line-34) · [LMX adapter: math.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15655) · [mat2x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9cf2a3b7153ef35).

  <a id="reading-method-capi_a9cf2a3b7153ef35"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15604)

  **Форма вызова [`glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15604):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_scale(input_m input_s)
  ```

  **Реализация C:** [mat2x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-49)

  Источник: [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=ru#line-42) · [LMX adapter: math.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15598) · [mat2x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26f0c13ff2cb0419).

  <a id="reading-method-capi_26f0c13ff2cb0419"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L15622)

  **Форма вызова [`glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L15622):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_transpose(input_src input_dest)
  ```

  **Реализация C:** [mat2x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-43)

  Источник: [mat2x4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=ru#line-38) · [LMX adapter: math.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15616) · [mat2x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d55d065dede6b89b).

  <a id="reading-method-capi_d55d065dede6b89b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L11815)

  **Форма вызова [`glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L11815):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_zero(input_m)
  ```

  **Реализация C:** [mat2x4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=ru#line-19)

  Источник: [mat2x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=ru#line-22) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11811) · [mat2x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=ru#line-22) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11811)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4043c6d4619ee746).

  <a id="reading-method-capi_4043c6d4619ee746"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12079)

  **Форма вызова [`glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12079):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_copy(input_src input_dest)
  ```

  **Реализация C:** [mat3x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-13)

  Источник: [mat3x2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=ru#line-18) · [LMX adapter: math.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12074) · [mat3x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2ac8bef7b055f18).

  <a id="reading-method-capi_b2ac8bef7b055f18"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L12882)

  **Форма вызова [`glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L12882):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_make(input_src input_dest)
  ```

  **Реализация C:** [mat3x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-25)

  Источник: [mat3x2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=ru#line-26) · [LMX adapter: math.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12876) · [mat3x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d011905d742796c6).

  <a id="reading-method-capi_d011905d742796c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16334)

  **Форма вызова [`glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16334):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat3x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-31)

  Источник: [mat3x2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=ru#line-30) · [LMX adapter: math.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16326) · [mat3x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e471ed098ed32b06).

  <a id="reading-method-capi_e471ed098ed32b06"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16355)

  **Форма вызова [`glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16355):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat3x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-37)

  Источник: [mat3x2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=ru#line-34) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16347) · [mat3x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6bc94be61280169).

  <a id="reading-method-capi_f6bc94be61280169"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16296)

  **Форма вызова [`glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16296):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_scale(input_m input_s)
  ```

  **Реализация C:** [mat3x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-49)

  Источник: [mat3x2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=ru#line-42) · [LMX adapter: math.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16290) · [mat3x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_27bb171056f57dae).

  <a id="reading-method-capi_27bb171056f57dae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16314)

  **Форма вызова [`glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16314):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_transpose(input_src input_dest)
  ```

  **Реализация C:** [mat3x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-43)

  Источник: [mat3x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=ru#line-38) · [LMX adapter: math.lm2:16308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16308) · [mat3x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1ff72f0b4bc9f37).

  <a id="reading-method-capi_b1ff72f0b4bc9f37"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12064)

  **Форма вызова [`glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12064):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_zero(input_m)
  ```

  **Реализация C:** [mat3x2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=ru#line-19)

  Источник: [mat3x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=ru#line-22) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12060) · [mat3x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=ru#line-22) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12060)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84abc867bf421ce9).

  <a id="reading-method-capi_84abc867bf421ce9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12120)

  **Форма вызова [`glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12120):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_copy(input_src input_dest)
  ```

  **Реализация C:** [mat3x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-13)

  Источник: [mat3x4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=ru#line-18) · [LMX adapter: math.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12115) · [mat3x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c5ccd630d095aec).

  <a id="reading-method-capi_0c5ccd630d095aec"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L12900)

  **Форма вызова [`glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L12900):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_make(input_src input_dest)
  ```

  **Реализация C:** [mat3x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-25)

  Источник: [mat3x4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=ru#line-26) · [LMX adapter: math.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12894) · [mat3x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_addf70237b710827).

  <a id="reading-method-capi_addf70237b710827"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16452)

  **Форма вызова [`glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16452):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat3x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-31)

  Источник: [mat3x4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=ru#line-30) · [LMX adapter: math.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16444) · [mat3x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2fb7ecc1b0d45f51).

  <a id="reading-method-capi_2fb7ecc1b0d45f51"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16473)

  **Форма вызова [`glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16473):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat3x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-37)

  Источник: [mat3x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=ru#line-34) · [LMX adapter: math.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16465) · [mat3x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5c2885b99079cc7).

  <a id="reading-method-capi_a5c2885b99079cc7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16414)

  **Форма вызова [`glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16414):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_scale(input_m input_s)
  ```

  **Реализация C:** [mat3x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-49)

  Источник: [mat3x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=ru#line-42) · [LMX adapter: math.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16408) · [mat3x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_add4aca5f17ab9c1).

  <a id="reading-method-capi_add4aca5f17ab9c1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16432)

  **Форма вызова [`glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16432):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_transpose(input_src input_dest)
  ```

  **Реализация C:** [mat3x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-43)

  Источник: [mat3x4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=ru#line-38) · [LMX adapter: math.lm2:16426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16426) · [mat3x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ecd1f023ffcff76).

  <a id="reading-method-capi_4ecd1f023ffcff76"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12105)

  **Форма вызова [`glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12105):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_zero(input_m)
  ```

  **Реализация C:** [mat3x4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=ru#line-19)

  Источник: [mat3x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=ru#line-22) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12101) · [mat3x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=ru#line-22) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12101)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57ddd417430eabc6).

  <a id="reading-method-capi_57ddd417430eabc6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12741)

  **Форма вызова [`glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12741):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_copy(input_src input_dest)
  ```

  **Реализация C:** [mat4x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-13)

  Источник: [mat4x2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=ru#line-18) · [LMX adapter: math.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12736) · [mat4x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_256c6bc471282264).

  <a id="reading-method-capi_256c6bc471282264"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L12936)

  **Форма вызова [`glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L12936):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_make(input_src input_dest)
  ```

  **Реализация C:** [mat4x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-25)

  Источник: [mat4x2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=ru#line-26) · [LMX adapter: math.lm2:12930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12930) · [mat4x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b4b06746283ae183).

  <a id="reading-method-capi_b4b06746283ae183"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19116)

  **Форма вызова [`glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19116):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat4x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-31)

  Источник: [mat4x2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=ru#line-30) · [LMX adapter: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108) · [mat4x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb841791ecfc10af).

  <a id="reading-method-capi_fb841791ecfc10af"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19137)

  **Форма вызова [`glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19137):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat4x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-37)

  Источник: [mat4x2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=ru#line-34) · [LMX adapter: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129) · [mat4x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8c6e854fe796cf6f).

  <a id="reading-method-capi_8c6e854fe796cf6f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19074)

  **Форма вызова [`glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19074):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_scale(input_m input_s)
  ```

  **Реализация C:** [mat4x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-49)

  Источник: [mat4x2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=ru#line-42) · [LMX adapter: math.lm2:19068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19068) · [mat4x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_760b770845e3bd8f).

  <a id="reading-method-capi_760b770845e3bd8f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19103)

  **Форма вызова [`glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19103):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_transpose(input_src input_dest)
  ```

  **Реализация C:** [mat4x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-43)

  Источник: [mat4x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=ru#line-38) · [LMX adapter: math.lm2:19097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19097) · [mat4x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04511c863dd9bd21).

  <a id="reading-method-capi_04511c863dd9bd21"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12726)

  **Форма вызова [`glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12726):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_zero(input_m)
  ```

  **Реализация C:** [mat4x2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=ru#line-19)

  Источник: [mat4x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=ru#line-22) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12722) · [mat4x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=ru#line-22) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12722)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e16ad93b3d68f4ea).

  <a id="reading-method-capi_e16ad93b3d68f4ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12782)

  **Форма вызова [`glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12782):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_copy(input_src input_dest)
  ```

  **Реализация C:** [mat4x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-13)

  Источник: [mat4x3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=ru#line-18) · [LMX adapter: math.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12777) · [mat4x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_baadb54ca976da8e).

  <a id="reading-method-capi_baadb54ca976da8e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L12954)

  **Форма вызова [`glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L12954):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_make(input_src input_dest)
  ```

  **Реализация C:** [mat4x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-25)

  Источник: [mat4x3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=ru#line-26) · [LMX adapter: math.lm2:12948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12948) · [mat4x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9fd873cba96338ef).

  <a id="reading-method-capi_9fd873cba96338ef"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19234)

  **Форма вызова [`glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19234):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat4x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-31)

  Источник: [mat4x3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=ru#line-30) · [LMX adapter: math.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19226) · [mat4x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6dc8596a9fdbc404).

  <a id="reading-method-capi_6dc8596a9fdbc404"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19255)

  **Форма вызова [`glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19255):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat4x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-37)

  Источник: [mat4x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=ru#line-34) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19247) · [mat4x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f18bce21b2bd967).

  <a id="reading-method-capi_5f18bce21b2bd967"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19196)

  **Форма вызова [`glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19196):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_scale(input_m input_s)
  ```

  **Реализация C:** [mat4x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-49)

  Источник: [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=ru#line-42) · [LMX adapter: math.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19190) · [mat4x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba4caad737f6e512).

  <a id="reading-method-capi_ba4caad737f6e512"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19214)

  **Форма вызова [`glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19214):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_transpose(input_src input_dest)
  ```

  **Реализация C:** [mat4x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-43)

  Источник: [mat4x3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=ru#line-38) · [LMX adapter: math.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19208) · [mat4x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b157181eec73afb1).

  <a id="reading-method-capi_b157181eec73afb1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12767)

  **Форма вызова [`glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12767):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_zero(input_m)
  ```

  **Реализация C:** [mat4x3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=ru#line-19)

  Источник: [mat4x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=ru#line-22) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12763) · [mat4x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=ru#line-22) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12763)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d19effaa0c0c35bb).

  <a id="reading-method-capi_d19effaa0c0c35bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L28752)

  Обнулите mat2x3s (dest).

  **Результат:** [out] dest — mat2x3s, построенная из raw pointer

  **Форма вызова [`glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L28752):**

  ```lm2
  math.linear\cglm\glms_mat2x3_(input_arg1)
  ```

  <a id="worked-capi_2fba5cb08feb3572"></a>
  **Пример на LMX · `glms_mat2x3_`**

  Соберём входные данные для `glms_mat2x3_` в одном описании метода.

  ```lm2
  ReadGlmsMat2x3:
      inputZero1 :math.linear\cglm\zero
      return: math.linear\cglm\mat2x3s
      run:
          return: math.linear\cglm\glms_mat2x3_(inputZero1)
  ```

  При вызове `run` получим значение типа `mat2x3s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-44) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28744)
  - [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-58) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28744)
  - [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-77) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28744)
  - [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-92) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28744)
  - [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-106) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28744)
  - [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-120) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28744)

  </details>

  Источник: [mat2x3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-37) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28744) · [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-44) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28744)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2fba5cb08feb3572).

  <a id="reading-method-capi_2fba5cb08feb3572"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L8677)

  **Форма вызова [`glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L8677):**

  ```lm2
  math.linear\cglm\glms_mat2x3_make(input_src)
  ```

  **Реализация в заголовке:** [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-58) · [LMX adapter: math.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8671)

  Источник: [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-58) · [LMX adapter: math.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8671) · [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-53) · [LMX adapter: math.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8671)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84829b9925b8b4f2).

  <a id="reading-method-capi_84829b9925b8b4f2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15579)

  **Форма вызова [`glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15579):**

  ```lm2
  math.linear\cglm\glms_mat2x3_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-77) · [LMX adapter: math.lm2:15571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15571)

  Источник: [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-77) · [LMX adapter: math.lm2:15571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15571) · [mat2x3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-71) · [LMX adapter: math.lm2:15571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15571)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_634eb09ae5e2d1ac).

  <a id="reading-method-capi_634eb09ae5e2d1ac"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15593)

  **Форма вызова [`glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15593):**

  ```lm2
  math.linear\cglm\glms_mat2x3_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-92) · [LMX adapter: math.lm2:15584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15584)

  Источник: [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-92) · [LMX adapter: math.lm2:15584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15584) · [mat2x3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-86) · [LMX adapter: math.lm2:15584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15584)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e635315e29362abd).

  <a id="reading-method-capi_e635315e29362abd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15566)

  **Форма вызова [`glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15566):**

  ```lm2
  math.linear\cglm\glms_mat2x3_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-120) · [LMX adapter: math.lm2:15558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15558)

  Источник: [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-120) · [LMX adapter: math.lm2:15558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15558) · [mat2x3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-115) · [LMX adapter: math.lm2:15558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15558)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_997c46ee11c6574c).

  <a id="reading-method-capi_997c46ee11c6574c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11806)

  **Форма вызова [`glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11806):**

  ```lm2
  math.linear\cglm\glms_mat2x3_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-106) · [LMX adapter: math.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11801)

  Источник: [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-106) · [LMX adapter: math.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11801) · [mat2x3.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-101) · [LMX adapter: math.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11801)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2993c779352e2ef0).

  <a id="reading-method-capi_2993c779352e2ef0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L23841)

  **Форма вызова [`glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L23841):**

  ```lm2
  math.linear\cglm\glms_mat2x3_zero()
  ```

  **Реализация в заголовке:** [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-44) · [LMX adapter: math.lm2:23836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23836)

  Источник: [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=ru#line-44) · [LMX adapter: math.lm2:23836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23836)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a665571595026521).

  <a id="reading-method-capi_a665571595026521"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L28764)

  Обнулите mat2x4s (dest).

  **Результат:** [out] dest построил mat2x4s из необработанного pointer

  **Форма вызова [`glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L28764):**

  ```lm2
  math.linear\cglm\glms_mat2x4_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-44) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28756)
  - [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-58) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28756)
  - [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-77) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28756)
  - [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-92) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28756)
  - [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-106) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28756)
  - [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-120) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28756)

  </details>

  Источник: [mat2x4.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-37) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28756) · [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-44) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28756)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dd025df74f4567f6).

  <a id="reading-method-capi_dd025df74f4567f6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L8687)

  **Форма вызова [`glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L8687):**

  ```lm2
  math.linear\cglm\glms_mat2x4_make(input_src)
  ```

  **Реализация в заголовке:** [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-58) · [LMX adapter: math.lm2:8681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8681)

  Источник: [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-58) · [LMX adapter: math.lm2:8681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8681) · [mat2x4.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-53) · [LMX adapter: math.lm2:8681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8681)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0bb9a4b907e1f232).

  <a id="reading-method-capi_0bb9a4b907e1f232"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15697)

  **Форма вызова [`glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15697):**

  ```lm2
  math.linear\cglm\glms_mat2x4_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-77) · [LMX adapter: math.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15689)

  Источник: [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-77) · [LMX adapter: math.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15689) · [mat2x4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-71) · [LMX adapter: math.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15689)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9f6f1e7d731cbd2b).

  <a id="reading-method-capi_9f6f1e7d731cbd2b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15711)

  **Форма вызова [`glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15711):**

  ```lm2
  math.linear\cglm\glms_mat2x4_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-92) · [LMX adapter: math.lm2:15702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15702)

  Источник: [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-92) · [LMX adapter: math.lm2:15702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15702) · [mat2x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-86) · [LMX adapter: math.lm2:15702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15702)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1e7b55e3cfe31f6).

  <a id="reading-method-capi_b1e7b55e3cfe31f6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15684)

  **Форма вызова [`glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15684):**

  ```lm2
  math.linear\cglm\glms_mat2x4_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-120) · [LMX adapter: math.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15676)

  Источник: [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-120) · [LMX adapter: math.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15676) · [mat2x4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-115) · [LMX adapter: math.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15676)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_198d683dd42315f0).

  <a id="reading-method-capi_198d683dd42315f0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L11847)

  **Форма вызова [`glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L11847):**

  ```lm2
  math.linear\cglm\glms_mat2x4_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-106) · [LMX adapter: math.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11842)

  Источник: [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-106) · [LMX adapter: math.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11842) · [mat2x4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-101) · [LMX adapter: math.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11842)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3c16c5c5b8326a6b).

  <a id="reading-method-capi_3c16c5c5b8326a6b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L23849)

  **Форма вызова [`glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L23849):**

  ```lm2
  math.linear\cglm\glms_mat2x4_zero()
  ```

  **Реализация в заголовке:** [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-44) · [LMX adapter: math.lm2:23844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23844)

  Источник: [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=ru#line-44) · [LMX adapter: math.lm2:23844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23844)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3fe44f7c64efd8ea).

  <a id="reading-method-capi_3fe44f7c64efd8ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L28776)

  Обнулите mat3x2s (dest).

  **Результат:** [out] dest — mat3x2s, созданный из raw pointer.

  **Форма вызова [`glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L28776):**

  ```lm2
  math.linear\cglm\glms_mat3x2_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-44) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28768)
  - [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-58) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28768)
  - [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-77) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28768)
  - [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-92) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28768)
  - [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-106) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28768)
  - [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-120) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28768)

  </details>

  Источник: [mat3x2.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-37) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28768) · [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-44) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28768)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3483386b2e3c6113).

  <a id="reading-method-capi_3483386b2e3c6113"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L8707)

  **Форма вызова [`glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L8707):**

  ```lm2
  math.linear\cglm\glms_mat3x2_make(input_src)
  ```

  **Реализация в заголовке:** [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-58) · [LMX adapter: math.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8701)

  Источник: [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-58) · [LMX adapter: math.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8701) · [mat3x2.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-53) · [LMX adapter: math.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8701)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_dadb2d5d8b974f0b).

  <a id="reading-method-capi_dadb2d5d8b974f0b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16389)

  **Форма вызова [`glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16389):**

  ```lm2
  math.linear\cglm\glms_mat3x2_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-77) · [LMX adapter: math.lm2:16381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16381)

  Источник: [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-77) · [LMX adapter: math.lm2:16381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16381) · [mat3x2.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-71) · [LMX adapter: math.lm2:16381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16381)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1bdfb2ca5a387303).

  <a id="reading-method-capi_1bdfb2ca5a387303"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16403)

  **Форма вызова [`glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16403):**

  ```lm2
  math.linear\cglm\glms_mat3x2_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-92) · [LMX adapter: math.lm2:16394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16394)

  Источник: [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-92) · [LMX adapter: math.lm2:16394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16394) · [mat3x2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-86) · [LMX adapter: math.lm2:16394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16394)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2ef6b28a7bf2b50d).

  <a id="reading-method-capi_2ef6b28a7bf2b50d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16376)

  **Форма вызова [`glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16376):**

  ```lm2
  math.linear\cglm\glms_mat3x2_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-120) · [LMX adapter: math.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16368)

  Источник: [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-120) · [LMX adapter: math.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16368) · [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-115) · [LMX adapter: math.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16368)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b18a089d1631b607).

  <a id="reading-method-capi_b18a089d1631b607"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12096)

  **Форма вызова [`glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12096):**

  ```lm2
  math.linear\cglm\glms_mat3x2_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-106) · [LMX adapter: math.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12091)

  Источник: [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-106) · [LMX adapter: math.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12091) · [mat3x2.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-101) · [LMX adapter: math.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12091)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_771fe2fd9622ed9f).

  <a id="reading-method-capi_771fe2fd9622ed9f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L23870)

  **Форма вызова [`glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L23870):**

  ```lm2
  math.linear\cglm\glms_mat3x2_zero()
  ```

  **Реализация в заголовке:** [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-44) · [LMX adapter: math.lm2:23865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23865)

  Источник: [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=ru#line-44) · [LMX adapter: math.lm2:23865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23865)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f4bfedf79873f71).

  <a id="reading-method-capi_1f4bfedf79873f71"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L28788)

  Обнулите mat3x4s (dest).

  **Результат:** [out] dest — mat3x4s, построенная из raw pointer

  **Форма вызова [`glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L28788):**

  ```lm2
  math.linear\cglm\glms_mat3x4_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-44) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28780)
  - [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-58) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28780)
  - [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-77) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28780)
  - [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-92) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28780)
  - [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-106) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28780)
  - [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-120) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28780)

  </details>

  Источник: [mat3x4.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-37) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28780) · [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-44) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28780)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6c09758f8503a8b5).

  <a id="reading-method-capi_6c09758f8503a8b5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L8717)

  **Форма вызова [`glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L8717):**

  ```lm2
  math.linear\cglm\glms_mat3x4_make(input_src)
  ```

  **Реализация в заголовке:** [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-58) · [LMX adapter: math.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8711)

  Источник: [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-58) · [LMX adapter: math.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8711) · [mat3x4.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-53) · [LMX adapter: math.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8711)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fb680123d07095ce).

  <a id="reading-method-capi_fb680123d07095ce"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16507)

  **Форма вызова [`glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16507):**

  ```lm2
  math.linear\cglm\glms_mat3x4_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-77) · [LMX adapter: math.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16499)

  Источник: [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-77) · [LMX adapter: math.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16499) · [mat3x4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-71) · [LMX adapter: math.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16499)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_70c3a7b385e6bcdd).

  <a id="reading-method-capi_70c3a7b385e6bcdd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16521)

  **Форма вызова [`glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16521):**

  ```lm2
  math.linear\cglm\glms_mat3x4_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-92) · [LMX adapter: math.lm2:16512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16512)

  Источник: [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-92) · [LMX adapter: math.lm2:16512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16512) · [mat3x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-86) · [LMX adapter: math.lm2:16512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8eff33c6a705017e).

  <a id="reading-method-capi_8eff33c6a705017e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16494)

  **Форма вызова [`glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16494):**

  ```lm2
  math.linear\cglm\glms_mat3x4_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-120) · [LMX adapter: math.lm2:16486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16486)

  Источник: [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-120) · [LMX adapter: math.lm2:16486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16486) · [mat3x4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-115) · [LMX adapter: math.lm2:16486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16486)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a493b7a4608f490).

  <a id="reading-method-capi_9a493b7a4608f490"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12137)

  **Форма вызова [`glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12137):**

  ```lm2
  math.linear\cglm\glms_mat3x4_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-106) · [LMX adapter: math.lm2:12132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12132)

  Источник: [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-106) · [LMX adapter: math.lm2:12132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12132) · [mat3x4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-101) · [LMX adapter: math.lm2:12132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12132)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_58204f49ab9b778b).

  <a id="reading-method-capi_58204f49ab9b778b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L23878)

  **Форма вызова [`glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L23878):**

  ```lm2
  math.linear\cglm\glms_mat3x4_zero()
  ```

  **Реализация в заголовке:** [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-44) · [LMX adapter: math.lm2:23873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23873)

  Источник: [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=ru#line-44) · [LMX adapter: math.lm2:23873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23873)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b00ddf40906be4d0).

  <a id="reading-method-capi_b00ddf40906be4d0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-matrix3"></a>
### Матрицы 3 × 3

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |
| `count` | Массив матриц и число матриц для пакетной инициализации или последовательного умножения. |
| `col1`, `col2`, `row1`, `row2` | Индексы переставляемых столбцов или строк, начиная с нуля. |
| `r`, `c` | В `rmc` — входные векторы строки и столбца: возвращается скаляр `r × m × c`. |

- [`math.linear\mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L11908)

  конвертирует mat3 в SIMD type Apple simd_float3x3

  **Результат:** simd_float3x3

  **Форма вызова [`glm_mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L11908):**

  ```lm2
  math.linear\cglm\mat3_applesimd(input_m)
  ```

  **Реализация в заголовке:** [applesimd.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-57) · [LMX adapter: math.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11901)

  Источник: [applesimd.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-51) · [LMX adapter: math.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11901) · [applesimd.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-57) · [LMX adapter: math.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11901)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9acce645af0b2a93).

  <a id="reading-method-capi_9acce645af0b2a93"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L11945)

  скопировать все member [mat] в [dest]

  **Форма вызова [`glm_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L11945):**

  ```lm2
  math.linear\cglm\mat3_copy(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-74) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926)

  Источник: [mat3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-66) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926) · [mat3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-74) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ce61dc967183e84).

  <a id="reading-method-capi_6ce61dc967183e84"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_det`](../../docs/core_catalog/bindings/math.lm2#L11968)

  определитель mat3

  **Результат:** определитель

  **Форма вызова [`glm_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L11968):**

  ```lm2
  math.linear\cglm\mat3_det(input_mat)
  ```

  <a id="worked-capi_d3d43c982222d916"></a>
  **Пример на LMX · `glm_mat3_det`**

  Измерим отклонение результата `mat3_det` от опорного значения `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\mat3_det(mat), difference := observed - reference
  ```

  Знак разности показывает направление отклонения. Например, для 2,5 и 2 получим 0,5.

  **Реализация в заголовке:** [mat3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-333) · [LMX adapter: math.lm2:11956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11956)

  Источник: [mat3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-324) · [LMX adapter: math.lm2:11956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11956) · [mat3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-333) · [LMX adapter: math.lm2:11956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11956)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d3d43c982222d916).

  <a id="reading-method-capi_d3d43c982222d916"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L11988)

  сделать данную матрицу тождественной. Это идентично приведенному ниже, но с помощью этой функции это проще сделать, особенно для участников, например. glm_mat3_identity(aStruct->aMatrix);

  **Пример из документации:**

  ```c
  glm_mat3_copy(GLM_MAT3_IDENTITY, mat); // C only

  // or
  mat3 mat = GLM_MAT3_IDENTITY_INIT;
  ```

  **Форма вызова [`glm_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L11988):**

  ```lm2
  math.linear\cglm\mat3_identity(input_mat)
  ```

  **Реализация в заголовке:** [mat3.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-104) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11972)

  Источник: [mat3.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-88) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11972) · [mat3.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-104) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11972)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf24e4ec330d3006).

  <a id="reading-method-capi_bf24e4ec330d3006"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15951)

  создать единичную матрицу каждого элемента данного матричного array

  **Форма вызова [`glm_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15951):**

  ```lm2
  math.linear\cglm\mat3_identity_array(input_mat input_count)
  ```

  **Реализация в заголовке:** [mat3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-119) · [LMX adapter: math.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15938)

  Источник: [mat3.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-109) · [LMX adapter: math.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15938) · [mat3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-119) · [LMX adapter: math.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15938)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_950b38fadf8067de).

  <a id="reading-method-capi_950b38fadf8067de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L11952)

  инвертировать mat3 и сохранить в dest

  **Форма вызова [`glm_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L11952):**

  ```lm2
  math.linear\cglm\mat3_inv(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-349) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926)

  Источник: [mat3.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-341) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926) · [mat3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-349) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36557cec6e5871ba).

  <a id="reading-method-capi_36557cec6e5871ba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_make`](../../docs/core_catalog/bindings/math.lm2#L12871)

  Создать матрицу mat3 из pointer

  **Форма вызова [`glm_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L12871):**

  ```lm2
  math.linear\cglm\mat3_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat3.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-438) · [LMX adapter: math.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12858)

  Источник: [mat3.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-430) · [LMX adapter: math.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12858) · [mat3.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-438) · [LMX adapter: math.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12858)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d998470c48b8040c).

  <a id="reading-method-capi_d998470c48b8040c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L11866)

  умножьте m1 и m2 на dest

  **Пример из документации:**

  ```c
  mat3 m = GLM_MAT3_IDENTITY_INIT;
  glm_mat3_mul(m, m, m);
  ```

  **Форма вызова [`glm_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L11866):**

  ```lm2
  math.linear\cglm\mat3_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Матрицы m1, m2 и dest могут быть одной и той же матрицей, можно написать так:

  </details>

  **Реализация в заголовке:** [mat3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-156) · [LMX adapter: math.lm2:11852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11852)

  Источник: [mat3.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-140) · [LMX adapter: math.lm2:11852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11852) · [mat3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-156) · [LMX adapter: math.lm2:11852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11852)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efef3286a4e91ac1).

  <a id="reading-method-capi_efef3286a4e91ac1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16085)

  умножьте mat3 на vec3 (вектор-столбец) и сохраните в векторе назначения

  **Форма вызова [`glm_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16085):**

  ```lm2
  math.linear\cglm\mat3_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-238) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16063)

  Источник: [mat3.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-229) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16063) · [mat3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-238) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16063)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3a04df81854ff11).

  <a id="reading-method-capi_f3a04df81854ff11"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_print`](../../docs/core_catalog/bindings/math.lm2#L15728)

  **Форма вызова [`glm_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L15728):**

  ```lm2
  math.linear\cglm\mat3_print(input_matrix input_ostream)
  ```

  **Реализация в заголовке:** [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-163) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15716)

  Источник: [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-163) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15716) · [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-163) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15716)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee5e1fff86f90219).

  <a id="reading-method-capi_ee5e1fff86f90219"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L20749)

  помощник для R (вектор-строка) * M (матрица) * C (вектор-столбец)

  **Результат:** скалярное значение, например Matrix1x1

  **Форма вызова [`glm_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L20749):**

  ```lm2
  math.linear\cglm\mat3_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  rmc означает Строка * Матрица * Столбец.

  результат является скалярным, потому что R * M = Matrix1x3 (вектор-строка), тогда Matrix1x3 * Vec3 (вектор-столбец) = Matrix1x1 (скаляр)

  </details>

  **Реализация в заголовке:** [mat3.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-424) · [LMX adapter: math.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20731)

  Источник: [mat3.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-408) · [LMX adapter: math.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20731) · [mat3.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-424) · [LMX adapter: math.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20731)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0164fa3a8c0aca3b).

  <a id="reading-method-capi_0164fa3a8c0aca3b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L15805)

  масштабная (умножить на скалярную) матрицу

  **Форма вызова [`glm_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L15805):**

  ```lm2
  math.linear\cglm\mat3_scale(input_m input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить матрицу на скаляр

  </details>

  **Реализация в заголовке:** [mat3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-318) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786)

  Источник: [mat3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-308) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786) · [mat3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-318) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_17387c8e30370e5a).

  <a id="reading-method-capi_17387c8e30370e5a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15896)

  поменять местами два столбца матрицы

  **Форма вызова [`glm_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15896):**

  ```lm2
  math.linear\cglm\mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация в заголовке:** [mat3.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-377) · [LMX adapter: math.lm2:15881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15881)

  Источник: [mat3.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-368) · [LMX adapter: math.lm2:15881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15881) · [mat3.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-377) · [LMX adapter: math.lm2:15881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15881)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1851ba834dbb2e93).

  <a id="reading-method-capi_1851ba834dbb2e93"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15915)

  поменять местами две строки матрицы

  **Форма вызова [`glm_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15915):**

  ```lm2
  math.linear\cglm\mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация в заголовке:** [mat3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-393) · [LMX adapter: math.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15900)

  Источник: [mat3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-384) · [LMX adapter: math.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15900) · [mat3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-393) · [LMX adapter: math.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15900)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bfc2d8bdf90cc5cf).

  <a id="reading-method-capi_bfc2d8bdf90cc5cf"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13294)

  Создайте матрицу mat3 из parameter преобразования texture.

  **Форма вызова [`glm_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13294):**

  ```lm2
  math.linear\cglm\mat3_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **Реализация в заголовке:** [mat3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-464) · [LMX adapter: math.lm2:13273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13273)

  Источник: [mat3.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-452) · [LMX adapter: math.lm2:13273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13273) · [mat3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-464) · [LMX adapter: math.lm2:13273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13273)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f5a8d36d95dca37b).

  <a id="reading-method-capi_f5a8d36d95dca37b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L11897)

  след матрицы

  **Форма вызова [`glm_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L11897):**

  ```lm2
  math.linear\cglm\mat3_trace(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сумма элементов на главной диагонали от левого верхнего угла к правому нижнему

  </details>

  **Реализация в заголовке:** [mat3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-255) · [LMX adapter: math.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11886)

  Источник: [mat3.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-246) · [LMX adapter: math.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11886) · [mat3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-255) · [LMX adapter: math.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11886)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_05b6fe419b00ba6f).

  <a id="reading-method-capi_05b6fe419b00ba6f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11922)

  транспонировать mat3 и сохранить результат в той же матрице

  **Форма вызова [`glm_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11922):**

  ```lm2
  math.linear\cglm\mat3_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat3.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-211) · [LMX adapter: math.lm2:11912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11912)

  Источник: [mat3.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-204) · [LMX adapter: math.lm2:11912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11912) · [mat3.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-211) · [LMX adapter: math.lm2:11912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11912)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b4bbbe816feff3b).

  <a id="reading-method-capi_3b4bbbe816feff3b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11882)

  транспонировать mat3 и сохранить в dest

  **Форма вызова [`glm_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11882):**

  ```lm2
  math.linear\cglm\mat3_transpose_to(input_m input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  исходная матрица не будет транспонирована, если dest не равен m

  </details>

  **Реализация в заголовке:** [mat3.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-192) · [LMX adapter: math.lm2:11870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11870)

  Источник: [mat3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-182) · [LMX adapter: math.lm2:11870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11870) · [mat3.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-192) · [LMX adapter: math.lm2:11870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11870)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ea520873881a52ba).

  <a id="reading-method-capi_ea520873881a52ba"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L11994)

  сделать данную матрицу нулевой.

  **Форма вызова [`glm_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L11994):**

  ```lm2
  math.linear\cglm\mat3_zero(input_mat)
  ```

  **Реализация в заголовке:** [mat3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-135) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11972)

  Источник: [mat3.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-128) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11972) · [mat3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=ru#line-135) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11972)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8ff903ec81a113a8).

  <a id="reading-method-capi_8ff903ec81a113a8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L11932)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L11932):**

  ```lm2
  math.linear\cglm\glmc_mat3_copy(input_mat input_dest)
  ```

  **Реализация C:** [mat3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-13)

  Источник: [mat3.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-16) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926) · [mat3.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-21) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d0a7aa6c93b8253c).

  <a id="reading-method-capi_d0a7aa6c93b8253c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L11961)

  **Форма вызова [`glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L11961):**

  ```lm2
  math.linear\cglm\glmc_mat3_det(input_mat)
  ```

  **Реализация C:** [mat3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-79)

  Источник: [mat3.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-65) · [LMX adapter: math.lm2:11956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11956) · [mat3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33b9866f3eedd53d).

  <a id="reading-method-capi_33b9866f3eedd53d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L11976)

  **Форма вызова [`glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L11976):**

  ```lm2
  math.linear\cglm\glmc_mat3_identity(input_mat)
  ```

  **Реализация C:** [mat3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-19)

  Источник: [mat3.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-25) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11972) · [mat3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_29915ee3524ca1a1).

  <a id="reading-method-capi_29915ee3524ca1a1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15944)

  **Форма вызова [`glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15944):**

  ```lm2
  math.linear\cglm\glmc_mat3_identity_array(input_mat input_count)
  ```

  **Реализация C:** [mat3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-31)

  Источник: [mat3.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-33) · [LMX adapter: math.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15938) · [mat3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d7c19a0846022f58).

  <a id="reading-method-capi_d7c19a0846022f58"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L11938)

  **Форма вызова [`glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L11938):**

  ```lm2
  math.linear\cglm\glmc_mat3_inv(input_mat input_dest)
  ```

  **Реализация C:** [mat3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-85)

  Источник: [mat3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-69) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11926) · [mat3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0aed49bfad3207d).

  <a id="reading-method-capi_e0aed49bfad3207d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L12864)

  **Форма вызова [`glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L12864):**

  ```lm2
  math.linear\cglm\glmc_mat3_make(input_src input_dest)
  ```

  **Реализация C:** [mat3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-109)

  Источник: [mat3.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-85) · [LMX adapter: math.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12858) · [mat3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_227a28c1a0345835).

  <a id="reading-method-capi_227a28c1a0345835"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L11858)

  **Форма вызова [`glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L11858):**

  ```lm2
  math.linear\cglm\glmc_mat3_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-37)

  Источник: [mat3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-37) · [LMX adapter: math.lm2:11852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11852) · [mat3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0e36b6d451fbfa3f).

  <a id="reading-method-capi_0e36b6d451fbfa3f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16070)

  **Форма вызова [`glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16070):**

  ```lm2
  math.linear\cglm\glmc_mat3_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-55)

  Источник: [mat3.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-49) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16063) · [mat3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a6bb55efb4e1ce0).

  <a id="reading-method-capi_3a6bb55efb4e1ce0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L15722)

  **Форма вызова [`glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L15722):**

  ```lm2
  math.linear\cglm\glmc_mat3_print(input_matrix input_ostream)
  ```

  **Реализация C:** [io.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=ru#line-22)

  Источник: [io.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-25) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15716) · [io.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-25) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15716)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_66ab7c844e72e3a6).

  <a id="reading-method-capi_66ab7c844e72e3a6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L20740)

  **Форма вызова [`glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L20740):**

  ```lm2
  math.linear\cglm\glmc_mat3_rmc(input_r input_m input_c)
  ```

  **Реализация C:** [mat3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-103)

  Источник: [mat3.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-81) · [LMX adapter: math.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20731) · [mat3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8aea5f5cb894f095).

  <a id="reading-method-capi_8aea5f5cb894f095"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L15792)

  **Форма вызова [`glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L15792):**

  ```lm2
  math.linear\cglm\glmc_mat3_scale(input_m input_s)
  ```

  **Реализация C:** [mat3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-73)

  Источник: [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-61) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15786) · [mat3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4deb030113f99327).

  <a id="reading-method-capi_4deb030113f99327"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15888)

  **Форма вызова [`glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15888):**

  ```lm2
  math.linear\cglm\glmc_mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация C:** [mat3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-91)

  Источник: [mat3.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-73) · [LMX adapter: math.lm2:15881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15881) · [mat3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_36e921260a161123).

  <a id="reading-method-capi_36e921260a161123"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15907)

  **Форма вызова [`glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15907):**

  ```lm2
  math.linear\cglm\glmc_mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация C:** [mat3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-97)

  Источник: [mat3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-77) · [LMX adapter: math.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15900) · [mat3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed714067a123c365).

  <a id="reading-method-capi_ed714067a123c365"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13283)

  **Форма вызова [`glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13283):**

  ```lm2
  math.linear\cglm\glmc_mat3_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **Реализация C:** [mat3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-115)

  Источник: [mat3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-89) · [LMX adapter: math.lm2:13273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13273) · [mat3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_22b0ba1d4c8f828d).

  <a id="reading-method-capi_22b0ba1d4c8f828d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L11891)

  **Форма вызова [`glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L11891):**

  ```lm2
  math.linear\cglm\glmc_mat3_trace(input_m)
  ```

  **Реализация C:** [mat3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-61)

  Источник: [mat3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-53) · [LMX adapter: math.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11886) · [mat3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_384399c82e553aa3).

  <a id="reading-method-capi_384399c82e553aa3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11916)

  **Форма вызова [`glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11916):**

  ```lm2
  math.linear\cglm\glmc_mat3_transpose(input_m)
  ```

  **Реализация C:** [mat3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-49)

  Источник: [mat3.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-45) · [LMX adapter: math.lm2:11912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11912) · [mat3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_473e366fb18751b6).

  <a id="reading-method-capi_473e366fb18751b6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11875)

  **Форма вызова [`glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11875):**

  ```lm2
  math.linear\cglm\glmc_mat3_transpose_to(input_m input_dest)
  ```

  **Реализация C:** [mat3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-43)

  Источник: [mat3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-41) · [LMX adapter: math.lm2:11870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11870) · [mat3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_11be9ec591e502a8).

  <a id="reading-method-capi_11be9ec591e502a8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L11981)

  **Форма вызова [`glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L11981):**

  ```lm2
  math.linear\cglm\glmc_mat3_zero(input_mat)
  ```

  **Реализация C:** [mat3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-25)

  Источник: [mat3.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=ru#line-29) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11972) · [mat3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ba907eaecc72ee1b).

  <a id="reading-method-capi_ba907eaecc72ee1b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L8634)

  **Форма вызова [`glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L8634):**

  ```lm2
  math.linear\cglm\glms_mat3_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (18)</summary>

  - [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-116) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-61) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-83) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-99) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-115) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-137) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-150) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-164) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-179) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-191) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-208) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-222) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-234) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-250) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-265) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-286) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-298) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)
  - [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-316) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)

  </details>

  Источник: [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-116) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627) · [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-116) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8627)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a2dd92748a16605).

  <a id="reading-method-capi_6a2dd92748a16605"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12041)

  **Форма вызова [`glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12041):**

  ```lm2
  math.linear\cglm\glms_mat3_copy(input_mat)
  ```

  **Реализация в заголовке:** [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-61) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12036)

  Источник: [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-61) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12036) · [mat3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-56) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_16ee7a2217969088).

  <a id="reading-method-capi_16ee7a2217969088"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12055)

  **Форма вызова [`glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12055):**

  ```lm2
  math.linear\cglm\glms_mat3_det(input_mat)
  ```

  **Реализация в заголовке:** [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-222) · [LMX adapter: math.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12050)

  Источник: [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-222) · [LMX adapter: math.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12050) · [mat3.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-216) · [LMX adapter: math.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12050)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a9d41174206a89c6).

  <a id="reading-method-capi_a9d41174206a89c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L23857)

  **Форма вызова [`glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L23857):**

  ```lm2
  math.linear\cglm\glms_mat3_identity()
  ```

  **Реализация в заголовке:** [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-83) · [LMX adapter: math.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23852)

  Источник: [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-83) · [LMX adapter: math.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23852)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5e9f3affbda237a8).

  <a id="reading-method-capi_5e9f3affbda237a8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16244)

  **Форма вызова [`glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16244):**

  ```lm2
  math.linear\cglm\glms_mat3_identity_array(input_mat input_count)
  ```

  **Реализация в заголовке:** [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-99) · [LMX adapter: math.lm2:16237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16237)

  Источник: [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-99) · [LMX adapter: math.lm2:16237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16237) · [mat3.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-95) · [LMX adapter: math.lm2:16237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16237)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a8b4b9795b3b2ae).

  <a id="reading-method-capi_6a8b4b9795b3b2ae"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12046)

  **Форма вызова [`glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12046):**

  ```lm2
  math.linear\cglm\glms_mat3_inv(input_mat)
  ```

  **Реализация в заголовке:** [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-234) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12036)

  Источник: [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-234) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12036) · [mat3.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-229) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12036)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d34143a1aee75e9).

  <a id="reading-method-capi_2d34143a1aee75e9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L8697)

  **Форма вызова [`glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L8697):**

  ```lm2
  math.linear\cglm\glms_mat3_make(input_src)
  ```

  **Реализация в заголовке:** [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-298) · [LMX adapter: math.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8691)

  Источник: [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-298) · [LMX adapter: math.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8691) · [mat3.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-293) · [LMX adapter: math.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8691)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45b49e2484f82c0c).

  <a id="reading-method-capi_45b49e2484f82c0c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12014)

  **Форма вызова [`glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12014):**

  ```lm2
  math.linear\cglm\glms_mat3_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-137) · [LMX adapter: math.lm2:12008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12008)

  Источник: [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-137) · [LMX adapter: math.lm2:12008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12008) · [mat3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-131) · [LMX adapter: math.lm2:12008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12008)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5d4fb722f30ebac2).

  <a id="reading-method-capi_5d4fb722f30ebac2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16279)

  **Форма вызова [`glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16279):**

  ```lm2
  math.linear\cglm\glms_mat3_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-164) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16271)

  Источник: [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-164) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16271) · [mat3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-158) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16271)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_783568032c832c72).

  <a id="reading-method-capi_783568032c832c72"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16122)

  **Форма вызова [`glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16122):**

  ```lm2
  math.linear\cglm\glms_mat3_print(input_matrix input_ostream)
  ```

  **Реализация в заголовке:** [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-42) · [LMX adapter: math.lm2:16116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16116)

  Источник: [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-42) · [LMX adapter: math.lm2:16116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16116) · [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-42) · [LMX adapter: math.lm2:16116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16116)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af641f6055e3de4f).

  <a id="reading-method-capi_af641f6055e3de4f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L22213)

  **Форма вызова [`glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L22213):**

  ```lm2
  math.linear\cglm\glms_mat3_rmc(input_r input_m input_c)
  ```

  **Реализация в заголовке:** [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-286) · [LMX adapter: math.lm2:22204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22204)

  Источник: [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-286) · [LMX adapter: math.lm2:22204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22204) · [mat3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-280) · [LMX adapter: math.lm2:22204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22204)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c32ef2f150a036d9).

  <a id="reading-method-capi_c32ef2f150a036d9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16155)

  **Форма вызова [`glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16155):**

  ```lm2
  math.linear\cglm\glms_mat3_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-208) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16148)

  Источник: [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-208) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16148) · [mat3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-202) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16148)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ccd02b815132c965).

  <a id="reading-method-capi_ccd02b815132c965"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16204)

  **Форма вызова [`glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16204):**

  ```lm2
  math.linear\cglm\glms_mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация в заголовке:** [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-250) · [LMX adapter: math.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16194)

  Источник: [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-250) · [LMX adapter: math.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16194) · [mat3.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-244) · [LMX adapter: math.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16194)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3f59ac46b6bfd16).

  <a id="reading-method-capi_b3f59ac46b6bfd16"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16218)

  **Форма вызова [`glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16218):**

  ```lm2
  math.linear\cglm\glms_mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация в заголовке:** [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-265) · [LMX adapter: math.lm2:16208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16208)

  Источник: [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-265) · [LMX adapter: math.lm2:16208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16208) · [mat3.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-258) · [LMX adapter: math.lm2:16208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16208)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2e8e77b7af9af09).

  <a id="reading-method-capi_a2e8e77b7af9af09"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L9359)

  **Форма вызова [`glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L9359):**

  ```lm2
  math.linear\cglm\glms_mat3_textrans(input_sx input_sy input_rot input_tx input_ty)
  ```

  **Реализация в заголовке:** [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-316) · [LMX adapter: math.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9345)

  Источник: [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-316) · [LMX adapter: math.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9345) · [mat3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-309) · [LMX adapter: math.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9345)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_746afeb4637c6cbb).

  <a id="reading-method-capi_746afeb4637c6cbb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12023)

  **Форма вызова [`glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12023):**

  ```lm2
  math.linear\cglm\glms_mat3_trace(input_m)
  ```

  **Реализация в заголовке:** [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-179) · [LMX adapter: math.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12018)

  Источник: [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-179) · [LMX adapter: math.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12018) · [mat3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-175) · [LMX adapter: math.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12018)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8f0a178bb455fa44).

  <a id="reading-method-capi_8f0a178bb455fa44"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12004)

  **Форма вызова [`glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12004):**

  ```lm2
  math.linear\cglm\glms_mat3_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-150) · [LMX adapter: math.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11999)

  Источник: [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-150) · [LMX adapter: math.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11999) · [mat3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-146) · [LMX adapter: math.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-11999)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b7bd9facda74d3c).

  <a id="reading-method-capi_6b7bd9facda74d3c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L23862)

  **Форма вызова [`glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L23862):**

  ```lm2
  math.linear\cglm\glms_mat3_zero()
  ```

  **Реализация в заголовке:** [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-115) · [LMX adapter: math.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23852)

  Источник: [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=ru#line-115) · [LMX adapter: math.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23852)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f064c24fcdbf8c3f).

  <a id="reading-method-capi_f064c24fcdbf8c3f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-matrix4"></a>
### Матрицы 4 × 4

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | Матрицы cglm хранят столбцы: `matCxR` содержит C столбцов по R элементов. При умножении `m1 × m2` число столбцов первой совпадает с числом строк второй. |
| `dest` | Место для результата соответствующего размера. `glms_*` возвращает матрицу-структуру значением; транспонирование без отдельного назначения меняет исходную квадратную матрицу. |
| `v`, `s`, `last` | `v` — входной вектор, `s` — скаляр масштаба; `last` дополняет vec3 четвёртым компонентом при умножении на mat4. |
| `matrices`, `count`, `len` | Массив матриц и число матриц для пакетной инициализации или последовательного умножения. |
| `col1`, `col2`, `row1`, `row2` | Индексы переставляемых столбцов или строк, начиная с нуля. |
| `r`, `c` | В `rmc` — входные векторы строки и столбца: возвращается скаляр `r × m × c`. |

- [`math.linear\mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L12260)

  конвертирует mat4 в SIMD type Apple simd_float4x4

  **Результат:** simd_float4x4

  **Форма вызова [`glm_mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L12260):**

  ```lm2
  math.linear\cglm\mat4_applesimd(input_m)
  ```

  **Реализация в заголовке:** [applesimd.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-25) · [LMX adapter: math.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12253)

  Источник: [applesimd.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-19) · [LMX adapter: math.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12253) · [applesimd.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-25) · [LMX adapter: math.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12253)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_60d8b12d965d6c89).

  <a id="reading-method-capi_60d8b12d965d6c89"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12315)

  скопировать все member [mat] в [dest]

  **Форма вызова [`glm_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12315):**

  ```lm2
  math.linear\cglm\mat4_copy(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-129) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  Источник: [mat4.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-121) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-129) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ff0d447059c4003e).

  <a id="reading-method-capi_ff0d447059c4003e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12352)

  определитель mat4

  **Результат:** определитель

  **Форма вызова [`glm_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12352):**

  ```lm2
  math.linear\cglm\mat4_det(input_mat)
  ```

  <a id="worked-capi_a2860b7bf5633658"></a>
  **Пример на LMX · `glm_mat4_det`**

  Проверим, обратимо ли преобразование transform, которое сжимает все точки в одну плоскость.

  ```lm2
  determinant :float math.linear\cglm\mat4_det(transform)
  singular :int (determinant = 0.0)
  ```

  При нулевом масштабе по одной из осей определитель равен нулю. Исходную высоту восстановить нельзя.

  **Реализация в заголовке:** [mat4.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-615) · [LMX adapter: math.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12340)

  Источник: [mat4.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-606) · [LMX adapter: math.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12340) · [mat4.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-615) · [LMX adapter: math.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12340)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2860b7bf5633658).

  <a id="reading-method-capi_a2860b7bf5633658"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12383)

  сделать данную матрицу тождественной. Это идентично приведенному ниже, но с помощью этой функции это проще сделать, особенно для участников, например. glm_mat4_identity(aStruct->aMatrix);

  **Пример из документации:**

  ```c
  glm_mat4_copy(GLM_MAT4_IDENTITY, mat); // C only

  // or
  mat4 mat = GLM_MAT4_IDENTITY_INIT;
  ```

  **Форма вызова [`glm_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12383):**

  ```lm2
  math.linear\cglm\mat4_identity(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-169) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356)

  Источник: [mat4.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-153) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356) · [mat4.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-169) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_355bd679d6a80ea4).

  <a id="reading-method-capi_355bd679d6a80ea4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17734)

  создать единичную матрицу каждого элемента данного матричного array

  **Форма вызова [`glm_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17734):**

  ```lm2
  math.linear\cglm\mat4_identity_array(input_mat input_count)
  ```

  **Реализация в заголовке:** [mat4.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-184) · [LMX adapter: math.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17721)

  Источник: [mat4.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-174) · [LMX adapter: math.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17721) · [mat4.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-184) · [LMX adapter: math.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17721)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d119d2ba670993e3).

  <a id="reading-method-capi_d119d2ba670993e3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L15933)

  скопируйте mat3 в верхний левый угол mat4

  **Форма вызова [`glm_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L15933):**

  ```lm2
  math.linear\cglm\mat4_ins3(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-287) · [LMX adapter: math.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15920)

  Источник: [mat4.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-279) · [LMX adapter: math.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15920) · [mat4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-287) · [LMX adapter: math.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15920)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_84715a405a889d74).

  <a id="reading-method-capi_84715a405a889d74"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12322)

  инвертировать mat4 и сохранить в dest

  **Форма вызова [`glm_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12322):**

  ```lm2
  math.linear\cglm\mat4_inv(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-652) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  Источник: [mat4.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-644) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-652) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bb4b07b2f306e2cc).

  <a id="reading-method-capi_bb4b07b2f306e2cc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12329)

  инвертировать mat4 и сохранить в dest

  **Форма вызова [`glm_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12329):**

  ```lm2
  math.linear\cglm\mat4_inv_fast(input_mat input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта функция использует обратную аппроксимацию без дополнительных поправок, например, Ньютона-Рафсона. это должно работать быстрее, чем обычно, для большей точности используйте версию glm_mat4_inv.

  примечание: вы потеряете точность, glm_mat4_inv более точен.

  </details>

  **Реализация в заголовке:** [mat4.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-708) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  Источник: [mat4.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-694) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-708) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_65462554eecd91b0).

  <a id="reading-method-capi_65462554eecd91b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_make`](../../docs/core_catalog/bindings/math.lm2#L12925)

  Создать матрицу mat4 из pointer

  **Форма вызова [`glm_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L12925):**

  ```lm2
  math.linear\cglm\mat4_make(input_src input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-791) · [LMX adapter: math.lm2:12912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12912)

  Источник: [mat4.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-783) · [LMX adapter: math.lm2:12912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12912) · [mat4.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-791) · [LMX adapter: math.lm2:12912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12912)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0909f96d80e59d45).

  <a id="reading-method-capi_0909f96d80e59d45"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12171)

  умножьте m1 и m2 на dest

  **Пример из документации:**

  ```c
  mat4 m = GLM_MAT4_IDENTITY_INIT;
  glm_mat4_mul(m, m, m);
  ```

  **Форма вызова [`glm_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12171):**

  ```lm2
  math.linear\cglm\mat4_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Матрицы m1, m2 и dest могут быть одной и той же матрицей, можно написать так:

  </details>

  **Реализация в заголовке:** [mat4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-317) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142)

  Источник: [mat4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-301) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142) · [mat4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-317) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a4cc7e27221a3f88).

  <a id="reading-method-capi_a4cc7e27221a3f88"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L17716)

  mupliply N mat4 матрицы и сохранить результат в dest

  **Пример из документации:**

  ```c
  mat4 m1, m2, m3, m4, res;

  glm_mat4_mulN((mat4 *[]){&m1, &m2, &m3, &m4}, 4, res);
  ```

  **Форма вызова [`glm_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L17716):**

  ```lm2
  math.linear\cglm\mat4_mulN(input_matrices input_len input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  эта function позволяет умножать несколько (более двух или более...) матриц. Умножение будет выполняться в цикле, это может уменьшить размер инструкций, но если len слишком мал, compiler может развернуть весь цикл,
  использование:

  предупреждение: parameter матрицы — это array pointer, а не array mat4!

  </details>

  **Реализация в заголовке:** [mat4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-377) · [LMX adapter: math.lm2:17700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17700)

  Источник: [mat4.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-356) · [LMX adapter: math.lm2:17700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17700) · [mat4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-377) · [LMX adapter: math.lm2:17700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17700)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_86f17b27f15a4441).

  <a id="reading-method-capi_86f17b27f15a4441"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18071)

  умножьте mat4 на vec4 (вектор-столбец) и сохраните в векторе назначения

  **Форма вызова [`glm_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18071):**

  ```lm2
  math.linear\cglm\mat4_mulv(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-399) · [LMX adapter: math.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18056)

  Источник: [mat4.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-390) · [LMX adapter: math.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18056) · [mat4.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-399) · [LMX adapter: math.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18056)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1f7e6f3282d9e04c).

  <a id="reading-method-capi_1f7e6f3282d9e04c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L17920)

  умножить вектор с помощью mat4

  **Форма вызова [`glm_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L17920):**

  ```lm2
  math.linear\cglm\mat4_mulv3(input_m input_v input_last input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  на самом деле результат — vec4, после умножения последний компонент обрезается. если вам это нужно, не используйте эту функцию.

  </details>

  **Реализация в заголовке:** [mat4.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-504) · [LMX adapter: math.lm2:17901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17901)

  Источник: [mat4.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-491) · [LMX adapter: math.lm2:17901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17901) · [mat4.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-504) · [LMX adapter: math.lm2:17901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17901)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f14fbd7287d3fe20).

  <a id="reading-method-capi_f14fbd7287d3fe20"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L17668)

  скопировать верхний левый угол mat4 в mat3

  **Форма вызова [`glm_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L17668):**

  ```lm2
  math.linear\cglm\mat4_pick3(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-241) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17649)

  Источник: [mat4.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-233) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17649) · [mat4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-241) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17649)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb02048ee946e482).

  <a id="reading-method-capi_cb02048ee946e482"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L17675)

  скопировать верхний левый угол mat4 в mat3 (транспонированный)

  **Форма вызова [`glm_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L17675):**

  ```lm2
  math.linear\cglm\mat4_pick3t(input_mat input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  постфикс t означает транспонирование

  </details>

  **Реализация в заголовке:** [mat4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-265) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17649)

  Источник: [mat4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-255) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17649) · [mat4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-265) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17649)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_23e781e575437456).

  <a id="reading-method-capi_23e781e575437456"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_print`](../../docs/core_catalog/bindings/math.lm2#L16538)

  **Форма вызова [`glm_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L16538):**

  ```lm2
  math.linear\cglm\mat4_print(input_matrix input_ostream)
  ```

  **Реализация в заголовке:** [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-120) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16526)

  Источник: [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-120) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16526) · [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=ru#line-120) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e6a82e30429a6be).

  <a id="reading-method-capi_8e6a82e30429a6be"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L22827)

  помощник для R (вектор-строка) * M (матрица) * C (вектор-столбец)

  **Результат:** скалярное значение, например Б(ы)

  **Форма вызова [`glm_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L22827):**

  ```lm2
  math.linear\cglm\mat4_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  rmc означает Строка * Матрица * Столбец.

  результат является скалярным, потому что R * M = Matrix1x4 (вектор-строка), тогда Matrix1x4 * Vec4 (вектор-столбец) = Matrix1x1 (скаляр)

  </details>

  **Реализация в заголовке:** [mat4.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-777) · [LMX adapter: math.lm2:22809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22809)

  Источник: [mat4.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-761) · [LMX adapter: math.lm2:22809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22809) · [mat4.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-777) · [LMX adapter: math.lm2:22809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22809)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aac8747f13d29f26).

  <a id="reading-method-capi_aac8747f13d29f26"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L16590)

  масштабная (умножить на скалярную) матрицу

  **Форма вызова [`glm_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L16590):**

  ```lm2
  math.linear\cglm\mat4_scale(input_m input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить матрицу на скаляр

  </details>

  **Реализация в заголовке:** [mat4.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-592) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565)

  Источник: [mat4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-582) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565) · [mat4.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-592) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1ed7b2987d645d36).

  <a id="reading-method-capi_1ed7b2987d645d36"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L16597)

  масштабировать (умножать на скалярную) матрицу без оптимизации SIMD

  **Форма вызова [`glm_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L16597):**

  ```lm2
  math.linear\cglm\mat4_scale_p(input_m input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  умножить матрицу на скаляр

  </details>

  **Реализация в заголовке:** [mat4.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-575) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565)

  Источник: [mat4.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-565) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565) · [mat4.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-575) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cb6f2b27c119bfcb).

  <a id="reading-method-capi_cb6f2b27c119bfcb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L17625)

  поменять местами два столбца матрицы

  **Форма вызова [`glm_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L17625):**

  ```lm2
  math.linear\cglm\mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация в заголовке:** [mat4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-727) · [LMX adapter: math.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17610)

  Источник: [mat4.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-718) · [LMX adapter: math.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17610) · [mat4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-727) · [LMX adapter: math.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17610)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8cd39844fa2e2d4e).

  <a id="reading-method-capi_8cd39844fa2e2d4e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L17644)

  поменять местами две строки матрицы

  **Форма вызова [`glm_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L17644):**

  ```lm2
  math.linear\cglm\mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация в заголовке:** [mat4.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-743) · [LMX adapter: math.lm2:17629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17629)

  Источник: [mat4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-734) · [LMX adapter: math.lm2:17629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17629) · [mat4.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-743) · [LMX adapter: math.lm2:17629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17629)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3fc973a721fb6c5).

  <a id="reading-method-capi_f3fc973a721fb6c5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13320)

  Создайте матрицу mat4 из parameter преобразования texture.

  **Форма вызова [`glm_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13320):**

  ```lm2
  math.linear\cglm\mat4_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-815) · [LMX adapter: math.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13299)

  Источник: [mat4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-803) · [LMX adapter: math.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13299) · [mat4.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-815) · [LMX adapter: math.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13299)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2f9bb0d220c2a62).

  <a id="reading-method-capi_a2f9bb0d220c2a62"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12234)

  след матрицы

  **Форма вызова [`glm_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12234):**

  ```lm2
  math.linear\cglm\mat4_trace(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сумма элементов на главной диагонали от левого верхнего угла к правому нижнему

  </details>

  **Реализация в заголовке:** [mat4.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-425) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12218)

  Источник: [mat4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-416) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12218) · [mat4.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-425) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12218)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d07dff840ae4f726).

  <a id="reading-method-capi_d07dff840ae4f726"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12240)

  след матрицы (часть вращения)

  **Форма вызова [`glm_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12240):**

  ```lm2
  math.linear\cglm\mat4_trace3(input_m)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  сумма элементов на главной диагонали от левого верхнего угла к правому нижнему

  </details>

  **Реализация в заголовке:** [mat4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-438) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12218)

  Источник: [mat4.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-429) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12218) · [mat4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-438) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12218)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b38c39ce0348e685).

  <a id="reading-method-capi_b38c39ce0348e685"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12274)

  транспонировать mat4 и сохранить результат в той же матрице

  **Форма вызова [`glm_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12274):**

  ```lm2
  math.linear\cglm\mat4_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat4.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-549) · [LMX adapter: math.lm2:12264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12264)

  Источник: [mat4.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-542) · [LMX adapter: math.lm2:12264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12264) · [mat4.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-549) · [LMX adapter: math.lm2:12264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12264)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efc09ea4a688b1ea).

  <a id="reading-method-capi_efc09ea4a688b1ea"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12203)

  транспонировать mat4 и сохранить в dest

  **Форма вызова [`glm_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12203):**

  ```lm2
  math.linear\cglm\mat4_transpose_to(input_m input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  исходная матрица не будет транспонирована, если dest не равен m

  </details>

  **Реализация в заголовке:** [mat4.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-521) · [LMX adapter: math.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12191)

  Источник: [mat4.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-511) · [LMX adapter: math.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12191) · [mat4.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-521) · [LMX adapter: math.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12191)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0f2135b132e66b19).

  <a id="reading-method-capi_0f2135b132e66b19"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12336)

  скопировать все member [mat] в [dest]

  **Форма вызова [`glm_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12336):**

  ```lm2
  math.linear\cglm\mat4_ucopy(input_mat input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  матрица может быть не выровнена, u означает невыровненную, это может быть полезно при копировании матрицы из внешнего источника, например. импортер активов...

  </details>

  **Реализация в заголовке:** [mat4.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-109) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  Источник: [mat4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-98) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-109) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_efa85cefd03e3092).

  <a id="reading-method-capi_efa85cefd03e3092"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12389)

  сделать данную матрицу нулевой.

  **Форма вызова [`glm_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12389):**

  ```lm2
  math.linear\cglm\mat4_zero(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-200) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356)

  Источник: [mat4.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-193) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356) · [mat4.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=ru#line-200) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12bfb98b76ecff09).

  <a id="reading-method-capi_12bfb98b76ecff09"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L19788)

  определить регион комплектования

  **Форма вызова [`glm_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L19788):**

  ```lm2
  math.linear\cglm\pickmatrix(input_center input_size input_vp input_dest)
  ```

  **Реализация в заголовке:** [project.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-149) · [LMX adapter: math.lm2:19770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19770)

  Источник: [project.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-139) · [LMX adapter: math.lm2:19770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19770) · [project.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=ru#line-149) · [LMX adapter: math.lm2:19770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19770)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_df0278646d179916).

  <a id="reading-method-capi_df0278646d179916"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12283)

  **Форма вызова [`glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12283):**

  ```lm2
  math.linear\cglm\glmc_mat4_copy(input_mat input_dest)
  ```

  **Реализация C:** [mat4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-19)

  Источник: [mat4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-26) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3213789def1336b3).

  <a id="reading-method-capi_3213789def1336b3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12345)

  **Форма вызова [`glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12345):**

  ```lm2
  math.linear\cglm\glmc_mat4_det(input_mat)
  ```

  **Реализация C:** [mat4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-127)

  Источник: [mat4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-98) · [LMX adapter: math.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12340) · [mat4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bdabbf5d261364c6).

  <a id="reading-method-capi_bdabbf5d261364c6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12365)

  **Форма вызова [`glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12365):**

  ```lm2
  math.linear\cglm\glmc_mat4_identity(input_mat)
  ```

  **Реализация C:** [mat4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-25)

  Источник: [mat4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-30) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356) · [mat4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a30d7bdaa044b41).

  <a id="reading-method-capi_6a30d7bdaa044b41"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17727)

  **Форма вызова [`glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17727):**

  ```lm2
  math.linear\cglm\glmc_mat4_identity_array(input_mat input_count)
  ```

  **Реализация C:** [mat4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-31)

  Источник: [mat4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-34) · [LMX adapter: math.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17721) · [mat4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c896128b3ac1588).

  <a id="reading-method-capi_2c896128b3ac1588"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L15926)

  **Форма вызова [`glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L15926):**

  ```lm2
  math.linear\cglm\glmc_mat4_ins3(input_mat input_dest)
  ```

  **Реализация C:** [mat4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-55)

  Источник: [mat4.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-50) · [LMX adapter: math.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-15920) · [mat4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d96d2043e94ead5b).

  <a id="reading-method-capi_d96d2043e94ead5b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12289)

  **Форма вызова [`glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12289):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv(input_mat input_dest)
  ```

  **Реализация C:** [mat4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-133)

  Источник: [mat4.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-102) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a73f0eddbc6b3015).

  <a id="reading-method-capi_a73f0eddbc6b3015"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12295)

  **Форма вызова [`glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12295):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv_fast(input_mat input_dest)
  ```

  **Реализация C:** [mat4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-145)

  Источник: [mat4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-110) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_80c9827f779ecbd5).

  <a id="reading-method-capi_80c9827f779ecbd5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L12301)

  **Форма вызова [`glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L12301):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv_precise(input_mat input_dest)
  ```

  **Реализация C:** [mat4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-139)

  Источник: [mat4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-106) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-106) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b82f9a839cc2f52a).

  <a id="reading-method-capi_b82f9a839cc2f52a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L12918)

  **Форма вызова [`glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L12918):**

  ```lm2
  math.linear\cglm\glmc_mat4_make(input_src input_dest)
  ```

  **Реализация C:** [mat4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-169)

  Источник: [mat4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-126) · [LMX adapter: math.lm2:12912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12912) · [mat4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6498661a64de2cfe).

  <a id="reading-method-capi_6498661a64de2cfe"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12148)

  **Форма вызова [`glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12148):**

  ```lm2
  math.linear\cglm\glmc_mat4_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [mat4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-61)

  Источник: [mat4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-54) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12142) · [mat4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a2f5f2d3ef418d1).

  <a id="reading-method-capi_9a2f5f2d3ef418d1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L17708)

  **Форма вызова [`glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L17708):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulN(input_matrices input_len input_dest)
  ```

  **Реализация C:** [mat4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-67)

  Источник: [mat4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-58) · [LMX adapter: math.lm2:17700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17700) · [mat4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4cacc0a6447e835d).

  <a id="reading-method-capi_4cacc0a6447e835d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18063)

  **Форма вызова [`glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18063):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulv(input_m input_v input_dest)
  ```

  **Реализация C:** [mat4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-73)

  Источник: [mat4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-62) · [LMX adapter: math.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18056) · [mat4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_db52befa28de7620).

  <a id="reading-method-capi_db52befa28de7620"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L17911)

  **Форма вызова [`glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L17911):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulv3(input_m input_v input_last input_dest)
  ```

  **Реализация C:** [mat4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-79)

  Источник: [mat4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-66) · [LMX adapter: math.lm2:17901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17901) · [mat4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d682f19e481a33ca).

  <a id="reading-method-capi_d682f19e481a33ca"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L17655)

  **Форма вызова [`glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L17655):**

  ```lm2
  math.linear\cglm\glmc_mat4_pick3(input_mat input_dest)
  ```

  **Реализация C:** [mat4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-43)

  Источник: [mat4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-42) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17649) · [mat4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a5699a557d462ccc).

  <a id="reading-method-capi_a5699a557d462ccc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L17661)

  **Форма вызова [`glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L17661):**

  ```lm2
  math.linear\cglm\glmc_mat4_pick3t(input_mat input_dest)
  ```

  **Реализация C:** [mat4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-49)

  Источник: [mat4.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-46) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17649) · [mat4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3efd4daa396ab53).

  <a id="reading-method-capi_f3efd4daa396ab53"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L16532)

  **Форма вызова [`glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L16532):**

  ```lm2
  math.linear\cglm\glmc_mat4_print(input_matrix input_ostream)
  ```

  **Реализация C:** [io.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=ru#line-15)

  Источник: [io.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-20) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16526) · [io.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=ru#line-20) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16526)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_40a4b9ff625188bc).

  <a id="reading-method-capi_40a4b9ff625188bc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L22818)

  **Форма вызова [`glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L22818):**

  ```lm2
  math.linear\cglm\glmc_mat4_rmc(input_r input_m input_c)
  ```

  **Реализация C:** [mat4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-163)

  Источник: [mat4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-122) · [LMX adapter: math.lm2:22809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-22809) · [mat4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a10cc9eb078f1c4e).

  <a id="reading-method-capi_a10cc9eb078f1c4e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L16571)

  **Форма вызова [`glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L16571):**

  ```lm2
  math.linear\cglm\glmc_mat4_scale(input_m input_s)
  ```

  **Реализация C:** [mat4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-121)

  Источник: [mat4.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-94) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565) · [mat4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_428e2320b986de07).

  <a id="reading-method-capi_428e2320b986de07"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L16577)

  **Форма вызова [`glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L16577):**

  ```lm2
  math.linear\cglm\glmc_mat4_scale_p(input_m input_s)
  ```

  **Реализация C:** [mat4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-115)

  Источник: [mat4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-90) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16565) · [mat4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa6bdb924b2f1511).

  <a id="reading-method-capi_aa6bdb924b2f1511"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L17617)

  **Форма вызова [`glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L17617):**

  ```lm2
  math.linear\cglm\glmc_mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация C:** [mat4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-151)

  Источник: [mat4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-114) · [LMX adapter: math.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17610) · [mat4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_33321eeebb3119f4).

  <a id="reading-method-capi_33321eeebb3119f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L17636)

  **Форма вызова [`glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L17636):**

  ```lm2
  math.linear\cglm\glmc_mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация C:** [mat4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-157)

  Источник: [mat4.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-118) · [LMX adapter: math.lm2:17629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17629) · [mat4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d8acca9b7a7a1e82).

  <a id="reading-method-capi_d8acca9b7a7a1e82"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13309)

  **Форма вызова [`glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13309):**

  ```lm2
  math.linear\cglm\glmc_mat4_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **Реализация C:** [mat4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-175)

  Источник: [mat4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-130) · [LMX adapter: math.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13299) · [mat4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3047d557bed9743).

  <a id="reading-method-capi_f3047d557bed9743"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12223)

  **Форма вызова [`glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12223):**

  ```lm2
  math.linear\cglm\glmc_mat4_trace(input_m)
  ```

  **Реализация C:** [mat4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-85)

  Источник: [mat4.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-70) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12218) · [mat4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aedf7fd8481f08bb).

  <a id="reading-method-capi_aedf7fd8481f08bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12228)

  **Форма вызова [`glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12228):**

  ```lm2
  math.linear\cglm\glmc_mat4_trace3(input_m)
  ```

  **Реализация C:** [mat4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-91)

  Источник: [mat4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-74) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12218) · [mat4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_90d3ea895843d49a).

  <a id="reading-method-capi_90d3ea895843d49a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12268)

  **Форма вызова [`glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12268):**

  ```lm2
  math.linear\cglm\glmc_mat4_transpose(input_m)
  ```

  **Реализация C:** [mat4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-109)

  Источник: [mat4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-86) · [LMX adapter: math.lm2:12264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12264) · [mat4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6ab2824c086d3789).

  <a id="reading-method-capi_6ab2824c086d3789"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12196)

  **Форма вызова [`glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12196):**

  ```lm2
  math.linear\cglm\glmc_mat4_transpose_to(input_m input_dest)
  ```

  **Реализация C:** [mat4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-103)

  Источник: [mat4.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-82) · [LMX adapter: math.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12191) · [mat4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9eeb2a24b86b8ffb).

  <a id="reading-method-capi_9eeb2a24b86b8ffb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12308)

  устарел! используйте версии _copy, _ucopy

  **Форма вызова [`glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12308):**

  ```lm2
  math.linear\cglm\glmc_mat4_ucopy(input_mat input_dest)
  ```

  **Реализация C:** [mat4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-13)

  Источник: [mat4.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-16) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278) · [mat4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-22) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d2de2f948e8e56c).

  <a id="reading-method-capi_8d2de2f948e8e56c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12370)

  **Форма вызова [`glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12370):**

  ```lm2
  math.linear\cglm\glmc_mat4_zero(input_mat)
  ```

  **Реализация C:** [mat4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-37)

  Источник: [mat4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=ru#line-38) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12356) · [mat4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_01c42f042c6e41b3).

  <a id="reading-method-capi_01c42f042c6e41b3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L19779)

  **Форма вызова [`glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L19779):**

  ```lm2
  math.linear\cglm\glmc_pickmatrix(input_center input_size input_vp input_dest)
  ```

  **Реализация C:** [project.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-37)

  Источник: [project.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=ru#line-34) · [LMX adapter: math.lm2:19770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19770) · [project.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_249d66d86f0357b2).

  <a id="reading-method-capi_249d66d86f0357b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L8656)

  **Форма вызова [`glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L8656):**

  ```lm2
  math.linear\cglm\glms_mat4_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (27)</summary>

  - [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-115) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-79) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-93) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-115) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-131) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-147) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-161) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-177) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-192) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-213) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-240) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-260) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-275) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-288) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-300) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-316) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-330) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-346) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-362) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-376) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-388) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-408) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-424) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-439) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-460) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-472) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)
  - [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-490) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)

  </details>

  Источник: [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-115) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649) · [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=ru#line-115) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8649)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_895e1970b4127dfc).

  <a id="reading-method-capi_895e1970b4127dfc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12611)

  **Форма вызова [`glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12611):**

  ```lm2
  math.linear\cglm\glms_mat4_copy(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-93) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606)

  Источник: [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-93) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606) · [mat4.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-88) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_120c9b077cc7a096).

  <a id="reading-method-capi_120c9b077cc7a096"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12635)

  **Форма вызова [`glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12635):**

  ```lm2
  math.linear\cglm\glms_mat4_det(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-376) · [LMX adapter: math.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12630)

  Источник: [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-376) · [LMX adapter: math.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12630) · [mat4.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-370) · [LMX adapter: math.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_297fca80c2e428b8).

  <a id="reading-method-capi_297fca80c2e428b8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L23886)

  **Форма вызова [`glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L23886):**

  ```lm2
  math.linear\cglm\glms_mat4_identity()
  ```

  **Реализация в заголовке:** [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-115) · [LMX adapter: math.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23881)

  Источник: [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-115) · [LMX adapter: math.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23881)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b2cdb806c8a617b5).

  <a id="reading-method-capi_b2cdb806c8a617b5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18894)

  **Форма вызова [`glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18894):**

  ```lm2
  math.linear\cglm\glms_mat4_identity_array(input_mat input_count)
  ```

  **Реализация в заголовке:** [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-131) · [LMX adapter: math.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18887)

  Источник: [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-131) · [LMX adapter: math.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18887) · [mat4.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-127) · [LMX adapter: math.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18887)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72d717c85b91e357).

  <a id="reading-method-capi_72d717c85b91e357"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16232)

  **Форма вызова [`glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16232):**

  ```lm2
  math.linear\cglm\glms_mat4_ins3(input_mat input_dest)
  ```

  **Реализация в заголовке:** [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-192) · [LMX adapter: math.lm2:16223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16223)

  Источник: [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-192) · [LMX adapter: math.lm2:16223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16223) · [mat4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-187) · [LMX adapter: math.lm2:16223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e8ebf636080c57cc).

  <a id="reading-method-capi_e8ebf636080c57cc"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12616)

  **Форма вызова [`glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12616):**

  ```lm2
  math.linear\cglm\glms_mat4_inv(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-388) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606)

  Источник: [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-388) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606) · [mat4.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-383) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96bdb9c393e6d4db).

  <a id="reading-method-capi_96bdb9c393e6d4db"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12621)

  **Форма вызова [`glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12621):**

  ```lm2
  math.linear\cglm\glms_mat4_inv_fast(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-408) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606)

  Источник: [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-408) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606) · [mat4.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-403) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7375195aa6bea46).

  <a id="reading-method-capi_e7375195aa6bea46"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L8727)

  **Форма вызова [`glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L8727):**

  ```lm2
  math.linear\cglm\glms_mat4_make(input_src)
  ```

  **Реализация в заголовке:** [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-472) · [LMX adapter: math.lm2:8721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8721)

  Источник: [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-472) · [LMX adapter: math.lm2:8721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8721) · [mat4.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-467) · [LMX adapter: math.lm2:8721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8721)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c29bd63e98c87a5).

  <a id="reading-method-capi_2c29bd63e98c87a5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12534)

  **Форма вызова [`glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12534):**

  ```lm2
  math.linear\cglm\glms_mat4_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-213) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528)

  Источник: [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-213) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528) · [mat4.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-207) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12528)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0443a9e23c4f96b0).

  <a id="reading-method-capi_0443a9e23c4f96b0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18882)

  **Форма вызова [`glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18882):**

  ```lm2
  math.linear\cglm\glms_mat4_mulN(input_matrices input_len)
  ```

  **Реализация в заголовке:** [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-240) · [LMX adapter: math.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18874)

  Источник: [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-240) · [LMX adapter: math.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18874) · [mat4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-235) · [LMX adapter: math.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18874)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_815a05a8d935e49f).

  <a id="reading-method-capi_815a05a8d935e49f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18993)

  **Форма вызова [`glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18993):**

  ```lm2
  math.linear\cglm\glms_mat4_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-260) · [LMX adapter: math.lm2:18985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18985)

  Источник: [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-260) · [LMX adapter: math.lm2:18985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18985) · [mat4.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-254) · [LMX adapter: math.lm2:18985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18985)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b431a7ae01ffc8a2).

  <a id="reading-method-capi_b431a7ae01ffc8a2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L18952)

  **Форма вызова [`glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L18952):**

  ```lm2
  math.linear\cglm\glms_mat4_mulv3(input_m input_v input_last)
  ```

  **Реализация в заголовке:** [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-316) · [LMX adapter: math.lm2:18940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18940)

  Источник: [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-316) · [LMX adapter: math.lm2:18940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18940) · [mat4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-311) · [LMX adapter: math.lm2:18940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18940)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_652925a7498585a0).

  <a id="reading-method-capi_652925a7498585a0"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L12644)

  **Форма вызова [`glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L12644):**

  ```lm2
  math.linear\cglm\glms_mat4_pick3(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-161) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12639)

  Источник: [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-161) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12639) · [mat4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-156) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12639)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ed352ec5fa8723dd).

  <a id="reading-method-capi_ed352ec5fa8723dd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L12649)

  **Форма вызова [`glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L12649):**

  ```lm2
  math.linear\cglm\glms_mat4_pick3t(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-177) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12639)

  Источник: [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-177) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12639) · [mat4.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-172) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12639)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b829653aab7cb700).

  <a id="reading-method-capi_b829653aab7cb700"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L18166)

  function: матрица CGLM_INLINE void glms_mat4_print(mat4s, FILE *ostream); Матрица CGLM_INLINE void glms_mat3_print(mat3s, FILE *ostream); CGLM_INLINE void glms_vec4_print(vec4s vec, FILE *ostream); CGLM_INLINE void glms_ivec4_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec3_print(vec3s vec, FILE *ostream); CGLM_INLINE void glms_ivec3_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec2_print(vec2s vec, FILE *ostream); CGLM_INLINE void glms_ivec2_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_versor_print(версия vec, FILE *ostream); CGLM_INLINE void glms_aabb_print(vec3s bbox[2], const char *tag, FILE *ostream);

  **Форма вызова [`glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L18166):**

  ```lm2
  math.linear\cglm\glms_mat4_print(input_matrix input_ostream)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function: матрица CGLM_INLINE void glms_mat4_print(mat4s, FILE *ostream); Матрица CGLM_INLINE void glms_mat3_print(mat3s, FILE *ostream); CGLM_INLINE void glms_vec4_print(vec4s vec, FILE *ostream); CGLM_INLINE void glms_ivec4_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec3_print(vec3s vec, FILE *ostream); CGLM_INLINE void glms_ivec3_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec2_print(vec2s vec, FILE *ostream); CGLM_INLINE void glms_ivec2_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_versor_print(версия vec, FILE *ostream); CGLM_INLINE void glms_aabb_print(vec3s bbox[2], const char *tag, FILE *ostream);

  </details>

  **Реализация в заголовке:** [io.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-34) · [LMX adapter: math.lm2:18156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18156)

  Источник: [io.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-8) · [LMX adapter: math.lm2:18156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18156) · [io.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=ru#line-34) · [LMX adapter: math.lm2:18156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18156)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ad4888263904b46e).

  <a id="reading-method-capi_ad4888263904b46e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23267)

  **Форма вызова [`glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23267):**

  ```lm2
  math.linear\cglm\glms_mat4_rmc(input_r input_m input_c)
  ```

  **Реализация в заголовке:** [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-460) · [LMX adapter: math.lm2:23258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23258)

  Источник: [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-460) · [LMX adapter: math.lm2:23258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23258) · [mat4.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-454) · [LMX adapter: math.lm2:23258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23258)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_67db02e1e1ebb798).

  <a id="reading-method-capi_67db02e1e1ebb798"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L18231)

  **Форма вызова [`glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L18231):**

  ```lm2
  math.linear\cglm\glms_mat4_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-362) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224)

  Источник: [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-362) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224) · [mat4.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-356) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_749d9187635cb702).

  <a id="reading-method-capi_749d9187635cb702"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L18237)

  **Форма вызова [`glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L18237):**

  ```lm2
  math.linear\cglm\glms_mat4_scale_p(input_m input_s)
  ```

  **Реализация в заголовке:** [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-346) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224)

  Источник: [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-346) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224) · [mat4.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-340) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18224)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7c6138f7a86567f).

  <a id="reading-method-capi_a7c6138f7a86567f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L18841)

  **Форма вызова [`glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L18841):**

  ```lm2
  math.linear\cglm\glms_mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **Реализация в заголовке:** [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-424) · [LMX adapter: math.lm2:18831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18831)

  Источник: [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-424) · [LMX adapter: math.lm2:18831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18831) · [mat4.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-418) · [LMX adapter: math.lm2:18831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18831)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe55c4653a45c443).

  <a id="reading-method-capi_fe55c4653a45c443"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L18855)

  **Форма вызова [`glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L18855):**

  ```lm2
  math.linear\cglm\glms_mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **Реализация в заголовке:** [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-439) · [LMX adapter: math.lm2:18845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18845)

  Источник: [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-439) · [LMX adapter: math.lm2:18845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18845) · [mat4.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-432) · [LMX adapter: math.lm2:18845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18845)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_72e29cba8eed1c2b).

  <a id="reading-method-capi_72e29cba8eed1c2b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L9377)

  **Форма вызова [`glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L9377):**

  ```lm2
  math.linear\cglm\glms_mat4_textrans(input_sx input_sy input_rot input_tx input_ty)
  ```

  **Реализация в заголовке:** [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-490) · [LMX adapter: math.lm2:9363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9363)

  Источник: [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-490) · [LMX adapter: math.lm2:9363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9363) · [mat4.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-483) · [LMX adapter: math.lm2:9363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9363)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f6142efb7075361c).

  <a id="reading-method-capi_f6142efb7075361c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12570)

  **Форма вызова [`glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12570):**

  ```lm2
  math.linear\cglm\glms_mat4_trace(input_m)
  ```

  **Реализация в заголовке:** [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-275) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12565)

  Источник: [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-275) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12565) · [mat4.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-271) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12565)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93126aa0c10451a8).

  <a id="reading-method-capi_93126aa0c10451a8"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12575)

  **Форма вызова [`glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12575):**

  ```lm2
  math.linear\cglm\glms_mat4_trace3(input_m)
  ```

  **Реализация в заголовке:** [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-288) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12565)

  Источник: [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-288) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12565) · [mat4.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-284) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12565)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6a7231b863ac1f01).

  <a id="reading-method-capi_6a7231b863ac1f01"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12524)

  **Форма вызова [`glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12524):**

  ```lm2
  math.linear\cglm\glms_mat4_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-330) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12512)

  Источник: [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-330) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12512) · [mat4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-325) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12512)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04c4444955d0a31b).

  <a id="reading-method-capi_04c4444955d0a31b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12626)

  **Форма вызова [`glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12626):**

  ```lm2
  math.linear\cglm\glms_mat4_ucopy(input_mat)
  ```

  **Реализация в заголовке:** [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-79) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606)

  Источник: [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-79) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606) · [mat4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-74) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12606)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3a6e8840ba194874).

  <a id="reading-method-capi_3a6e8840ba194874"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L23891)

  **Форма вызова [`glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L23891):**

  ```lm2
  math.linear\cglm\glms_mat4_zero()
  ```

  **Реализация в заголовке:** [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-147) · [LMX adapter: math.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23881)

  Источник: [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=ru#line-147) · [LMX adapter: math.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23881)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e5e18573c5fc1593).

  <a id="reading-method-capi_e5e18573c5fc1593"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
