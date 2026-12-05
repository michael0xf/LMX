# Матрицы и системы уравнений — 2

Матрицы и системы уравнений — библиотеки cglm, libfixmatrix и linmath.h.

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)

Группа: `math\linear`.

| Библиотека | Справка | Адаптеры | Каталог |
| --- | --- | --- | --- |
| linmath.h | [Справка](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/base_linmath.lm3) | [Каталог](../../docs/core_catalog/catalog/base_linmath.lmx) |
| cglm | [Справка](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/extras_cglm.lm3) | [Каталог](../../docs/core_catalog/catalog/extras_cglm.lmx) |
| libfixmatrix | [Справка](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Адаптеры](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | [Каталог](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx) |

<a id="purpose-matrices"></a>
## Матрицы и системы уравнений

Построение и преобразование матриц, матричная арифметика и решение линейных систем.

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2349)
- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2350)
- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2351)
- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2352)
- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2353)
- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2354)
- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2355)
- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2357)
- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2358)
- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2359)
- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2360)
- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2361)
- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2362)
- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2363)
- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/catalog/extras_cglm.lmx#L2470) — Задать область выбора.
- [`math\linear\mat4x4_add`](../../docs/core_catalog/catalog/base_linmath.lmx#L50)
- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/catalog/base_linmath.lmx#L51)
- [`math\linear\mat4x4_col`](../../docs/core_catalog/catalog/base_linmath.lmx#L52)
- [`math\linear\mat4x4_dup`](../../docs/core_catalog/catalog/base_linmath.lmx#L53)
- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/catalog/base_linmath.lmx#L55)
- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/catalog/base_linmath.lmx#L56)
- [`math\linear\mat4x4_identity`](../../docs/core_catalog/catalog/base_linmath.lmx#L57)
- [`math\linear\mat4x4_invert`](../../docs/core_catalog/catalog/base_linmath.lmx#L58)
- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/catalog/base_linmath.lmx#L59)
- [`math\linear\mat4x4_mul`](../../docs/core_catalog/catalog/base_linmath.lmx#L60)
- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/catalog/base_linmath.lmx#L61)
- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/catalog/base_linmath.lmx#L62)
- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/catalog/base_linmath.lmx#L63)
- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/catalog/base_linmath.lmx#L64)
- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/catalog/base_linmath.lmx#L65)
- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/catalog/base_linmath.lmx#L66)
- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/catalog/base_linmath.lmx#L67)
- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/catalog/base_linmath.lmx#L68)
- [`math\linear\mat4x4_row`](../../docs/core_catalog/catalog/base_linmath.lmx#L69)
- [`math\linear\mat4x4_scale`](../../docs/core_catalog/catalog/base_linmath.lmx#L70)
- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/catalog/base_linmath.lmx#L71)
- [`math\linear\mat4x4_sub`](../../docs/core_catalog/catalog/base_linmath.lmx#L72)
- [`math\linear\mat4x4_translate`](../../docs/core_catalog/catalog/base_linmath.lmx#L73)
- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/catalog/base_linmath.lmx#L74)
- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/catalog/base_linmath.lmx#L75)
- [`math\linear\mf16_add`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L46)
- [`math\linear\mf16_cholesky`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L47)
- [`math\linear\mf16_div_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L48)
- [`math\linear\mf16_fill`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L49)
- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L50)
- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L51)
- [`math\linear\mf16_mul`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L52)
- [`math\linear\mf16_mul_at`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L53)
- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L54)
- [`math\linear\mf16_mul_s`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L55)
- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L56)
- [`math\linear\mf16_solve`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L57)
- [`math\linear\mf16_sub`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L58)
- [`math\linear\mf16_transpose`](../../docs/core_catalog/catalog/numeric_extra_libfixmatrix.lmx#L59)

[Все группы операторов](../operators.ru.md) · [Линейная алгебра](math-linear.ru.md)
