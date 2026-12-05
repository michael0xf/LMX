# Matrices and linear systems — 1

Matrices and linear systems — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8117) | Vectors, matrices, quaternions and graphics transforms. |

<a id="purpose-matrices"></a>
## Matrices and linear systems

Matrix construction and transformations, matrix arithmetic and linear-system solving.


<a id="family-matrix2"></a>
### 2 × 2 matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |
| `mats`, `count` | An array of matrices and its matrix count for bulk initialization or chained multiplication. |
| `col1`, `col2`, `row1`, `row2` | Zero-based indices of the columns or rows to swap. |
| `r`, `c` | For `rmc`, input row and column vectors: the result is the scalar `r × m × c`. |

- [`math\linear\mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L18677) — Copy mat2 (mat) to mat2 (dest).
- [`math\linear\mat2_det`](../../docs/core_catalog/bindings/math.lm2#L17683)
- [`math\linear\mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L17688) — Copy a mat2 identity to mat2 (m), or makes mat2 (m) an identity.
- [`math\linear\mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13811) — Given an array of mat2’s (mats) make each matrix an identity matrix.
- [`math\linear\mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L18682) — Inverse mat2 (mat) and store in mat2 (dest).
- [`math\linear\mat2_make`](../../docs/core_catalog/bindings/math.lm2#L13667) — Create mat2 (dest) from pointer (src).
- [`math\linear\mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L17901) — Multiply mat2 (m1) by mat2 (m2) and store in mat2 (dest).
- [`math\linear\mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18396) — Multiply mat2 (m) by vec2 (v) and store in vec2 (dest).
- [`math\linear\mat2_print`](../../docs/core_catalog/bindings/math.lm2#L12967)
- [`math\linear\mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19545) — Helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L10254) — Multiply mat2 (m) by scalar constant (s).
- [`math\linear\mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11732) — Swap two columns in mat2 (mat) and store in same matrix.
- [`math\linear\mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11784) — Swap two rows in mat2 (mat) and store in same matrix.
- [`math\linear\mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L17693) — Returns trace of matrix.
- [`math\linear\mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17698) — Transpose mat2 (m) and store result in the same matrix.
- [`math\linear\mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L18687) — Transpose mat2 (mat) and store in mat2 (dest).
- [`math\linear\mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L17703) — Zero out the mat2 (m).
- [`math\linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L18607)
- [`math\linear\glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L17493)
- [`math\linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L17498)
- [`math\linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13801)
- [`math\linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L18612)
- [`math\linear\glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L13602)
- [`math\linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L17846)
- [`math\linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18316)
- [`math\linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19515)
- [`math\linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L10134)
- [`math\linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11702)
- [`math\linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11754)
- [`math\linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L17503)
- [`math\linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17508)
- [`math\linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L18617)
- [`math\linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L17513)
- [`math\linear\glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L16889)
- [`math\linear\glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L17593)
- [`math\linear\glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L13872)
- [`math\linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13806)
- [`math\linear\glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L17598)
- [`math\linear\glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L21106)
- [`math\linear\glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L17784)
- [`math\linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18174)
- [`math\linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19530)
- [`math\linear\glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L10194)
- [`math\linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11717)
- [`math\linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11769)
- [`math\linear\glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L17603)
- [`math\linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17608)
- [`math\linear\glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L13877)


<a id="family-rectangular"></a>
### Rectangular matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |

- [`math\linear\mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L19753) — Copy mat2x3 (src) to mat2x3 (dest).
- [`math\linear\mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L13672) — Create mat2x3 (dest) from pointer (src).
- [`math\linear\mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17906) — Multiply mat2x3 (m1) by mat3x2 (m2) and store in mat3 (dest).
- [`math\linear\mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18401) — Multiply mat2x3 (m) by vec2 (v) and store in vec3 (dest).
- [`math\linear\mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10259) — Multiply mat2x3 (m) by scalar constant (s).
- [`math\linear\mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19758) — Transpose mat2x3 (src) and store in mat3x2 (dest).
- [`math\linear\mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L17708) — Zero out the mat2x3 (m).
- [`math\linear\mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L19763) — Copy mat2x4 (src) to mat2x4 (dest).
- [`math\linear\mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L13677) — Create mat2x4 (dest) from pointer (src).
- [`math\linear\mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17911) — Multiply mat2x4 (m1) by mat4x2 (m2) and store in mat4 (dest).
- [`math\linear\mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18406) — Multiply mat2x4 (m) by vec2 (v) and store in vec4 (dest).
- [`math\linear\mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10264) — Multiply mat2x4 (m) by scalar constant (s).
- [`math\linear\mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19768) — Transpose mat2x4 (src) and store in mat4x2 (dest).
- [`math\linear\mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L17713) — Zero out the mat2x4 (m).
- [`math\linear\mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L19773) — Copy mat3x2 (src) to mat3x2 (dest).
- [`math\linear\mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L13687) — Create mat3x2 (dest) from pointer (src).
- [`math\linear\mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17921) — Multiply mat3x2 (m1) by mat2x3 (m2) and store in mat2 (dest).
- [`math\linear\mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18416) — Multiply mat3x2 (m) by vec3 (v) and store in vec2 (dest).
- [`math\linear\mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10274) — Multiply mat3x2 (m) by scalar constant (s).
- [`math\linear\mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19778) — Transpose mat3x2 (src) and store in mat2x3 (dest).
- [`math\linear\mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L17733) — Zero out the mat3x2 (m).
- [`math\linear\mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L19783) — Copy mat3x4 (src) to mat3x4 (dest).
- [`math\linear\mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L13692) — Create mat3x4 (dest) from pointer (src).
- [`math\linear\mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17926) — Multiply mat3x4 (m1) by mat4x3 (m2) and store in mat4 (dest).
- [`math\linear\mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18421) — Multiply mat3x4 (m) by vec3 (v) and store in vec4 (dest).
- [`math\linear\mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10279) — Multiply mat3x4 (m) by scalar constant (s).
- [`math\linear\mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19788) — Transpose mat3x4 (src) and store in mat4x3 (dest).
- [`math\linear\mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L17738) — Zero out the mat3x4 (m).
- [`math\linear\mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L19793) — Copy mat4x2 (src) to mat4x2 (dest).
- [`math\linear\mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L13702) — Create mat4x2 (dest) from pointer (src).
- [`math\linear\mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17936) — Multiply mat4x2 (m1) by mat2x4 (m2) and store in mat2 (dest).
- [`math\linear\mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18431) — Multiply mat4x2 (m) by vec4 (v) and store in vec2 (dest).
- [`math\linear\mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10294) — Multiply mat4x2 (m) by scalar constant (s).
- [`math\linear\mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L18012) — Transpose mat4x2 (src) and store in mat2x4 (dest).
- [`math\linear\mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L17763) — Zero out the mat4x2 (m).
- [`math\linear\mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L19798) — Copy mat4x3 (src) to mat4x3 (dest).
- [`math\linear\mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L13707) — Create mat4x3 (dest) from pointer (src).
- [`math\linear\mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17941) — Multiply mat4x3 (m1) by mat3x4 (m2) and store in mat3 (dest).
- [`math\linear\mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18436) — Multiply mat4x3 (m) by vec4 (v) and store in vec3 (dest).
- [`math\linear\mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10299) — Multiply mat4x3 (m) by scalar constant (s).
- [`math\linear\mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19803) — Transpose mat4x3 (src) and store in mat3x4 (dest).
- [`math\linear\mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L17768) — Zero out the mat4x3 (m).
- [`math\linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L19693)
- [`math\linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L13607)
- [`math\linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17851)
- [`math\linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18321)
- [`math\linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10139)
- [`math\linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19698)
- [`math\linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L17518)
- [`math\linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L19703)
- [`math\linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L13612)
- [`math\linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17856)
- [`math\linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18326)
- [`math\linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10144)
- [`math\linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19708)
- [`math\linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L17523)
- [`math\linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L19713)
- [`math\linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L13622)
- [`math\linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17866)
- [`math\linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18336)
- [`math\linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10154)
- [`math\linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19718)
- [`math\linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L17538)
- [`math\linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L19723)
- [`math\linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L13627)
- [`math\linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17871)
- [`math\linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18341)
- [`math\linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10159)
- [`math\linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L19728)
- [`math\linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L17543)
- [`math\linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L19733)
- [`math\linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L13637)
- [`math\linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17881)
- [`math\linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18351)
- [`math\linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10174)
- [`math\linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19738)
- [`math\linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L17563)
- [`math\linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L19743)
- [`math\linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L13642)
- [`math\linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17886)
- [`math\linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18356)
- [`math\linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10179)
- [`math\linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19748)
- [`math\linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L17568)
- [`math\linear\glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L16894)
- [`math\linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L21111)
- [`math\linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L17789)
- [`math\linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18179)
- [`math\linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L10199)
- [`math\linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17613)
- [`math\linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L13882)
- [`math\linear\glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L16899)
- [`math\linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L21116)
- [`math\linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17794)
- [`math\linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18184)
- [`math\linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10204)
- [`math\linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17618)
- [`math\linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L13887)
- [`math\linear\glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L16909)
- [`math\linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L21126)
- [`math\linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L17804)
- [`math\linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L18194)
- [`math\linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L10214)
- [`math\linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L17638)
- [`math\linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L13902)
- [`math\linear\glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L16914)
- [`math\linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L21131)
- [`math\linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L17809)
- [`math\linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18199)
- [`math\linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L10219)
- [`math\linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17643)
- [`math\linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L13907)


<a id="family-matrix3"></a>
### 3 × 3 matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |
| `count` | An array of matrices and its matrix count for bulk initialization or chained multiplication. |
| `col1`, `col2`, `row1`, `row2` | Zero-based indices of the columns or rows to swap. |
| `r`, `c` | For `rmc`, input row and column vectors: the result is the scalar `r × m × c`. |

- [`math\linear\mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L17718) — converts mat3 to Apple's simd type simd_float3x3
- [`math\linear\mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L18692) — copy all members of [mat] to [dest]
- [`math\linear\mat3_det`](../../docs/core_catalog/bindings/math.lm2#L18571)
- [`math\linear\mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L18576)
- [`math\linear\mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13785) — make given matrix array's each element identity matrix
- [`math\linear\mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L18697) — inverse mat3 and store in dest
- [`math\linear\mat3_make`](../../docs/core_catalog/bindings/math.lm2#L13682) — Create mat3 matrix from pointer
- [`math\linear\mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L17916) — multiply m1 and m2 to dest
- [`math\linear\mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18411) — multiply mat3 with vec3 (column vector) and store in dest vector
- [`math\linear\mat3_print`](../../docs/core_catalog/bindings/math.lm2#L12972)
- [`math\linear\mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L19550) — helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L10269) — scale (multiply with scalar) matrix
- [`math\linear\mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11737) — swap two matrix columns
- [`math\linear\mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11789) — swap two matrix rows
- [`math\linear\mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L8909) — Create mat3 matrix from texture transform parameters
- [`math\linear\mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L17723)
- [`math\linear\mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17728) — transpose mat3 and store result in same matrix
- [`math\linear\mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L17997) — transpose mat3 and store in dest
- [`math\linear\mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L18581) — make given matrix zero.
- [`math\linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L18622)
- [`math\linear\glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L18486)
- [`math\linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L18491)
- [`math\linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13765)
- [`math\linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L18627)
- [`math\linear\glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L13617)
- [`math\linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L17861)
- [`math\linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18331)
- [`math\linear\glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L12947)
- [`math\linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L19520)
- [`math\linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L10149)
- [`math\linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11707)
- [`math\linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11759)
- [`math\linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L8899)
- [`math\linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L17528)
- [`math\linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17533)
- [`math\linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L17977)
- [`math\linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L18496)
- [`math\linear\glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L16904)
- [`math\linear\glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L18516)
- [`math\linear\glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L18521)
- [`math\linear\glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L13892)
- [`math\linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13775)
- [`math\linear\glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L18526)
- [`math\linear\glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L21121)
- [`math\linear\glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L17799)
- [`math\linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L18189)
- [`math\linear\glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L12957)
- [`math\linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L19535)
- [`math\linear\glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L10209)
- [`math\linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11722)
- [`math\linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11774)
- [`math\linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L8489)
- [`math\linear\glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L17628)
- [`math\linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L17633)
- [`math\linear\glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L13897)


<a id="family-matrix4"></a>
### 4 × 4 matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s`, `last` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |
| `matrices`, `count`, `len` | An array of matrices and its matrix count for bulk initialization or chained multiplication. |
| `col1`, `col2`, `row1`, `row2` | Zero-based indices of the columns or rows to swap. |
| `r`, `c` | For `rmc`, input row and column vectors: the result is the scalar `r × m × c`. |

- [`math\linear\mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L17743) — converts mat4 to Apple's simd type simd_float4x4
- [`math\linear\mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L18702) — copy all members of [mat] to [dest]
- [`math\linear\mat4_det`](../../docs/core_catalog/bindings/math.lm2#L18586)
- [`math\linear\mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L18591)
- [`math\linear\mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13790) — make given matrix array's each element identity matrix
- [`math\linear\mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L18707) — copy mat3 to mat4's upper-left
- [`math\linear\mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L18712) — inverse mat4 and store in dest
- [`math\linear\mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L18717) — inverse mat4 and store in dest
- [`math\linear\mat4_make`](../../docs/core_catalog/bindings/math.lm2#L13697) — Create mat4 matrix from pointer
- [`math\linear\mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L17931) — multiply m1 and m2 to dest
- [`math\linear\mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L9994) — mupliply N mat4 matrices and store result in dest
- [`math\linear\mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18426) — multiply mat4 with vec4 (column vector) and store in dest vector
- [`math\linear\mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L12659) — multiply vector with mat4
- [`math\linear\mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18722) — copy upper-left of mat4 to mat3
- [`math\linear\mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18727) — copy upper-left of mat4 to mat3 (transposed)
- [`math\linear\mat4_print`](../../docs/core_catalog/bindings/math.lm2#L12977)
- [`math\linear\mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L19555) — helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L10284) — scale (multiply with scalar) matrix
- [`math\linear\mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L10289) — scale (multiply with scalar) matrix without simd optimization
- [`math\linear\mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11742) — swap two matrix columns
- [`math\linear\mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11794) — swap two matrix rows
- [`math\linear\mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L8914) — Create mat4 matrix from texture transform parameters
- [`math\linear\mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L17748)
- [`math\linear\mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L17753) — trace of matrix (rotation part)
- [`math\linear\mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17758) — transpose mat4 and store result in same matrix
- [`math\linear\mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L18007) — transpose mat4 and store in dest
- [`math\linear\mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L18732) — copy all members of [mat] to [dest]
- [`math\linear\mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L18596) — make given matrix zero.
- [`math\linear\pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L16984) — define a picking region
- [`math\linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L18632)
- [`math\linear\glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L18501)
- [`math\linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L18506)
- [`math\linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13770)
- [`math\linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L18637)
- [`math\linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L18642)
- [`math\linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L18647)
- [`math\linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L18652)
- [`math\linear\glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L13632)
- [`math\linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L17876)
- [`math\linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L9989)
- [`math\linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18346)
- [`math\linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L12654)
- [`math\linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18657)
- [`math\linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18662)
- [`math\linear\glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L12952)
- [`math\linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L19525)
- [`math\linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L10164)
- [`math\linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L10169)
- [`math\linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11712)
- [`math\linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11764)
- [`math\linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L8904)
- [`math\linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L17548)
- [`math\linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L17553)
- [`math\linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17558)
- [`math\linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L17987)
- [`math\linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L18667)
- [`math\linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L18511)
- [`math\linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L16979)
- [`math\linear\glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L16919)
- [`math\linear\glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L18531)
- [`math\linear\glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L18536)
- [`math\linear\glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L13912)
- [`math\linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L13780)
- [`math\linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L18672)
- [`math\linear\glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L18541)
- [`math\linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L18546)
- [`math\linear\glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L21136)
- [`math\linear\glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L17814)
- [`math\linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L9976)
- [`math\linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18204)
- [`math\linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L12872)
- [`math\linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L18551)
- [`math\linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L18556)
- [`math\linear\glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L12962)
- [`math\linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L19540)
- [`math\linear\glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L10224)
- [`math\linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L10229)
- [`math\linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L11727)
- [`math\linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L11779)
- [`math\linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L8494)
- [`math\linear\glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L17653)
- [`math\linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L17658)
- [`math\linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L17663)
- [`math\linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L18561)
- [`math\linear\glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L13917)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
