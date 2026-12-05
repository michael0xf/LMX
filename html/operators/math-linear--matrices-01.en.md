# Matrices and linear systems — 1

Matrices and linear systems — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/extras_cglm.lm3) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-matrices"></a>
## Matrices and linear systems

Matrix construction and transformations, matrix arithmetic and linear-system solving.


<a id="family-matrix2"></a>
### 2 × 2 matrices

- `math\linear\glm_mat2_copy` — Copy mat2 (mat) to mat2 (dest).
- `math\linear\glm_mat2_det`
- `math\linear\glm_mat2_identity` — Copy a mat2 identity to mat2 (m), or makes mat2 (m) an identity.
- `math\linear\glm_mat2_identity_array` — Given an array of mat2’s (mats) make each matrix an identity matrix.
- `math\linear\glm_mat2_inv` — Inverse mat2 (mat) and store in mat2 (dest).
- `math\linear\glm_mat2_make` — Create mat2 (dest) from pointer (src).
- `math\linear\glm_mat2_mul` — Multiply mat2 (m1) by mat2 (m2) and store in mat2 (dest).
- `math\linear\glm_mat2_mulv` — Multiply mat2 (m) by vec2 (v) and store in vec2 (dest).
- `math\linear\glm_mat2_print`
- `math\linear\glm_mat2_rmc` — Helper for R (row vector) * M (matrix) * C (column vector)
- `math\linear\glm_mat2_scale` — Multiply mat2 (m) by scalar constant (s).
- `math\linear\glm_mat2_swap_col` — Swap two columns in mat2 (mat) and store in same matrix.
- `math\linear\glm_mat2_swap_row` — Swap two rows in mat2 (mat) and store in same matrix.
- `math\linear\glm_mat2_trace` — Returns trace of matrix.
- `math\linear\glm_mat2_transpose` — Transpose mat2 (m) and store result in the same matrix.
- `math\linear\glm_mat2_transpose_to` — Transpose mat2 (mat) and store in mat2 (dest).
- `math\linear\glm_mat2_zero` — Zero out the mat2 (m).
- `math\linear\glmc_mat2_copy`
- `math\linear\glmc_mat2_det`
- `math\linear\glmc_mat2_identity`
- `math\linear\glmc_mat2_identity_array`
- `math\linear\glmc_mat2_inv`
- `math\linear\glmc_mat2_make`
- `math\linear\glmc_mat2_mul`
- `math\linear\glmc_mat2_mulv`
- `math\linear\glmc_mat2_rmc`
- `math\linear\glmc_mat2_scale`
- `math\linear\glmc_mat2_swap_col`
- `math\linear\glmc_mat2_swap_row`
- `math\linear\glmc_mat2_trace`
- `math\linear\glmc_mat2_transpose`
- `math\linear\glmc_mat2_transpose_to`
- `math\linear\glmc_mat2_zero`
- `math\linear\glms_mat2_`
- `math\linear\glms_mat2_det`
- `math\linear\glms_mat2_identity`
- `math\linear\glms_mat2_identity_array`
- `math\linear\glms_mat2_inv`
- `math\linear\glms_mat2_make`
- `math\linear\glms_mat2_mul`
- `math\linear\glms_mat2_mulv`
- `math\linear\glms_mat2_rmc`
- `math\linear\glms_mat2_scale`
- `math\linear\glms_mat2_swap_col`
- `math\linear\glms_mat2_swap_row`
- `math\linear\glms_mat2_trace`
- `math\linear\glms_mat2_transpose`
- `math\linear\glms_mat2_zero`


<a id="family-rectangular"></a>
### Rectangular matrices

- `math\linear\glm_mat2x3_copy` — Copy mat2x3 (src) to mat2x3 (dest).
- `math\linear\glm_mat2x3_make` — Create mat2x3 (dest) from pointer (src).
- `math\linear\glm_mat2x3_mul` — Multiply mat2x3 (m1) by mat3x2 (m2) and store in mat3 (dest).
- `math\linear\glm_mat2x3_mulv` — Multiply mat2x3 (m) by vec2 (v) and store in vec3 (dest).
- `math\linear\glm_mat2x3_scale` — Multiply mat2x3 (m) by scalar constant (s).
- `math\linear\glm_mat2x3_transpose` — Transpose mat2x3 (src) and store in mat3x2 (dest).
- `math\linear\glm_mat2x3_zero` — Zero out the mat2x3 (m).
- `math\linear\glm_mat2x4_copy` — Copy mat2x4 (src) to mat2x4 (dest).
- `math\linear\glm_mat2x4_make` — Create mat2x4 (dest) from pointer (src).
- `math\linear\glm_mat2x4_mul` — Multiply mat2x4 (m1) by mat4x2 (m2) and store in mat4 (dest).
- `math\linear\glm_mat2x4_mulv` — Multiply mat2x4 (m) by vec2 (v) and store in vec4 (dest).
- `math\linear\glm_mat2x4_scale` — Multiply mat2x4 (m) by scalar constant (s).
- `math\linear\glm_mat2x4_transpose` — Transpose mat2x4 (src) and store in mat4x2 (dest).
- `math\linear\glm_mat2x4_zero` — Zero out the mat2x4 (m).
- `math\linear\glm_mat3x2_copy` — Copy mat3x2 (src) to mat3x2 (dest).
- `math\linear\glm_mat3x2_make` — Create mat3x2 (dest) from pointer (src).
- `math\linear\glm_mat3x2_mul` — Multiply mat3x2 (m1) by mat2x3 (m2) and store in mat2 (dest).
- `math\linear\glm_mat3x2_mulv` — Multiply mat3x2 (m) by vec3 (v) and store in vec2 (dest).
- `math\linear\glm_mat3x2_scale` — Multiply mat3x2 (m) by scalar constant (s).
- `math\linear\glm_mat3x2_transpose` — Transpose mat3x2 (src) and store in mat2x3 (dest).
- `math\linear\glm_mat3x2_zero` — Zero out the mat3x2 (m).
- `math\linear\glm_mat3x4_copy` — Copy mat3x4 (src) to mat3x4 (dest).
- `math\linear\glm_mat3x4_make` — Create mat3x4 (dest) from pointer (src).
- `math\linear\glm_mat3x4_mul` — Multiply mat3x4 (m1) by mat4x3 (m2) and store in mat4 (dest).
- `math\linear\glm_mat3x4_mulv` — Multiply mat3x4 (m) by vec3 (v) and store in vec4 (dest).
- `math\linear\glm_mat3x4_scale` — Multiply mat3x4 (m) by scalar constant (s).
- `math\linear\glm_mat3x4_transpose` — Transpose mat3x4 (src) and store in mat4x3 (dest).
- `math\linear\glm_mat3x4_zero` — Zero out the mat3x4 (m).
- `math\linear\glm_mat4x2_copy` — Copy mat4x2 (src) to mat4x2 (dest).
- `math\linear\glm_mat4x2_make` — Create mat4x2 (dest) from pointer (src).
- `math\linear\glm_mat4x2_mul` — Multiply mat4x2 (m1) by mat2x4 (m2) and store in mat2 (dest).
- `math\linear\glm_mat4x2_mulv` — Multiply mat4x2 (m) by vec4 (v) and store in vec2 (dest).
- `math\linear\glm_mat4x2_scale` — Multiply mat4x2 (m) by scalar constant (s).
- `math\linear\glm_mat4x2_transpose` — Transpose mat4x2 (src) and store in mat2x4 (dest).
- `math\linear\glm_mat4x2_zero` — Zero out the mat4x2 (m).
- `math\linear\glm_mat4x3_copy` — Copy mat4x3 (src) to mat4x3 (dest).
- `math\linear\glm_mat4x3_make` — Create mat4x3 (dest) from pointer (src).
- `math\linear\glm_mat4x3_mul` — Multiply mat4x3 (m1) by mat3x4 (m2) and store in mat3 (dest).
- `math\linear\glm_mat4x3_mulv` — Multiply mat4x3 (m) by vec4 (v) and store in vec3 (dest).
- `math\linear\glm_mat4x3_scale` — Multiply mat4x3 (m) by scalar constant (s).
- `math\linear\glm_mat4x3_transpose` — Transpose mat4x3 (src) and store in mat3x4 (dest).
- `math\linear\glm_mat4x3_zero` — Zero out the mat4x3 (m).
- `math\linear\glmc_mat2x3_copy`
- `math\linear\glmc_mat2x3_make`
- `math\linear\glmc_mat2x3_mul`
- `math\linear\glmc_mat2x3_mulv`
- `math\linear\glmc_mat2x3_scale`
- `math\linear\glmc_mat2x3_transpose`
- `math\linear\glmc_mat2x3_zero`
- `math\linear\glmc_mat2x4_copy`
- `math\linear\glmc_mat2x4_make`
- `math\linear\glmc_mat2x4_mul`
- `math\linear\glmc_mat2x4_mulv`
- `math\linear\glmc_mat2x4_scale`
- `math\linear\glmc_mat2x4_transpose`
- `math\linear\glmc_mat2x4_zero`
- `math\linear\glmc_mat3x2_copy`
- `math\linear\glmc_mat3x2_make`
- `math\linear\glmc_mat3x2_mul`
- `math\linear\glmc_mat3x2_mulv`
- `math\linear\glmc_mat3x2_scale`
- `math\linear\glmc_mat3x2_transpose`
- `math\linear\glmc_mat3x2_zero`
- `math\linear\glmc_mat3x4_copy`
- `math\linear\glmc_mat3x4_make`
- `math\linear\glmc_mat3x4_mul`
- `math\linear\glmc_mat3x4_mulv`
- `math\linear\glmc_mat3x4_scale`
- `math\linear\glmc_mat3x4_transpose`
- `math\linear\glmc_mat3x4_zero`
- `math\linear\glmc_mat4x2_copy`
- `math\linear\glmc_mat4x2_make`
- `math\linear\glmc_mat4x2_mul`
- `math\linear\glmc_mat4x2_mulv`
- `math\linear\glmc_mat4x2_scale`
- `math\linear\glmc_mat4x2_transpose`
- `math\linear\glmc_mat4x2_zero`
- `math\linear\glmc_mat4x3_copy`
- `math\linear\glmc_mat4x3_make`
- `math\linear\glmc_mat4x3_mul`
- `math\linear\glmc_mat4x3_mulv`
- `math\linear\glmc_mat4x3_scale`
- `math\linear\glmc_mat4x3_transpose`
- `math\linear\glmc_mat4x3_zero`
- `math\linear\glms_mat2x3_`
- `math\linear\glms_mat2x3_make`
- `math\linear\glms_mat2x3_mul`
- `math\linear\glms_mat2x3_mulv`
- `math\linear\glms_mat2x3_scale`
- `math\linear\glms_mat2x3_transpose`
- `math\linear\glms_mat2x3_zero`
- `math\linear\glms_mat2x4_`
- `math\linear\glms_mat2x4_make`
- `math\linear\glms_mat2x4_mul`
- `math\linear\glms_mat2x4_mulv`
- `math\linear\glms_mat2x4_scale`
- `math\linear\glms_mat2x4_transpose`
- `math\linear\glms_mat2x4_zero`
- `math\linear\glms_mat3x2_`
- `math\linear\glms_mat3x2_make`
- `math\linear\glms_mat3x2_mul`
- `math\linear\glms_mat3x2_mulv`
- `math\linear\glms_mat3x2_scale`
- `math\linear\glms_mat3x2_transpose`
- `math\linear\glms_mat3x2_zero`
- `math\linear\glms_mat3x4_`
- `math\linear\glms_mat3x4_make`
- `math\linear\glms_mat3x4_mul`
- `math\linear\glms_mat3x4_mulv`
- `math\linear\glms_mat3x4_scale`
- `math\linear\glms_mat3x4_transpose`
- `math\linear\glms_mat3x4_zero`


<a id="family-matrix3"></a>
### 3 × 3 matrices

- `math\linear\glm_mat3_applesimd` — converts mat3 to Apple's simd type simd_float3x3
- `math\linear\glm_mat3_copy` — copy all members of [mat] to [dest]
- `math\linear\glm_mat3_det`
- `math\linear\glm_mat3_identity`
- `math\linear\glm_mat3_identity_array` — make given matrix array's each element identity matrix
- `math\linear\glm_mat3_inv` — inverse mat3 and store in dest
- `math\linear\glm_mat3_make` — Create mat3 matrix from pointer
- `math\linear\glm_mat3_mul` — multiply m1 and m2 to dest
- `math\linear\glm_mat3_mulv` — multiply mat3 with vec3 (column vector) and store in dest vector
- `math\linear\glm_mat3_print`
- `math\linear\glm_mat3_rmc` — helper for R (row vector) * M (matrix) * C (column vector)
- `math\linear\glm_mat3_scale` — scale (multiply with scalar) matrix
- `math\linear\glm_mat3_swap_col` — swap two matrix columns
- `math\linear\glm_mat3_swap_row` — swap two matrix rows
- `math\linear\glm_mat3_textrans` — Create mat3 matrix from texture transform parameters
- `math\linear\glm_mat3_trace`
- `math\linear\glm_mat3_transpose` — transpose mat3 and store result in same matrix
- `math\linear\glm_mat3_transpose_to` — transpose mat3 and store in dest
- `math\linear\glm_mat3_zero` — make given matrix zero.
- `math\linear\glmc_mat3_copy`
- `math\linear\glmc_mat3_det`
- `math\linear\glmc_mat3_identity`
- `math\linear\glmc_mat3_identity_array`
- `math\linear\glmc_mat3_inv`
- `math\linear\glmc_mat3_make`
- `math\linear\glmc_mat3_mul`
- `math\linear\glmc_mat3_mulv`
- `math\linear\glmc_mat3_print`
- `math\linear\glmc_mat3_rmc`
- `math\linear\glmc_mat3_scale`
- `math\linear\glmc_mat3_swap_col`
- `math\linear\glmc_mat3_swap_row`
- `math\linear\glmc_mat3_textrans`
- `math\linear\glmc_mat3_trace`
- `math\linear\glmc_mat3_transpose`
- `math\linear\glmc_mat3_transpose_to`
- `math\linear\glmc_mat3_zero`
- `math\linear\glms_mat3_`
- `math\linear\glms_mat3_copy`
- `math\linear\glms_mat3_det`
- `math\linear\glms_mat3_identity`
- `math\linear\glms_mat3_identity_array`
- `math\linear\glms_mat3_inv`
- `math\linear\glms_mat3_make`
- `math\linear\glms_mat3_mul`
- `math\linear\glms_mat3_mulv`
- `math\linear\glms_mat3_print`
- `math\linear\glms_mat3_rmc`
- `math\linear\glms_mat3_scale`
- `math\linear\glms_mat3_swap_col`
- `math\linear\glms_mat3_swap_row`
- `math\linear\glms_mat3_textrans`
- `math\linear\glms_mat3_trace`
- `math\linear\glms_mat3_transpose`
- `math\linear\glms_mat3_zero`


<a id="family-matrix4"></a>
### 4 × 4 matrices

- `math\linear\glm_mat4_applesimd` — converts mat4 to Apple's simd type simd_float4x4
- `math\linear\glm_mat4_copy` — copy all members of [mat] to [dest]
- `math\linear\glm_mat4_det`
- `math\linear\glm_mat4_identity`
- `math\linear\glm_mat4_identity_array` — make given matrix array's each element identity matrix
- `math\linear\glm_mat4_ins3` — copy mat3 to mat4's upper-left
- `math\linear\glm_mat4_inv` — inverse mat4 and store in dest
- `math\linear\glm_mat4_inv_fast` — inverse mat4 and store in dest
- `math\linear\glm_mat4_make` — Create mat4 matrix from pointer
- `math\linear\glm_mat4_mul` — multiply m1 and m2 to dest
- `math\linear\glm_mat4_mulN` — mupliply N mat4 matrices and store result in dest
- `math\linear\glm_mat4_mulv` — multiply mat4 with vec4 (column vector) and store in dest vector
- `math\linear\glm_mat4_mulv3` — multiply vector with mat4
- `math\linear\glm_mat4_pick3` — copy upper-left of mat4 to mat3
- `math\linear\glm_mat4_pick3t` — copy upper-left of mat4 to mat3 (transposed)
- `math\linear\glm_mat4_print`
- `math\linear\glm_mat4_rmc` — helper for R (row vector) * M (matrix) * C (column vector)
- `math\linear\glm_mat4_scale` — scale (multiply with scalar) matrix
- `math\linear\glm_mat4_scale_p` — scale (multiply with scalar) matrix without simd optimization
- `math\linear\glm_mat4_swap_col` — swap two matrix columns
- `math\linear\glm_mat4_swap_row` — swap two matrix rows
- `math\linear\glm_mat4_textrans` — Create mat4 matrix from texture transform parameters
- `math\linear\glm_mat4_trace`
- `math\linear\glm_mat4_trace3` — trace of matrix (rotation part)
- `math\linear\glm_mat4_transpose` — transpose mat4 and store result in same matrix
- `math\linear\glm_mat4_transpose_to` — transpose mat4 and store in dest
- `math\linear\glm_mat4_ucopy` — copy all members of [mat] to [dest]
- `math\linear\glm_mat4_zero` — make given matrix zero.
- `math\linear\glm_pickmatrix` — define a picking region
- `math\linear\glmc_mat4_copy`
- `math\linear\glmc_mat4_det`
- `math\linear\glmc_mat4_identity`
- `math\linear\glmc_mat4_identity_array`
- `math\linear\glmc_mat4_ins3`
- `math\linear\glmc_mat4_inv`
- `math\linear\glmc_mat4_inv_fast`
- `math\linear\glmc_mat4_inv_precise`
- `math\linear\glmc_mat4_make`
- `math\linear\glmc_mat4_mul`
- `math\linear\glmc_mat4_mulN`
- `math\linear\glmc_mat4_mulv`
- `math\linear\glmc_mat4_mulv3`
- `math\linear\glmc_mat4_pick3`
- `math\linear\glmc_mat4_pick3t`
- `math\linear\glmc_mat4_print`
- `math\linear\glmc_mat4_rmc`
- `math\linear\glmc_mat4_scale`
- `math\linear\glmc_mat4_scale_p`
- `math\linear\glmc_mat4_swap_col`
- `math\linear\glmc_mat4_swap_row`
- `math\linear\glmc_mat4_textrans`
- `math\linear\glmc_mat4_trace`
- `math\linear\glmc_mat4_trace3`
- `math\linear\glmc_mat4_transpose`
- `math\linear\glmc_mat4_transpose_to`
- `math\linear\glmc_mat4_ucopy`
- `math\linear\glmc_mat4_zero`
- `math\linear\glmc_pickmatrix`
- `math\linear\glms_mat4_`
- `math\linear\glms_mat4_copy`
- `math\linear\glms_mat4_det`
- `math\linear\glms_mat4_identity`
- `math\linear\glms_mat4_identity_array`
- `math\linear\glms_mat4_ins3`
- `math\linear\glms_mat4_inv`
- `math\linear\glms_mat4_inv_fast`
- `math\linear\glms_mat4_make`
- `math\linear\glms_mat4_mul`
- `math\linear\glms_mat4_mulN`
- `math\linear\glms_mat4_mulv`
- `math\linear\glms_mat4_mulv3`
- `math\linear\glms_mat4_pick3`
- `math\linear\glms_mat4_pick3t`
- `math\linear\glms_mat4_print`
- `math\linear\glms_mat4_rmc`
- `math\linear\glms_mat4_scale`
- `math\linear\glms_mat4_scale_p`
- `math\linear\glms_mat4_swap_col`
- `math\linear\glms_mat4_swap_row`
- `math\linear\glms_mat4_textrans`
- `math\linear\glms_mat4_trace`
- `math\linear\glms_mat4_trace3`
- `math\linear\glms_mat4_transpose`
- `math\linear\glms_mat4_ucopy`
- `math\linear\glms_mat4_zero`


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
