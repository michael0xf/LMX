# Матрицы и системы уравнений — 2

Матрицы и системы уравнений — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

**Adapter** — метод LMX, который передаёт аргументы функции внешней библиотеки. Таблицы используют имена её параметров. [Имена полей LMX, вызов и результат adapter](../operators.ru.md#adapter-use).

Группа: `math.linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Adapters | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_linmath.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L33082) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L32319) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

<a id="purpose-matrices"></a>
## Матрицы и системы уравнений

Построение и преобразование матриц, матричная арифметика и решение линейных систем.


<a id="family-rectangular"></a>
### Прямоугольные матрицы

| Аргументы | Назначение и использование |
| --- | --- |
| `m`, `m1`, `m2`, `src` | Прямоугольные cglm-матрицы: `matCxR` хранит C столбцов по R элементов; `glms_*` возвращает результат значением. |
| `M`, `R`, `Q`, `T`, `N`, `a`, `b` | Матрицы linmath имеют размер 4 × 4. В арифметике и построении преобразований первый аргумент получает результат; `M` в `invert`/`rotate` и при чтении `col`/`row` — исходная матрица. |
| `r`, `v`, `i` | `r` — выходной vec4 в `col`, `row`, `mul_vec4`; `v` — входной вектор, `i` — индекс строки/столбца. |
| `l`, `r`, `b`, `t`, `n`, `f` | Матрицы linmath имеют размер 4 × 4. В арифметике и построении преобразований первый аргумент получает результат; `M` в `invert`/`rotate` и при чтении `col`/`row` — исходная матрица. |
| `y_fov`, `aspect`, `angle`, `x`, `y`, `z`, `s`, `k` | Углы в радианах, отношение ширины/высоты, компоненты оси/переноса/масштаба и скалярный множитель. |

- [`math.linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L28800)

  Обнулите mat4x2s (dest).

  **Результат:** [out] dest построил mat4x2s из необработанного pointer

  **Форма вызова [`glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L28800):**

  ```lm2
  math.linear\cglm\glms_mat4x2_(input_arg1)
  ```

  <a id="worked-capi_1c23da14ac49a9b6"></a>
  **Пример на LMX · `glms_mat4x2_`**

  Соберём входные данные для `glms_mat4x2_` в одном описании метода.

  ```lm2
  ReadGlmsMat4x2:
      inputZero1 :math.linear\cglm\zero
      return: math.linear\cglm\mat4x2s
      run:
          return: math.linear\cglm\glms_mat4x2_(inputZero1)
  ```

  При вызове `run` получим значение типа `mat4x2s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-45) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28792)
  - [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-59) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28792)
  - [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-78) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28792)
  - [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-93) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28792)
  - [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-107) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28792)
  - [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-121) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28792)

  </details>

  Источник: [mat4x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-38) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28792) · [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-45) · [LMX adapter: math.lm2:28792](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28792)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c23da14ac49a9b6).

  <a id="reading-method-capi_1c23da14ac49a9b6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L8737)

  **Форма вызова [`glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L8737):**

  ```lm2
  math.linear\cglm\glms_mat4x2_make(input_src)
  ```

  **Реализация в заголовке:** [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-59) · [LMX adapter: math.lm2:8731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8731)

  Источник: [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-59) · [LMX adapter: math.lm2:8731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8731) · [mat4x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-54) · [LMX adapter: math.lm2:8731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8731)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b31b5564da5c6ed).

  <a id="reading-method-capi_6b31b5564da5c6ed"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19171)

  **Форма вызова [`glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19171):**

  ```lm2
  math.linear\cglm\glms_mat4x2_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-78) · [LMX adapter: math.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19163)

  Источник: [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-78) · [LMX adapter: math.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19163) · [mat4x2.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-72) · [LMX adapter: math.lm2:19163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6586f8a41405bbc6).

  <a id="reading-method-capi_6586f8a41405bbc6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19185)

  **Форма вызова [`glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19185):**

  ```lm2
  math.linear\cglm\glms_mat4x2_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-93) · [LMX adapter: math.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19176)

  Источник: [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-93) · [LMX adapter: math.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19176) · [mat4x2.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-87) · [LMX adapter: math.lm2:19176](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19176)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e953267f579c313).

  <a id="reading-method-capi_3e953267f579c313"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19158)

  **Форма вызова [`glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19158):**

  ```lm2
  math.linear\cglm\glms_mat4x2_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-121) · [LMX adapter: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150)

  Источник: [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-121) · [LMX adapter: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150) · [mat4x2.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-116) · [LMX adapter: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_410664c1e958edfa).

  <a id="reading-method-capi_410664c1e958edfa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12758)

  **Форма вызова [`glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12758):**

  ```lm2
  math.linear\cglm\glms_mat4x2_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-107) · [LMX adapter: math.lm2:12753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12753)

  Источник: [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-107) · [LMX adapter: math.lm2:12753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12753) · [mat4x2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-102) · [LMX adapter: math.lm2:12753](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12753)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_49a88a16153fcd14).

  <a id="reading-method-capi_49a88a16153fcd14"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L23899)

  **Форма вызова [`glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L23899):**

  ```lm2
  math.linear\cglm\glms_mat4x2_zero()
  ```

  **Реализация в заголовке:** [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-45) · [LMX adapter: math.lm2:23894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23894)

  Источник: [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-45) · [LMX adapter: math.lm2:23894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23894)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_022077fd22a8c29e).

  <a id="reading-method-capi_022077fd22a8c29e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L28812)

  Обнулите mat4x3s (dest).

  **Результат:** [out] dest — mat4x3s, созданный из raw pointer.

  **Форма вызова [`glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L28812):**

  ```lm2
  math.linear\cglm\glms_mat4x3_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-44) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28804)
  - [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-58) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28804)
  - [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-77) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28804)
  - [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-92) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28804)
  - [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-106) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28804)
  - [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-120) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28804)

  </details>

  Источник: [mat4x3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-37) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28804) · [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-44) · [LMX adapter: math.lm2:28804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28804)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53bdcf1bd000a97d).

  <a id="reading-method-capi_53bdcf1bd000a97d"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L8747)

  **Форма вызова [`glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L8747):**

  ```lm2
  math.linear\cglm\glms_mat4x3_make(input_src)
  ```

  **Реализация в заголовке:** [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-58) · [LMX adapter: math.lm2:8741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8741)

  Источник: [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-58) · [LMX adapter: math.lm2:8741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8741) · [mat4x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-53) · [LMX adapter: math.lm2:8741](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-8741)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bcaf2da18de9ec99).

  <a id="reading-method-capi_bcaf2da18de9ec99"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19289)

  **Форма вызова [`glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19289):**

  ```lm2
  math.linear\cglm\glms_mat4x3_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-77) · [LMX adapter: math.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19281)

  Источник: [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-77) · [LMX adapter: math.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19281) · [mat4x3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-71) · [LMX adapter: math.lm2:19281](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19281)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0899c66149c37fb).

  <a id="reading-method-capi_e0899c66149c37fb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19303)

  **Форма вызова [`glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19303):**

  ```lm2
  math.linear\cglm\glms_mat4x3_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-92) · [LMX adapter: math.lm2:19294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19294)

  Источник: [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-92) · [LMX adapter: math.lm2:19294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19294) · [mat4x3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-86) · [LMX adapter: math.lm2:19294](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19294)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_458d2de486e547b7).

  <a id="reading-method-capi_458d2de486e547b7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19276)

  **Форма вызова [`glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19276):**

  ```lm2
  math.linear\cglm\glms_mat4x3_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-120) · [LMX adapter: math.lm2:19268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19268)

  Источник: [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-120) · [LMX adapter: math.lm2:19268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19268) · [mat4x3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-115) · [LMX adapter: math.lm2:19268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19268)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8a797436cc2610a).

  <a id="reading-method-capi_c8a797436cc2610a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12799)

  **Форма вызова [`glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12799):**

  ```lm2
  math.linear\cglm\glms_mat4x3_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-106) · [LMX adapter: math.lm2:12794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12794)

  Источник: [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-106) · [LMX adapter: math.lm2:12794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12794) · [mat4x3.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-101) · [LMX adapter: math.lm2:12794](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12794)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4603411aef22a3c4).

  <a id="reading-method-capi_4603411aef22a3c4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L23907)

  **Форма вызова [`glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L23907):**

  ```lm2
  math.linear\cglm\glms_mat4x3_zero()
  ```

  **Реализация в заголовке:** [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-44) · [LMX adapter: math.lm2:23902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23902)

  Источник: [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-44) · [LMX adapter: math.lm2:23902](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23902)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_645daca3d2a3cfa1).

  <a id="reading-method-capi_645daca3d2a3cfa1"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L33276)

  **Форма вызова [`mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L33276):**

  ```lm2
  math.linear\linmath\mat4x4_add(input_M input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33269)

  Источник: [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a91b25f97bef8e88).

  <a id="reading-method-capi_a91b25f97bef8e88"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L33319)

  **Форма вызова [`mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L33319):**

  ```lm2
  math.linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
  ```

  **Реализация в заголовке:** [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576) · [LMX adapter: math.lm2:33308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33308)

  Источник: [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576) · [LMX adapter: math.lm2:33308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33308)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8ccb6d15de0c0dc7).

  <a id="reading-method-capi_8ccb6d15de0c0dc7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L33580)

  **Форма вызова [`mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L33580):**

  ```lm2
  math.linear\linmath\mat4x4_col(input_r input_M input_i)
  ```

  **Реализация в заголовке:** [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125) · [LMX adapter: math.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33572)

  Источник: [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125) · [LMX adapter: math.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33572)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_09c54dc7816ec8e4).

  <a id="reading-method-capi_09c54dc7816ec8e4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L33168)

  **Форма вызова [`mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L33168):**

  ```lm2
  math.linear\linmath\mat4x4_dup(input_M input_N)
  ```

  **Реализация в заголовке:** [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113) · [LMX adapter: math.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33162)

  Источник: [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113) · [LMX adapter: math.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8dea46093a5fda1a).

  <a id="reading-method-capi_8dea46093a5fda1a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L33342)

  **Форма вызова [`mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L33342):**

  ```lm2
  math.linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202) · [LMX adapter: math.lm2:33335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33335)

  Источник: [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202) · [LMX adapter: math.lm2:33335](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33335)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9b2da424afddb6fa).

  <a id="reading-method-capi_9b2da424afddb6fa"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L33146)

  **Форма вызова [`mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L33146):**

  ```lm2
  math.linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Реализация в заголовке:** [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342) · [LMX adapter: math.lm2:33135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33135)

  Источник: [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342) · [LMX adapter: math.lm2:33135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_c977f362f4cc7b41).

  <a id="reading-method-capi_c977f362f4cc7b41"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L33090)

  **Форма вызова [`mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L33090):**

  ```lm2
  math.linear\linmath\mat4x4_identity(input_M)
  ```

  **Реализация в заголовке:** [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106) · [LMX adapter: math.lm2:33086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33086)

  Источник: [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106) · [LMX adapter: math.lm2:33086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33086)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8afa026c8a3953bb).

  <a id="reading-method-capi_8afa026c8a3953bb"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L33194)

  **Форма вызова [`mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L33194):**

  ```lm2
  math.linear\linmath\mat4x4_invert(input_T input_M)
  ```

  **Реализация в заголовке:** [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278) · [LMX adapter: math.lm2:33188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33188)

  Источник: [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278) · [LMX adapter: math.lm2:33188](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33188)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_dd82e666a6bd6b54).

  <a id="reading-method-capi_dd82e666a6bd6b54"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-linmath-transform-roundtrip"></a>
  **Перенос точки и обратное преобразование**

  Точка (1,2,3) переходит из локальных координат в мировые с переносом на (10,−2,5). Запишем её однородными координатами (1,2,3,1): последняя единица позволяет матрице учитывать перенос. Затем обратим матрицу и вернём точку обратно.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathTransformRoundtrip:
      return: int
      run:
          math.linear\linmath\mat4x4: transform inverse
          math.linear\linmath\vec4:
              local := [1.0, 2.0, 3.0, 1.0]
              world := [0.0, 0.0, 0.0, 0.0]
              restored := [0.0, 0.0, 0.0, 0.0]
          math.linear\mat4x4_translate(transform, 10.0, -2.0, 5.0)
          math.linear\mat4x4_mul_vec4(world transform local)
          math.linear\mat4x4_invert(inverse transform)
          math.linear\mat4x4_mul_vec4(restored inverse world)
          standard.assert(world[0] = 11.0)
          standard.assert(world[1] = 0.0)
          standard.assert(world[2] = 8.0)
          standard.assert(world[3] = 1.0)
          i :int 0
          while: i < 4
              standard.assert(math.fabs(restored[i] - local[i]) < 1e-6)
              i := i + 1
          standard.puts("world = (11, 0, 8); local point restored")
          return: 0
  ```

  Мировые координаты равны (11,0,8). Обратное преобразование восстанавливает все четыре исходные координаты.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.lm3&lang=ru&ref=main#line-1)

- [`math.linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L33355)

  **Форма вызова [`mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L33355):**

  ```lm2
  math.linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
  ```

  **Реализация в заголовке:** [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400) · [LMX adapter: math.lm2:33347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33347)

  Источник: [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400) · [LMX adapter: math.lm2:33347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33347)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6ad1151670490ac7).

  <a id="reading-method-capi_6ad1151670490ac7"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L33283)

  **Форма вызова [`mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L33283):**

  ```lm2
  math.linear\linmath\mat4x4_mul(input_M input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33269)

  Источник: [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7597625fb04e8871).

  <a id="reading-method-capi_7597625fb04e8871"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L33600)

  **Форма вызова [`mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L33600):**

  ```lm2
  math.linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
  ```

  **Реализация в заголовке:** [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176) · [LMX adapter: math.lm2:33592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33592)

  Источник: [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176) · [LMX adapter: math.lm2:33592](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33592)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7b5a96bd2f0100e4).

  <a id="reading-method-capi_7b5a96bd2f0100e4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L33157)

  **Форма вызова [`mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L33157):**

  ```lm2
  math.linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Реализация в заголовке:** [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358) · [LMX adapter: math.lm2:33135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33135)

  Источник: [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358) · [LMX adapter: math.lm2:33135](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33135)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_b1084dc8db452964).

  <a id="reading-method-capi_b1084dc8db452964"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L33184)

  **Форма вызова [`mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L33184):**

  ```lm2
  math.linear\linmath\mat4x4_orthonormalize(input_R input_M)
  ```

  **Реализация в заголовке:** [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319) · [LMX adapter: math.lm2:33178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33178)

  Источник: [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319) · [LMX adapter: math.lm2:33178](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33178)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6d4d0c7a2a64debd).

  <a id="reading-method-capi_6d4d0c7a2a64debd"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L33130)

  **Форма вызова [`mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L33130):**

  ```lm2
  math.linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
  ```

  **Реализация в заголовке:** [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374) · [LMX adapter: math.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33120)

  Источник: [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374) · [LMX adapter: math.lm2:33120](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33120)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_3faf16e0c33c8372).

  <a id="reading-method-capi_3faf16e0c33c8372"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L33264)

  **Форма вызова [`mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L33264):**

  ```lm2
  math.linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
  ```

  **Реализация в заголовке:** [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208) · [LMX adapter: math.lm2:33253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33253)

  Источник: [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208) · [LMX adapter: math.lm2:33253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33253)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a590700f113d9380).

  <a id="reading-method-capi_a590700f113d9380"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L33219)

  **Форма вызова [`mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L33219):**

  ```lm2
  math.linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
  ```

  **Реализация в заголовке:** [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33211)

  Источник: [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a778bbc83299b418).

  <a id="reading-method-capi_a778bbc83299b418"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L33226)

  **Форма вызова [`mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L33226):**

  ```lm2
  math.linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
  ```

  **Реализация в заголовке:** [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33211)

  Источник: [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9f9f4d15de279a44).

  <a id="reading-method-capi_9f9f4d15de279a44"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L33233)

  **Форма вызова [`mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L33233):**

  ```lm2
  math.linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
  ```

  **Реализация в заголовке:** [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33211)

  Источник: [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266) · [LMX adapter: math.lm2:33211](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33211)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_e789b9cc963d2cd5).

  <a id="reading-method-capi_e789b9cc963d2cd5"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L33587)

  **Форма вызова [`mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L33587):**

  ```lm2
  math.linear\linmath\mat4x4_row(input_r input_M input_i)
  ```

  **Реализация в заголовке:** [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119) · [LMX adapter: math.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33572)

  Источник: [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119) · [LMX adapter: math.lm2:33572](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33572)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_2a297bc79c9925f4).

  <a id="reading-method-capi_2a297bc79c9925f4"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L33207)

  **Форма вызова [`mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L33207):**

  ```lm2
  math.linear\linmath\mat4x4_scale(input_M input_a input_k)
  ```

  **Реализация в заголовке:** [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152) · [LMX adapter: math.lm2:33199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33199)

  Источник: [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152) · [LMX adapter: math.lm2:33199](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33199)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_e83854fb6389a433).

  <a id="reading-method-capi_e83854fb6389a433"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L33248)

  **Форма вызова [`mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L33248):**

  ```lm2
  math.linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
  ```

  **Реализация в заголовке:** [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158) · [LMX adapter: math.lm2:33238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33238)

  Источник: [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158) · [LMX adapter: math.lm2:33238](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33238)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7dbff20d15e52dc9).

  <a id="reading-method-capi_7dbff20d15e52dc9"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L33290)

  **Форма вызова [`mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L33290):**

  ```lm2
  math.linear\linmath\mat4x4_sub(input_M input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33269)

  Источник: [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146) · [LMX adapter: math.lm2:33269](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33269)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_73a57e9e7bcc3072).

  <a id="reading-method-capi_73a57e9e7bcc3072"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L33115)

  **Форма вызова [`mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L33115):**

  ```lm2
  math.linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
  ```

  **Реализация в заголовке:** [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185) · [LMX adapter: math.lm2:33107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33107)

  Источник: [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185) · [LMX adapter: math.lm2:33107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33107)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6fad30afe3ef34b2).

  <a id="reading-method-capi_6fad30afe3ef34b2"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L33103)

  **Форма вызова [`mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L33103):**

  ```lm2
  math.linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
  ```

  **Реализация в заголовке:** [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192) · [LMX adapter: math.lm2:33095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33095)

  Источник: [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192) · [LMX adapter: math.lm2:33095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33095)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_eb22c9b9f7de5934).

  <a id="reading-method-capi_eb22c9b9f7de5934"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L33174)

  **Форма вызова [`mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L33174):**

  ```lm2
  math.linear\linmath\mat4x4_transpose(input_M input_N)
  ```

  **Реализация в заголовке:** [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131) · [LMX adapter: math.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33162)

  Источник: [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131) · [LMX adapter: math.lm2:33162](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33162)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8468552a2a3fa44b).

  <a id="reading-method-capi_8468552a2a3fa44b"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-matrix4"></a>
### Матрицы 4 × 4

| Аргументы | Назначение и использование |
| --- | --- |
| `center`, `size` | Центр `[x, y]` и размер `[width, height]` выбранной области окна. |
| `vp` | Viewport `[x, y, width, height]`; результат — матрица, отображающая выбранную область на весь viewport. |

- [`math.linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20018)

  определить регион комплектования

  **Результат:** координаты проекции

  **Форма вызова [`glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20018):**

  ```lm2
  math.linear\cglm\glms_pickmatrix(input_center input_size input_vp)
  ```

  <a id="worked-capi_a7bc8d4d9d374162"></a>
  **Пример на LMX · `glms_pickmatrix`**

  Соберём входные данные для `glms_pickmatrix` в одном описании метода.

  ```lm2
  ReadGlmsPickmatrix:
      center :math.linear\cglm\vec2s
      size :math.linear\cglm\vec2s
      vp :math.linear\cglm\vec4s
      return: math.linear\cglm\mat4s
      run:
          return: math.linear\cglm\glms_pickmatrix(center size vp)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-156) · [LMX adapter: math.lm2:20008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20008)

  Источник: [project.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-146) · [LMX adapter: math.lm2:20008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20008) · [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-156) · [LMX adapter: math.lm2:20008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20008)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7bc8d4d9d374162).

  <a id="reading-method-capi_a7bc8d4d9d374162"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | Матрицы `mf16`: размеры хранятся в `rows`/`columns`, элементы — Q16.16. `at` и `bt` передаются уже транспонированными. |
| `dest`, `q`, `r` | Матрица результата; QR-разложение заполняет `q` и `r`. |
| `scalar`, `value` | Скаляр для умножения, деления или заполнения в том же формате Q16.16. |
| `reorthogonalize` | Повторная ортогонализация при QR-разложении. |

- [`math.linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L32516)

  Кроме сложения и вычитания разрешены a = dest и b = dest.

  **Форма вызова [`mf16_add`](../../docs/core_catalog/bindings/math.lm2#L32516):**

  ```lm2
  math.linear\libfixmatrix\mf16_add(input_dest input_a input_b)
  ```

  **Реализация C:** [fixmatrix.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-162)

  Источник: [fixmatrix.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-80) · [LMX adapter: math.lm2:32508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32508) · [fixmatrix.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-81) · [LMX adapter: math.lm2:32508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32508)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_9b5f724e8d4e66de).

  <a id="reading-method-capi_9b5f724e8d4e66de"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L32466)

  Разложение Холецкого симметричной положительно определенной матрицы (квадратный корень матрицы)

  **Форма вызова [`mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L32466):**

  ```lm2
  math.linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Находит L так, что L L' = A и L является нижнетреугольным.

  Любые отрицательные квадратные корни в вычислениях сводятся к нулю. Если они меньше -0.001, FIXMATRIX_NEGATIVE
  , устанавливается flag error. Маленькие отрицательные значения часто вызваны ошибками округления, тогда как большие отрицательные значения указывают на неположительно определенную матрицу.

  Матрица не проверяется на симметричность. Используются только значения в левом нижнем треугольнике.

  Dest и матрица могут иметь псевдонимы.

  *********************** Разложение Холецкого *
  ************************

  </details>

  **Реализация C:** [fixmatrix.c:410](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-410)

  Источник: [fixmatrix.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-406) · [fixmatrix.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-125) · [LMX adapter: math.lm2:32457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32457)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_eeddb47ff9c38534).

  <a id="reading-method-capi_eeddb47ff9c38534"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32495)

  **Форма вызова [`mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L32495):**

  ```lm2
  math.linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
  ```

  **Реализация C:** [fixmatrix.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-247)

  Источник: [fixmatrix.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-91) · [LMX adapter: math.lm2:32487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32487)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8fe3b7524ccf3b09).

  <a id="reading-method-capi_8fe3b7524ccf3b09"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L32444)

  function инициализации. Они ожидают, что количество строк и столбцов будет установлено вызывающим абонентом, все остальное инициализируется function.

  **Форма вызова [`mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L32444):**

  ```lm2
  math.linear\libfixmatrix\mf16_fill(input_dest input_value)
  ```

  <a id="worked-capi_d47daf5b099cb261"></a>
  **Пример на LMX · `mf16_fill`**

  Посчитаем вызовы `mf16_fill` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math.linear\libfixmatrix\mf16_fill(dest givenValue)
      calls += 1
  ```

  Переменную `calls` обнуляют до начала обработки. При пустой очереди счётчик не меняется.

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Заполните все записи одинаковым значением и очистите статус ошибки.

  ************************* function инициализации *
  **************************

  </details>

  **Реализация C:** [fixmatrix.c:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-8)

  Источник: [fixmatrix.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-4) · [fixmatrix.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-62) · [LMX adapter: math.lm2:32435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32435)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_d47daf5b099cb261).

  <a id="reading-method-capi_d47daf5b099cb261"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L32452)

  Заполните диагональные записи заданным значением, а все остальное нулями и очистите статус ошибки.

  **Форма вызова [`mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L32452):**

  ```lm2
  math.linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
  ```

  **Реализация C:** [fixmatrix.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-22)

  Источник: [fixmatrix.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-68) · [LMX adapter: math.lm2:32435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32435) · [fixmatrix.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-69) · [LMX adapter: math.lm2:32435](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32435)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_815efb4ef6d87d4e).

  <a id="reading-method-capi_815efb4ef6d87d4e"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L32475)

  Матричное обращение матрицы путем ее нижнетреугольного разложения.

  **Форма вызова [`mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L32475):**

  ```lm2
  math.linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Находит inv(A) через L, так что A inv(A) = I и I — единичная матрица, а L — нижняя треугольная матрица, такая что L L' = A.

  Требуемую нижнюю треугольную матрицу можно получить с помощью mf16_cholesky().

  Матрица не проверяется на симметричность. Используются только значения в левом нижнем треугольнике.

  Dest и матрица могут иметь псевдонимы.

  ******************************** Нижнетреугольная обратная матрица *
  ********************************

  </details>

  **Реализация C:** [fixmatrix.c:488](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-488)

  Источник: [fixmatrix.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-484) · [fixmatrix.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-141) · [LMX adapter: math.lm2:32457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32457)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_dabeddf574585582).

  <a id="reading-method-capi_dabeddf574585582"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32524)

  Операции между двумя матрицами

  **Форма вызова [`mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L32524):**

  ```lm2
  math.linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ****************************** Операции между матрицами 2 *
  *******************************

  </details>

  **Реализация C:** [fixmatrix.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-39)

  Источник: [fixmatrix.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-35) · [fixmatrix.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-71) · [LMX adapter: math.lm2:32508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32508)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_6cf9b89544559a6a).

  <a id="reading-method-capi_6cf9b89544559a6a"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

  <a id="scenario-more_science_fixed_matrix_scale"></a>
  **Масштабирование точки матрицей**

  Матрица diag(2,3) масштабирует две координаты независимо. Умножим её на столбец [4,5] в формате фиксированной точки Q16.16.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"
  include: "../bindings/extensions/numeric_extra_libfixmath.lm2"

  FixedMatrixScale:
      return: int
      run:
          math.linear\libfixmatrix\mf16: a b out
          standard.memset(@a 0 sizeof(a))
          standard.memset(@b 0 sizeof(b))
          standard.memset(@out 0 sizeof(out))
          a\rows := 2
          a\columns := 2
          b\rows := 2
          b\columns := 1
          a\data[0][0] := 2 * numeric_extra_libfixmath.one()
          a\data[1][1] := 3 * numeric_extra_libfixmath.one()
          b\data[0][0] := 4 * numeric_extra_libfixmath.one()
          b\data[1][0] := 5 * numeric_extra_libfixmath.one()
          math.linear\mf16_mul(@out @a @b)
          standard.assert(out\rows = 2 && out\columns = 1 && out\errors = 0)
          standard.assert(out\data[0][0] = 8 * numeric_extra_libfixmath.one() && out\data[1][0] = 15 * numeric_extra_libfixmath.one())
          standard.puts("Q16.16 matrix result = [8, 15]; shape = 2x1")
          return: 0
  ```

  Результат — столбец [8,15] размером 2×1. Проверим также отсутствие флагов переполнения и несовместимых размеров.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.lm3&lang=ru&ref=main#line-1)

- [`math.linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L32555)

  Умножить транспонирование at на b

  **Форма вызова [`mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L32555):**

  ```lm2
  math.linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
  ```

  **Реализация C:** [fixmatrix.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-71)

  Источник: [fixmatrix.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-70) · [fixmatrix.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-74) · [LMX adapter: math.lm2:32547](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32547)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_1b658dde67f7005f).

  <a id="reading-method-capi_1b658dde67f7005f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L32543)

  Умножьте a с транспонированием bt

  **Форма вызова [`mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L32543):**

  ```lm2
  math.linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
  ```

  **Реализация C:** [fixmatrix.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-102)

  Источник: [fixmatrix.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-77) · [LMX adapter: math.lm2:32535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32535) · [fixmatrix.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-78) · [LMX adapter: math.lm2:32535](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32535)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_e750a3b914e05c59).

  <a id="reading-method-capi_e750a3b914e05c59"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32503)

  Операции над матрицей и скалярной матрицей и псевдонимом dest.

  **Форма вызова [`mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L32503):**

  ```lm2
  math.linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
  ```

  **Реализация C:** [fixmatrix.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-242)

  Источник: [fixmatrix.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-88) · [LMX adapter: math.lm2:32487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32487) · [fixmatrix.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-90) · [LMX adapter: math.lm2:32487](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32487)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8b99ed3c63cc877c).

  <a id="reading-method-capi_8b99ed3c63cc877c"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L32599)

  QR-разложение матрицы

  **Форма вызова [`mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L32599):**

  ```lm2
  math.linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Находит Q и R так, что QR = A, Q является ортогональным, а R является верхнетреугольным.

  Эта function не поддерживает матрицы с недостаточным рангом.
  Если Rank(A) < cols(A), устанавливается FIXMATRIX_SINGULAR.

  Поддерживаются переопределенные системы строк (A) > столбцов (A).
  Для них возвращается факторизация 'economy', где q не является квадратным. mf16_solve затем вернет решение по методу наименьших квадратов.

  Указание реортогонализации > 0 увеличивает количество итераций и повышает точность результатов. Реортогонализация = 0 — самый быстрый метод, который обычно дает ошибку округления 0.1-0.5%. Значения >1 редко повышают точность.

  В mf16_qr_decomposition q и матрица или, альтернативно, r и матрица могут быть псевдонимами, т.е. указывать на одну и ту же ячейку memory.

  </details>

  **Реализация C:** [fixmatrix.c:282](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-282)

  Источник: [fixmatrix.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-93) · [LMX adapter: math.lm2:32589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32589) · [fixmatrix.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-112) · [LMX adapter: math.lm2:32589](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32589)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_430c6b6cd34a0b11).

  <a id="reading-method-capi_430c6b6cd34a0b11"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L32572)

  Решение системы линейных уравнений Ax = b или, что то же самое, левого деления A\b с использованием QR-разложения. Матрица — это b, а x сохраняется в dest. Dest может иметь псевдоним с матрицей или q, но не с r. матрица может иметь несколько столбцов, которые затем решаются независимо. Если вы действительно хотите и думаете, что инвертировать матрицы — это хорошая идея, вы можете сделать это, передав идентификационную матрицу как 'matrix'.

  **Форма вызова [`mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L32572):**

  ```lm2
  math.linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
  ```

  **Реализация C:** [fixmatrix.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-352)

  Источник: [fixmatrix.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-114) · [LMX adapter: math.lm2:32560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32560) · [fixmatrix.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-123) · [LMX adapter: math.lm2:32560](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32560)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_3ad3cbe1f15c479f).

  <a id="reading-method-capi_3ad3cbe1f15c479f"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L32531)

  **Форма вызова [`mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L32531):**

  ```lm2
  math.linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
  ```

  **Реализация C:** [fixmatrix.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-167)

  Источник: [fixmatrix.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-82) · [LMX adapter: math.lm2:32508](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32508)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8efd1b3e777d52e6).

  <a id="reading-method-capi_8efd1b3e777d52e6"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

- [`math.linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L32482)

  Операции с одной матрицей и псевдонимом dest can.

  **Форма вызова [`mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L32482):**

  ```lm2
  math.linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ****************************** Операции над одной матрицей *
  *******************************

  </details>

  **Реализация C:** [fixmatrix.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-176)

  Источник: [fixmatrix.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-172) · [fixmatrix.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-84) · [LMX adapter: math.lm2:32457](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-32457)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_19748d40ecea5ec3).

  <a id="reading-method-capi_19748d40ecea5ec3"></a>

  [По теме: Как vectors, matrices и scene files описывают объекты в пространстве](../read.html?doc=html/reading/vectors-transforms.ru.md&lang=ru)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
