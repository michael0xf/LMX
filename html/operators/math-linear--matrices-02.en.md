# Matrices and linear systems — 2

Matrices and linear systems — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L46539) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L9029) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lmx) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L45488) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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
### 4 × 4 matrices

| Arguments | Meaning and use |
| --- | --- |
| `center`, `size` | Center `[x, y]` and size `[width, height]` of the window picking region. |
| `vp` | Viewport `[x, y, width, height]`; the result maps the picking region to the entire viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L49051) — define a picking region


<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | `mf16` matrices: dimensions are stored in `rows`/`columns`, elements are Q16.16. `at` and `bt` are already transposed. |
| `dest`, `q`, `r` | Destination matrix; QR decomposition fills `q` and `r`. |
| `scalar`, `value` | A Q16.16 scalar for multiplication, division or filling. |
| `reorthogonalize` | Enables reorthogonalization in QR decomposition. |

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


[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
