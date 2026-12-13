# Перенос, поворот и масштаб

Перенос, поворот и масштаб — библиотека cglm.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Перенос, поворот и масштаб строят или изменяют матрицу преобразования. Операции с суффиксом `_to` записывают результат в отдельное назначение. При составлении преобразований порядок умножения определяет конечное положение точки.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Пример](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#example) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8999) | Векторы, матрицы, кватернионы и преобразования для графики. |

<a id="purpose-transforms"></a>
## Перенос, поворот и масштаб

Аффинные преобразования и разложение преобразования на перенос, поворот и масштаб.


<a id="family-decompose"></a>
### Параметры готового преобразования

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Исходная матрица преобразования 4 × 4. |
| `t`, `r`, `s` | Выходные компоненты разложения: перенос, поворот и масштаб; `s` содержит три коэффициента масштаба. |

- [`math\linear\decompose`](../../docs/core_catalog/bindings/math.lm2#L18901)

  разложить аффинное преобразование, TODO: извлечь коэффициенты сдвига. DON'T передает проецируемую матрицу здесь

  **Форма вызова [`glm_decompose`](../../docs/core_catalog/bindings/math.lm2#L18901):**

  ```lm2
  math\linear\cglm\decompose(input_m input_t input_r input_s)
  ```

  **Реализация в заголовке:** [affine.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-230) · [Адаптер LMX: math.lm2:18890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18890)

  Источник: [affine.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:18890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18890) · [affine.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-230) · [Адаптер LMX: math.lm2:18890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18890)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ee4e3350297a7afc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18545)

  разложить матрицу вращения (mat4) и масштабный вектор [Sx, Sy, Sz] DON'T передать здесь проецируемую матрицу

  **Форма вызова [`glm_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18545):**

  ```lm2
  math\linear\cglm\decompose_rs(input_m input_r input_s)
  ```

  **Реализация в заголовке:** [affine.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18536)

  Источник: [affine.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18536) · [affine.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18536)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0750098ddcf7d710).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18620)

  разложить масштабный вектор

  **Форма вызова [`glm_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18620):**

  ```lm2
  math\linear\cglm\decompose_scalev(input_m input_s)
  ```

  **Реализация в заголовке:** [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:18613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18613)

  Источник: [affine.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:18613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18613) · [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:18613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18613)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_765c65b6bb15f26e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L18909)

  **Форма вызова [`glmc_decompose`](../../docs/core_catalog/bindings/math.lm2#L18909):**

  ```lm2
  math\linear\cglm\glmc_decompose(input_m input_t input_r input_s)
  ```

  **Реализация C:** [affine.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-205)

  Источник: [affine.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:18890](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18890) · [affine.c:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-205)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3236caa3369e151c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18552)

  **Форма вызова [`glmc_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L18552):**

  ```lm2
  math\linear\cglm\glmc_decompose_rs(input_m input_r input_s)
  ```

  **Реализация C:** [affine.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-133)

  Источник: [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:18536](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18536) · [affine.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-133)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_98925863688f663d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18626)

  **Форма вызова [`glmc_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L18626):**

  ```lm2
  math\linear\cglm\glmc_decompose_scalev(input_m input_s)
  ```

  **Реализация C:** [affine.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-121)

  Источник: [affine.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:18613](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18613) · [affine.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-121)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf7337b30664a723).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L19902)

  разложить аффинное преобразование, TODO: извлечь коэффициенты сдвига. DON'T передает проецируемую матрицу здесь

  **Форма вызова [`glms_decompose`](../../docs/core_catalog/bindings/math.lm2#L19902):**

  ```lm2
  math\linear\cglm\glms_decompose(input_m input_t input_r input_s)
  ```

  **Реализация в заголовке:** [affine.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19891)

  Источник: [affine.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-183) · [Адаптер LMX: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19891) · [affine.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:19891](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19891)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3966b093b128b866).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L19738)

  разложить матрицу вращения (mat4) и масштабный вектор [Sx, Sy, Sz] DON'T передать здесь проецируемую матрицу

  **Форма вызова [`glms_decompose_rs`](../../docs/core_catalog/bindings/math.lm2#L19738):**

  ```lm2
  math\linear\cglm\glms_decompose_rs(input_m input_r input_s)
  ```

  **Реализация в заголовке:** [affine.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:19729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19729)

  Источник: [affine.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:19729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19729) · [affine.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:19729](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19729)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c354b7e8d10cf671).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L13343)

  разложить масштабный вектор

  **Результат:** масштабный вектор (Sx, Sy, Sz)

  **Форма вызова [`glms_decompose_scalev`](../../docs/core_catalog/bindings/math.lm2#L13343):**

  ```lm2
  math\linear\cglm\glms_decompose_scalev(input_m)
  ```

  <a id="worked-capi_b88a7bfc8221aa22"></a>
  **Пример на LMX · `glms_decompose_scalev`**

  Соберём входные данные для `glms_decompose_scalev` в одном описании метода.

  ```lm2
  ReadGlmsDecomposeScalev:
      math\linear\cglm\mat4s: m
      return: math\linear\cglm\vec3s
      run:
          return: math\linear\cglm\glms_decompose_scalev(m)
  ```

  При вызове `run` получим значение типа `vec3s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [affine.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:13336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13336)

  Источник: [affine.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-141) · [Адаптер LMX: math.lm2:13336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13336) · [affine.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:13336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13336)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b88a7bfc8221aa22).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-rotation"></a>
### Поворот

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (для `rotate2d` — 3 × 3). В формах без отдельного назначения поворот меняет её на месте. |
| `angle`, `rad`, `angles` | Угол или три угла Euler в радианах. |
| `axis`, `pivot` | Трёхкомпонентная ось и центр поворота. |
| `ord` | Порядок осей Euler для операции с явным выбором порядка. |
| `dest` | Место для результирующей матрицы; `glms_*` возвращает её значением. |

- [`math\linear\euler`](../../docs/core_catalog/bindings/math.lm2#L21640)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler`](../../docs/core_catalog/bindings/math.lm2#L21640):**

  ```lm2
  math\linear\cglm\euler(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:168](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-168) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-176) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5b5a142f8a83dc26).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18603)

  извлечь углы Эйлера (в радианах), используя порядок xyz

  **Форма вызова [`glm_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18603):**

  ```lm2
  math\linear\cglm\euler_angles(input_m input_dest)
  ```

  **Реализация в заголовке:** [euler.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18596)

  Источник: [euler.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18596) · [euler.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18596)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e2bac74ff3f0483).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21584)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21584):**

  ```lm2
  math\linear\cglm\euler_by_order(input_angles input_ord input_dest)
  ```

  **Реализация в заголовке:** [euler.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-382) · [Адаптер LMX: math.lm2:21575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21575)

  Источник: [euler.h:373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-373) · [Адаптер LMX: math.lm2:21575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21575) · [euler.h:382](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-382) · [Адаптер LMX: math.lm2:21575](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21575)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_25b0fb5a8eeaa8f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_order`](../../docs/core_catalog/bindings/math.lm2#L10362)

  type: перечисление glm_euler_seq

  **Форма вызова [`glm_euler_order`](../../docs/core_catalog/bindings/math.lm2#L10362):**

  ```lm2
  math\linear\cglm\euler_order(input_ord)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  function:
  CGLM_INLINE glm_euler_seq glm_euler_order(int newOrder[3]);
  CGLM_INLINE void glm_euler_angles(mat4 m, vec3 dest); CGLM_INLINE void glm_euler(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_xyz(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_zyx(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_zxy(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_xzy(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_yzx(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_yxz(vec3 углы, mat4 dest); CGLM_INLINE void glm_euler_by_order(vec3 углы, glm_euler_seq ord, mat4 dest); CGLM_INLINE void glm_euler_xyz_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_xzy_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_yxz_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_yzx_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_zxy_quat(vec3 углы, версия); CGLM_INLINE void glm_euler_zyx_quat(vec3 углы, версия);

  </details>

  **Реализация в заголовке:** [euler.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:10356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10356)

  Источник: [euler.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-16) · [Адаптер LMX: math.lm2:10356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10356) · [euler.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:10356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-10356)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2367eaea45e994ce).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21647)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21647):**

  ```lm2
  math\linear\cglm\euler_xyz(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cd73a15c2f8d075c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21654)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21654):**

  ```lm2
  math\linear\cglm\euler_xzy(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-188) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:180](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-180) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-188) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3151f28edabae23f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21661)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21661):**

  ```lm2
  math\linear\cglm\euler_yxz(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:219](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-219) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:227](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-227) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d61e19178f28b2ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21668)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21668):**

  ```lm2
  math\linear\cglm\euler_yzx(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-258) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:266](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-266) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f12ffc562ae2e325).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21675)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21675):**

  ```lm2
  math\linear\cglm\euler_zxy(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:297](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-297) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:305](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-305) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_134aadb293e1d4c4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21682)

  построить матрицу вращения по углам Эйлера

  **Форма вызова [`glm_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21682):**

  ```lm2
  math\linear\cglm\euler_zyx(input_angles input_dest)
  ```

  **Реализация в заголовке:** [euler.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-343) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  Источник: [euler.h:335](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-335) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.h:343](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Feuler.h&lang=ru#line-343) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3d5f2c6009e708c3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate`](../../docs/core_catalog/bindings/math.lm2#L18342)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол ORIGIN (0,0,0)

  **Форма вызова [`glm_rotate`](../../docs/core_catalog/bindings/math.lm2#L18342):**

  ```lm2
  math\linear\cglm\rotate(input_m input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  **❗️важно ❗️**

  Если вам нужно повернуть object вокруг себя, например. центре object или в какой-то точке [object], то `glm_rotate_at()` будет лучшим выбором для этого.

  Даже если преобразование модели object является идентичным, вращение может не происходить вокруг центра object, если object не располагается идеально в ORIGIN.

  Использование `glm_rotate_at()` с центром ограничивающей формы ( AABB, Sphere ... ) было бы простым вариантом вращения вокруг object, если object не находится в начале координат.

  Еще один вариант вращения вокруг себя в любой точке — `glm_spin()`, который идеально подходит, если требуется только вращение вокруг положения модели, например. не конкретная точка модели, например центр геометрии или центр масс, опять же, если геометрия не идеально центрирована в начале координат при тождественном преобразовании, вращение может не происходить вокруг геометрии.

  </details>

  **Реализация в заголовке:** [affine-pre.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-236) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  Источник: [affine-pre.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-209) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine-pre.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-236) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_674e797456f0faf7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16593)

  повернуть существующую матрицу 2D-преобразования вокруг оси Z на угол и сохранить результат в той же матрице

  **Форма вызова [`glm_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16593):**

  ```lm2
  math\linear\cglm\rotate2d(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine2d.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574)

  Источник: [affine2d.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-209) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574) · [affine2d.h:218](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-218) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f9961a304b5c67f7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16600)

  создает матрицу вращения NEW на угол вокруг оси Z

  **Форма вызова [`glm_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16600):**

  ```lm2
  math\linear\cglm\rotate2d_make(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine2d.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574)

  Источник: [affine2d.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-182) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574) · [affine2d.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3010c38543d4eac7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16717)

  повернуть существующую матрицу 2D-преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16717):**

  ```lm2
  math\linear\cglm\rotate2d_to(input_m input_angle input_dest)
  ```

  **Реализация в заголовке:** [affine2d.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:16701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16701)

  Источник: [affine2d.h:236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-236) · [Адаптер LMX: math.lm2:16701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16701) · [affine2d.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-246) · [Адаптер LMX: math.lm2:16701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16701)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ca370cce394b41f2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18736)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Форма вызова [`glm_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18736):**

  ```lm2
  math\linear\cglm\rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701)

  Источник: [affine-pre.h:242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-242) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701) · [affine-pre.h:253](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-253) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_260c78ee7f12c095).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18745)

  создает матрицу вращения NEW по углу и оси в заданной точке

  **Форма вызова [`glm_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18745):**

  ```lm2
  math\linear\cglm\rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это создает матрицу вращения, предполагается, что у вас нет матрицы

  это должно работать быстрее, чем glm_rotate_at, поскольку уменьшает один glm_translate.

  </details>

  **Реализация в заголовке:** [affine-pre.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701)

  Источник: [affine-pre.h:263](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-263) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701) · [affine-pre.h:278](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-278) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_994e77361ae3db02).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18350)

  создает матрицу вращения NEW по углу и оси

  **Форма вызова [`glm_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18350):**

  ```lm2
  math\linear\cglm\rotate_make(input_m input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ось будет нормализована, поэтому вам не нужно ее нормализовать

  </details>

  **Реализация в заголовке:** [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  Источник: [affine.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-117) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b1ec7a8aa41339ef).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17704)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17704):**

  ```lm2
  math\linear\cglm\rotate_x(input_m input_angle input_dest)
  ```

  **Реализация в заголовке:** [affine-pre.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  Источник: [affine-pre.h:134](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-134) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine-pre.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8e8c1251aace1671).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17712)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17712):**

  ```lm2
  math\linear\cglm\rotate_y(input_m input_angle input_dest)
  ```

  **Реализация в заголовке:** [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  Источник: [affine-pre.h:159](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-159) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_45dfe06757905527).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17720)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17720):**

  ```lm2
  math\linear\cglm\rotate_z(input_m input_angle input_dest)
  ```

  **Реализация в заголовке:** [affine-pre.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  Источник: [affine-pre.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-184) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine-pre.h:194](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-194) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4b7f12150a81bf3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated`](../../docs/core_catalog/bindings/math.lm2#L18358)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Форма вызова [`glm_rotated`](../../docs/core_catalog/bindings/math.lm2#L18358):**

  ```lm2
  math\linear\cglm\rotated(input_m input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  Источник: [affine-post.h:190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-190) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine-post.h:201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-201) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_848fc83c8915ade9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated2d`](../../docs/core_catalog/bindings/math.lm2#L16607)

  повернуть существующую матрицу преобразования на угол

  **Форма вызова [`glm_rotated2d`](../../docs/core_catalog/bindings/math.lm2#L16607):**

  ```lm2
  math\linear\cglm\rotated2d(input_m input_angle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-76) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574)

  Источник: [affine2d-post.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574) · [affine2d-post.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-76) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_604e23129874b13a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18754)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Форма вызова [`glm_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18754):**

  ```lm2
  math\linear\cglm\rotated_at(input_m input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701)

  Источник: [affine-post.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-207) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701) · [affine-post.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-220) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c8cd8e0db8076921).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17728)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17728):**

  ```lm2
  math\linear\cglm\rotated_x(input_m input_angle input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  Источник: [affine-post.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ced4a3765ba1660c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17736)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17736):**

  ```lm2
  math\linear\cglm\rotated_y(input_m input_angle input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  Источник: [affine-post.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine-post.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4c082ad52be71356).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17744)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Форма вызова [`glm_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17744):**

  ```lm2
  math\linear\cglm\rotated_z(input_m input_angle input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  Источник: [affine-post.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine-post.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-175) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7c3f3854b4b6eec).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\spin`](../../docs/core_catalog/bindings/math.lm2#L18366)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Форма вызова [`glm_spin`](../../docs/core_catalog/bindings/math.lm2#L18366):**

  ```lm2
  math\linear\cglm\spin(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  Источник: [affine-pre.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-288) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine-pre.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-298) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f188d36ef0d6a7e4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\spinned`](../../docs/core_catalog/bindings/math.lm2#L18374)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Форма вызова [`glm_spinned`](../../docs/core_catalog/bindings/math.lm2#L18374):**

  ```lm2
  math\linear\cglm\spinned(input_m input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  Источник: [affine-post.h:230](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-230) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine-post.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-241) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79f97dce923f2325).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L21688)

  **Форма вызова [`glmc_euler`](../../docs/core_catalog/bindings/math.lm2#L21688):**

  ```lm2
  math\linear\cglm\glmc_euler(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-19)

  Источник: [euler.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24490ebfaa3b79b8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18609)

  **Форма вызова [`glmc_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L18609):**

  ```lm2
  math\linear\cglm\glmc_euler_angles(input_m input_dest)
  ```

  **Реализация C:** [euler.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-13)

  Источник: [euler.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:18596](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18596) · [euler.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7bb82a22e4078e6d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21571)

  **Форма вызова [`glmc_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L21571):**

  ```lm2
  math\linear\cglm\glmc_euler_by_order(input_angles input_axis input_dest)
  ```

  **Реализация C:** [euler.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-61)

  Источник: [euler.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:21563](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21563) · [euler.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_13687b33e6dd1e01).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21694)

  **Форма вызова [`glmc_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L21694):**

  ```lm2
  math\linear\cglm\glmc_euler_xyz(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-25)

  Источник: [euler.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3b94690fd3109323).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21700)

  **Форма вызова [`glmc_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L21700):**

  ```lm2
  math\linear\cglm\glmc_euler_xzy(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-43)

  Источник: [euler.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7cf29b3cc93f5966).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21706)

  **Форма вызова [`glmc_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L21706):**

  ```lm2
  math\linear\cglm\glmc_euler_yxz(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-55)

  Источник: [euler.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_089e817ecfbdadfd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21712)

  **Форма вызова [`glmc_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L21712):**

  ```lm2
  math\linear\cglm\glmc_euler_yzx(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-49)

  Источник: [euler.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e5c23f59835ffd5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21718)

  **Форма вызова [`glmc_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L21718):**

  ```lm2
  math\linear\cglm\glmc_euler_zxy(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-37)

  Источник: [euler.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c9743ec23174a74f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21724)

  **Форма вызова [`glmc_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L21724):**

  ```lm2
  math\linear\cglm\glmc_euler_zyx(input_angles input_dest)
  ```

  **Реализация C:** [euler.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-31)

  Источник: [euler.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Feuler.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:21633](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-21633) · [euler.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Feuler.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_687f287b1d6a5af8).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L18306)

  **Форма вызова [`glmc_rotate`](../../docs/core_catalog/bindings/math.lm2#L18306):**

  ```lm2
  math\linear\cglm\glmc_rotate(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-97)

  Источник: [affine.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-97)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_504c959727116bc2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16580)

  **Форма вызова [`glmc_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16580):**

  ```lm2
  math\linear\cglm\glmc_rotate2d(input_m input_angle)
  ```

  **Реализация C:** [affine2d.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-73)

  Источник: [affine2d.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574) · [affine2d.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7fde0eb18d3f0bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16586)

  **Форма вызова [`glmc_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16586):**

  ```lm2
  math\linear\cglm\glmc_rotate2d_make(input_m input_angle)
  ```

  **Реализация C:** [affine2d.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-67)

  Источник: [affine2d.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:16574](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16574) · [affine2d.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9c8bcac42bcc748a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16709)

  **Форма вызова [`glmc_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16709):**

  ```lm2
  math\linear\cglm\glmc_rotate2d_to(input_m input_angle input_dest)
  ```

  **Реализация C:** [affine2d.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-79)

  Источник: [affine2d.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:16701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16701) · [affine2d.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d229b74c5f2ac8a3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18711)

  **Форма вызова [`glmc_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L18711):**

  ```lm2
  math\linear\cglm\glmc_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация C:** [affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-103)

  Источник: [affine.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701) · [affine.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-103)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_808010da50ff98e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18719)

  **Форма вызова [`glmc_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L18719):**

  ```lm2
  math\linear\cglm\glmc_rotate_atm(input_m input_pivot input_angle input_axis)
  ```

  **Реализация C:** [affine.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-109)

  Источник: [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701) · [affine.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-109)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e9a2e88d2151de5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18313)

  **Форма вызова [`glmc_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L18313):**

  ```lm2
  math\linear\cglm\glmc_rotate_make(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-91)

  Источник: [affine.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-91)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1963a26a41ea9ba4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17756)

  **Форма вызова [`glmc_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L17756):**

  ```lm2
  math\linear\cglm\glmc_rotate_x(input_m input_rad input_dest)
  ```

  **Реализация C:** [affine.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-73)

  Источник: [affine.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:17748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17748) · [affine.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-73)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f3e1eb07abd48f16).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17763)

  **Форма вызова [`glmc_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L17763):**

  ```lm2
  math\linear\cglm\glmc_rotate_y(input_m input_rad input_dest)
  ```

  **Реализация C:** [affine.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-79)

  Источник: [affine.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:17748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17748) · [affine.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-79)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0c57e5bc4feafa26).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17770)

  **Форма вызова [`glmc_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L17770):**

  ```lm2
  math\linear\cglm\glmc_rotate_z(input_m input_rad input_dest)
  ```

  **Реализация C:** [affine.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-85)

  Источник: [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:17748](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17748) · [affine.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-85)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_448f311b0c170f38).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L18320)

  **Форма вызова [`glmc_rotated`](../../docs/core_catalog/bindings/math.lm2#L18320):**

  ```lm2
  math\linear\cglm\glmc_rotated(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-187)

  Источник: [affine.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-140) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine.c:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-187)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2d7ee7b4be4a50c5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18727)

  **Форма вызова [`glmc_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L18727):**

  ```lm2
  math\linear\cglm\glmc_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация C:** [affine.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-193)

  Источник: [affine.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:18701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18701) · [affine.c:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-193)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c7bc5e0d695c0cb).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17682)

  **Форма вызова [`glmc_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L17682):**

  ```lm2
  math\linear\cglm\glmc_rotated_x(input_m input_angle input_dest)
  ```

  **Реализация C:** [affine.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-169)

  Источник: [affine.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-169)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e7f55c5a33a8f718).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17689)

  **Форма вызова [`glmc_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L17689):**

  ```lm2
  math\linear\cglm\glmc_rotated_y(input_m input_angle input_dest)
  ```

  **Реализация C:** [affine.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-175)

  Источник: [affine.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-132) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-175)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1131a1cd357db59a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17696)

  **Форма вызова [`glmc_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L17696):**

  ```lm2
  math\linear\cglm\glmc_rotated_z(input_m input_angle input_dest)
  ```

  **Реализация C:** [affine.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-181)

  Источник: [affine.h:136](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-136) · [Адаптер LMX: math.lm2:17674](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17674) · [affine.c:181](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-181)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_faa3770f45edd9cc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L18327)

  **Форма вызова [`glmc_spin`](../../docs/core_catalog/bindings/math.lm2#L18327):**

  ```lm2
  math\linear\cglm\glmc_spin(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-115)

  Источник: [affine.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-115)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53088fc0066ffbd7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L18334)

  **Форма вызова [`glmc_spinned`](../../docs/core_catalog/bindings/math.lm2#L18334):**

  ```lm2
  math\linear\cglm\glmc_spinned(input_m input_angle input_axis)
  ```

  **Реализация C:** [affine.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-199)

  Источник: [affine.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-148) · [Адаптер LMX: math.lm2:18298](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18298) · [affine.c:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-199)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_00ba0b6d639fe725).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L13350)

  извлечь углы Эйлера (в радианах), используя порядок xyz

  **Результат:** вектор углов [x, y, z]

  **Форма вызова [`glms_euler_angles`](../../docs/core_catalog/bindings/math.lm2#L13350):**

  ```lm2
  math\linear\cglm\glms_euler_angles(input_m)
  ```

  **Реализация в заголовке:** [euler.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:13336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13336)

  Источник: [euler.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:13336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13336) · [euler.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:13336](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13336)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_03bd77ff589b850d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L23092)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_by_order`](../../docs/core_catalog/bindings/math.lm2#L23092):**

  ```lm2
  math\linear\cglm\glms_euler_by_order(input_angles input_ord)
  ```

  **Реализация в заголовке:** [euler.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:23083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23083)

  Источник: [euler.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:23083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23083) · [euler.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:23083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23083)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f1e22124add70ee9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L27630)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_xyz`](../../docs/core_catalog/bindings/math.lm2#L27630):**

  ```lm2
  math\linear\cglm\glms_euler_xyz(input_angles)
  ```

  <a id="worked-capi_8aa101906f5ff035"></a>
  **Пример на LMX · `glms_euler_xyz`**

  Соберём входные данные для `glms_euler_xyz` в одном описании метода.

  ```lm2
  ReadGlmsEulerXyz:
      math\linear\cglm\vec3s: angles
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_euler_xyz(angles)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  Источник: [euler.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623) · [euler.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8aa101906f5ff035).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L27637)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_xzy`](../../docs/core_catalog/bindings/math.lm2#L27637):**

  ```lm2
  math\linear\cglm\glms_euler_xzy(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  Источник: [euler.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623) · [euler.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_487f4d552ff46034).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L27644)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_yxz`](../../docs/core_catalog/bindings/math.lm2#L27644):**

  ```lm2
  math\linear\cglm\glms_euler_yxz(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-95) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  Источник: [euler.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-87) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623) · [euler.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-95) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_404231bc66f827bc).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L27651)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_yzx`](../../docs/core_catalog/bindings/math.lm2#L27651):**

  ```lm2
  math\linear\cglm\glms_euler_yzx(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  Источник: [euler.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-101) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623) · [euler.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-109) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2f5e3d9d504a6c62).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L27658)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_zxy`](../../docs/core_catalog/bindings/math.lm2#L27658):**

  ```lm2
  math\linear\cglm\glms_euler_zxy(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  Источник: [euler.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623) · [euler.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-123) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1d25f7221f4843e6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L27665)

  построить матрицу вращения по углам Эйлера

  **Результат:** матрица вращения

  **Форма вызова [`glms_euler_zyx`](../../docs/core_catalog/bindings/math.lm2#L27665):**

  ```lm2
  math\linear\cglm\glms_euler_zyx(input_angles)
  ```

  **Реализация в заголовке:** [euler.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  Источник: [euler.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-129) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623) · [euler.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Feuler.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:27623](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-27623)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4dca3d499e2d8e29).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L19666)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate`](../../docs/core_catalog/bindings/math.lm2#L19666):**

  ```lm2
  math\linear\cglm\glms_rotate(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655)

  Источник: [affine-pre.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655) · [affine-pre.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_79c1de3a9c9c3825).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16980)

  повернуть существующую матрицу 2D-преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d`](../../docs/core_catalog/bindings/math.lm2#L16980):**

  ```lm2
  math\linear\cglm\glms_rotate2d(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine2d.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16971)

  Источник: [affine2d.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-149) · [Адаптер LMX: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16971) · [affine2d.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16971)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1761efb7885599e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L9265)

  создает NEW 2d матрицу вращения по углу и оси

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d_make`](../../docs/core_catalog/bindings/math.lm2#L9265):**

  ```lm2
  math\linear\cglm\glms_rotate2d_make(input_angle)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ось будет нормализована, поэтому вам не нужно ее нормализовать

  </details>

  **Реализация в заголовке:** [affine2d.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:9258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9258)

  Источник: [affine2d.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-133) · [Адаптер LMX: math.lm2:9258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9258) · [affine2d.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-143) · [Адаптер LMX: math.lm2:9258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-9258)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3acabfab1c23df1f).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16988)

  повернуть существующую матрицу 2D-преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16988):**

  ```lm2
  math\linear\cglm\glms_rotate2d_to(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-172) · [Адаптер LMX: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16971)

  Источник: [affine2d.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16971) · [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-172) · [Адаптер LMX: math.lm2:16971](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16971)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0d3c88112b76ab2d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19839)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_at`](../../docs/core_catalog/bindings/math.lm2#L19839):**

  ```lm2
  math\linear\cglm\glms_rotate_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-164) · [Адаптер LMX: math.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19826)

  Источник: [affine-pre.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19826) · [affine-pre.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-164) · [Адаптер LMX: math.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19826)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d1bf53f7ceb2572).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23062)

  создает матрицу вращения NEW по углу и оси в заданной точке

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_atm`](../../docs/core_catalog/bindings/math.lm2#L23062):**

  ```lm2
  math\linear\cglm\glms_rotate_atm(input_pivot input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это создает матрицу вращения, предполагается, что у вас нет матрицы

  это должно работать быстрее, чем glm_rotate_at, поскольку уменьшает один glm_translate.

  </details>

  **Реализация в заголовке:** [affine.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:23051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23051)

  Источник: [affine.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:23051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23051) · [affine.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-135) · [Адаптер LMX: math.lm2:23051](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-23051)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8d03a608364ab0b2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L14848)

  создает матрицу вращения NEW по углу и оси

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotate_make`](../../docs/core_catalog/bindings/math.lm2#L14848):**

  ```lm2
  math\linear\cglm\glms_rotate_make(input_angle input_axis)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  ось будет нормализована, поэтому вам не нужно ее нормализовать

  </details>

  **Реализация в заголовке:** [affine.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:14839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14839)

  Источник: [affine.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:14839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14839) · [affine.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-114) · [Адаптер LMX: math.lm2:14839](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-14839)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_abc30726c7edb673).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L19039)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_x`](../../docs/core_catalog/bindings/math.lm2#L19039):**

  ```lm2
  math\linear\cglm\glms_rotate_x(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-pre.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  Источник: [affine-pre.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030) · [affine-pre.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_640cac6493bc0d69).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L19047)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_y`](../../docs/core_catalog/bindings/math.lm2#L19047):**

  ```lm2
  math\linear\cglm\glms_rotate_y(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-pre.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  Источник: [affine-pre.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030) · [affine-pre.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4ad2dadf2660013d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L19055)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotate_z`](../../docs/core_catalog/bindings/math.lm2#L19055):**

  ```lm2
  math\linear\cglm\glms_rotate_z(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-pre.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  Источник: [affine-pre.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030) · [affine-pre.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7dce83d7b211f764).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L19675)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotated`](../../docs/core_catalog/bindings/math.lm2#L19675):**

  ```lm2
  math\linear\cglm\glms_rotated(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-post.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655)

  Источник: [affine-post.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-137) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655) · [affine-post.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-147) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f4738b9e1ffee8c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L19849)

  повернуть существующее преобразование вокруг заданной оси на угол в заданной точке поворота (центре вращения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_rotated_at`](../../docs/core_catalog/bindings/math.lm2#L19849):**

  ```lm2
  math\linear\cglm\glms_rotated_at(input_m input_pivot input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-post.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-164) · [Адаптер LMX: math.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19826)

  Источник: [affine-post.h:152](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-152) · [Адаптер LMX: math.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19826) · [affine-post.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-164) · [Адаптер LMX: math.lm2:19826](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19826)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f78dacd289a42016).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L19063)

  повернуть существующую матрицу преобразования вокруг оси X на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_x`](../../docs/core_catalog/bindings/math.lm2#L19063):**

  ```lm2
  math\linear\cglm\glms_rotated_x(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-post.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  Источник: [affine-post.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-89) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030) · [affine-post.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_95cb96c9ffc1b0a5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L19071)

  повернуть существующую матрицу преобразования вокруг оси Y на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_y`](../../docs/core_catalog/bindings/math.lm2#L19071):**

  ```lm2
  math\linear\cglm\glms_rotated_y(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-post.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  Источник: [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030) · [affine-post.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-115) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fccbb0076ad6baf4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L19079)

  повернуть существующую матрицу преобразования вокруг оси Z на угол и сохранить результат в dest

  **Результат:** повернутая матрица

  **Форма вызова [`glms_rotated_z`](../../docs/core_catalog/bindings/math.lm2#L19079):**

  ```lm2
  math\linear\cglm\glms_rotated_z(input_m input_angle)
  ```

  **Реализация в заголовке:** [affine-post.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  Источник: [affine-post.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-121) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030) · [affine-post.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-131) · [Адаптер LMX: math.lm2:19030](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19030)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7e3d114dbc78b828).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_spin`](../../docs/core_catalog/bindings/math.lm2#L19684)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_spin`](../../docs/core_catalog/bindings/math.lm2#L19684):**

  ```lm2
  math\linear\cglm\glms_spin(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-pre.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655)

  Источник: [affine-pre.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655) · [affine-pre.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_26a958d89488bff9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L19693)

  повернуть существующую матрицу преобразования вокруг заданной оси на угол вокруг себя (не зависит от положения)

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_spinned`](../../docs/core_catalog/bindings/math.lm2#L19693):**

  ```lm2
  math\linear\cglm\glms_spinned(input_m input_angle input_axis)
  ```

  **Реализация в заголовке:** [affine-post.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655)

  Источник: [affine-post.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-169) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655) · [affine-post.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-179) · [Адаптер LMX: math.lm2:19655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19655)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0071dd236521fa80).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-composition"></a>
### Составление и обращение преобразований

| Аргументы | Назначение и использование |
| --- | --- |
| `m1`, `m2` | Матрицы преобразований 4 × 4, перемножаемые в порядке `m1 × m2`. |
| `dest` | Матрица результата; `glms_*` возвращает структуру значением. |
| `mat`, `m` | Матрица для обращения на месте. Быстрые формы для жёсткого преобразования рассчитаны на поворот и перенос. |

- [`math\linear\inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13122)

  обратное ортонормированное вращение + матрица перевода (ridig-body)

  **Пример из документации:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  **Форма вызова [`glm_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13122):**

  ```lm2
  math\linear\cglm\inv_tr(input_mat)
  ```

  **Реализация в заголовке:** [affine-mat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13102)

  Источник: [affine-mat.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-155) · [Адаптер LMX: math.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13102) · [affine-mat.h:167](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-167) · [Адаптер LMX: math.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13102)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_19e57f9925f5bc06).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\mul`](../../docs/core_catalog/bindings/math.lm2#L12923)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Форма вызова [`glm_mul`](../../docs/core_catalog/bindings/math.lm2#L12923):**

  ```lm2
  math\linear\cglm\mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  format матрицы должен быть:
  Р Р Р X Р Р Р Й Р Р Р Z 0  0  0  W

  это уменьшает некоторые умножения. Он должен быть быстрее, чем mat4_mul.
  если вы не уверены в format матрицы, то DON НЕ используйте это! используйте mat4_mul

  </details>

  **Реализация в заголовке:** [affine-mat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884)

  Источник: [affine-mat.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884) · [affine-mat.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_abb128b2e2eccbd4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12931)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Форма вызова [`glm_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12931):**

  ```lm2
  math\linear\cglm\mul_rot(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Правильный format матрицы должен быть:
  R R R 0 R R R 0 R R R 0
  0  0  0  1

  это уменьшает некоторые умножения. Он должен быть быстрее, чем mat4_mul.
  если вы не уверены в format матрицы, то DON НЕ используйте это! используйте mat4_mul

  </details>

  **Реализация в заголовке:** [affine-mat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884)

  Источник: [affine-mat.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884) · [affine-mat.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-mat.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b22350a52c100b7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13106)

  **Форма вызова [`glmc_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13106):**

  ```lm2
  math\linear\cglm\glmc_inv_tr(input_mat)
  ```

  **Реализация C:** [affine.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-223)

  Источник: [affine.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-162) · [Адаптер LMX: math.lm2:13102](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13102) · [affine.c:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-223)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a0b5fd4429197724).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L12900)

  аффинный мат

  **Форма вызова [`glmc_mul`](../../docs/core_catalog/bindings/math.lm2#L12900):**

  ```lm2
  math\linear\cglm\glmc_mul(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [affine.c:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-211)

  Источник: [affine.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-150) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884) · [affine.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-154) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_467db865ea87fa70).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12907)

  **Форма вызова [`glmc_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L12907):**

  ```lm2
  math\linear\cglm\glmc_mul_rot(input_m1 input_m2 input_dest)
  ```

  **Реализация C:** [affine.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-217)

  Источник: [affine.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-158) · [Адаптер LMX: math.lm2:12884](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12884) · [affine.c:217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-217)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d60c1167076b0276).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13275)

  обратное ортонормированное вращение + матрица перевода (ridig-body)

  **Результат:** матрица назначения

  **Пример из документации:**

  ```c
  X = | R  T |   X' = | R' -R'T |
      | 0  1 |        | 0     1 |
  ```

  **Форма вызова [`glms_inv_tr`](../../docs/core_catalog/bindings/math.lm2#L13275):**

  ```lm2
  math\linear\cglm\glms_inv_tr(input_m)
  ```

  <a id="worked-capi_4d67d01b3093a633"></a>
  **Пример на LMX · `glms_inv_tr`**

  Соберём входные данные для `glms_inv_tr` в одном описании метода.

  ```lm2
  ReadGlmsInvTr:
      math\linear\cglm\mat4s: m
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_inv_tr(m)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [affine-mat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:13268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13268)

  Источник: [affine-mat.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-73) · [Адаптер LMX: math.lm2:13268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13268) · [affine-mat.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:13268](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13268)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_4d67d01b3093a633).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mul`](../../docs/core_catalog/bindings/math.lm2#L13299)

  это похоже на glms_mat4_mul, но специализировано для аффинного преобразования.

  **Результат:** матрица назначения

  **Форма вызова [`glms_mul`](../../docs/core_catalog/bindings/math.lm2#L13299):**

  ```lm2
  math\linear\cglm\glms_mul(input_m1 input_m2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  format матрицы должен быть:
  Р Р Р X Р Р Р Й Р Р Р Z 0  0  0  W

  это уменьшает некоторые умножения. Он должен быть быстрее, чем mat4_mul.
  если вы не уверены в format матрицы, то DON НЕ используйте это! используйте mat4_mul

  </details>

  **Реализация в заголовке:** [affine-mat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13284)

  Источник: [affine-mat.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-25) · [Адаптер LMX: math.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13284) · [affine-mat.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13284)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b3d8c2fae79ca6db).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L13307)

  это похоже на glm_mat4_mul, но специализировано для аффинного преобразования.

  **Результат:** матрица назначения

  **Форма вызова [`glms_mul_rot`](../../docs/core_catalog/bindings/math.lm2#L13307):**

  ```lm2
  math\linear\cglm\glms_mul_rot(input_m1 input_m2)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  Правильный format матрицы должен быть:
  R R R 0 R R R 0 R R R 0
  0  0  0  1

  это уменьшает некоторые умножения. Он должен быть быстрее, чем mat4_mul.
  если вы не уверены в format матрицы, то DON НЕ используйте это! используйте mat4_mul

  </details>

  **Реализация в заголовке:** [affine-mat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13284)

  Источник: [affine-mat.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-49) · [Адаптер LMX: math.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13284) · [affine-mat.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-mat.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:13284](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13284)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9694c76070b73a7d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-scaling"></a>
### Масштаб

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица преобразования; `scale` меняет её на месте, `scale_make` строит матрицу масштаба. |
| `v`, `s` | `v` задаёт масштаб по осям (два или три компонента), `s` — одинаковый масштаб по всем осям. |
| `dest` | Отдельная матрица результата в формах `_to`; `glms_*` возвращает матрицу значением. |

- [`math\linear\scale`](../../docs/core_catalog/bindings/math.lm2#L18668)

  масштабирует существующую матрицу преобразования по вектору v и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale`](../../docs/core_catalog/bindings/math.lm2#L18668):**

  ```lm2
  math\linear\cglm\scale(input_m input_v)
  ```

  **Реализация в заголовке:** [affine.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  Источник: [affine.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-90) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-99) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_53c148b2166e98da).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d`](../../docs/core_catalog/bindings/math.lm2#L16830)

  масштабирует существующую матрицу двумерного преобразования по вектору v и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16830):**

  ```lm2
  math\linear\cglm\scale2d(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  Источник: [affine2d.h:144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-144) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-153) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_af764a2fede23380).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16837)

  создает матрицу двумерного масштаба NEW по вектору v

  **Форма вызова [`glm_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16837):**

  ```lm2
  math\linear\cglm\scale2d_make(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  Источник: [affine2d.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-130) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-138) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f612b2ae40f1dfd9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16893)

  масштабировать существующую матрицу 2D-преобразования с помощью вектора v и сохранять результат в dest

  **Форма вызова [`glm_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16893):**

  ```lm2
  math\linear\cglm\scale2d_to(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [affine2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16870)

  Источник: [affine2d.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16870) · [affine2d.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16870)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_644c881e932eb184).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16653)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s] и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16653):**

  ```lm2
  math\linear\cglm\scale2d_uni(input_m input_s)
  ```

  **Реализация в заголовке:** [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-172) · [Адаптер LMX: math.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16627)

  Источник: [affine2d.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-163) · [Адаптер LMX: math.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16627) · [affine2d.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-172) · [Адаптер LMX: math.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16627)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a02c47a1c0722a2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_make`](../../docs/core_catalog/bindings/math.lm2#L18675)

  создает матрицу масштаба NEW по вектору v

  **Форма вызова [`glm_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18675):**

  ```lm2
  math\linear\cglm\scale_make(input_m input_v)
  ```

  **Реализация в заголовке:** [affine.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  Источник: [affine.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-83) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1806d00676d6abb3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_to`](../../docs/core_catalog/bindings/math.lm2#L18812)

  масштабировать существующую матрицу преобразования вектором v и сохранять результат в dest

  **Форма вызова [`glm_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18812):**

  ```lm2
  math\linear\cglm\scale_to(input_m input_v input_dest)
  ```

  **Реализация в заголовке:** [affine.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782)

  Источник: [affine.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-57) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782) · [affine.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa01f282a4e5bb3d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17450)

  применяет единый масштаб к существующей матрице преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Форма вызова [`glm_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17450):**

  ```lm2
  math\linear\cglm\scale_uni(input_m input_s)
  ```

  **Реализация в заголовке:** [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:17411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17411)

  Источник: [affine.h:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-103) · [Адаптер LMX: math.lm2:17411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17411) · [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:17411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17411)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d9e31e8b46e60768).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scaled2d`](../../docs/core_catalog/bindings/math.lm2#L16844)

  масштабировать существующую матрицу двумерного преобразования с помощью вектора v

  **Форма вызова [`glm_scaled2d`](../../docs/core_catalog/bindings/math.lm2#L16844):**

  ```lm2
  math\linear\cglm\scaled2d(input_m input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  Источник: [affine2d-post.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d-post.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_61f65cd24444f256).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16660)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s]

  **Форма вызова [`glm_scaled2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16660):**

  ```lm2
  math\linear\cglm\scaled2d_uni(input_m input_s)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16627)

  Источник: [affine2d-post.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16627) · [affine2d-post.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-122) · [Адаптер LMX: math.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16627)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e36ea5fbefbd1031).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12959)

  возвращает true, если матрица имеет равномерный масштаб. Это полезно для создания нормальной матрицы.

  **Результат:** boolean значение

  **Форма вызова [`glm_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12959):**

  ```lm2
  math\linear\cglm\uniscaled(input_m)
  ```

  **Реализация в заголовке:** [affine.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:12952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12952)

  Источник: [affine.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-164) · [Адаптер LMX: math.lm2:12952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12952) · [affine.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-174) · [Адаптер LMX: math.lm2:12952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12952)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7929aedc1cfbbc4a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L18636)

  **Форма вызова [`glmc_scale`](../../docs/core_catalog/bindings/math.lm2#L18636):**

  ```lm2
  math\linear\cglm\glmc_scale(input_m input_v)
  ```

  **Реализация C:** [affine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-61)

  Источник: [affine.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a432ef5d8e387e80).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16805)

  **Форма вызова [`glmc_scale2d`](../../docs/core_catalog/bindings/math.lm2#L16805):**

  ```lm2
  math\linear\cglm\glmc_scale2d(input_m input_v)
  ```

  **Реализация C:** [affine2d.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-55)

  Источник: [affine2d.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_81f8ab0a30082520).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16811)

  **Форма вызова [`glmc_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L16811):**

  ```lm2
  math\linear\cglm\glmc_scale2d_make(input_m input_v)
  ```

  **Реализация C:** [affine2d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-49)

  Источник: [affine2d.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c9ed47d4995d312).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16878)

  **Форма вызова [`glmc_scale2d_to`](../../docs/core_catalog/bindings/math.lm2#L16878):**

  ```lm2
  math\linear\cglm\glmc_scale2d_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-43)

  Источник: [affine2d.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16870) · [affine2d.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0ebec7ec98570fd7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16639)

  **Форма вызова [`glmc_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L16639):**

  ```lm2
  math\linear\cglm\glmc_scale2d_uni(input_m input_s)
  ```

  **Реализация C:** [affine2d.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-61)

  Источник: [affine2d.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-50) · [Адаптер LMX: math.lm2:16627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16627) · [affine2d.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-61)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0236246fc67a950c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18642)

  **Форма вызова [`glmc_scale_make`](../../docs/core_catalog/bindings/math.lm2#L18642):**

  ```lm2
  math\linear\cglm\glmc_scale_make(input_m input_v)
  ```

  **Реализация C:** [affine.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-49)

  Источник: [affine.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-49)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_24ef697dae90c37c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18790)

  **Форма вызова [`glmc_scale_to`](../../docs/core_catalog/bindings/math.lm2#L18790):**

  ```lm2
  math\linear\cglm\glmc_scale_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-55)

  Источник: [affine.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782) · [affine.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-55)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fe216667d0ac2873).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17429)

  **Форма вызова [`glmc_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L17429):**

  ```lm2
  math\linear\cglm\glmc_scale_uni(input_m input_s)
  ```

  **Реализация C:** [affine.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-67)

  Источник: [affine.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-54) · [Адаптер LMX: math.lm2:17411](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17411) · [affine.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-67)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a472e6c47cfed6bd).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12994)

  **Форма вызова [`glmc_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L12994):**

  ```lm2
  math\linear\cglm\glmc_uniscaled(input_m)
  ```

  <a id="worked-capi_195f22cde9da583d"></a>
  **Пример на LMX · `glmc_uniscaled`**

  Сохраним ответ `glmc_uniscaled` и отметим его в счётчике истинных ответов.

  ```lm2
  int: matches := 0
  native_bool: flag := math\linear\cglm\glmc_uniscaled(m)
  if: flag
      matches += 1
  ```

  После одного вызова счётчик равен 1 для истинного ответа и 0 для ложного.

  **Реализация C:** [affine.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-127)

  Источник: [affine.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-94) · [Адаптер LMX: math.lm2:12989](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-12989) · [affine.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-127)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_195f22cde9da583d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale`](../../docs/core_catalog/bindings/math.lm2#L19777)

  масштабирует существующую матрицу преобразования по вектору v и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale`](../../docs/core_catalog/bindings/math.lm2#L19777):**

  ```lm2
  math\linear\cglm\glms_scale(input_m input_v)
  ```

  **Реализация в заголовке:** [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768)

  Источник: [affine.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768) · [affine.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_fed5eb83a6784dbf).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L17104)

  масштабирует существующую матрицу двумерного преобразования по вектору v и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d`](../../docs/core_catalog/bindings/math.lm2#L17104):**

  ```lm2
  math\linear\cglm\glms_scale2d(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:17095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17095)

  Источник: [affine2d.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-102) · [Адаптер LMX: math.lm2:17095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17095) · [affine2d.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:17095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17095)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_82d880d21bb4516a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L26285)

  создает матрицу двумерного масштаба NEW по вектору v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d_make`](../../docs/core_catalog/bindings/math.lm2#L26285):**

  ```lm2
  math\linear\cglm\glms_scale2d_make(input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-96) · [Адаптер LMX: math.lm2:26278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26278)

  Источник: [affine2d.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:26278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26278) · [affine2d.h:96](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-96) · [Адаптер LMX: math.lm2:26278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f04a5aa719e6c3c2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L17007)

  применяет единый масштаб к существующей матрице двумерного преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale2d_uni`](../../docs/core_catalog/bindings/math.lm2#L17007):**

  ```lm2
  math\linear\cglm\glms_scale2d_uni(input_m input_s)
  ```

  **Реализация в заголовке:** [affine2d.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:16992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16992)

  Источник: [affine2d.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-118) · [Адаптер LMX: math.lm2:16992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16992) · [affine2d.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-128) · [Адаптер LMX: math.lm2:16992](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16992)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85a6d8baf3b65bf6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L28172)

  создает матрицу масштаба NEW по вектору v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale_make`](../../docs/core_catalog/bindings/math.lm2#L28172):**

  ```lm2
  math\linear\cglm\glms_scale_make(input_v)
  ```

  **Реализация в заголовке:** [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  Источник: [affine.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-58) · [Адаптер LMX: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165) · [affine.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-66) · [Адаптер LMX: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5f169d768f25403c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L19104)

  применяет единый масштаб к существующей матрице преобразования v = [s, s, s] и сохраняет результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_scale_uni`](../../docs/core_catalog/bindings/math.lm2#L19104):**

  ```lm2
  math\linear\cglm\glms_scale_uni(input_m input_s)
  ```

  **Реализация в заголовке:** [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19083)

  Источник: [affine.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19083) · [affine.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:19083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19083)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_04121f8d10bfe9b5).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13318)

  возвращает true, если матрица имеет равномерный масштаб. Это полезно для создания нормальной матрицы.

  **Результат:** boolean значение

  **Форма вызова [`glms_uniscaled`](../../docs/core_catalog/bindings/math.lm2#L13318):**

  ```lm2
  math\linear\cglm\glms_uniscaled(input_m)
  ```

  **Реализация в заголовке:** [affine.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:13311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13311)

  Источник: [affine.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-155) · [Адаптер LMX: math.lm2:13311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13311) · [affine.h:165](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-165) · [Адаптер LMX: math.lm2:13311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-13311)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_0cfef64aeab8a4a4).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

<a id="family-translation"></a>
### Перенос

| Аргументы | Назначение и использование |
| --- | --- |
| `m` | Матрица 4 × 4 (3 × 3 для двухмерных форм), которую дополняют переносом или заполняют в `_make`. |
| `v`, `x`, `y`, `z` | Вектор смещения либо его компонент по указанной оси. |
| `dest`, `to` | Отдельная матрица результата. У форм без назначения меняется `m`; `glms_*` возвращает матрицу значением. |

- [`math\linear\translate`](../../docs/core_catalog/bindings/math.lm2#L18682)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translate`](../../docs/core_catalog/bindings/math.lm2#L18682):**

  ```lm2
  math\linear\cglm\translate(input_m input_v)
  ```

  **Реализация в заголовке:** [affine-pre.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  Источник: [affine-pre.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine-pre.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-43) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6d6eba2295d625e1).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d`](../../docs/core_catalog/bindings/math.lm2#L16851)

  перевести существующую матрицу 2D-преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16851):**

  ```lm2
  math\linear\cglm\translate2d(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  Источник: [affine2d.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_bf53858322cb7a59).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16858)

  создает NEW, переводит матрицу двумерного преобразования с помощью вектора v

  **Форма вызова [`glm_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16858):**

  ```lm2
  math\linear\cglm\translate2d_make(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  Источник: [affine2d.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-92) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-100) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c32cb9303e1c645a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16901)

  перевести существующую матрицу двумерного преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16901):**

  ```lm2
  math\linear\cglm\translate2d_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  исходная матрица останется прежней

  </details>

  **Реализация в заголовке:** [affine2d.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16870)

  Источник: [affine2d.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16870) · [affine2d.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-59) · [Адаптер LMX: math.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16870)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e2f67c42317f5a28).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16671)

  перевести существующую матрицу 2D-преобразования на коэффициент x

  **Форма вызова [`glm_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16671):**

  ```lm2
  math\linear\cglm\translate2d_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:16664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16664)

  Источник: [affine2d.h:64](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-64) · [Адаптер LMX: math.lm2:16664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16664) · [affine2d.h:72](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-72) · [Адаптер LMX: math.lm2:16664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16664)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_12a1f0b3e72f4dd9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16689)

  перевести существующую матрицу 2D-преобразования на коэффициент y

  **Форма вызова [`glm_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16689):**

  ```lm2
  math\linear\cglm\translate2d_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine2d.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:16682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16682)

  Источник: [affine2d.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-78) · [Адаптер LMX: math.lm2:16682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16682) · [affine2d.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d.h&lang=ru#line-86) · [Адаптер LMX: math.lm2:16682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16682)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_ab024df03c027cd9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_make`](../../docs/core_catalog/bindings/math.lm2#L18689)

  создает матрицу преобразования NEW с помощью вектора v

  **Форма вызова [`glm_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18689):**

  ```lm2
  math\linear\cglm\translate_make(input_m input_v)
  ```

  **Реализация в заголовке:** [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  Источник: [affine.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_269d58050d17e405).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_to`](../../docs/core_catalog/bindings/math.lm2#L18820)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18820):**

  ```lm2
  math\linear\cglm\translate_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  исходная матрица останется прежней

  </details>

  **Реализация в заголовке:** [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782)

  Источник: [affine-pre.h:63](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-63) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782) · [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5905c7f19f905f37).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_x`](../../docs/core_catalog/bindings/math.lm2#L17467)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17467):**

  ```lm2
  math\linear\cglm\translate_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine-pre.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17454)

  Источник: [affine-pre.h:80](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-80) · [Адаптер LMX: math.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17454) · [affine-pre.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-88) · [Адаптер LMX: math.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17454)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_96053cbb0178f46e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_y`](../../docs/core_catalog/bindings/math.lm2#L17491)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17491):**

  ```lm2
  math\linear\cglm\translate_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine-pre.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17478)

  Источник: [affine-pre.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-98) · [Адаптер LMX: math.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17478) · [affine-pre.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-106) · [Адаптер LMX: math.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17478)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e0309d1552b5e9b6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translate_z`](../../docs/core_catalog/bindings/math.lm2#L17515)

  перевести существующую матрицу преобразования на коэффициент z

  **Форма вызова [`glm_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17515):**

  ```lm2
  math\linear\cglm\translate_z(input_m input_z)
  ```

  **Реализация в заголовке:** [affine-pre.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:17502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17502)

  Источник: [affine-pre.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:17502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17502) · [affine-pre.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-pre.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:17502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17502)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_869f8c2fa412b8ac).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translated`](../../docs/core_catalog/bindings/math.lm2#L18696)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translated`](../../docs/core_catalog/bindings/math.lm2#L18696):**

  ```lm2
  math\linear\cglm\translated(input_m input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  Источник: [affine-post.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-33) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine-post.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_8b77c48ea2eda439).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d`](../../docs/core_catalog/bindings/math.lm2#L16865)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Форма вызова [`glm_translated2d`](../../docs/core_catalog/bindings/math.lm2#L16865):**

  ```lm2
  math\linear\cglm\translated2d(input_m input_v)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  Источник: [affine2d-post.h:23](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-23) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d-post.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_622923ed467b06ed).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L16678)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translated2d_x`](../../docs/core_catalog/bindings/math.lm2#L16678):**

  ```lm2
  math\linear\cglm\translated2d_x(input_m input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:16664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16664)

  Источник: [affine2d-post.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:16664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16664) · [affine2d-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:16664](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16664)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_7bc28884ff3271e9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L16696)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translated2d_y`](../../docs/core_catalog/bindings/math.lm2#L16696):**

  ```lm2
  math\linear\cglm\translated2d_y(input_m input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine2d-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:16682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16682)

  Источник: [affine2d-post.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:16682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16682) · [affine2d-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine2d-post.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:16682](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16682)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_f31467360826740e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_to`](../../docs/core_catalog/bindings/math.lm2#L18828)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в dest

  **Форма вызова [`glm_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18828):**

  ```lm2
  math\linear\cglm\translated_to(input_m input_v input_dest)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  исходная матрица останется прежней

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782)

  Источник: [affine-post.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-48) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782) · [affine-post.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-62) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a2879d0e2e9fb865).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_x`](../../docs/core_catalog/bindings/math.lm2#L17474)

  перевести существующую матрицу преобразования на коэффициент x

  **Форма вызова [`glm_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17474):**

  ```lm2
  math\linear\cglm\translated_x(input_m input_x)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17454)

  Источник: [affine-post.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-67) · [Адаптер LMX: math.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17454) · [affine-post.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-77) · [Адаптер LMX: math.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17454)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cf8e2fbdadb74f6c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_y`](../../docs/core_catalog/bindings/math.lm2#L17498)

  перевести существующую матрицу преобразования на коэффициент y

  **Форма вызова [`glm_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17498):**

  ```lm2
  math\linear\cglm\translated_y(input_m input_y)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17478)

  Источник: [affine-post.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-81) · [Адаптер LMX: math.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17478) · [affine-post.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-91) · [Адаптер LMX: math.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17478)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aa5a1f8259f59dff).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\translated_z`](../../docs/core_catalog/bindings/math.lm2#L17522)

  перевести существующую матрицу преобразования на коэффициент z

  **Форма вызова [`glm_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17522):**

  ```lm2
  math\linear\cglm\translated_z(input_m input_z)
  ```

  <details>
  <summary>Подробности из документации библиотеки</summary>

  это преобразование POST, применяется к существующему преобразованию в качестве последнего преобразования.

  </details>

  **Реализация в заголовке:** [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:17502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17502)

  Источник: [affine-post.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-95) · [Адаптер LMX: math.lm2:17502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17502) · [affine-post.h:105](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Faffine-post.h&lang=ru#line-105) · [Адаптер LMX: math.lm2:17502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17502)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_aaacc16b130be81d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L18648)

  **Форма вызова [`glmc_translate`](../../docs/core_catalog/bindings/math.lm2#L18648):**

  ```lm2
  math\linear\cglm\glmc_translate(input_m input_v)
  ```

  **Реализация C:** [affine.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-25)

  Источник: [affine.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cc07e9b43767bd3e).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16817)

  **Форма вызова [`glmc_translate2d`](../../docs/core_catalog/bindings/math.lm2#L16817):**

  ```lm2
  math\linear\cglm\glmc_translate2d(input_m input_v)
  ```

  **Реализация C:** [affine2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-25)

  Источник: [affine2d.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-26) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-25)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1edda1cfe74a2ec9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16823)

  **Форма вызова [`glmc_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L16823):**

  ```lm2
  math\linear\cglm\glmc_translate2d_make(input_m input_v)
  ```

  **Реализация C:** [affine2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-13)

  Источник: [affine2d.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:16799](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16799) · [affine2d.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9e57098fa87b3d7c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16885)

  **Форма вызова [`glmc_translate2d_to`](../../docs/core_catalog/bindings/math.lm2#L16885):**

  ```lm2
  math\linear\cglm\glmc_translate2d_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-19)

  Источник: [affine2d.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:16870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16870) · [affine2d.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2448c015c737cf0d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16617)

  **Форма вызова [`glmc_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L16617):**

  ```lm2
  math\linear\cglm\glmc_translate2d_x(input_m input_to)
  ```

  **Реализация C:** [affine2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-31)

  Источник: [affine2d.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:16611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16611) · [affine2d.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1abaf2af04240436).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16623)

  **Форма вызова [`glmc_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L16623):**

  ```lm2
  math\linear\cglm\glmc_translate2d_y(input_m input_to)
  ```

  **Реализация C:** [affine2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-37)

  Источник: [affine2d.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine2d.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:16611](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-16611) · [affine2d.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine2d.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3650a98de0db1ae2).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18654)

  **Форма вызова [`glmc_translate_make`](../../docs/core_catalog/bindings/math.lm2#L18654):**

  ```lm2
  math\linear\cglm\glmc_translate_make(input_m input_v)
  ```

  **Реализация C:** [affine.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-13)

  Источник: [affine.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-18) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-13)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c06d15c43334fa7b).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18797)

  **Форма вызова [`glmc_translate_to`](../../docs/core_catalog/bindings/math.lm2#L18797):**

  ```lm2
  math\linear\cglm\glmc_translate_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-19)

  Источник: [affine.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-22) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782) · [affine.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-19)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_2c44fcfa634d90e3).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17395)

  **Форма вызова [`glmc_translate_x`](../../docs/core_catalog/bindings/math.lm2#L17395):**

  ```lm2
  math\linear\cglm\glmc_translate_x(input_m input_to)
  ```

  **Реализация C:** [affine.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-31)

  Источник: [affine.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-30) · [Адаптер LMX: math.lm2:17389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17389) · [affine.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-31)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9a269feda1b43e05).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17401)

  **Форма вызова [`glmc_translate_y`](../../docs/core_catalog/bindings/math.lm2#L17401):**

  ```lm2
  math\linear\cglm\glmc_translate_y(input_m input_to)
  ```

  **Реализация C:** [affine.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-37)

  Источник: [affine.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-34) · [Адаптер LMX: math.lm2:17389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17389) · [affine.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-37)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_93989e2951d06c47).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17407)

  **Форма вызова [`glmc_translate_z`](../../docs/core_catalog/bindings/math.lm2#L17407):**

  ```lm2
  math\linear\cglm\glmc_translate_z(input_m input_to)
  ```

  **Реализация C:** [affine.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-43)

  Источник: [affine.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-38) · [Адаптер LMX: math.lm2:17389](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17389) · [affine.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-43)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_9ee71809b0b329ca).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L18661)

  аффинная почта

  **Форма вызова [`glmc_translated`](../../docs/core_catalog/bindings/math.lm2#L18661):**

  ```lm2
  math\linear\cglm\glmc_translated(input_m input_v)
  ```

  **Реализация C:** [affine.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-139)

  Источник: [affine.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-104) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630) · [affine.h:108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-108) · [Адаптер LMX: math.lm2:18630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18630)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_1e6670757ec7485a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18804)

  **Форма вызова [`glmc_translated_to`](../../docs/core_catalog/bindings/math.lm2#L18804):**

  ```lm2
  math\linear\cglm\glmc_translated_to(input_m input_v input_dest)
  ```

  **Реализация C:** [affine.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-145)

  Источник: [affine.h:112](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-112) · [Адаптер LMX: math.lm2:18782](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-18782) · [affine.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-145)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c99153b3189874a9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17460)

  **Форма вызова [`glmc_translated_x`](../../docs/core_catalog/bindings/math.lm2#L17460):**

  ```lm2
  math\linear\cglm\glmc_translated_x(input_m input_x)
  ```

  **Реализация C:** [affine.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-151)

  Источник: [affine.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-116) · [Адаптер LMX: math.lm2:17454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17454) · [affine.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-151)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_3d8a343d7b275064).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17484)

  **Форма вызова [`glmc_translated_y`](../../docs/core_catalog/bindings/math.lm2#L17484):**

  ```lm2
  math\linear\cglm\glmc_translated_y(input_m input_y)
  ```

  **Реализация C:** [affine.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-157)

  Источник: [affine.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-120) · [Адаптер LMX: math.lm2:17478](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17478) · [affine.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-157)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_c543366b2ec1334c).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17508)

  **Форма вызова [`glmc_translated_z`](../../docs/core_catalog/bindings/math.lm2#L17508):**

  ```lm2
  math\linear\cglm\glmc_translated_z(input_m input_z)
  ```

  **Реализация C:** [affine.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-163)

  Источник: [affine.h:124](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Faffine.h&lang=ru#line-124) · [Адаптер LMX: math.lm2:17502](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17502) · [affine.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Faffine.c&lang=ru#line-163)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_153af0186915b98a).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate`](../../docs/core_catalog/bindings/math.lm2#L19785)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate`](../../docs/core_catalog/bindings/math.lm2#L19785):**

  ```lm2
  math\linear\cglm\glms_translate(input_m input_v)
  ```

  **Реализация в заголовке:** [affine-pre.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768)

  Источник: [affine-pre.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768) · [affine-pre.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_d01a2e10164b7ff6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L17112)

  перевести существующую матрицу 2D-преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d`](../../docs/core_catalog/bindings/math.lm2#L17112):**

  ```lm2
  math\linear\cglm\glms_translate2d(input_m input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:17095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17095)

  Источник: [affine2d.h:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-31) · [Адаптер LMX: math.lm2:17095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17095) · [affine2d.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-41) · [Адаптер LMX: math.lm2:17095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17095)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_86988cb2dbcd8703).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L26292)

  создает NEW, переводит матрицу двумерного преобразования с помощью вектора v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_make`](../../docs/core_catalog/bindings/math.lm2#L26292):**

  ```lm2
  math\linear\cglm\glms_translate2d_make(input_v)
  ```

  **Реализация в заголовке:** [affine2d.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:26278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26278)

  Источник: [affine2d.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-74) · [Адаптер LMX: math.lm2:26278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26278) · [affine2d.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-82) · [Адаптер LMX: math.lm2:26278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-26278)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_5c62b9eb5c544293).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L17020)

  перевести существующую матрицу 2D-преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_x`](../../docs/core_catalog/bindings/math.lm2#L17020):**

  ```lm2
  math\linear\cglm\glms_translate2d_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine2d.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:17011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17011)

  Источник: [affine2d.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-46) · [Адаптер LMX: math.lm2:17011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17011) · [affine2d.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-55) · [Адаптер LMX: math.lm2:17011](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17011)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e55aa34951ca891d).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L17033)

  перевести существующую матрицу 2D-преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate2d_y`](../../docs/core_catalog/bindings/math.lm2#L17033):**

  ```lm2
  math\linear\cglm\glms_translate2d_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:17024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17024)

  Источник: [affine2d.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-60) · [Адаптер LMX: math.lm2:17024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17024) · [affine2d.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine2d.h&lang=ru#line-69) · [Адаптер LMX: math.lm2:17024](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-17024)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_cbeaf44c40af8181).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L28179)

  создает матрицу преобразования NEW с помощью вектора v

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_make`](../../docs/core_catalog/bindings/math.lm2#L28179):**

  ```lm2
  math\linear\cglm\glms_translate_make(input_v)
  ```

  <a id="worked-capi_e49c93bffbd907de"></a>
  **Пример на LMX · `glms_translate_make`**

  Соберём входные данные для `glms_translate_make` в одном описании метода.

  ```lm2
  ReadGlmsTranslateMake:
      math\linear\cglm\vec3s: v
      return: math\linear\cglm\mat4s
      run:
          return: math\linear\cglm\glms_translate_make(v)
  ```

  При вызове `run` получим значение типа `mat4s`. Его можно передать следующему методу с таким же типом входа.

  **Реализация в заголовке:** [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  Источник: [affine.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-44) · [Адаптер LMX: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165) · [affine.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine.h&lang=ru#line-52) · [Адаптер LMX: math.lm2:28165](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-28165)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_e49c93bffbd907de).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L19117)

  перевести существующую матрицу преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_x`](../../docs/core_catalog/bindings/math.lm2#L19117):**

  ```lm2
  math\linear\cglm\glms_translate_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine-pre.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108)

  Источник: [affine-pre.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108) · [affine-pre.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_243df55e019c91d6).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L19138)

  перевести существующую матрицу преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_y`](../../docs/core_catalog/bindings/math.lm2#L19138):**

  ```lm2
  math\linear\cglm\glms_translate_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine-pre.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129)

  Источник: [affine-pre.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129) · [affine-pre.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_129aaeb9b483c224).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L19159)

  перевести существующую матрицу преобразования на коэффициент z

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translate_z`](../../docs/core_catalog/bindings/math.lm2#L19159):**

  ```lm2
  math\linear\cglm\glms_translate_z(input_m input_z)
  ```

  **Реализация в заголовке:** [affine-pre.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150)

  Источник: [affine-pre.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150) · [affine-pre.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-pre.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_85193743e88f4089).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated`](../../docs/core_catalog/bindings/math.lm2#L19793)

  перевести существующую матрицу преобразования с помощью вектора v и сохранить результат в той же матрице

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated`](../../docs/core_catalog/bindings/math.lm2#L19793):**

  ```lm2
  math\linear\cglm\glms_translated(input_m input_v)
  ```

  **Реализация в заголовке:** [affine-post.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768)

  Источник: [affine-post.h:32](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-32) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768) · [affine-post.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-42) · [Адаптер LMX: math.lm2:19768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19768)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_6e26d4ad76d05854).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L19125)

  перевести существующую матрицу преобразования на коэффициент x

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_x`](../../docs/core_catalog/bindings/math.lm2#L19125):**

  ```lm2
  math\linear\cglm\glms_translated_x(input_m input_x)
  ```

  **Реализация в заголовке:** [affine-post.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108)

  Источник: [affine-post.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-47) · [Адаптер LMX: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108) · [affine-post.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-56) · [Адаптер LMX: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19108)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_a54bd45f8d4f5004).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L19146)

  перевести существующую матрицу преобразования на коэффициент y

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_y`](../../docs/core_catalog/bindings/math.lm2#L19146):**

  ```lm2
  math\linear\cglm\glms_translated_y(input_m input_y)
  ```

  **Реализация в заголовке:** [affine-post.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129)

  Источник: [affine-post.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-61) · [Адаптер LMX: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129) · [affine-post.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-70) · [Адаптер LMX: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19129)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_57c8221e2cd33fb9).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

- [`math\linear\glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L19167)

  перевести существующую матрицу преобразования на коэффициент z

  **Результат:** аффинное преобразование

  **Форма вызова [`glms_translated_z`](../../docs/core_catalog/bindings/math.lm2#L19167):**

  ```lm2
  math\linear\cglm\glms_translated_z(input_m input_z)
  ```

  **Реализация в заголовке:** [affine-post.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150)

  Источник: [affine-post.h:75](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-75) · [Адаптер LMX: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150) · [affine-post.h:84](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Faffine-post.h&lang=ru#line-84) · [Адаптер LMX: math.lm2:19150](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=ru#line-19150)

  [Полная справка](../../docs/core_catalog/bindings/help/extras_cglm.ru.md#method-capi_b7783bbbafc73ef7).

  **По теме:** [DevDocs: Математические функции C: по теме](https://devdocs.io/c/numeric/math) · [Википедия: Линейная алгебра](https://ru.wikipedia.org/wiki/%D0%9B%D0%B8%D0%BD%D0%B5%D0%B9%D0%BD%D0%B0%D1%8F_%D0%B0%D0%BB%D0%B3%D0%B5%D0%B1%D1%80%D0%B0) · [Репозиторий: cglm](https://github.com/recp/cglm)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
