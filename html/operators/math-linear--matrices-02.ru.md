# Матрицы и системы уравнений — 2

Матрицы и системы уравнений — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/base_linmath.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L33876) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8999) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L33097) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L30018)

  Обнулите mat4x2s (dest).

  **Результат:** [out] dest построил mat4x2s из необработанного pointer

  **Форма вызова [`glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L30018):**

  ```lm2
  math\linear\cglm\glms_mat4x2_(input_arg1)
  ```

  <a id="worked-capi_1c23da14ac49a9b6"></a>
  **Пример на LMX · `glms_mat4x2_`**

  Соберём входные данные для `glms_mat4x2_` в одном описании метода.

  ```lm2
  ReadGlmsMat4x2:
      math\linear\cglm\zero: inputZero1
      return: math\linear\cglm\mat4x2s
      run:
          return: math\linear\cglm\glms_mat4x2_(inputZero1)
  ```

  При вызове `run` получим значение типа `mat4x2s`. Его можно передать следующему методу с таким же типом входа.

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30010)
  - [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30010)
  - [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30010)
  - [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30010)
  - [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30010)
  - [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30010)

  </details>

  Источник: [mat4x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30010) · [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:30010](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30010)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1c23da14ac49a9b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9149)

  **Форма вызова [`glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9149):**

  ```lm2
  math\linear\cglm\glms_mat4x2_make(input_src)
  ```

  **Реализация в заголовке:** [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9143)

  Источник: [mat4x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:9143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9143) · [mat4x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:9143](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9143)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6b31b5564da5c6ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20040)

  **Форма вызова [`glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L20040):**

  ```lm2
  math\linear\cglm\glms_mat4x2_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20032)

  Источник: [mat4x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20032) · [mat4x2.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:20032](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20032)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6586f8a41405bbc6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20054)

  **Форма вызова [`glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L20054):**

  ```lm2
  math\linear\cglm\glms_mat4x2_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20045)

  Источник: [mat4x2.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20045) · [mat4x2.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-87) · [Адаптер LMX: math.lm2:20045](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20045)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3e953267f579c313).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20027)

  **Форма вызова [`glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L20027):**

  ```lm2
  math\linear\cglm\glms_mat4x2_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20019)

  Источник: [mat4x2.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20019) · [mat4x2.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:20019](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20019)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_410664c1e958edfa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L13536)

  **Форма вызова [`glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L13536):**

  ```lm2
  math\linear\cglm\glms_mat4x2_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:13531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13531)

  Источник: [mat4x2.h:107](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-107) · [Адаптер LMX: math.lm2:13531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13531) · [mat4x2.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:13531](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13531)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_49a88a16153fcd14).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L24833)

  **Форма вызова [`glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L24833):**

  ```lm2
  math\linear\cglm\glms_mat4x2_zero()
  ```

  **Реализация в заголовке:** [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:24828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24828)

  Источник: [mat4x2.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x2.h&lang=ru#line-45) · [Адаптер LMX: math.lm2:24828](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24828)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_022077fd22a8c29e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L30030)

  Обнулите mat4x3s (dest).

  **Результат:** [out] dest — mat4x3s, созданный из raw pointer.

  **Форма вызова [`glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L30030):**

  ```lm2
  math\linear\cglm\glms_mat4x3_(input_arg1)
  ```

  <details>
  <summary>Реализация в заголовке — варианты исходников (6)</summary>

  - [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30022)
  - [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30022)
  - [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30022)
  - [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30022)
  - [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30022)
  - [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30022)

  </details>

  Источник: [mat4x3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-37) · [Адаптер LMX: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30022) · [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:30022](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-30022)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53bdcf1bd000a97d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9159)

  **Форма вызова [`glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9159):**

  ```lm2
  math\linear\cglm\glms_mat4x3_make(input_src)
  ```

  **Реализация в заголовке:** [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9153)

  Источник: [mat4x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9153) · [mat4x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-53) · [Адаптер LMX: math.lm2:9153](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9153)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bcaf2da18de9ec99).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L20158)

  **Форма вызова [`glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L20158):**

  ```lm2
  math\linear\cglm\glms_mat4x3_mul(input_m1 input_m2)
  ```

  **Реализация в заголовке:** [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:20150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20150)

  Источник: [mat4x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:20150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20150) · [mat4x3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:20150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20150)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0899c66149c37fb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L20172)

  **Форма вызова [`glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L20172):**

  ```lm2
  math\linear\cglm\glms_mat4x3_mulv(input_m input_v)
  ```

  **Реализация в заголовке:** [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:20163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20163)

  Источник: [mat4x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:20163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20163) · [mat4x3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:20163](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_458d2de486e547b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L20145)

  **Форма вызова [`glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L20145):**

  ```lm2
  math\linear\cglm\glms_mat4x3_scale(input_m input_s)
  ```

  **Реализация в заголовке:** [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:20137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20137)

  Источник: [mat4x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:20137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20137) · [mat4x3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:20137](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20137)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8a797436cc2610a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L13598)

  **Форма вызова [`glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L13598):**

  ```lm2
  math\linear\cglm\glms_mat4x3_transpose(input_m)
  ```

  **Реализация в заголовке:** [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13593)

  Источник: [mat4x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13593) · [mat4x3.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-101) · [Адаптер LMX: math.lm2:13593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13593)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4603411aef22a3c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L24841)

  **Форма вызова [`glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L24841):**

  ```lm2
  math\linear\cglm\glms_mat4x3_zero()
  ```

  **Реализация в заголовке:** [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24836)

  Источник: [mat4x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4x3.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:24836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-24836)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_645daca3d2a3cfa1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L34097)

  **Форма вызова [`mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L34097):**

  ```lm2
  math\linear\linmath\mat4x4_add(input_M input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

  Источник: [linmath.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a91b25f97bef8e88).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:140 (linmath: mat4x4_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L34141)

  **Форма вызова [`mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L34141):**

  ```lm2
  math\linear\linmath\mat4x4_arcball(input_R input_M input__a input__b input_s)
  ```

  **Реализация в заголовке:** [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576) · [Адаптер LMX: math.lm2:34129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34129)

  Источник: [linmath.h:576](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576) · [Адаптер LMX: math.lm2:34129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34129)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8ccb6d15de0c0dc7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:576 (linmath: mat4x4_arcball)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-576) · [Адаптер LMX: math.lm2:34129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34129)

- [`math\linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L34409)

  **Форма вызова [`mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L34409):**

  ```lm2
  math\linear\linmath\mat4x4_col(input_r input_M input_i)
  ```

  **Реализация в заголовке:** [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

  Источник: [linmath.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_09c54dc7816ec8e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:125 (linmath: mat4x4_col)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

- [`math\linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L33983)

  **Форма вызова [`mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L33983):**

  ```lm2
  math\linear\linmath\mat4x4_dup(input_M input_N)
  ```

  **Реализация в заголовке:** [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

  Источник: [linmath.h:113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8dea46093a5fda1a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:113 (linmath: mat4x4_dup)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-113) · [Адаптер LMX: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L34165)

  **Форма вызова [`mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L34165):**

  ```lm2
  math\linear\linmath\mat4x4_from_vec3_mul_outer(input_M input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:34157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34157)

  Источник: [linmath.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:34157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34157)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9b2da424afddb6fa).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:202 (linmath: mat4x4_from_vec3_mul_outer)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-202) · [Адаптер LMX: math.lm2:34157](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34157)

- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L33961)

  **Форма вызова [`mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L33961):**

  ```lm2
  math\linear\linmath\mat4x4_frustum(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Реализация в заголовке:** [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

  Источник: [linmath.h:342](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_c977f362f4cc7b41).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: linmath.h:342 (linmath: mat4x4_frustum)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-342) · [Адаптер LMX: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

- [`math\linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L33893)

  **Форма вызова [`mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L33893):**

  ```lm2
  math\linear\linmath\mat4x4_identity(input_M)
  ```

  **Реализация в заголовке:** [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33889)

  Источник: [linmath.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33889)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8afa026c8a3953bb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:106 (linmath: mat4x4_identity)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:33889](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33889)

- [`math\linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L34009)

  **Форма вызова [`mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L34009):**

  ```lm2
  math\linear\linmath\mat4x4_invert(input_T input_M)
  ```

  **Реализация в заголовке:** [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34003)

  Источник: [linmath.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34003)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_dd82e666a6bd6b54).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:278 (linmath: mat4x4_invert)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:34003](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34003)

  <a id="scenario-linmath-transform-roundtrip"></a>
  **Перенос точки и обратное преобразование**

  Точка (1,2,3) переходит из локальных координат в мировые с переносом на (10,−2,5). Запишем её однородными координатами (1,2,3,1): последняя единица позволяет матрице учитывать перенос. Затем обратим матрицу и вернём точку обратно.

  ```lm3
  include: "../bindings/standard.lm2"
  include: "../bindings/math.lm2"

  LinmathTransformRoundtrip:
      return: int
      run:
          math\linear\linmath\mat4x4: transform
          math\linear\linmath\mat4x4: inverse
          math\linear\linmath\vec4: local := [1.0, 2.0, 3.0, 1.0]
          math\linear\linmath\vec4: world := [0.0, 0.0, 0.0, 0.0]
          math\linear\linmath\vec4: restored := [0.0, 0.0, 0.0, 0.0]
          math\linear\mat4x4_translate(transform, 10.0, -2.0, 5.0)
          math\linear\mat4x4_mul_vec4(world transform local)
          math\linear\mat4x4_invert(inverse transform)
          math\linear\mat4x4_mul_vec4(restored inverse world)
          Standard\assert(world[0] = 11.0)
          Standard\assert(world[1] = 0.0)
          Standard\assert(world[2] = 8.0)
          Standard\assert(world[3] = 1.0)
          int: i := 0
          while: i < 4
              Standard\assert(math\fabs(restored[i] - local[i]) < 1e-6)
              i := i + 1
          Standard\puts("world = (11, 0, 8); local point restored")
          return: 0
  ```

  Мировые координаты равны (11,0,8). Обратное преобразование восстанавливает все четыре исходные координаты.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Flinmath-transform-roundtrip.lm3&lang=ru&ref=main#line-1)

- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L34180)

  **Форма вызова [`mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L34180):**

  ```lm2
  math\linear\linmath\mat4x4_look_at(input_m input_eye input_center input_up)
  ```

  **Реализация в заголовке:** [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400) · [Адаптер LMX: math.lm2:34170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34170)

  Источник: [linmath.h:400](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400) · [Адаптер LMX: math.lm2:34170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34170)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6ad1151670490ac7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: linmath.h:400 (linmath: mat4x4_look_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-400) · [Адаптер LMX: math.lm2:34170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34170)

- [`math\linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L34104)

  **Форма вызова [`mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L34104):**

  ```lm2
  math\linear\linmath\mat4x4_mul(input_M input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

  Источник: [linmath.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7597625fb04e8871).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:165 (linmath: mat4x4_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L34429)

  **Форма вызова [`mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L34429):**

  ```lm2
  math\linear\linmath\mat4x4_mul_vec4(input_r input_M input_v)
  ```

  **Реализация в заголовке:** [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:34421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34421)

  Источник: [linmath.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:34421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34421)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7b5a96bd2f0100e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:176 (linmath: mat4x4_mul_vec4)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:34421](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34421)

- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L33972)

  **Форма вызова [`mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L33972):**

  ```lm2
  math\linear\linmath\mat4x4_ortho(input_M input_l input_r input_b input_t input_n input_f)
  ```

  **Реализация в заголовке:** [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

  Источник: [linmath.h:358](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_b1084dc8db452964).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: linmath.h:358 (linmath: mat4x4_ortho)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-358) · [Адаптер LMX: math.lm2:33945](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33945)

- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L33999)

  **Форма вызова [`mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L33999):**

  ```lm2
  math\linear\linmath\mat4x4_orthonormalize(input_R input_M)
  ```

  **Реализация в заголовке:** [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:33993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33993)

  Источник: [linmath.h:319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:33993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33993)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6d4d0c7a2a64debd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Единичный вектор](https://ru.wikipedia.org/wiki/%D0%95%D0%B4%D0%B8%D0%BD%D0%B8%D1%87%D0%BD%D1%8B%D0%B9_%D0%B2%D0%B5%D0%BA%D1%82%D0%BE%D1%80) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:319 (linmath: mat4x4_orthonormalize)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-319) · [Адаптер LMX: math.lm2:33993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33993)

- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L33940)

  **Форма вызова [`mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L33940):**

  ```lm2
  math\linear\linmath\mat4x4_perspective(input_m input_y_fov input_aspect input_n input_f)
  ```

  **Реализация в заголовке:** [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:33927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33927)

  Источник: [linmath.h:374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:33927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33927)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_3faf16e0c33c8372).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: 3D projection (англ.)](https://en.wikipedia.org/wiki/3D_projection) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Википедия: Компьютерная графика](https://ru.wikipedia.org/wiki/%D0%9A%D0%BE%D0%BC%D0%BF%D1%8C%D1%8E%D1%82%D0%B5%D1%80%D0%BD%D0%B0%D1%8F_%D0%B3%D1%80%D0%B0%D1%84%D0%B8%D0%BA%D0%B0) · [Исходник C: linmath.h:374 (linmath: mat4x4_perspective)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-374) · [Адаптер LMX: math.lm2:33927](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33927)

- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L34084)

  **Форма вызова [`mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L34084):**

  ```lm2
  math\linear\linmath\mat4x4_rotate(input_R input_M input_x input_y input_z input_angle)
  ```

  **Реализация в заголовке:** [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:34070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34070)

  Источник: [linmath.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:34070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34070)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a590700f113d9380).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:208 (linmath: mat4x4_rotate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-208) · [Адаптер LMX: math.lm2:34070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34070)

- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L34034)

  **Форма вызова [`mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L34034):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_X(input_Q input_M input_angle)
  ```

  **Реализация в заголовке:** [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

  Источник: [linmath.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_a778bbc83299b418).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:242 (linmath: mat4x4_rotate_X)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L34041)

  **Форма вызова [`mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L34041):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Y(input_Q input_M input_angle)
  ```

  **Реализация в заголовке:** [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

  Источник: [linmath.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_9f9f4d15de279a44).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:254 (linmath: mat4x4_rotate_Y)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-254) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L34048)

  **Форма вызова [`mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L34048):**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Z(input_Q input_M input_angle)
  ```

  **Реализация в заголовке:** [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

  Источник: [linmath.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_e789b9cc963d2cd5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:266 (linmath: mat4x4_rotate_Z)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:34026](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34026)

- [`math\linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L34416)

  **Форма вызова [`mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L34416):**

  ```lm2
  math\linear\linmath\mat4x4_row(input_r input_M input_i)
  ```

  **Реализация в заголовке:** [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

  Источник: [linmath.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_2a297bc79c9925f4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:119 (linmath: mat4x4_row)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-119) · [Адаптер LMX: math.lm2:34401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34401)

- [`math\linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L34022)

  **Форма вызова [`mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L34022):**

  ```lm2
  math\linear\linmath\mat4x4_scale(input_M input_a input_k)
  ```

  **Реализация в заголовке:** [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:34014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34014)

  Источник: [linmath.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:34014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34014)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_e83854fb6389a433).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:152 (linmath: mat4x4_scale)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:34014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34014)

- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L34065)

  **Форма вызова [`mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L34065):**

  ```lm2
  math\linear\linmath\mat4x4_scale_aniso(input_M input_a input_x input_y input_z)
  ```

  **Реализация в заголовке:** [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:34053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34053)

  Источник: [linmath.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:34053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34053)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_7dbff20d15e52dc9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:158 (linmath: mat4x4_scale_aniso)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:34053](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34053)

- [`math\linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L34111)

  **Форма вызова [`mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L34111):**

  ```lm2
  math\linear\linmath\mat4x4_sub(input_M input_a input_b)
  ```

  **Реализация в заголовке:** [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

  Источник: [linmath.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_73a57e9e7bcc3072).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:146 (linmath: mat4x4_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:34089](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-34089)

- [`math\linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L33922)

  **Форма вызова [`mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L33922):**

  ```lm2
  math\linear\linmath\mat4x4_translate(input_T input_x input_y input_z)
  ```

  **Реализация в заголовке:** [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:33912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33912)

  Источник: [linmath.h:185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:33912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33912)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_6fad30afe3ef34b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:185 (linmath: mat4x4_translate)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-185) · [Адаптер LMX: math.lm2:33912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33912)

- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L33908)

  **Форма вызова [`mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L33908):**

  ```lm2
  math\linear\linmath\mat4x4_translate_in_place(input_M input_x input_y input_z)
  ```

  **Реализация в заголовке:** [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:33898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33898)

  Источник: [linmath.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:33898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33898)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_eb22c9b9f7de5934).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:192 (linmath: mat4x4_translate_in_place)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-192) · [Адаптер LMX: math.lm2:33898](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33898)

- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L33989)

  **Форма вызова [`mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L33989):**

  ```lm2
  math\linear\linmath\mat4x4_transpose(input_M input_N)
  ```

  **Реализация в заголовке:** [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

  Источник: [linmath.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

  [Полная справка](../../docs/core_catalog/bindings/help/base_linmath.ru.md#method-capi_8468552a2a3fa44b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Исходник C: linmath.h:131 (linmath: mat4x4_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flinmath%2Flinmath.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:33977](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33977)

<a id="family-matrix4"></a>
### Матрицы 4 × 4

| Аргументы | Назначение и использование |
| --- | --- |
| `center`, `size` | Центр `[x, y]` и размер `[width, height]` выбранной области окна. |
| `vp` | Viewport `[x, y, width, height]`; результат — матрица, отображающая выбранную область на весь viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20896)

  определить регион комплектования

  **Результат:** координаты проекции

  **Форма вызова [`glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L20896):**

  ```lm2
  math\linear\cglm\glms_pickmatrix(input_center input_size input_vp)
  ```

  <a id="worked-capi_a7bc8d4d9d374162"></a>
  **Пример на LMX · `glms_pickmatrix`**

  Соберём входные данные для `glms_pickmatrix` в одном описании метода.

  ```lm2
  ReadGlmsPickmatrix:
      math\linear\cglm\vec2s: center
      math\linear\cglm\vec2s: size
      math\linear\cglm\vec4s: vp
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_pickmatrix(center size vp)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-156) · [Адаптер LMX: math.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20885)

  Источник: [project.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-146) · [Адаптер LMX: math.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20885) · [project.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fproject.h&lang=ru#line-156) · [Адаптер LMX: math.lm2:20885](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-20885)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a7bc8d4d9d374162).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | Матрицы `mf16`: размеры хранятся в `rows`/`columns`, элементы — Q16.16. `at` и `bt` передаются уже транспонированными. |
| `dest`, `q`, `r` | Матрица результата; QR-разложение заполняет `q` и `r`. |
| `scalar`, `value` | Скаляр для умножения, деления или заполнения в том же формате Q16.16. |
| `reorthogonalize` | Повторная ортогонализация при QR-разложении. |

- [`math\linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L33318)

  Кроме сложения и вычитания разрешены a = dest и b = dest.

  **Форма вызова [`mf16_add`](../../docs/core_catalog/bindings/math.lm2#L33318):**

  ```lm2
  math\linear\libfixmatrix\mf16_add(input_dest input_a input_b)
  ```

  **Реализация C:** [fixmatrix.c:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-162)

  Источник: [fixmatrix.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309) · [fixmatrix.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_9b5f724e8d4e66de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:81 (libfixmatrix: mf16_add)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

- [`math\linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L33267)

  Разложение Холецкого симметричной положительно определенной матрицы (квадратный корень матрицы)

  **Форма вызова [`mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L33267):**

  ```lm2
  math\linear\libfixmatrix\mf16_cholesky(input_dest input_matrix)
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

  Источник: [fixmatrix.c:406](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-406) · [fixmatrix.h:125](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-125) · [Адаптер LMX: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_eeddb47ff9c38534).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:139 (libfixmatrix: mf16_cholesky)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-139) · [Адаптер LMX: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

- [`math\linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33296)

  **Форма вызова [`mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L33296):**

  ```lm2
  math\linear\libfixmatrix\mf16_div_s(input_dest input_matrix input_scalar)
  ```

  **Реализация C:** [fixmatrix.c:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-247)

  Источник: [fixmatrix.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8fe3b7524ccf3b09).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:91 (libfixmatrix: mf16_div_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288)

- [`math\linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L33245)

  function инициализации. Они ожидают, что количество строк и столбцов будет установлено вызывающим абонентом, все остальное инициализируется function.

  **Форма вызова [`mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L33245):**

  ```lm2
  math\linear\libfixmatrix\mf16_fill(input_dest input_value)
  ```

  <a id="worked-capi_d47daf5b099cb261"></a>
  **Пример на LMX · `mf16_fill`**

  Посчитаем вызовы `mf16_fill` при обработке очередного элемента.

  ```lm2
  if: hasItem
      math\linear\libfixmatrix\mf16_fill(dest givenValue)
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

  Источник: [fixmatrix.c:4](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-4) · [fixmatrix.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_d47daf5b099cb261).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:66 (libfixmatrix: mf16_fill)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236)

- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L33253)

  Заполните диагональные записи заданным значением, а все остальное нулями и очистите статус ошибки.

  **Форма вызова [`mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L33253):**

  ```lm2
  math\linear\libfixmatrix\mf16_fill_diagonal(input_dest input_value)
  ```

  **Реализация C:** [fixmatrix.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-22)

  Источник: [fixmatrix.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-68) · [Адаптер LMX: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236) · [fixmatrix.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_815efb4ef6d87d4e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:69 (libfixmatrix: mf16_fill_diagonal)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:33236](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33236)

- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L33276)

  Матричное обращение матрицы путем ее нижнетреугольного разложения.

  **Форма вызова [`mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L33276):**

  ```lm2
  math\linear\libfixmatrix\mf16_invert_lt(input_dest input_matrix)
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

  Источник: [fixmatrix.c:484](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-484) · [fixmatrix.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-141) · [Адаптер LMX: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_dabeddf574585582).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:152 (libfixmatrix: mf16_invert_lt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

- [`math\linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33326)

  Операции между двумя матрицами

  **Форма вызова [`mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L33326):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul(input_dest input_a input_b)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ****************************** Операции между матрицами 2 *
  *******************************

  </details>

  **Реализация C:** [fixmatrix.c:39](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-39)

  Источник: [fixmatrix.c:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-35) · [fixmatrix.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-71) · [Адаптер LMX: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_6cf9b89544559a6a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:72 (libfixmatrix: mf16_mul)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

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
          math\linear\libfixmatrix\mf16: a
          math\linear\libfixmatrix\mf16: b
          math\linear\libfixmatrix\mf16: out
          Standard\memset(@a 0 sizeof(a))
          Standard\memset(@b 0 sizeof(b))
          Standard\memset(@out 0 sizeof(out))
          a\rows := 2
          a\columns := 2
          b\rows := 2
          b\columns := 1
          a\data[0][0] := 2 * LibFixMathNative\one()
          a\data[1][1] := 3 * LibFixMathNative\one()
          b\data[0][0] := 4 * LibFixMathNative\one()
          b\data[1][0] := 5 * LibFixMathNative\one()
          math\linear\mf16_mul(@out @a @b)
          Standard\assert(out\rows = 2 && out\columns = 1 && out\errors = 0)
          Standard\assert(out\data[0][0] = 8 * LibFixMathNative\one() && out\data[1][0] = 15 * LibFixMathNative\one())
          Standard\puts("Q16.16 matrix result = [8, 15]; shape = 2x1")
          return: 0
  ```

  Результат — столбец [8,15] размером 2×1. Проверим также отсутствие флагов переполнения и несовместимых размеров.

  [Прототип C99](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.c&lang=ru&ref=main#line-1) · [Пример LMX](../read.html?doc=docs%2Fcore_catalog%2Fexamples%2Fmore_science_fixed_matrix_scale.lm3&lang=ru&ref=main#line-1)

- [`math\linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L33359)

  Умножить транспонирование at на b

  **Форма вызова [`mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L33359):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_at(input_dest input_at input_b)
  ```

  **Реализация C:** [fixmatrix.c:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-71)

  Источник: [fixmatrix.c:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-70) · [fixmatrix.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:33350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33350)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_1b658dde67f7005f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:75 (libfixmatrix: mf16_mul_at)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:33350](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33350)

- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L33346)

  Умножьте a с транспонированием bt

  **Форма вызова [`mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L33346):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_bt(input_dest input_a input_bt)
  ```

  **Реализация C:** [fixmatrix.c:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-102)

  Источник: [fixmatrix.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:33337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33337) · [fixmatrix.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:33337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33337)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_e750a3b914e05c59).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:78 (libfixmatrix: mf16_mul_bt)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:33337](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33337)

- [`math\linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33304)

  Операции над матрицей и скалярной матрицей и псевдонимом dest.

  **Форма вызова [`mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L33304):**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_s(input_dest input_matrix input_scalar)
  ```

  **Реализация C:** [fixmatrix.c:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-242)

  Источник: [fixmatrix.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288) · [fixmatrix.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8b99ed3c63cc877c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:90 (libfixmatrix: mf16_mul_s)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:33288](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33288)

- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L33406)

  QR-разложение матрицы

  **Форма вызова [`mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L33406):**

  ```lm2
  math\linear\libfixmatrix\mf16_qr_decomposition(input_q input_r input_matrix input_reorthogonalize)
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

  Источник: [fixmatrix.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-93) · [Адаптер LMX: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33395) · [fixmatrix.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33395)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_430c6b6cd34a0b11).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:112 (libfixmatrix: mf16_qr_decomposition)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:33395](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33395)

- [`math\linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L33378)

  Решение системы линейных уравнений Ax = b или, что то же самое, левого деления A\b с использованием QR-разложения. Матрица — это b, а x сохраняется в dest. Dest может иметь псевдоним с матрицей или q, но не с r. матрица может иметь несколько столбцов, которые затем решаются независимо. Если вы действительно хотите и думаете, что инвертировать матрицы — это хорошая идея, вы можете сделать это, передав идентификационную матрицу как 'matrix'.

  **Форма вызова [`mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L33378):**

  ```lm2
  math\linear\libfixmatrix\mf16_solve(input_dest input_q input_r input_matrix)
  ```

  **Реализация C:** [fixmatrix.c:352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-352)

  Источник: [fixmatrix.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:33364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33364) · [fixmatrix.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:33364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33364)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_3ad3cbe1f15c479f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:123 (libfixmatrix: mf16_solve)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:33364](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33364)

- [`math\linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L33333)

  **Форма вызова [`mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L33333):**

  ```lm2
  math\linear\libfixmatrix\mf16_sub(input_dest input_a input_b)
  ```

  **Реализация C:** [fixmatrix.c:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-167)

  Источник: [fixmatrix.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_8efd1b3e777d52e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:82 (libfixmatrix: mf16_sub)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:33309](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33309)

- [`math\linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L33283)

  Операции с одной матрицей и псевдонимом dest can.

  **Форма вызова [`mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L33283):**

  ```lm2
  math\linear\libfixmatrix\mf16_transpose(input_dest input_matrix)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ****************************** Операции над одной матрицей *
  *******************************

  </details>

  **Реализация C:** [fixmatrix.c:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-176)

  Источник: [fixmatrix.c:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.c&lang=ru#line-172) · [fixmatrix.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

  [Полная справка](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.ru.md#method-capi_19748d40ecea5ec3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Матрица (математика)](https://ru.wikipedia.org/wiki/%D0%9C%D0%B0%D1%82%D1%80%D0%B8%D1%86%D0%B0_%28%D0%BC%D0%B0%D1%82%D0%B5%D0%BC%D0%B0%D1%82%D0%B8%D0%BA%D0%B0%29) · [Исходник C: fixmatrix.h:86 (libfixmatrix: mf16_transpose)](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Flibfixmatrix%2Ffixmatrix.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:33258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-33258)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
