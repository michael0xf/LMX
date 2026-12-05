# Матрицы и системы уравнений — 2

Матрицы и системы уравнений — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_linmath.lm3) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45878)
- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45890)
- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45902)
- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45915)
- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45928)
- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45941)
- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45953)
- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45964)
- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45976)
- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45988)
- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46001)
- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46014)
- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46027)
- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L46039)
- [`math\linear\mat4x4_add`](../../docs/core_catalog/bindings/base_linmath.lm3#L585)
- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/bindings/base_linmath.lm3#L599)
- [`math\linear\mat4x4_col`](../../docs/core_catalog/bindings/base_linmath.lm3#L615)
- [`math\linear\mat4x4_dup`](../../docs/core_catalog/bindings/base_linmath.lm3#L629)
- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/base_linmath.lm3#L655)
- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/bindings/base_linmath.lm3#L669)
- [`math\linear\mat4x4_identity`](../../docs/core_catalog/bindings/base_linmath.lm3#L687)
- [`math\linear\mat4x4_invert`](../../docs/core_catalog/bindings/base_linmath.lm3#L699)
- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/bindings/base_linmath.lm3#L712)
- [`math\linear\mat4x4_mul`](../../docs/core_catalog/bindings/base_linmath.lm3#L727)
- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/base_linmath.lm3#L741)
- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/bindings/base_linmath.lm3#L755)
- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/base_linmath.lm3#L773)
- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/bindings/base_linmath.lm3#L786)
- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/bindings/base_linmath.lm3#L802)
- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/base_linmath.lm3#L819)
- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/base_linmath.lm3#L833)
- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/base_linmath.lm3#L847)
- [`math\linear\mat4x4_row`](../../docs/core_catalog/bindings/base_linmath.lm3#L861)
- [`math\linear\mat4x4_scale`](../../docs/core_catalog/bindings/base_linmath.lm3#L875)
- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/base_linmath.lm3#L889)
- [`math\linear\mat4x4_sub`](../../docs/core_catalog/bindings/base_linmath.lm3#L905)
- [`math\linear\mat4x4_translate`](../../docs/core_catalog/bindings/base_linmath.lm3#L919)
- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/base_linmath.lm3#L934)
- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/bindings/base_linmath.lm3#L949)


<a id="family-matrix4"></a>
### Матрицы 4 × 4

| Аргументы | Назначение и использование |
| --- | --- |
| `center`, `size` | Центр `[x, y]` и размер `[width, height]` выбранной области окна. |
| `vp` | Viewport `[x, y, width, height]`; результат — матрица, отображающая выбранную область на весь viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L47469) — Задать область выбора.


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | Матрицы `mf16`: размеры хранятся в `rows`/`columns`, элементы — Q16.16. `at` и `bt` передаются уже транспонированными. |
| `dest`, `q`, `r` | Матрица результата; QR-разложение заполняет `q` и `r`. |
| `scalar`, `value` | Скаляр для умножения, деления или заполнения в том же формате Q16.16. |
| `reorthogonalize` | Повторная ортогонализация при QR-разложении. |

- [`math\linear\mf16_add`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L532)
- [`math\linear\mf16_cholesky`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L546)
- [`math\linear\mf16_div_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L559)
- [`math\linear\mf16_fill`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L573)
- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L586)
- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L599)
- [`math\linear\mf16_mul`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L612)
- [`math\linear\mf16_mul_at`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L626)
- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L640)
- [`math\linear\mf16_mul_s`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L654)
- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L668)
- [`math\linear\mf16_solve`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L683)
- [`math\linear\mf16_sub`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L698)
- [`math\linear\mf16_transpose`](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3#L712)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
