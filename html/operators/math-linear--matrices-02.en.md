# Matrices and linear systems — 2

Matrices and linear systems — the cglm, libfixmatrix and linmath.h libraries.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math\linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| linmath.h | [Help](../../docs/core_catalog/bindings/base_linmath.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L31603) | Small float vector, matrix and quaternion operations. |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L7752) | Vectors, matrices, quaternions and graphics transforms. |
| libfixmatrix | [Help](../../docs/core_catalog/bindings/numeric_extra_libfixmatrix.help.lm2) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L30890) | Small matrices, vectors and quaternions built on libfixmath Q16.16 values. |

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

- [`math\linear\glms_mat4x2_`](../../docs/core_catalog/bindings/math.lm2#L15705)

  Zero out the mat4x2s (dest).

  **Result:** [out] dest constructed mat4x2s from raw pointer

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x2_(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x2.h:38](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L38) · [mat4x2.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1c23da14ac49a9b6).

- [`math\linear\glms_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L9613)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x2_make(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x2.h:59](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L59)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b31b5564da5c6ed).

- [`math\linear\glms_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L22818)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x2_mul(m1 := input_m1; m2 := input_m2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x2.h:78](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6586f8a41405bbc6).

- [`math\linear\glms_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L22830)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x2_mulv(m := input_m; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x2.h:93](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L93)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3e953267f579c313).

- [`math\linear\glms_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L22842)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x2_scale(m := input_m; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x2.h:121](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_410664c1e958edfa).

- [`math\linear\glms_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11344)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x2_transpose(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x2.h:107](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L107)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_49a88a16153fcd14).

- [`math\linear\glms_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L27749)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x2_zero()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mat4x2.h:45](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x2.h#L45)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_022077fd22a8c29e).

- [`math\linear\glms_mat4x3_`](../../docs/core_catalog/bindings/math.lm2#L15716)

  Zero out the mat4x3s (dest).

  **Result:** [out] dest constructed mat4x3s from raw pointer

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x3_(arg1 := input_arg1)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x3.h:37](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L37) · [mat4x3.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_53bdcf1bd000a97d).

- [`math\linear\glms_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L9622)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x3_make(src := input_src)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x3.h:58](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L58)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bcaf2da18de9ec99).

- [`math\linear\glms_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L22932)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x3_mul(m1 := input_m1; m2 := input_m2)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x3.h:77](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L77)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0899c66149c37fb).

- [`math\linear\glms_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L22944)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x3_mulv(m := input_m; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x3.h:92](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L92)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_458d2de486e547b7).

- [`math\linear\glms_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L22956)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x3_scale(m := input_m; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x3.h:120](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L120)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8a797436cc2610a).

- [`math\linear\glms_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11386)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x3_transpose(m := input_m)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [mat4x3.h:106](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4603411aef22a3c4).

- [`math\linear\glms_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L27757)

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_mat4x3_zero()
  ```

  This operation takes no arguments. Its native build profile and documented prerequisites still apply.

  Source: [mat4x3.h:44](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/mat4x3.h#L44)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_645daca3d2a3cfa1).

- [`math\linear\mat4x4_add`](../../docs/core_catalog/bindings/math.lm2#L31732)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_add(M := input_M; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:140](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L140)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a91b25f97bef8e88).

- [`math\linear\mat4x4_arcball`](../../docs/core_catalog/bindings/math.lm2#L31776)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_arcball(R := input_R; M := input_M; _a := input__a; _b := input__b; s := input_s)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:576](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L576)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8ccb6d15de0c0dc7).

- [`math\linear\mat4x4_col`](../../docs/core_catalog/bindings/math.lm2#L32210)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_col(r := input_r; M := input_M; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:125](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_09c54dc7816ec8e4).

- [`math\linear\mat4x4_dup`](../../docs/core_catalog/bindings/math.lm2#L31693)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_dup(M := input_M; N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:113](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L113)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8dea46093a5fda1a).

- [`math\linear\mat4x4_from_vec3_mul_outer`](../../docs/core_catalog/bindings/math.lm2#L31875)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_from_vec3_mul_outer(M := input_M; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:202](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L202)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9b2da424afddb6fa).

- [`math\linear\mat4x4_frustum`](../../docs/core_catalog/bindings/math.lm2#L31957)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_frustum(M := input_M; l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:342](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L342)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_c977f362f4cc7b41).

- [`math\linear\mat4x4_identity`](../../docs/core_catalog/bindings/math.lm2#L31673)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_identity(M := input_M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:106](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L106)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8afa026c8a3953bb).

- [`math\linear\mat4x4_invert`](../../docs/core_catalog/bindings/math.lm2#L31719)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_invert(T := input_T; M := input_M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:278](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L278)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_dd82e666a6bd6b54).

- [`math\linear\mat4x4_look_at`](../../docs/core_catalog/bindings/math.lm2#L31890)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_look_at(m := input_m; eye := input_eye; center := input_center; up := input_up)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:400](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L400)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6ad1151670490ac7).

- [`math\linear\mat4x4_mul`](../../docs/core_catalog/bindings/math.lm2#L31739)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_mul(M := input_M; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:165](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L165)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7597625fb04e8871).

- [`math\linear\mat4x4_mul_vec4`](../../docs/core_catalog/bindings/math.lm2#L32197)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_mul_vec4(r := input_r; M := input_M; v := input_v)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:176](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L176)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7b5a96bd2f0100e4).

- [`math\linear\mat4x4_ortho`](../../docs/core_catalog/bindings/math.lm2#L31968)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_ortho(M := input_M; l := input_l; r := input_r; b := input_b; t := input_t; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:358](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L358)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_b1084dc8db452964).

- [`math\linear\mat4x4_orthonormalize`](../../docs/core_catalog/bindings/math.lm2#L31709)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_orthonormalize(R := input_R; M := input_M)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:319](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L319)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6d4d0c7a2a64debd).

- [`math\linear\mat4x4_perspective`](../../docs/core_catalog/bindings/math.lm2#L31936)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_perspective(m := input_m; y_fov := input_y_fov; aspect := input_aspect; n := input_n; f := input_f)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:374](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L374)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_3faf16e0c33c8372).

- [`math\linear\mat4x4_rotate`](../../docs/core_catalog/bindings/math.lm2#L31851)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_rotate(R := input_R; M := input_M; x := input_x; y := input_y; z := input_z; angle := input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:208](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L208)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a590700f113d9380).

- [`math\linear\mat4x4_rotate_X`](../../docs/core_catalog/bindings/math.lm2#L31801)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_rotate_X(Q := input_Q; M := input_M; angle := input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:242](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L242)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_a778bbc83299b418).

- [`math\linear\mat4x4_rotate_Y`](../../docs/core_catalog/bindings/math.lm2#L31808)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Y(Q := input_Q; M := input_M; angle := input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:254](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L254)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_9f9f4d15de279a44).

- [`math\linear\mat4x4_rotate_Z`](../../docs/core_catalog/bindings/math.lm2#L31815)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_rotate_Z(Q := input_Q; M := input_M; angle := input_angle)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:266](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L266)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_e789b9cc963d2cd5).

- [`math\linear\mat4x4_row`](../../docs/core_catalog/bindings/math.lm2#L32217)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_row(r := input_r; M := input_M; i := input_i)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:119](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L119)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_2a297bc79c9925f4).

- [`math\linear\mat4x4_scale`](../../docs/core_catalog/bindings/math.lm2#L31789)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_scale(M := input_M; a := input_a; k := input_k)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:152](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L152)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_e83854fb6389a433).

- [`math\linear\mat4x4_scale_aniso`](../../docs/core_catalog/bindings/math.lm2#L31832)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_scale_aniso(M := input_M; a := input_a; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:158](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L158)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_7dbff20d15e52dc9).

- [`math\linear\mat4x4_sub`](../../docs/core_catalog/bindings/math.lm2#L31746)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_sub(M := input_M; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:146](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L146)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_73a57e9e7bcc3072).

- [`math\linear\mat4x4_translate`](../../docs/core_catalog/bindings/math.lm2#L31919)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_translate(T := input_T; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:185](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L185)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_6fad30afe3ef34b2).

- [`math\linear\mat4x4_translate_in_place`](../../docs/core_catalog/bindings/math.lm2#L31905)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_translate_in_place(M := input_M; x := input_x; y := input_y; z := input_z)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:192](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L192)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_eb22c9b9f7de5934).

- [`math\linear\mat4x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L31699)

  **Call shape:**

  ```lm2
  math\linear\linmath\mat4x4_transpose(M := input_M; N := input_N)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [linmath.h:131](https://github.com/datenwolf/linmath.h/blob/3eef82841046507e16a0f6194a61cee2eadd34b3/linmath.h#L131)

  [Full method reference](../../docs/core_catalog/bindings/help/base_linmath.md#method-capi_8468552a2a3fa44b).

<a id="family-matrix4"></a>
### 4 × 4 matrices

| Arguments | Meaning and use |
| --- | --- |
| `center`, `size` | Center `[x, y]` and size `[width, height]` of the window picking region. |
| `vp` | Viewport `[x, y, width, height]`; the result maps the picking region to the entire viewport. |

- [`math\linear\glms_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L23372)

  define a picking region

  **Result:** projected coordinates

  **Call shape:**

  ```lm2
  math\linear\cglm\glms_pickmatrix(center := input_center; size := input_size; vp := input_vp)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [project.h:146](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L146) · [project.h:156](https://github.com/recp/cglm/blob/888aca08d5bdf38e873ec23d6cac42d7f23a669c/include/cglm/struct/project.h#L156)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7bc8d4d9d374162).

<a id="family-fixed"></a>
### Q16.16 calculations

| Arguments | Meaning and use |
| --- | --- |
| `a`, `b`, `matrix`, `at`, `bt` | `mf16` matrices: dimensions are stored in `rows`/`columns`, elements are Q16.16. `at` and `bt` are already transposed. |
| `dest`, `q`, `r` | Destination matrix; QR decomposition fills `q` and `r`. |
| `scalar`, `value` | A Q16.16 scalar for multiplication, division or filling. |
| `reorthogonalize` | Enables reorthogonalization in QR decomposition. |

- [`math\linear\mf16_add`](../../docs/core_catalog/bindings/math.lm2#L31170)

  In addition and subtraction, a = dest and b = dest are allowed.

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_add(dest := input_dest; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.h:80](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L80) · [fixmatrix.h:81](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L81)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_9b5f724e8d4e66de).

- [`math\linear\mf16_cholesky`](../../docs/core_catalog/bindings/math.lm2#L31102)

  Cholesky decomposition of a symmetric positive-definite matrix (matrix square root)

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_cholesky(dest := input_dest; matrix := input_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.c:406](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L406) · [fixmatrix.h:125](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L125)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_eeddb47ff9c38534).

- [`math\linear\mf16_div_s`](../../docs/core_catalog/bindings/math.lm2#L31129)

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_div_s(dest := input_dest; matrix := input_matrix; scalar := input_scalar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.h:91](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L91)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8fe3b7524ccf3b09).

- [`math\linear\mf16_fill`](../../docs/core_catalog/bindings/math.lm2#L31083)

  Initialization functions. These expect rows and column counts to be set be the caller, everything else is initialized by the functions.

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_fill(dest := input_dest; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.c:4](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L4) · [fixmatrix.h:62](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L62)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_d47daf5b099cb261).

- [`math\linear\mf16_fill_diagonal`](../../docs/core_catalog/bindings/math.lm2#L31090)

  Fill the diagonal entries with the given value and everything else with zeroes, and clear error status.

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_fill_diagonal(dest := input_dest; value := input_value)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.h:68](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L68) · [fixmatrix.h:69](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L69)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_815efb4ef6d87d4e).

- [`math\linear\mf16_invert_lt`](../../docs/core_catalog/bindings/math.lm2#L31109)

  Matrix inversion of a matrix through its lower triangular decomposition.

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_invert_lt(dest := input_dest; matrix := input_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.c:484](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L484) · [fixmatrix.h:141](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L141)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_dabeddf574585582).

- [`math\linear\mf16_mul`](../../docs/core_catalog/bindings/math.lm2#L31178)

  Operations between two matrices

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_mul(dest := input_dest; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.c:35](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L35) · [fixmatrix.h:71](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L71)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_6cf9b89544559a6a).

- [`math\linear\mf16_mul_at`](../../docs/core_catalog/bindings/math.lm2#L31211)

  Multiply transpose of at with b

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_at(dest := input_dest; at := input_at; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.c:70](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L70) · [fixmatrix.h:74](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L74)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_1b658dde67f7005f).

- [`math\linear\mf16_mul_bt`](../../docs/core_catalog/bindings/math.lm2#L31198)

  Multiply a with transpose of bt

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_bt(dest := input_dest; a := input_a; bt := input_bt)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.h:77](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L77) · [fixmatrix.h:78](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L78)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_e750a3b914e05c59).

- [`math\linear\mf16_mul_s`](../../docs/core_catalog/bindings/math.lm2#L31137)

  Operations of a matrix and a scalar matrix and dest can alias.

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_mul_s(dest := input_dest; matrix := input_matrix; scalar := input_scalar)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.h:88](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L88) · [fixmatrix.h:90](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L90)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8b99ed3c63cc877c).

- [`math\linear\mf16_qr_decomposition`](../../docs/core_catalog/bindings/math.lm2#L31239)

  QR-decomposition of a matrix

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_qr_decomposition(q := input_q; r := input_r; matrix := input_matrix; reorthogonalize := input_reorthogonalize)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.h:93](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L93) · [fixmatrix.h:112](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L112)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_430c6b6cd34a0b11).

- [`math\linear\mf16_solve`](../../docs/core_catalog/bindings/math.lm2#L31156)

  Solving a system of linear equations Ax = b, or equivalently, left division A\b, using QR-decomposition. matrix is the b and x is stored to dest. Dest can alias with matrix or q, but not with r. matrix may have multiple columns, which are then solved independently. If you really really want and think that it is a good idea to invert matrices, you can do it by passing identity matrix as 'matrix'.

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_solve(dest := input_dest; q := input_q; r := input_r; matrix := input_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.h:114](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L114) · [fixmatrix.h:123](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L123)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_3ad3cbe1f15c479f).

- [`math\linear\mf16_sub`](../../docs/core_catalog/bindings/math.lm2#L31185)

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_sub(dest := input_dest; a := input_a; b := input_b)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.h:82](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L82)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_8efd1b3e777d52e6).

- [`math\linear\mf16_transpose`](../../docs/core_catalog/bindings/math.lm2#L31116)

  Operations on a single matrix matrix and dest can alias.

  **Call shape:**

  ```lm2
  math\linear\libfixmatrix\mf16_transpose(dest := input_dest; matrix := input_matrix)
  ```

  Call shape forwarding already initialized native input values into the adapter DATA. The input_ names stand for values of the exact types listed above; they do not allocate resources or establish pointer lifetimes.

  Source: [fixmatrix.c:172](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.c#L172) · [fixmatrix.h:84](https://github.com/PetteriAimonen/libfixmatrix/blob/a8d583e4fe1fa27ba2e0ec55970f73a1b1e6928b/fixmatrix.h#L84)

  [Full method reference](../../docs/core_catalog/bindings/help/numeric_extra_libfixmatrix.md#method-capi_19748d40ecea5ec3).

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
