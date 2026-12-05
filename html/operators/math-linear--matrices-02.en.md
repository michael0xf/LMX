# Matrices and linear systems — 2

Matrices and linear systems — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L40889) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8117) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L39944) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

<a id="purpose-matrices"></a>
## Matrices and linear systems

Matrix construction and transformations, matrix arithmetic and linear-system solving.


<a id="family-rectangular"></a>
### Rectangular matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `m1`, `m2`, `src` | Rectangular cglm matrices: `matCxR` stores C columns of R elements; `glms_*` returns the result by value. |
| `M`, `R`, `Q`, `T`, `N`, `a`, `b` | linmath matrices are 4 × 4. Arithmetic and transform constructors write their first argument; `M` in `invert`/`rotate` and in `col`/`row` reads is the source matrix. |
| `r`, `v`, `i` | `r` is output vec4 in `col`, `row`, `mul_vec4`; `v` is an input vector and `i` a row/column index. |
| `l`, `r`, `b`, `t`, `n`, `f` | linmath matrices are 4 × 4. Arithmetic and transform constructors write their first argument; `M` in `invert`/`rotate` and in `col`/`row` reads is the source matrix. |
| `y_fov`, `aspect`, `angle`, `x`, `y`, `z`, `s`, `k` | Angles in radians, width/height ratio, axis/translation/scale components and scalar scale factor. |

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
### 4 × 4 matrices

| Arguments | Meaning and use |
| --- | --- |
| `center`, `size` | Center `[x, y]` and size `[width, height]` of the window picking region. |
| `vp` | Viewport `[x, y, width, height]`; the result maps the picking region to the entire viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L16966) — define a picking region


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | `mf16` matrices: dimensions are stored in `rows`/`columns`, elements are Q16.16. `at` and `bt` are already transposed. |
| `dest`, `q`, `r` | Destination matrix; QR decomposition fills `q` and `r`. |
| `scalar`, `value` | A Q16.16 scalar for multiplication, division or filling. |
| `reorthogonalize` | Enables reorthogonalization in QR decomposition. |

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


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
