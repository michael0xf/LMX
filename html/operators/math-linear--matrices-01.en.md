# Matrices and linear systems — 1

Matrices and linear systems — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L9029) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math\linear\mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L49524) — Copy mat2 (mat) to mat2 (dest).
- [`math\linear\mat2_det`](../../docs/core_catalog/bindings/math.lm2#L49525)
- [`math\linear\mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L49526) — Copy a mat2 identity to mat2 (m), or makes mat2 (m) an identity.
- [`math\linear\mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49527) — Given an array of mat2’s (mats) make each matrix an identity matrix.
- [`math\linear\mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L49528) — Inverse mat2 (mat) and store in mat2 (dest).
- [`math\linear\mat2_make`](../../docs/core_catalog/bindings/math.lm2#L49529) — Create mat2 (dest) from pointer (src).
- [`math\linear\mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L49530) — Multiply mat2 (m1) by mat2 (m2) and store in mat2 (dest).
- [`math\linear\mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L49531) — Multiply mat2 (m) by vec2 (v) and store in vec2 (dest).
- [`math\linear\mat2_print`](../../docs/core_catalog/bindings/math.lm2#L49532)
- [`math\linear\mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L49533) — Helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L49534) — Multiply mat2 (m) by scalar constant (s).
- [`math\linear\mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L49535) — Swap two columns in mat2 (mat) and store in same matrix.
- [`math\linear\mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L49536) — Swap two rows in mat2 (mat) and store in same matrix.
- [`math\linear\mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L49537) — Returns trace of matrix.
- [`math\linear\mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L49538) — Transpose mat2 (m) and store result in the same matrix.
- [`math\linear\mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L49539) — Transpose mat2 (mat) and store in mat2 (dest).
- [`math\linear\mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L49540) — Zero out the mat2 (m).
- [`math\linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L48108)
- [`math\linear\glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L48109)
- [`math\linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L48110)
- [`math\linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48111)
- [`math\linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L48112)
- [`math\linear\glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L48113)
- [`math\linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L48114)
- [`math\linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48115)
- [`math\linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L48116)
- [`math\linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L48117)
- [`math\linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48118)
- [`math\linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48119)
- [`math\linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L48120)
- [`math\linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48121)
- [`math\linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L48122)
- [`math\linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L48123)
- [`math\linear\glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L48841)
- [`math\linear\glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L48842)
- [`math\linear\glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L48843)
- [`math\linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48844)
- [`math\linear\glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L48845)
- [`math\linear\glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L48846)
- [`math\linear\glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L48847)
- [`math\linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48848)
- [`math\linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L48849)
- [`math\linear\glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L48850)
- [`math\linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48851)
- [`math\linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48852)
- [`math\linear\glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L48853)
- [`math\linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48854)
- [`math\linear\glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L48855)


<a id="family-rectangular"></a>
### Rectangular matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |

- [`math\linear\mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L49541) — Copy mat2x3 (src) to mat2x3 (dest).
- [`math\linear\mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L49542) — Create mat2x3 (dest) from pointer (src).
- [`math\linear\mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L49543) — Multiply mat2x3 (m1) by mat3x2 (m2) and store in mat3 (dest).
- [`math\linear\mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L49544) — Multiply mat2x3 (m) by vec2 (v) and store in vec3 (dest).
- [`math\linear\mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L49545) — Multiply mat2x3 (m) by scalar constant (s).
- [`math\linear\mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L49546) — Transpose mat2x3 (src) and store in mat3x2 (dest).
- [`math\linear\mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L49547) — Zero out the mat2x3 (m).
- [`math\linear\mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L49548) — Copy mat2x4 (src) to mat2x4 (dest).
- [`math\linear\mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L49549) — Create mat2x4 (dest) from pointer (src).
- [`math\linear\mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L49550) — Multiply mat2x4 (m1) by mat4x2 (m2) and store in mat4 (dest).
- [`math\linear\mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L49551) — Multiply mat2x4 (m) by vec2 (v) and store in vec4 (dest).
- [`math\linear\mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L49552) — Multiply mat2x4 (m) by scalar constant (s).
- [`math\linear\mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L49553) — Transpose mat2x4 (src) and store in mat4x2 (dest).
- [`math\linear\mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L49554) — Zero out the mat2x4 (m).
- [`math\linear\mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L49575) — Copy mat3x2 (src) to mat3x2 (dest).
- [`math\linear\mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L49576) — Create mat3x2 (dest) from pointer (src).
- [`math\linear\mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L49577) — Multiply mat3x2 (m1) by mat2x3 (m2) and store in mat2 (dest).
- [`math\linear\mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L49578) — Multiply mat3x2 (m) by vec3 (v) and store in vec2 (dest).
- [`math\linear\mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L49579) — Multiply mat3x2 (m) by scalar constant (s).
- [`math\linear\mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L49580) — Transpose mat3x2 (src) and store in mat2x3 (dest).
- [`math\linear\mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L49581) — Zero out the mat3x2 (m).
- [`math\linear\mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L49582) — Copy mat3x4 (src) to mat3x4 (dest).
- [`math\linear\mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L49583) — Create mat3x4 (dest) from pointer (src).
- [`math\linear\mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L49584) — Multiply mat3x4 (m1) by mat4x3 (m2) and store in mat4 (dest).
- [`math\linear\mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L49585) — Multiply mat3x4 (m) by vec3 (v) and store in vec4 (dest).
- [`math\linear\mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L49586) — Multiply mat3x4 (m) by scalar constant (s).
- [`math\linear\mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L49587) — Transpose mat3x4 (src) and store in mat4x3 (dest).
- [`math\linear\mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L49588) — Zero out the mat3x4 (m).
- [`math\linear\mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L49618) — Copy mat4x2 (src) to mat4x2 (dest).
- [`math\linear\mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L49619) — Create mat4x2 (dest) from pointer (src).
- [`math\linear\mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L49620) — Multiply mat4x2 (m1) by mat2x4 (m2) and store in mat2 (dest).
- [`math\linear\mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L49621) — Multiply mat4x2 (m) by vec4 (v) and store in vec2 (dest).
- [`math\linear\mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L49622) — Multiply mat4x2 (m) by scalar constant (s).
- [`math\linear\mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L49623) — Transpose mat4x2 (src) and store in mat2x4 (dest).
- [`math\linear\mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L49624) — Zero out the mat4x2 (m).
- [`math\linear\mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L49625) — Copy mat4x3 (src) to mat4x3 (dest).
- [`math\linear\mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L49626) — Create mat4x3 (dest) from pointer (src).
- [`math\linear\mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L49627) — Multiply mat4x3 (m1) by mat3x4 (m2) and store in mat3 (dest).
- [`math\linear\mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L49628) — Multiply mat4x3 (m) by vec4 (v) and store in vec3 (dest).
- [`math\linear\mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L49629) — Multiply mat4x3 (m) by scalar constant (s).
- [`math\linear\mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L49630) — Transpose mat4x3 (src) and store in mat3x4 (dest).
- [`math\linear\mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L49631) — Zero out the mat4x3 (m).
- [`math\linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L48124)
- [`math\linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L48125)
- [`math\linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L48126)
- [`math\linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48127)
- [`math\linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L48128)
- [`math\linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48129)
- [`math\linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L48130)
- [`math\linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L48131)
- [`math\linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L48132)
- [`math\linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L48133)
- [`math\linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48134)
- [`math\linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L48135)
- [`math\linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48136)
- [`math\linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L48137)
- [`math\linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L48157)
- [`math\linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L48158)
- [`math\linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L48159)
- [`math\linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48160)
- [`math\linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L48161)
- [`math\linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48162)
- [`math\linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L48163)
- [`math\linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L48164)
- [`math\linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L48165)
- [`math\linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L48166)
- [`math\linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48167)
- [`math\linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L48168)
- [`math\linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48169)
- [`math\linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L48170)
- [`math\linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L48200)
- [`math\linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L48201)
- [`math\linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L48202)
- [`math\linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48203)
- [`math\linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L48204)
- [`math\linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48205)
- [`math\linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L48206)
- [`math\linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L48207)
- [`math\linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L48208)
- [`math\linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L48209)
- [`math\linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48210)
- [`math\linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L48211)
- [`math\linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48212)
- [`math\linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L48213)
- [`math\linear\glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L48856)
- [`math\linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L48857)
- [`math\linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L48858)
- [`math\linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48859)
- [`math\linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L48860)
- [`math\linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48861)
- [`math\linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L48862)
- [`math\linear\glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L48863)
- [`math\linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L48864)
- [`math\linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L48865)
- [`math\linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48866)
- [`math\linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L48867)
- [`math\linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48868)
- [`math\linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L48869)
- [`math\linear\glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L48889)
- [`math\linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L48890)
- [`math\linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L48891)
- [`math\linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L48892)
- [`math\linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L48893)
- [`math\linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L48894)
- [`math\linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L48895)
- [`math\linear\glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L48896)
- [`math\linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L48897)
- [`math\linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L48898)
- [`math\linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48899)
- [`math\linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L48900)
- [`math\linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48901)
- [`math\linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L48902)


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

- [`math\linear\mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L49555) — converts mat3 to Apple's simd type simd_float3x3
- [`math\linear\mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L49556) — copy all members of [mat] to [dest]
- [`math\linear\mat3_det`](../../docs/core_catalog/bindings/math.lm2#L49557)
- [`math\linear\mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L49558)
- [`math\linear\mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49559) — make given matrix array's each element identity matrix
- [`math\linear\mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L49560) — inverse mat3 and store in dest
- [`math\linear\mat3_make`](../../docs/core_catalog/bindings/math.lm2#L49561) — Create mat3 matrix from pointer
- [`math\linear\mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L49562) — multiply m1 and m2 to dest
- [`math\linear\mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L49563) — multiply mat3 with vec3 (column vector) and store in dest vector
- [`math\linear\mat3_print`](../../docs/core_catalog/bindings/math.lm2#L49564)
- [`math\linear\mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L49566) — helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L49567) — scale (multiply with scalar) matrix
- [`math\linear\mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L49568) — swap two matrix columns
- [`math\linear\mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L49569) — swap two matrix rows
- [`math\linear\mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L49570) — Create mat3 matrix from texture transform parameters
- [`math\linear\mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L49571)
- [`math\linear\mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L49572) — transpose mat3 and store result in same matrix
- [`math\linear\mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L49573) — transpose mat3 and store in dest
- [`math\linear\mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L49574) — make given matrix zero.
- [`math\linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L48138)
- [`math\linear\glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L48139)
- [`math\linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L48140)
- [`math\linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48141)
- [`math\linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L48142)
- [`math\linear\glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L48143)
- [`math\linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L48144)
- [`math\linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48145)
- [`math\linear\glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L48146)
- [`math\linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L48148)
- [`math\linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L48149)
- [`math\linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48150)
- [`math\linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48151)
- [`math\linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L48152)
- [`math\linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L48153)
- [`math\linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48154)
- [`math\linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L48155)
- [`math\linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L48156)
- [`math\linear\glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L48870)
- [`math\linear\glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L48871)
- [`math\linear\glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L48872)
- [`math\linear\glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L48873)
- [`math\linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48874)
- [`math\linear\glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L48875)
- [`math\linear\glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L48876)
- [`math\linear\glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L48877)
- [`math\linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L48878)
- [`math\linear\glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L48879)
- [`math\linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L48881)
- [`math\linear\glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L48882)
- [`math\linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48883)
- [`math\linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48884)
- [`math\linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L48885)
- [`math\linear\glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L48886)
- [`math\linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L48887)
- [`math\linear\glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L48888)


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

- [`math\linear\mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L49589) — converts mat4 to Apple's simd type simd_float4x4
- [`math\linear\mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L49590) — copy all members of [mat] to [dest]
- [`math\linear\mat4_det`](../../docs/core_catalog/bindings/math.lm2#L49591)
- [`math\linear\mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L49592)
- [`math\linear\mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L49593) — make given matrix array's each element identity matrix
- [`math\linear\mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L49594) — copy mat3 to mat4's upper-left
- [`math\linear\mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L49595) — inverse mat4 and store in dest
- [`math\linear\mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L49596) — inverse mat4 and store in dest
- [`math\linear\mat4_make`](../../docs/core_catalog/bindings/math.lm2#L49597) — Create mat4 matrix from pointer
- [`math\linear\mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L49598) — multiply m1 and m2 to dest
- [`math\linear\mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L49599) — mupliply N mat4 matrices and store result in dest
- [`math\linear\mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L49600) — multiply mat4 with vec4 (column vector) and store in dest vector
- [`math\linear\mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L49601) — multiply vector with mat4
- [`math\linear\mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L49602) — copy upper-left of mat4 to mat3
- [`math\linear\mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L49603) — copy upper-left of mat4 to mat3 (transposed)
- [`math\linear\mat4_print`](../../docs/core_catalog/bindings/math.lm2#L49604)
- [`math\linear\mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L49606) — helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L49607) — scale (multiply with scalar) matrix
- [`math\linear\mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L49608) — scale (multiply with scalar) matrix without simd optimization
- [`math\linear\mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L49609) — swap two matrix columns
- [`math\linear\mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L49610) — swap two matrix rows
- [`math\linear\mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L49611) — Create mat4 matrix from texture transform parameters
- [`math\linear\mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L49612)
- [`math\linear\mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L49613) — trace of matrix (rotation part)
- [`math\linear\mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L49614) — transpose mat4 and store result in same matrix
- [`math\linear\mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L49615) — transpose mat4 and store in dest
- [`math\linear\mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L49616) — copy all members of [mat] to [dest]
- [`math\linear\mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L49617) — make given matrix zero.
- [`math\linear\pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L49794) — define a picking region
- [`math\linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L48171)
- [`math\linear\glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L48172)
- [`math\linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L48173)
- [`math\linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48174)
- [`math\linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L48175)
- [`math\linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L48176)
- [`math\linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L48177)
- [`math\linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L48178)
- [`math\linear\glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L48179)
- [`math\linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L48180)
- [`math\linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L48181)
- [`math\linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48182)
- [`math\linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L48183)
- [`math\linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L48184)
- [`math\linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L48185)
- [`math\linear\glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L48186)
- [`math\linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L48188)
- [`math\linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L48189)
- [`math\linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L48190)
- [`math\linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48191)
- [`math\linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48192)
- [`math\linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L48193)
- [`math\linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L48194)
- [`math\linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L48195)
- [`math\linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48196)
- [`math\linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L48197)
- [`math\linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L48198)
- [`math\linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L48199)
- [`math\linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L48317)
- [`math\linear\glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L48903)
- [`math\linear\glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L48904)
- [`math\linear\glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L48905)
- [`math\linear\glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L48906)
- [`math\linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L48907)
- [`math\linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L48908)
- [`math\linear\glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L48909)
- [`math\linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L48910)
- [`math\linear\glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L48911)
- [`math\linear\glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L48912)
- [`math\linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L48913)
- [`math\linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L48914)
- [`math\linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L48915)
- [`math\linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L48916)
- [`math\linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L48917)
- [`math\linear\glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L48918)
- [`math\linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L48920)
- [`math\linear\glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L48921)
- [`math\linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L48922)
- [`math\linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L48923)
- [`math\linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L48924)
- [`math\linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L48925)
- [`math\linear\glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L48926)
- [`math\linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L48927)
- [`math\linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L48928)
- [`math\linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L48929)
- [`math\linear\glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L48930)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
