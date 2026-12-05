# Матрицы и системы уравнений — 2

Матрицы и системы уравнений — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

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

- `math\linear\glms_mat4x2_`
- `math\linear\glms_mat4x2_make`
- `math\linear\glms_mat4x2_mul`
- `math\linear\glms_mat4x2_mulv`
- `math\linear\glms_mat4x2_scale`
- `math\linear\glms_mat4x2_transpose`
- `math\linear\glms_mat4x2_zero`
- `math\linear\glms_mat4x3_`
- `math\linear\glms_mat4x3_make`
- `math\linear\glms_mat4x3_mul`
- `math\linear\glms_mat4x3_mulv`
- `math\linear\glms_mat4x3_scale`
- `math\linear\glms_mat4x3_transpose`
- `math\linear\glms_mat4x3_zero`
- `math\linear\mat4x4_add`
- `math\linear\mat4x4_arcball`
- `math\linear\mat4x4_col`
- `math\linear\mat4x4_dup`
- `math\linear\mat4x4_from_vec3_mul_outer`
- `math\linear\mat4x4_frustum`
- `math\linear\mat4x4_identity`
- `math\linear\mat4x4_invert`
- `math\linear\mat4x4_look_at`
- `math\linear\mat4x4_mul`
- `math\linear\mat4x4_mul_vec4`
- `math\linear\mat4x4_ortho`
- `math\linear\mat4x4_orthonormalize`
- `math\linear\mat4x4_perspective`
- `math\linear\mat4x4_rotate`
- `math\linear\mat4x4_rotate_X`
- `math\linear\mat4x4_rotate_Y`
- `math\linear\mat4x4_rotate_Z`
- `math\linear\mat4x4_row`
- `math\linear\mat4x4_scale`
- `math\linear\mat4x4_scale_aniso`
- `math\linear\mat4x4_sub`
- `math\linear\mat4x4_translate`
- `math\linear\mat4x4_translate_in_place`
- `math\linear\mat4x4_transpose`


<a id="family-matrix4"></a>
### Матрицы 4 × 4

- `math\linear\glms_pickmatrix` — Задать область выбора.


<a id="family-fixed"></a>
### Вычисления с Q16.16

- `math\linear\mf16_add`
- `math\linear\mf16_cholesky`
- `math\linear\mf16_div_s`
- `math\linear\mf16_fill`
- `math\linear\mf16_fill_diagonal`
- `math\linear\mf16_invert_lt`
- `math\linear\mf16_mul`
- `math\linear\mf16_mul_at`
- `math\linear\mf16_mul_bt`
- `math\linear\mf16_mul_s`
- `math\linear\mf16_qr_decomposition`
- `math\linear\mf16_solve`
- `math\linear\mf16_sub`
- `math\linear\mf16_transpose`


[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
