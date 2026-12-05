# Matrices and linear systems — 1

Matrices and linear systems — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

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

| Arguments | Meaning and use |
| --- | --- |
| `m`, `mat`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |
| `mats`, `count` | An array of matrices and its matrix count for bulk initialization or chained multiplication. |
| `col1`, `col2`, `row1`, `row2` | Zero-based indices of the columns or rows to swap. |
| `r`, `c` | For `rmc`, input row and column vectors: the result is the scalar `r × m × c`. |

- [`math\linear\glm_mat2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24471) — Copy mat2 (mat) to mat2 (dest).
- [`math\linear\glm_mat2_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24484)
- [`math\linear\glm_mat2_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24496) — Copy a mat2 identity to mat2 (m), or makes mat2 (m) an identity.
- [`math\linear\glm_mat2_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24508) — Given an array of mat2’s (mats) make each matrix an identity matrix.
- [`math\linear\glm_mat2_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24521) — Inverse mat2 (mat) and store in mat2 (dest).
- [`math\linear\glm_mat2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24534) — Create mat2 (dest) from pointer (src).
- [`math\linear\glm_mat2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24547) — Multiply mat2 (m1) by mat2 (m2) and store in mat2 (dest).
- [`math\linear\glm_mat2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24561) — Multiply mat2 (m) by vec2 (v) and store in vec2 (dest).
- [`math\linear\glm_mat2_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24575)
- [`math\linear\glm_mat2_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24588) — Helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\glm_mat2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24602) — Multiply mat2 (m) by scalar constant (s).
- [`math\linear\glm_mat2_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24615) — Swap two columns in mat2 (mat) and store in same matrix.
- [`math\linear\glm_mat2_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24629) — Swap two rows in mat2 (mat) and store in same matrix.
- [`math\linear\glm_mat2_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24643) — Returns trace of matrix.
- [`math\linear\glm_mat2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24655) — Transpose mat2 (m) and store result in the same matrix.
- [`math\linear\glm_mat2_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24667) — Transpose mat2 (mat) and store in mat2 (dest).
- [`math\linear\glm_mat2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24680) — Zero out the mat2 (m).
- [`math\linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34895)
- [`math\linear\glmc_mat2_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34908)
- [`math\linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34920)
- [`math\linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34932)
- [`math\linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34945)
- [`math\linear\glmc_mat2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34958)
- [`math\linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34971)
- [`math\linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34985)
- [`math\linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L34999)
- [`math\linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35013)
- [`math\linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35026)
- [`math\linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35040)
- [`math\linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35054)
- [`math\linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35066)
- [`math\linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35078)
- [`math\linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35091)
- [`math\linear\glms_mat2_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44751)
- [`math\linear\glms_mat2_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44763)
- [`math\linear\glms_mat2_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44775)
- [`math\linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44786)
- [`math\linear\glms_mat2_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44799)
- [`math\linear\glms_mat2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44811)
- [`math\linear\glms_mat2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44823)
- [`math\linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44836)
- [`math\linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44849)
- [`math\linear\glms_mat2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44863)
- [`math\linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44876)
- [`math\linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44890)
- [`math\linear\glms_mat2_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44904)
- [`math\linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44916)
- [`math\linear\glms_mat2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44928)


<a id="family-rectangular"></a>
### Rectangular matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |

- [`math\linear\glm_mat2x3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24692) — Copy mat2x3 (src) to mat2x3 (dest).
- [`math\linear\glm_mat2x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24705) — Create mat2x3 (dest) from pointer (src).
- [`math\linear\glm_mat2x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24718) — Multiply mat2x3 (m1) by mat3x2 (m2) and store in mat3 (dest).
- [`math\linear\glm_mat2x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24732) — Multiply mat2x3 (m) by vec2 (v) and store in vec3 (dest).
- [`math\linear\glm_mat2x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24746) — Multiply mat2x3 (m) by scalar constant (s).
- [`math\linear\glm_mat2x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24759) — Transpose mat2x3 (src) and store in mat3x2 (dest).
- [`math\linear\glm_mat2x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24772) — Zero out the mat2x3 (m).
- [`math\linear\glm_mat2x4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24784) — Copy mat2x4 (src) to mat2x4 (dest).
- [`math\linear\glm_mat2x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24797) — Create mat2x4 (dest) from pointer (src).
- [`math\linear\glm_mat2x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24810) — Multiply mat2x4 (m1) by mat4x2 (m2) and store in mat4 (dest).
- [`math\linear\glm_mat2x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24824) — Multiply mat2x4 (m) by vec2 (v) and store in vec4 (dest).
- [`math\linear\glm_mat2x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24838) — Multiply mat2x4 (m) by scalar constant (s).
- [`math\linear\glm_mat2x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24851) — Transpose mat2x4 (src) and store in mat4x2 (dest).
- [`math\linear\glm_mat2x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24864) — Zero out the mat2x4 (m).
- [`math\linear\glm_mat3x2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25139) — Copy mat3x2 (src) to mat3x2 (dest).
- [`math\linear\glm_mat3x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25152) — Create mat3x2 (dest) from pointer (src).
- [`math\linear\glm_mat3x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25165) — Multiply mat3x2 (m1) by mat2x3 (m2) and store in mat2 (dest).
- [`math\linear\glm_mat3x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25179) — Multiply mat3x2 (m) by vec3 (v) and store in vec2 (dest).
- [`math\linear\glm_mat3x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25193) — Multiply mat3x2 (m) by scalar constant (s).
- [`math\linear\glm_mat3x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25206) — Transpose mat3x2 (src) and store in mat2x3 (dest).
- [`math\linear\glm_mat3x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25219) — Zero out the mat3x2 (m).
- [`math\linear\glm_mat3x4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25231) — Copy mat3x4 (src) to mat3x4 (dest).
- [`math\linear\glm_mat3x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25244) — Create mat3x4 (dest) from pointer (src).
- [`math\linear\glm_mat3x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25257) — Multiply mat3x4 (m1) by mat4x3 (m2) and store in mat4 (dest).
- [`math\linear\glm_mat3x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25271) — Multiply mat3x4 (m) by vec3 (v) and store in vec4 (dest).
- [`math\linear\glm_mat3x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25285) — Multiply mat3x4 (m) by scalar constant (s).
- [`math\linear\glm_mat3x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25298) — Transpose mat3x4 (src) and store in mat4x3 (dest).
- [`math\linear\glm_mat3x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25311) — Zero out the mat3x4 (m).
- [`math\linear\glm_mat4x2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25705) — Copy mat4x2 (src) to mat4x2 (dest).
- [`math\linear\glm_mat4x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25718) — Create mat4x2 (dest) from pointer (src).
- [`math\linear\glm_mat4x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25731) — Multiply mat4x2 (m1) by mat2x4 (m2) and store in mat2 (dest).
- [`math\linear\glm_mat4x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25745) — Multiply mat4x2 (m) by vec4 (v) and store in vec2 (dest).
- [`math\linear\glm_mat4x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25759) — Multiply mat4x2 (m) by scalar constant (s).
- [`math\linear\glm_mat4x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25772) — Transpose mat4x2 (src) and store in mat2x4 (dest).
- [`math\linear\glm_mat4x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25785) — Zero out the mat4x2 (m).
- [`math\linear\glm_mat4x3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25797) — Copy mat4x3 (src) to mat4x3 (dest).
- [`math\linear\glm_mat4x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25810) — Create mat4x3 (dest) from pointer (src).
- [`math\linear\glm_mat4x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25823) — Multiply mat4x3 (m1) by mat3x4 (m2) and store in mat3 (dest).
- [`math\linear\glm_mat4x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25837) — Multiply mat4x3 (m) by vec4 (v) and store in vec3 (dest).
- [`math\linear\glm_mat4x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25851) — Multiply mat4x3 (m) by scalar constant (s).
- [`math\linear\glm_mat4x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25864) — Transpose mat4x3 (src) and store in mat3x4 (dest).
- [`math\linear\glm_mat4x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25877) — Zero out the mat4x3 (m).
- [`math\linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35103)
- [`math\linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35116)
- [`math\linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35129)
- [`math\linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35143)
- [`math\linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35157)
- [`math\linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35170)
- [`math\linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35183)
- [`math\linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35195)
- [`math\linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35208)
- [`math\linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35221)
- [`math\linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35235)
- [`math\linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35249)
- [`math\linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35262)
- [`math\linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35275)
- [`math\linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35538)
- [`math\linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35551)
- [`math\linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35564)
- [`math\linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35578)
- [`math\linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35592)
- [`math\linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35605)
- [`math\linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35618)
- [`math\linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35630)
- [`math\linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35643)
- [`math\linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35656)
- [`math\linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35670)
- [`math\linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35684)
- [`math\linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35697)
- [`math\linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35710)
- [`math\linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36105)
- [`math\linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36118)
- [`math\linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36131)
- [`math\linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36145)
- [`math\linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36159)
- [`math\linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36172)
- [`math\linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36185)
- [`math\linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36197)
- [`math\linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36210)
- [`math\linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36223)
- [`math\linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36237)
- [`math\linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36251)
- [`math\linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36264)
- [`math\linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36277)
- [`math\linear\glms_mat2x3_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44939)
- [`math\linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44951)
- [`math\linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44963)
- [`math\linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44976)
- [`math\linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L44989)
- [`math\linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45002)
- [`math\linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45014)
- [`math\linear\glms_mat2x4_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45025)
- [`math\linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45037)
- [`math\linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45049)
- [`math\linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45062)
- [`math\linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45075)
- [`math\linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45088)
- [`math\linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45100)
- [`math\linear\glms_mat3x2_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45352)
- [`math\linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45364)
- [`math\linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45376)
- [`math\linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45389)
- [`math\linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45402)
- [`math\linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45415)
- [`math\linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45427)
- [`math\linear\glms_mat3x4_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45438)
- [`math\linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45450)
- [`math\linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45462)
- [`math\linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45475)
- [`math\linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45488)
- [`math\linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45501)
- [`math\linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45513)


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

- [`math\linear\glm_mat3_applesimd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24876) — converts mat3 to Apple's simd type simd_float3x3
- [`math\linear\glm_mat3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24888) — copy all members of [mat] to [dest]
- [`math\linear\glm_mat3_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24901)
- [`math\linear\glm_mat3_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24913)
- [`math\linear\glm_mat3_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24925) — make given matrix array's each element identity matrix
- [`math\linear\glm_mat3_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24938) — inverse mat3 and store in dest
- [`math\linear\glm_mat3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24951) — Create mat3 matrix from pointer
- [`math\linear\glm_mat3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24964) — multiply m1 and m2 to dest
- [`math\linear\glm_mat3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24978) — multiply mat3 with vec3 (column vector) and store in dest vector
- [`math\linear\glm_mat3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L24992)
- [`math\linear\glm_mat3_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25018) — helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\glm_mat3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25032) — scale (multiply with scalar) matrix
- [`math\linear\glm_mat3_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25045) — swap two matrix columns
- [`math\linear\glm_mat3_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25059) — swap two matrix rows
- [`math\linear\glm_mat3_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25073) — Create mat3 matrix from texture transform parameters
- [`math\linear\glm_mat3_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25090)
- [`math\linear\glm_mat3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25102) — transpose mat3 and store result in same matrix
- [`math\linear\glm_mat3_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25114) — transpose mat3 and store in dest
- [`math\linear\glm_mat3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25127) — make given matrix zero.
- [`math\linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35287)
- [`math\linear\glmc_mat3_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35300)
- [`math\linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35312)
- [`math\linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35324)
- [`math\linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35337)
- [`math\linear\glmc_mat3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35350)
- [`math\linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35363)
- [`math\linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35377)
- [`math\linear\glmc_mat3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35391)
- [`math\linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35417)
- [`math\linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35431)
- [`math\linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35444)
- [`math\linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35458)
- [`math\linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35472)
- [`math\linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35489)
- [`math\linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35501)
- [`math\linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35513)
- [`math\linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35526)
- [`math\linear\glms_mat3_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45111)
- [`math\linear\glms_mat3_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45123)
- [`math\linear\glms_mat3_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45135)
- [`math\linear\glms_mat3_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45147)
- [`math\linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45158)
- [`math\linear\glms_mat3_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45171)
- [`math\linear\glms_mat3_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45183)
- [`math\linear\glms_mat3_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45195)
- [`math\linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45208)
- [`math\linear\glms_mat3_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45221)
- [`math\linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45246)
- [`math\linear\glms_mat3_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45260)
- [`math\linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45273)
- [`math\linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45287)
- [`math\linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45301)
- [`math\linear\glms_mat3_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45317)
- [`math\linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45329)
- [`math\linear\glms_mat3_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45341)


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

- [`math\linear\glm_mat4_applesimd`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25323) — converts mat4 to Apple's simd type simd_float4x4
- [`math\linear\glm_mat4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25335) — copy all members of [mat] to [dest]
- [`math\linear\glm_mat4_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25348)
- [`math\linear\glm_mat4_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25360)
- [`math\linear\glm_mat4_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25372) — make given matrix array's each element identity matrix
- [`math\linear\glm_mat4_ins3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25385) — copy mat3 to mat4's upper-left
- [`math\linear\glm_mat4_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25398) — inverse mat4 and store in dest
- [`math\linear\glm_mat4_inv_fast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25411) — inverse mat4 and store in dest
- [`math\linear\glm_mat4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25424) — Create mat4 matrix from pointer
- [`math\linear\glm_mat4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25437) — multiply m1 and m2 to dest
- [`math\linear\glm_mat4_mulN`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25451) — mupliply N mat4 matrices and store result in dest
- [`math\linear\glm_mat4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25465) — multiply mat4 with vec4 (column vector) and store in dest vector
- [`math\linear\glm_mat4_mulv3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25479) — multiply vector with mat4
- [`math\linear\glm_mat4_pick3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25494) — copy upper-left of mat4 to mat3
- [`math\linear\glm_mat4_pick3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25507) — copy upper-left of mat4 to mat3 (transposed)
- [`math\linear\glm_mat4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25520)
- [`math\linear\glm_mat4_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25546) — helper for R (row vector) * M (matrix) * C (column vector)
- [`math\linear\glm_mat4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25560) — scale (multiply with scalar) matrix
- [`math\linear\glm_mat4_scale_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25573) — scale (multiply with scalar) matrix without simd optimization
- [`math\linear\glm_mat4_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25586) — swap two matrix columns
- [`math\linear\glm_mat4_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25600) — swap two matrix rows
- [`math\linear\glm_mat4_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25614) — Create mat4 matrix from texture transform parameters
- [`math\linear\glm_mat4_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25631)
- [`math\linear\glm_mat4_trace3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25643) — trace of matrix (rotation part)
- [`math\linear\glm_mat4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25655) — transpose mat4 and store result in same matrix
- [`math\linear\glm_mat4_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25667) — transpose mat4 and store in dest
- [`math\linear\glm_mat4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25680) — copy all members of [mat] to [dest]
- [`math\linear\glm_mat4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L25693) — make given matrix zero.
- [`math\linear\glm_pickmatrix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L27562) — define a picking region
- [`math\linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35722)
- [`math\linear\glmc_mat4_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35735)
- [`math\linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35747)
- [`math\linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35759)
- [`math\linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35772)
- [`math\linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35785)
- [`math\linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35798)
- [`math\linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35811)
- [`math\linear\glmc_mat4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35824)
- [`math\linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35837)
- [`math\linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35851)
- [`math\linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35865)
- [`math\linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35879)
- [`math\linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35894)
- [`math\linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35907)
- [`math\linear\glmc_mat4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35920)
- [`math\linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35946)
- [`math\linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35960)
- [`math\linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35973)
- [`math\linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L35986)
- [`math\linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36000)
- [`math\linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36014)
- [`math\linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36031)
- [`math\linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36043)
- [`math\linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36055)
- [`math\linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36067)
- [`math\linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36080)
- [`math\linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L36093)
- [`math\linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/extras_cglm.lm3#L37719)
- [`math\linear\glms_mat4_`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45524)
- [`math\linear\glms_mat4_copy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45536)
- [`math\linear\glms_mat4_det`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45548)
- [`math\linear\glms_mat4_identity`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45560)
- [`math\linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45571)
- [`math\linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45584)
- [`math\linear\glms_mat4_inv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45597)
- [`math\linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45609)
- [`math\linear\glms_mat4_make`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45621)
- [`math\linear\glms_mat4_mul`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45633)
- [`math\linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45646)
- [`math\linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45659)
- [`math\linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45672)
- [`math\linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45686)
- [`math\linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45698)
- [`math\linear\glms_mat4_print`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45710)
- [`math\linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45735)
- [`math\linear\glms_mat4_scale`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45749)
- [`math\linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45762)
- [`math\linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45775)
- [`math\linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45789)
- [`math\linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45803)
- [`math\linear\glms_mat4_trace`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45819)
- [`math\linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45831)
- [`math\linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45843)
- [`math\linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45855)
- [`math\linear\glms_mat4_zero`](../../docs/core_catalog/bindings/extras_cglm.lm3#L45867)


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
