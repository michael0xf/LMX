# Матрицы и системы уравнений — 2

Матрицы и системы уравнений — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L40889) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L8117) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L39944) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L16924)
- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L21141)
- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17819)
- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18209)
- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10234)
- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17668)
- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L13922)
- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L16929)
- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L21146)
- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17824)
- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18214)
- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10239)
- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17673)
- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L13927)
- [`math\linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L41121)
- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L41082)
- [`math\linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L41062)
- [`math\linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L41104)
- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L41126)
- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L40943)
- [`math\linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L41093)
- [`math\linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L41181)
- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L41215)
- [`math\linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L41131)
- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L41248)
- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L40948)
- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L41158)
- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L40926)
- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L40977)
- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L41002)
- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L41007)
- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L41012)
- [`math\linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L41067)
- [`math\linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L40990)
- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L41049)
- [`math\linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L41136)
- [`math\linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L40911)
- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L40898)
- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L41109)


<a id="family-matrix4"></a>
### Матрицы 4 × 4

| Аргументы | Назначение и использование |
| --- | --- |
| `center`, `size` | Центр `[x, y]` и размер `[width, height]` выбранной области окна. |
| `vp` | Viewport `[x, y, width, height]`; результат — матрица, отображающая выбранную область на весь viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L16966) — Задать область выбора.


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | Матрицы `mf16`: размеры хранятся в `rows`/`columns`, элементы — Q16.16. `at` и `bt` передаются уже транспонированными. |
| `dest`, `q`, `r` | Матрица результата; QR-разложение заполняет `q` и `r`. |
| `scalar`, `value` | Скаляр для умножения, деления или заполнения в том же формате Q16.16. |
| `reorthogonalize` | Повторная ортогонализация при QR-разложении. |

- [`math\linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L40211)
- [`math\linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L40281)
- [`math\linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L40062)
- [`math\linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L39979)
- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L39984)
- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L40286)
- [`math\linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L40216)
- [`math\linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L40270)
- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L40258)
- [`math\linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L40067)
- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L40122)
- [`math\linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L40342)
- [`math\linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L40221)
- [`math\linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L40291)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
