# Матрицы и системы уравнений — 2

Матрицы и системы уравнений — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Таблицы используют имена нативных параметров. [Имена полей LMX, вызов и результат адаптера](../operators.ru.md#adapter-use).

Группа: `math\linear`.

Размер матрицы выбирается явно. В именах cglm `matCxR` означает C столбцов и R строк; `mat4` — матрицу 4 × 4. Матричное умножение учитывает внутренний размер и порядок множителей; транспонирование меняет местами строки и столбцы.

| Библиотека | Справка | Адаптеры | Что делает |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L46539) | Компактные операции с векторами, матрицами и кватернионами типа float. |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L9029) | Векторы, матрицы, кватернионы и преобразования для графики. |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/math.lm2#L45488) | Небольшие матрицы, векторы и кватернионы на значениях libfixmath Q16.16. |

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

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L48931)
- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L48932)
- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L48933)
- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48934)
- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L48935)
- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48936)
- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L48937)
- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L48938)
- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L48939)
- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L48940)
- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48941)
- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L48942)
- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48943)
- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L48944)
- [`math\linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L49632)
- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L49633)
- [`math\linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L49634)
- [`math\linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L49635)
- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L49637)
- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L49638)
- [`math\linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L49639)
- [`math\linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L49640)
- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L49641)
- [`math\linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L49642)
- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L49643)
- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L49644)
- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L49645)
- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L49646)
- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L49647)
- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L49648)
- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L49649)
- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L49650)
- [`math\linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L49651)
- [`math\linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L49652)
- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L49653)
- [`math\linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L49654)
- [`math\linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L49655)
- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L49656)
- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L49657)


<a id="family-matrix4"></a>
### Матрицы 4 × 4

| Аргументы | Назначение и использование |
| --- | --- |
| `center`, `size` | Центр `[x, y]` и размер `[width, height]` выбранной области окна. |
| `vp` | Viewport `[x, y, width, height]`; результат — матрица, отображающая выбранную область на весь viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L49051) — Задать область выбора.


<a id="family-fixed"></a>
### Вычисления с Q16.16

| Аргументы | Назначение и использование |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | Матрицы `mf16`: размеры хранятся в `rows`/`columns`, элементы — Q16.16. `at` и `bt` передаются уже транспонированными. |
| `dest`, `q`, `r` | Матрица результата; QR-разложение заполняет `q` и `r`. |
| `scalar`, `value` | Скаляр для умножения, деления или заполнения в том же формате Q16.16. |
| `reorthogonalize` | Повторная ортогонализация при QR-разложении. |

- [`math\linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L49660)
- [`math\linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L49661)
- [`math\linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L49662)
- [`math\linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L49663)
- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L49664)
- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L49665)
- [`math\linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L49666)
- [`math\linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L49667)
- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L49668)
- [`math\linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L49669)
- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L49670)
- [`math\linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L49671)
- [`math\linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L49672)
- [`math\linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L49673)


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
