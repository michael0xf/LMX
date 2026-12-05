# Matrices and linear systems — 2

Matrices and linear systems — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/base_linmath.lm3) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.lm3) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-matrices"></a>
## Matrices and linear systems

Matrix construction and transformations, matrix arithmetic and linear-system solving.


<a id="family-rectangular"></a>
### Rectangular matrices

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
### 4 × 4 matrices

- `math\linear\glms_pickmatrix` — define a picking region


<a id="family-fixed"></a>
### Q16.16 calculations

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


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
