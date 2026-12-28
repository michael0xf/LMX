# Matrices and linear systems — 1

Matrices and linear systems — the cglm library.

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)

An **adapter** is an LMX method that passes arguments to an external library function. Tables use that function's parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `math.linear`.

Matrix dimensions are explicit. In cglm names, `matCxR` means C columns and R rows; `mat4` is a 4 × 4 matrix. Matrix multiplication respects the inner dimension and factor order; transposition exchanges rows and columns.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| cglm | [Help](../../docs/core_catalog/bindings/extras_cglm.help.lm2) · [Example](../../docs/core_catalog/bindings/help/extras_cglm.md#example) | [Adapters](../../docs/core_catalog/bindings/math.lm2#L8586) | Vectors, matrices, quaternions and graphics transforms. |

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

- [`math.linear\mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L11712)

  Copy mat2 (mat) to mat2 (dest).

  **Call shape [`glm_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L11712):**

  ```lm2
  math.linear\cglm\mat2_copy(input_mat input_dest)
  ```

  **Implementation in header:** [mat2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-82) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688)

  Source: [mat2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-74) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688) · [mat2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-82) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6f3ba3187ad62da8).

  <a id="reading-method-capi_6f3ba3187ad62da8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11641)

  Returns mat2 determinant.

  **Result:** [out] mat2 determinant (float)

  **Call shape [`glm_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11641):**

  ```lm2
  math.linear\cglm\mat2_det(input_m)
  ```

  <a id="worked-capi_fc312f325503e453"></a>
  **LMX example · `glm_mat2_det`**

  Measure how far the result of `mat2_det` lies from `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\mat2_det(m), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [mat2.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-321) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11624)

  Source: [mat2.h:312](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-312) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11624) · [mat2.h:321](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-321) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11624)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fc312f325503e453).

  <a id="reading-method-capi_fc312f325503e453"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L11672)

  Copy a mat2 identity to mat2 (m), or makes mat2 (m) an identity.

  **Upstream example:**

  ```c
  glm_mat2_copy(GLM_MAT2_IDENTITY, mat); // C only

  // or
  mat2 mat = GLM_MAT2_IDENTITY_INIT;
  ```

  **Call shape [`glm_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L11672):**

  ```lm2
  math.linear\cglm\mat2_identity(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The same thing may be achieved with either of bellow methods,
  but it is more easy to do that with this func especially for members
  e.g. glm_mat2_identity(aStruct->aMatrix);

  </details>

  **Implementation in header:** [mat2.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-104) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652)

  Source: [mat2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-86) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652) · [mat2.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-104) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9c3f3e38929f839a).

  <a id="reading-method-capi_9c3f3e38929f839a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15392)

  Given an array of mat2’s (mats) make each matrix an identity matrix.

  **Call shape [`glm_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15392):**

  ```lm2
  math.linear\cglm\mat2_identity_array(input_mats input_count)
  ```

  **Implementation in header:** [mat2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-117) · [LMX adapter: math.lm2:15379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15379)

  Source: [mat2.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-109) · [LMX adapter: math.lm2:15379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15379) · [mat2.h:117](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-117) · [LMX adapter: math.lm2:15379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15379)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2324c107c4a6d6c).

  <a id="reading-method-capi_b2324c107c4a6d6c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11719)

  Inverse mat2 (mat) and store in mat2 (dest).

  **Call shape [`glm_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11719):**

  ```lm2
  math.linear\cglm\mat2_inv(input_mat input_dest)
  ```

  **Implementation in header:** [mat2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-255) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688)

  Source: [mat2.h:247](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-247) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688) · [mat2.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-255) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dddcf16b32c43759).

  <a id="reading-method-capi_dddcf16b32c43759"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_make`](../../docs/core_catalog/bindings/math.lm2#L12817)

  Create mat2 (dest) from pointer (src).

  **Call shape [`glm_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L12817):**

  ```lm2
  math.linear\cglm\mat2_make(input_src input_dest)
  ```

  **Implementation in header:** [mat2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-67) · [LMX adapter: math.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12804)

  Source: [mat2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-59) · [LMX adapter: math.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12804) · [mat2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-67) · [LMX adapter: math.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12804)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f99e2c1c4d89a026).

  <a id="reading-method-capi_f99e2c1c4d89a026"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11620)

  Multiply mat2 (m1) by mat2 (m2) and store in mat2 (dest).

  **Upstream example:**

  ```c
  mat2 m = GLM_MAT2_IDENTITY_INIT;
  glm_mat2_mul(m, m, m);
  ```

  **Call shape [`glm_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11620):**

  ```lm2
  math.linear\cglm\mat2_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  m1, m2 and dest matrices can be same matrix, it is possible to write this:

  </details>

  **Implementation in header:** [mat2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-154) · [LMX adapter: math.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11606)

  Source: [mat2.h:138](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-138) · [LMX adapter: math.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11606) · [mat2.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-154) · [LMX adapter: math.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11606)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4a8802fe7ec36935).

  <a id="reading-method-capi_4a8802fe7ec36935"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15412)

  Multiply mat2 (m) by vec2 (v) and store in vec2 (dest).

  **Call shape [`glm_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15412):**

  ```lm2
  math.linear\cglm\mat2_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-183) · [LMX adapter: math.lm2:15397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15397)

  Source: [mat2.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-174) · [LMX adapter: math.lm2:15397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15397) · [mat2.h:183](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-183) · [LMX adapter: math.lm2:15397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15397)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58911dee7d4762f3).

  <a id="reading-method-capi_58911dee7d4762f3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_print`](../../docs/core_catalog/bindings/math.lm2#L15317)

  **Call shape [`glm_mat2_print`](../../docs/core_catalog/bindings/math.lm2#L15317):**

  ```lm2
  math.linear\cglm\mat2_print(input_matrix input_ostream)
  ```

  **Implementation in header:** [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-205) · [LMX adapter: math.lm2:15311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15311)

  Source: [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-205) · [LMX adapter: math.lm2:15311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15311) · [io.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-205) · [LMX adapter: math.lm2:15311](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15311)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c614710fd9d2732c).

  <a id="reading-method-capi_c614710fd9d2732c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19712)

  Helper for R (row vector) * M (matrix) * C (column vector)

  **Result:** [out] Scalar value (float, 1x1)

  **Call shape [`glm_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19712):**

  ```lm2
  math.linear\cglm\mat2_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rmc stands for Row * Matrix * Column

  the result is scalar because M * C = ResC (1x2, column vector),
  then if you take the dot_product(R (2x1), ResC (1x2)) = scalar value.

  </details>

  **Implementation in header:** [mat2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-357) · [LMX adapter: math.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19694)

  Source: [mat2.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-341) · [LMX adapter: math.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19694) · [mat2.h:357](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-357) · [LMX adapter: math.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19694)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_634e72baf195f76a).

  <a id="reading-method-capi_634e72baf195f76a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15335)

  Multiply mat2 (m) by scalar constant (s).

  **Call shape [`glm_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15335):**

  ```lm2
  math.linear\cglm\mat2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-231) · [LMX adapter: math.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15322)

  Source: [mat2.h:223](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-223) · [LMX adapter: math.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15322) · [mat2.h:231](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-231) · [LMX adapter: math.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15322)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91ebbcd728aceeef).

  <a id="reading-method-capi_91ebbcd728aceeef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15355)

  Swap two columns in mat2 (mat) and store in same matrix.

  **Call shape [`glm_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15355):**

  ```lm2
  math.linear\cglm\mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-277) · [LMX adapter: math.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15340)

  Source: [mat2.h:268](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-268) · [LMX adapter: math.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15340) · [mat2.h:277](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-277) · [LMX adapter: math.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15340)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_50e23d03ca4ba551).

  <a id="reading-method-capi_50e23d03ca4ba551"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15374)

  Swap two rows in mat2 (mat) and store in same matrix.

  **Call shape [`glm_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15374):**

  ```lm2
  math.linear\cglm\mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat2.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-299) · [LMX adapter: math.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15359)

  Source: [mat2.h:290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-290) · [LMX adapter: math.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15359) · [mat2.h:299](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-299) · [LMX adapter: math.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15359)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9f63c908e34a042).

  <a id="reading-method-capi_a9f63c908e34a042"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11648)

  Returns trace of matrix. Which is:

  **Result:** [out] mat2 trace (float)

  **Call shape [`glm_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11648):**

  ```lm2
  math.linear\cglm\mat2_trace(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The sum of the elements on the main diagonal from
  upper left corner to the bottom right corner.

  </details>

  **Implementation in header:** [mat2.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-337) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11624)

  Source: [mat2.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-325) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11624) · [mat2.h:337](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-337) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11624)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93825e947b21246f).

  <a id="reading-method-capi_93825e947b21246f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11678)

  Transpose mat2 (m) and store result in the same matrix.

  **Call shape [`glm_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11678):**

  ```lm2
  math.linear\cglm\mat2_transpose(input_m)
  ```

  **Implementation in header:** [mat2.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-216) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652)

  Source: [mat2.h:209](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-209) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652) · [mat2.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-216) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_417a4aa4f556ebce).

  <a id="reading-method-capi_417a4aa4f556ebce"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11726)

  Transpose mat2 (mat) and store in mat2 (dest).

  **Call shape [`glm_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11726):**

  ```lm2
  math.linear\cglm\mat2_transpose_to(input_mat input_dest)
  ```

  **Implementation in header:** [mat2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-196) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688)

  Source: [mat2.h:188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-188) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688) · [mat2.h:196](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-196) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6da6653c48598bc3).

  <a id="reading-method-capi_6da6653c48598bc3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L11684)

  Zero out the mat2 (m).

  **Call shape [`glm_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L11684):**

  ```lm2
  math.linear\cglm\mat2_zero(input_m)
  ```

  **Implementation in header:** [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652)

  Source: [mat2.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-126) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652) · [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e4f19bf58330250b).

  <a id="reading-method-capi_e4f19bf58330250b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L11693)

  **Call shape [`glmc_mat2_copy`](../../docs/core_catalog/bindings/math.lm2#L11693):**

  ```lm2
  math.linear\cglm\glmc_mat2_copy(input_mat input_dest)
  ```

  **C implementation:** [mat2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-19)

  Source: [mat2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-22) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688) · [mat2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7bd561aa40736ac).

  <a id="reading-method-capi_b7bd561aa40736ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11629)

  **Call shape [`glmc_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11629):**

  ```lm2
  math.linear\cglm\glmc_mat2_det(input_m)
  ```

  **C implementation:** [mat2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-91)

  Source: [mat2.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-74) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11624) · [mat2.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af4afefffc387157).

  <a id="reading-method-capi_af4afefffc387157"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L11656)

  **Call shape [`glmc_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L11656):**

  ```lm2
  math.linear\cglm\glmc_mat2_identity(input_m)
  ```

  **C implementation:** [mat2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-25)

  Source: [mat2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-26) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652) · [mat2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_adeac3dd48300e22).

  <a id="reading-method-capi_adeac3dd48300e22"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15385)

  **Call shape [`glmc_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15385):**

  ```lm2
  math.linear\cglm\glmc_mat2_identity_array(input_mats input_count)
  ```

  **C implementation:** [mat2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-31)

  Source: [mat2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-30) · [LMX adapter: math.lm2:15379](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15379) · [mat2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_83f9238c645af402).

  <a id="reading-method-capi_83f9238c645af402"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11699)

  **Call shape [`glmc_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11699):**

  ```lm2
  math.linear\cglm\glmc_mat2_inv(input_mat input_dest)
  ```

  **C implementation:** [mat2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-73)

  Source: [mat2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-58) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688) · [mat2.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_874ac504dc20b2d7).

  <a id="reading-method-capi_874ac504dc20b2d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L12810)

  **Call shape [`glmc_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L12810):**

  ```lm2
  math.linear\cglm\glmc_mat2_make(input_src input_dest)
  ```

  **C implementation:** [mat2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-13)

  Source: [mat2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-18) · [LMX adapter: math.lm2:12804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12804) · [mat2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a3a5e692150c5595).

  <a id="reading-method-capi_a3a5e692150c5595"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11612)

  **Call shape [`glmc_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11612):**

  ```lm2
  math.linear\cglm\glmc_mat2_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-43)

  Source: [mat2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-38) · [LMX adapter: math.lm2:11606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11606) · [mat2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_438a6c54540ced63).

  <a id="reading-method-capi_438a6c54540ced63"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15404)

  **Call shape [`glmc_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15404):**

  ```lm2
  math.linear\cglm\glmc_mat2_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-49)

  Source: [mat2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-42) · [LMX adapter: math.lm2:15397](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15397) · [mat2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93990afef9a656a3).

  <a id="reading-method-capi_93990afef9a656a3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19703)

  **Call shape [`glmc_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19703):**

  ```lm2
  math.linear\cglm\glmc_mat2_rmc(input_r input_m input_c)
  ```

  **C implementation:** [mat2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-103)

  Source: [mat2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-78) · [LMX adapter: math.lm2:19694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19694) · [mat2.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9be60d9dea4dafb3).

  <a id="reading-method-capi_9be60d9dea4dafb3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15328)

  **Call shape [`glmc_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15328):**

  ```lm2
  math.linear\cglm\glmc_mat2_scale(input_m input_s)
  ```

  **C implementation:** [mat2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-67)

  Source: [mat2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-54) · [LMX adapter: math.lm2:15322](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15322) · [mat2.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0eaec5229288133e).

  <a id="reading-method-capi_0eaec5229288133e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15347)

  **Call shape [`glmc_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15347):**

  ```lm2
  math.linear\cglm\glmc_mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **C implementation:** [mat2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-79)

  Source: [mat2.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-62) · [LMX adapter: math.lm2:15340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15340) · [mat2.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36b586c2af6f5616).

  <a id="reading-method-capi_36b586c2af6f5616"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15366)

  **Call shape [`glmc_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15366):**

  ```lm2
  math.linear\cglm\glmc_mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **C implementation:** [mat2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-85)

  Source: [mat2.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-66) · [LMX adapter: math.lm2:15359](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15359) · [mat2.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a52d6324415fd947).

  <a id="reading-method-capi_a52d6324415fd947"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11634)

  **Call shape [`glmc_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11634):**

  ```lm2
  math.linear\cglm\glmc_mat2_trace(input_m)
  ```

  **C implementation:** [mat2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-97)

  Source: [mat2.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-70) · [LMX adapter: math.lm2:11624](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11624) · [mat2.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aefa6e6f419d2bf).

  <a id="reading-method-capi_9aefa6e6f419d2bf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11661)

  **Call shape [`glmc_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11661):**

  ```lm2
  math.linear\cglm\glmc_mat2_transpose(input_m)
  ```

  **C implementation:** [mat2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-61)

  Source: [mat2.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-50) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652) · [mat2.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0494805f5214cfd3).

  <a id="reading-method-capi_0494805f5214cfd3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11705)

  **Call shape [`glmc_mat2_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11705):**

  ```lm2
  math.linear\cglm\glmc_mat2_transpose_to(input_mat input_dest)
  ```

  **C implementation:** [mat2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-55)

  Source: [mat2.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-46) · [LMX adapter: math.lm2:11688](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11688) · [mat2.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d1a203f86ec8e9d).

  <a id="reading-method-capi_8d1a203f86ec8e9d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L11666)

  **Call shape [`glmc_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L11666):**

  ```lm2
  math.linear\cglm\glmc_mat2_zero(input_m)
  ```

  **C implementation:** [mat2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-37)

  Source: [mat2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2.h&lang=en#line-34) · [LMX adapter: math.lm2:11652](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11652) · [mat2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_25fefc31a227158f).

  <a id="reading-method-capi_25fefc31a227158f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L11601)

  Returns mat2s (r) from pointer (src).

  **Result:** [out] r   constructed mat2s from raw pointer

  **Call shape [`glms_mat2_`](../../docs/core_catalog/bindings/math.lm2#L11601):**

  ```lm2
  math.linear\cglm\glms_mat2_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (14)</summary>

  - [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-57) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-81) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-95) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-111) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-148) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-162) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-176) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-189) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-205) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-220) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-234) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-250) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)
  - [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-270) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)

  </details>

  Source: [mat2.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-49) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593) · [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-57) · [LMX adapter: math.lm2:11593](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11593)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b59347749de576ef).

  <a id="reading-method-capi_b59347749de576ef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11760)

  **Call shape [`glms_mat2_det`](../../docs/core_catalog/bindings/math.lm2#L11760):**

  ```lm2
  math.linear\cglm\glms_mat2_det(input_m)
  ```

  **Implementation in header:** [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-234) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11755)

  Source: [mat2.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-234) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11755) · [mat2.h:228](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-228) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11755)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c0cfff768c4a8079).

  <a id="reading-method-capi_c0cfff768c4a8079"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L23828)

  **Call shape [`glms_mat2_identity`](../../docs/core_catalog/bindings/math.lm2#L23828):**

  ```lm2
  math.linear\cglm\glms_mat2_identity()
  ```

  **Implementation in header:** [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-81) · [LMX adapter: math.lm2:23823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23823)

  Source: [mat2.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-81) · [LMX adapter: math.lm2:23823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23823)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0942bffae92199d7).

  <a id="reading-method-capi_0942bffae92199d7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15462)

  **Call shape [`glms_mat2_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15462):**

  ```lm2
  math.linear\cglm\glms_mat2_identity_array(input_mats input_count)
  ```

  **Implementation in header:** [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-95) · [LMX adapter: math.lm2:15454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15454)

  Source: [mat2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-95) · [LMX adapter: math.lm2:15454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15454) · [mat2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-91) · [LMX adapter: math.lm2:15454](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15454)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b80bc6bdb72d3021).

  <a id="reading-method-capi_b80bc6bdb72d3021"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11736)

  **Call shape [`glms_mat2_inv`](../../docs/core_catalog/bindings/math.lm2#L11736):**

  ```lm2
  math.linear\cglm\glms_mat2_inv(input_m)
  ```

  **Implementation in header:** [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-189) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11731)

  Source: [mat2.h:189](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-189) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11731) · [mat2.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-184) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11731)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f10b30359ae66aa1).

  <a id="reading-method-capi_f10b30359ae66aa1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L8667)

  **Call shape [`glms_mat2_make`](../../docs/core_catalog/bindings/math.lm2#L8667):**

  ```lm2
  math.linear\cglm\glms_mat2_make(input_src)
  ```

  **Implementation in header:** [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-57) · [LMX adapter: math.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8661)

  Source: [mat2.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-57) · [LMX adapter: math.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8661) · [mat2.h:52](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-52) · [LMX adapter: math.lm2:8661](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8661)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a8ccfbc01c91d9ac).

  <a id="reading-method-capi_a8ccfbc01c91d9ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11751)

  **Call shape [`glms_mat2_mul`](../../docs/core_catalog/bindings/math.lm2#L11751):**

  ```lm2
  math.linear\cglm\glms_mat2_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:11745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11745)

  Source: [mat2.h:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-133) · [LMX adapter: math.lm2:11745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11745) · [mat2.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-127) · [LMX adapter: math.lm2:11745](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11745)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c79adfab5cd4d3f2).

  <a id="reading-method-capi_c79adfab5cd4d3f2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15475)

  **Call shape [`glms_mat2_mulv`](../../docs/core_catalog/bindings/math.lm2#L15475):**

  ```lm2
  math.linear\cglm\glms_mat2_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-148) · [LMX adapter: math.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15467)

  Source: [mat2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-148) · [LMX adapter: math.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15467) · [mat2.h:142](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-142) · [LMX adapter: math.lm2:15467](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15467)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9aeb644e7b519a05).

  <a id="reading-method-capi_9aeb644e7b519a05"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19971)

  **Call shape [`glms_mat2_rmc`](../../docs/core_catalog/bindings/math.lm2#L19971):**

  ```lm2
  math.linear\cglm\glms_mat2_rmc(input_r input_m input_c)
  ```

  **Implementation in header:** [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-270) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19960)

  Source: [mat2.h:270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-270) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19960) · [mat2.h:264](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-264) · [LMX adapter: math.lm2:19960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19960)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aef56ae6006b93bb).

  <a id="reading-method-capi_aef56ae6006b93bb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15424)

  **Call shape [`glms_mat2_scale`](../../docs/core_catalog/bindings/math.lm2#L15424):**

  ```lm2
  math.linear\cglm\glms_mat2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-176) · [LMX adapter: math.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15417)

  Source: [mat2.h:176](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-176) · [LMX adapter: math.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15417) · [mat2.h:170](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-170) · [LMX adapter: math.lm2:15417](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15417)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3e496a98d01c783).

  <a id="reading-method-capi_f3e496a98d01c783"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15437)

  **Call shape [`glms_mat2_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15437):**

  ```lm2
  math.linear\cglm\glms_mat2_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-205) · [LMX adapter: math.lm2:15429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15429)

  Source: [mat2.h:205](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-205) · [LMX adapter: math.lm2:15429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15429) · [mat2.h:199](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-199) · [LMX adapter: math.lm2:15429](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15429)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f62c04dd8d9e8721).

  <a id="reading-method-capi_f62c04dd8d9e8721"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15449)

  **Call shape [`glms_mat2_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15449):**

  ```lm2
  math.linear\cglm\glms_mat2_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-220) · [LMX adapter: math.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15441)

  Source: [mat2.h:220](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-220) · [LMX adapter: math.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15441) · [mat2.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-213) · [LMX adapter: math.lm2:15441](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15441)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5fbf08b23d9bcb94).

  <a id="reading-method-capi_5fbf08b23d9bcb94"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11765)

  **Call shape [`glms_mat2_trace`](../../docs/core_catalog/bindings/math.lm2#L11765):**

  ```lm2
  math.linear\cglm\glms_mat2_trace(input_m)
  ```

  **Implementation in header:** [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-250) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11755)

  Source: [mat2.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-250) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11755) · [mat2.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-244) · [LMX adapter: math.lm2:11755](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11755)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1f48a405ab94c12).

  <a id="reading-method-capi_b1f48a405ab94c12"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11741)

  **Call shape [`glms_mat2_transpose`](../../docs/core_catalog/bindings/math.lm2#L11741):**

  ```lm2
  math.linear\cglm\glms_mat2_transpose(input_m)
  ```

  **Implementation in header:** [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-162) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11731)

  Source: [mat2.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-162) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11731) · [mat2.h:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-157) · [LMX adapter: math.lm2:11731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11731)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7f60f74d1b29d98d).

  <a id="reading-method-capi_7f60f74d1b29d98d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L23833)

  **Call shape [`glms_mat2_zero`](../../docs/core_catalog/bindings/math.lm2#L23833):**

  ```lm2
  math.linear\cglm\glms_mat2_zero()
  ```

  **Implementation in header:** [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-111) · [LMX adapter: math.lm2:23823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23823)

  Source: [mat2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2.h&lang=en#line-111) · [LMX adapter: math.lm2:23823](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23823)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bd7873c62219cc3e).

  <a id="reading-method-capi_bd7873c62219cc3e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

<a id="family-rectangular"></a>
### Rectangular matrices

| Arguments | Meaning and use |
| --- | --- |
| `m`, `src`, `m1`, `m2` | cglm matrices store columns: `matCxR` contains C columns of R elements. For `m1 × m2`, the first matrix’s column count equals the second matrix’s row count. |
| `dest` | Storage of the appropriate result size. `glms_*` returns a matrix structure by value; transposition without a separate destination modifies the input square matrix. |
| `v`, `s` | `v` is the input vector, `s` the scale; `last` supplies the fourth component when multiplying a vec3 by a mat4. |

- [`math.linear\mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11796)

  Copy mat2x3 (src) to mat2x3 (dest).

  **Call shape [`glm_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11796):**

  ```lm2
  math.linear\cglm\mat2x3_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat2x3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-41) · [LMX adapter: math.lm2:11784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11784)

  Source: [mat2x3.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-33) · [LMX adapter: math.lm2:11784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11784) · [mat2x3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-41) · [LMX adapter: math.lm2:11784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11784)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_7cc26f4f38d5d23d).

  <a id="reading-method-capi_7cc26f4f38d5d23d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L12835)

  Create mat2x3 (dest) from pointer (src).

  **Call shape [`glm_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L12835):**

  ```lm2
  math.linear\cglm\mat2x3_make(input_src input_dest)
  ```

  **Implementation in header:** [mat2x3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-66) · [LMX adapter: math.lm2:12822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12822)

  Source: [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-58) · [LMX adapter: math.lm2:12822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12822) · [mat2x3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-66) · [LMX adapter: math.lm2:12822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12822)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_00d63175fe8b9701).

  <a id="reading-method-capi_00d63175fe8b9701"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15532)

  Multiply mat2x3 (m1) by mat3x2 (m2) and store in mat3 (dest).

  **Upstream example:**

  ```c
  glm_mat2x3_mul(mat2x3, mat3x2, mat3);
  ```

  **Call shape [`glm_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15532):**

  ```lm2
  math.linear\cglm\mat2x3_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat2x3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-89) · [LMX adapter: math.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15516)

  Source: [mat2x3.h:76](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-76) · [LMX adapter: math.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15516) · [mat2x3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-89) · [LMX adapter: math.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15516)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0fab656baeaa16c6).

  <a id="reading-method-capi_0fab656baeaa16c6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15553)

  Multiply mat2x3 (m) by vec2 (v) and store in vec3 (dest).

  **Call shape [`glm_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15553):**

  ```lm2
  math.linear\cglm\mat2x3_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat2x3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-119) · [LMX adapter: math.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15537)

  Source: [mat2x3.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-110) · [LMX adapter: math.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15537) · [mat2x3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-119) · [LMX adapter: math.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15537)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b7fbd0e718f30184).

  <a id="reading-method-capi_b7fbd0e718f30184"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15493)

  Multiply mat2x3 (m) by scalar constant (s).

  **Call shape [`glm_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15493):**

  ```lm2
  math.linear\cglm\mat2x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2x3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-149) · [LMX adapter: math.lm2:15480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15480)

  Source: [mat2x3.h:141](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-141) · [LMX adapter: math.lm2:15480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15480) · [mat2x3.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-149) · [LMX adapter: math.lm2:15480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15480)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c86efd9320dfe1ed).

  <a id="reading-method-capi_c86efd9320dfe1ed"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L15511)

  Transpose mat2x3 (src) and store in mat3x2 (dest).

  **Call shape [`glm_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L15511):**

  ```lm2
  math.linear\cglm\mat2x3_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat2x3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-135) · [LMX adapter: math.lm2:15498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15498)

  Source: [mat2x3.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-127) · [LMX adapter: math.lm2:15498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15498) · [mat2x3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-135) · [LMX adapter: math.lm2:15498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15498)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aacbab178783b73e).

  <a id="reading-method-capi_aacbab178783b73e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11780)

  Zero out the mat2x3 (m).

  **Call shape [`glm_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11780):**

  ```lm2
  math.linear\cglm\mat2x3_zero(input_m)
  ```

  **Implementation in header:** [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-53) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11770)

  Source: [mat2x3.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-46) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11770) · [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x3.h&lang=en#line-53) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11770)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_395fc787ae547083).

  <a id="reading-method-capi_395fc787ae547083"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L11837)

  Copy mat2x4 (src) to mat2x4 (dest).

  **Call shape [`glm_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L11837):**

  ```lm2
  math.linear\cglm\mat2x4_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-42) · [LMX adapter: math.lm2:11825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11825)

  Source: [mat2x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-34) · [LMX adapter: math.lm2:11825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11825) · [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-42) · [LMX adapter: math.lm2:11825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11825)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_869965dbef194194).

  <a id="reading-method-capi_869965dbef194194"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L12853)

  Create mat2x4 (dest) from pointer (src).

  **Call shape [`glm_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L12853):**

  ```lm2
  math.linear\cglm\mat2x4_make(input_src input_dest)
  ```

  **Implementation in header:** [mat2x4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-67) · [LMX adapter: math.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12840)

  Source: [mat2x4.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-59) · [LMX adapter: math.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12840) · [mat2x4.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-67) · [LMX adapter: math.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12840)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_63e37dea0c3b288f).

  <a id="reading-method-capi_63e37dea0c3b288f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15650)

  Multiply mat2x4 (m1) by mat4x2 (m2) and store in mat4 (dest).

  **Upstream example:**

  ```c
  glm_mat2x4_mul(mat2x4, mat4x2, mat4);
  ```

  **Call shape [`glm_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15650):**

  ```lm2
  math.linear\cglm\mat2x4_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15634)

  Source: [mat2x4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-79) · [LMX adapter: math.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15634) · [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15634)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1cef7bab150ea43c).

  <a id="reading-method-capi_1cef7bab150ea43c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15671)

  Multiply mat2x4 (m) by vec2 (v) and store in vec4 (dest).

  **Call shape [`glm_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15671):**

  ```lm2
  math.linear\cglm\mat2x4_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat2x4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-131) · [LMX adapter: math.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15655)

  Source: [mat2x4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-122) · [LMX adapter: math.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15655) · [mat2x4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-131) · [LMX adapter: math.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15655)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8cdf0a3cc5a8a11).

  <a id="reading-method-capi_c8cdf0a3cc5a8a11"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15611)

  Multiply mat2x4 (m) by scalar constant (s).

  **Call shape [`glm_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15611):**

  ```lm2
  math.linear\cglm\mat2x4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-163) · [LMX adapter: math.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15598)

  Source: [mat2x4.h:155](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-155) · [LMX adapter: math.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15598) · [mat2x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-163) · [LMX adapter: math.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15598)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0a8b65f7a27230f0).

  <a id="reading-method-capi_0a8b65f7a27230f0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L15629)

  Transpose mat2x4 (src) and store in mat4x2 (dest).

  **Call shape [`glm_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L15629):**

  ```lm2
  math.linear\cglm\mat2x4_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat2x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-148) · [LMX adapter: math.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15616)

  Source: [mat2x4.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-140) · [LMX adapter: math.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15616) · [mat2x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-148) · [LMX adapter: math.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15616)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e832cbec0397df7).

  <a id="reading-method-capi_2e832cbec0397df7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L11821)

  Zero out the mat2x4 (m).

  **Call shape [`glm_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L11821):**

  ```lm2
  math.linear\cglm\mat2x4_zero(input_m)
  ```

  **Implementation in header:** [mat2x4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-54) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11811)

  Source: [mat2x4.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-47) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11811) · [mat2x4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat2x4.h&lang=en#line-54) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11811)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a45618ea874ad5ea).

  <a id="reading-method-capi_a45618ea874ad5ea"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12086)

  Copy mat3x2 (src) to mat3x2 (dest).

  **Call shape [`glm_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12086):**

  ```lm2
  math.linear\cglm\mat3x2_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat3x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-41) · [LMX adapter: math.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12074)

  Source: [mat3x2.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-33) · [LMX adapter: math.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12074) · [mat3x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-41) · [LMX adapter: math.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12074)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c15e5a293fd5fea9).

  <a id="reading-method-capi_c15e5a293fd5fea9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L12889)

  Create mat3x2 (dest) from pointer (src).

  **Call shape [`glm_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L12889):**

  ```lm2
  math.linear\cglm\mat3x2_make(input_src input_dest)
  ```

  **Implementation in header:** [mat3x2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-67) · [LMX adapter: math.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12876)

  Source: [mat3x2.h:59](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-59) · [LMX adapter: math.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12876) · [mat3x2.h:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-67) · [LMX adapter: math.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12876)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fd2ca841b95b3ad1).

  <a id="reading-method-capi_fd2ca841b95b3ad1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16342)

  Multiply mat3x2 (m1) by mat2x3 (m2) and store in mat2 (dest).

  **Upstream example:**

  ```c
  glm_mat3x2_mul(mat3x2, mat2x3, mat2);
  ```

  **Call shape [`glm_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16342):**

  ```lm2
  math.linear\cglm\mat3x2_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat3x2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-91) · [LMX adapter: math.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16326)

  Source: [mat3x2.h:78](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-78) · [LMX adapter: math.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16326) · [mat3x2.h:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-91) · [LMX adapter: math.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16326)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4e42a53e227ec464).

  <a id="reading-method-capi_4e42a53e227ec464"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16363)

  Multiply mat3x2 (m) by vec3 (v) and store in vec2 (dest).

  **Call shape [`glm_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16363):**

  ```lm2
  math.linear\cglm\mat3x2_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-115) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16347)

  Source: [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-106) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16347) · [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-115) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16347)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3eaa33fd789add7c).

  <a id="reading-method-capi_3eaa33fd789add7c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16303)

  Multiply mat3x2 (m) by scalar constant (s).

  **Call shape [`glm_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16303):**

  ```lm2
  math.linear\cglm\mat3x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3x2.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-143) · [LMX adapter: math.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16290)

  Source: [mat3x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-135) · [LMX adapter: math.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16290) · [mat3x2.h:143](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-143) · [LMX adapter: math.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16290)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_18c603244b1e8e81).

  <a id="reading-method-capi_18c603244b1e8e81"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16321)

  Transpose mat3x2 (src) and store in mat2x3 (dest).

  **Call shape [`glm_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16321):**

  ```lm2
  math.linear\cglm\mat3x2_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat3x2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-130) · [LMX adapter: math.lm2:16308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16308)

  Source: [mat3x2.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-122) · [LMX adapter: math.lm2:16308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16308) · [mat3x2.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-130) · [LMX adapter: math.lm2:16308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16308)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91ebee91f687a369).

  <a id="reading-method-capi_91ebee91f687a369"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12070)

  Zero out the mat3x2 (m).

  **Call shape [`glm_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12070):**

  ```lm2
  math.linear\cglm\mat3x2_zero(input_m)
  ```

  **Implementation in header:** [mat3x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-54) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12060)

  Source: [mat3x2.h:47](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-47) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12060) · [mat3x2.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x2.h&lang=en#line-54) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12060)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91b9951f82e50e3d).

  <a id="reading-method-capi_91b9951f82e50e3d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12127)

  Copy mat3x4 (src) to mat3x4 (dest).

  **Call shape [`glm_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12127):**

  ```lm2
  math.linear\cglm\mat3x4_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat3x4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-43) · [LMX adapter: math.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12115)

  Source: [mat3x4.h:35](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-35) · [LMX adapter: math.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12115) · [mat3x4.h:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-43) · [LMX adapter: math.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54a95d67d2df790f).

  <a id="reading-method-capi_54a95d67d2df790f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L12907)

  Create mat3x4 (dest) from pointer (src).

  **Call shape [`glm_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L12907):**

  ```lm2
  math.linear\cglm\mat3x4_make(input_src input_dest)
  ```

  **Implementation in header:** [mat3x4.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-69) · [LMX adapter: math.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12894)

  Source: [mat3x4.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-61) · [LMX adapter: math.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12894) · [mat3x4.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-69) · [LMX adapter: math.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12894)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_077fd918ec3c7545).

  <a id="reading-method-capi_077fd918ec3c7545"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16460)

  Multiply mat3x4 (m1) by mat4x3 (m2) and store in mat4 (dest).

  **Upstream example:**

  ```c
  glm_mat3x4_mul(mat3x4, mat4x3, mat4);
  ```

  **Call shape [`glm_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16460):**

  ```lm2
  math.linear\cglm\mat3x4_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat3x4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-99) · [LMX adapter: math.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16444)

  Source: [mat3x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-86) · [LMX adapter: math.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16444) · [mat3x4.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-99) · [LMX adapter: math.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16444)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_758ee3a8a1f096e3).

  <a id="reading-method-capi_758ee3a8a1f096e3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16481)

  Multiply mat3x4 (m) by vec3 (v) and store in vec4 (dest).

  **Call shape [`glm_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16481):**

  ```lm2
  math.linear\cglm\mat3x4_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat3x4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-139) · [LMX adapter: math.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16465)

  Source: [mat3x4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-130) · [LMX adapter: math.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16465) · [mat3x4.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-139) · [LMX adapter: math.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16465)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_54f06cf25474b22b).

  <a id="reading-method-capi_54f06cf25474b22b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16421)

  Multiply mat3x4 (m) by scalar constant (s).

  **Call shape [`glm_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16421):**

  ```lm2
  math.linear\cglm\mat3x4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3x4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-171) · [LMX adapter: math.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16408)

  Source: [mat3x4.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-163) · [LMX adapter: math.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16408) · [mat3x4.h:171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-171) · [LMX adapter: math.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16408)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66d66bfd0db850cb).

  <a id="reading-method-capi_66d66bfd0db850cb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16439)

  Transpose mat3x4 (src) and store in mat4x3 (dest).

  **Call shape [`glm_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16439):**

  ```lm2
  math.linear\cglm\mat3x4_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat3x4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-156) · [LMX adapter: math.lm2:16426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16426)

  Source: [mat3x4.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-148) · [LMX adapter: math.lm2:16426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16426) · [mat3x4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-156) · [LMX adapter: math.lm2:16426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16426)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9bf341b899f730c8).

  <a id="reading-method-capi_9bf341b899f730c8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12111)

  Zero out the mat3x4 (m).

  **Call shape [`glm_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12111):**

  ```lm2
  math.linear\cglm\mat3x4_zero(input_m)
  ```

  **Implementation in header:** [mat3x4.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-56) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12101)

  Source: [mat3x4.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-49) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12101) · [mat3x4.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3x4.h&lang=en#line-56) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12101)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ec1da40543064d67).

  <a id="reading-method-capi_ec1da40543064d67"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12748)

  Copy mat4x2 (src) to mat4x2 (dest).

  **Call shape [`glm_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12748):**

  ```lm2
  math.linear\cglm\mat4x2_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat4x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-41) · [LMX adapter: math.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12736)

  Source: [mat4x2.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-33) · [LMX adapter: math.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12736) · [mat4x2.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-41) · [LMX adapter: math.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12736)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5b88cdb54d7bed9d).

  <a id="reading-method-capi_5b88cdb54d7bed9d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L12943)

  Create mat4x2 (dest) from pointer (src).

  **Call shape [`glm_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L12943):**

  ```lm2
  math.linear\cglm\mat4x2_make(input_src input_dest)
  ```

  **Implementation in header:** [mat4x2.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-68) · [LMX adapter: math.lm2:12930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12930)

  Source: [mat4x2.h:60](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-60) · [LMX adapter: math.lm2:12930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12930) · [mat4x2.h:68](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-68) · [LMX adapter: math.lm2:12930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12930)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5d4357ff05246cad).

  <a id="reading-method-capi_5d4357ff05246cad"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19124)

  Multiply mat4x2 (m1) by mat2x4 (m2) and store in mat2 (dest).

  **Upstream example:**

  ```c
  glm_mat4x2_mul(mat4x2, mat2x4, mat2);
  ```

  **Call shape [`glm_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19124):**

  ```lm2
  math.linear\cglm\mat4x2_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat4x2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-95) · [LMX adapter: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19108)

  Source: [mat4x2.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-82) · [LMX adapter: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19108) · [mat4x2.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-95) · [LMX adapter: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19108)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_291e523f41d01abf).

  <a id="reading-method-capi_291e523f41d01abf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19145)

  Multiply mat4x2 (m) by vec4 (v) and store in vec2 (dest).

  **Call shape [`glm_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19145):**

  ```lm2
  math.linear\cglm\mat4x2_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat4x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-120) · [LMX adapter: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19129)

  Source: [mat4x2.h:111](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-111) · [LMX adapter: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19129) · [mat4x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-120) · [LMX adapter: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19129)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4fa55b78f0157dc8).

  <a id="reading-method-capi_4fa55b78f0157dc8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19081)

  Multiply mat4x2 (m) by scalar constant (s).

  **Call shape [`glm_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19081):**

  ```lm2
  math.linear\cglm\mat4x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-148) · [LMX adapter: math.lm2:19068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19068)

  Source: [mat4x2.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-140) · [LMX adapter: math.lm2:19068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19068) · [mat4x2.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-148) · [LMX adapter: math.lm2:19068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19068)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_21c4411e6101f384).

  <a id="reading-method-capi_21c4411e6101f384"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19093)

  Transpose mat4x2 (src) and store in mat2x4 (dest).

  **Call shape [`glm_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19093):**

  ```lm2
  math.linear\cglm\mat4x2_transpose(input_m input_dest)
  ```

  **Implementation in header:** [mat4x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-135) · [LMX adapter: math.lm2:19086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19086)

  Source: [mat4x2.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-127) · [LMX adapter: math.lm2:19086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19086) · [mat4x2.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-135) · [LMX adapter: math.lm2:19086](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19086)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd9049287cd943c3).

  <a id="reading-method-capi_dd9049287cd943c3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12732)

  Zero out the mat4x2 (m).

  **Call shape [`glm_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12732):**

  ```lm2
  math.linear\cglm\mat4x2_zero(input_m)
  ```

  **Implementation in header:** [mat4x2.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-55) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12722)

  Source: [mat4x2.h:48](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-48) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12722) · [mat4x2.h:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x2.h&lang=en#line-55) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12722)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57c81069eca5413e).

  <a id="reading-method-capi_57c81069eca5413e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12789)

  Copy mat4x3 (src) to mat4x3 (dest).

  **Call shape [`glm_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12789):**

  ```lm2
  math.linear\cglm\mat4x3_copy(input_src input_dest)
  ```

  **Implementation in header:** [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-42) · [LMX adapter: math.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12777)

  Source: [mat4x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-34) · [LMX adapter: math.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12777) · [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-42) · [LMX adapter: math.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12777)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d893df9b900af85c).

  <a id="reading-method-capi_d893df9b900af85c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L12961)

  Create mat4x3 (dest) from pointer (src).

  **Call shape [`glm_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L12961):**

  ```lm2
  math.linear\cglm\mat4x3_make(input_src input_dest)
  ```

  **Implementation in header:** [mat4x3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-69) · [LMX adapter: math.lm2:12948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12948)

  Source: [mat4x3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-61) · [LMX adapter: math.lm2:12948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12948) · [mat4x3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-69) · [LMX adapter: math.lm2:12948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12948)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d7d74ae6dd7d88bd).

  <a id="reading-method-capi_d7d74ae6dd7d88bd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19242)

  Multiply mat4x3 (m1) by mat3x4 (m2) and store in mat3 (dest).

  **Upstream example:**

  ```c
  glm_mat4x3_mul(mat4x3, mat3x4, mat3);
  ```

  **Call shape [`glm_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19242):**

  ```lm2
  math.linear\cglm\mat4x3_mul(input_m1 input_m2 input_dest)
  ```

  **Implementation in header:** [mat4x3.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-100) · [LMX adapter: math.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19226)

  Source: [mat4x3.h:87](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-87) · [LMX adapter: math.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19226) · [mat4x3.h:100](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-100) · [LMX adapter: math.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19226)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed22010a4e210767).

  <a id="reading-method-capi_ed22010a4e210767"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19263)

  Multiply mat4x3 (m) by vec4 (v) and store in vec3 (dest).

  **Call shape [`glm_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19263):**

  ```lm2
  math.linear\cglm\mat4x3_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat4x3.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-132) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  Source: [mat4x3.h:123](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-123) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247) · [mat4x3.h:132](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-132) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a7ee84123b7a17a).

  <a id="reading-method-capi_6a7ee84123b7a17a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19203)

  Multiply mat4x3 (m) by scalar constant (s).

  **Call shape [`glm_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19203):**

  ```lm2
  math.linear\cglm\mat4x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4x3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-162) · [LMX adapter: math.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19190)

  Source: [mat4x3.h:154](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-154) · [LMX adapter: math.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19190) · [mat4x3.h:162](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-162) · [LMX adapter: math.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19190)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c8cce4fac7dbcd63).

  <a id="reading-method-capi_c8cce4fac7dbcd63"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19221)

  Transpose mat4x3 (src) and store in mat3x4 (dest).

  **Call shape [`glm_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19221):**

  ```lm2
  math.linear\cglm\mat4x3_transpose(input_src input_dest)
  ```

  **Implementation in header:** [mat4x3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-148) · [LMX adapter: math.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19208)

  Source: [mat4x3.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-140) · [LMX adapter: math.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19208) · [mat4x3.h:148](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-148) · [LMX adapter: math.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19208)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a55863dd00667228).

  <a id="reading-method-capi_a55863dd00667228"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12773)

  Zero out the mat4x3 (m).

  **Call shape [`glm_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12773):**

  ```lm2
  math.linear\cglm\mat4x3_zero(input_m)
  ```

  **Implementation in header:** [mat4x3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-56) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12763)

  Source: [mat4x3.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-49) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12763) · [mat4x3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4x3.h&lang=en#line-56) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12763)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_59ccb4fad49c69d4).

  <a id="reading-method-capi_59ccb4fad49c69d4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11789)

  **Call shape [`glmc_mat2x3_copy`](../../docs/core_catalog/bindings/math.lm2#L11789):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_copy(input_src input_dest)
  ```

  **C implementation:** [mat2x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-13)

  Source: [mat2x3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-18) · [LMX adapter: math.lm2:11784](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11784) · [mat2x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_671769b4484fe302).

  <a id="reading-method-capi_671769b4484fe302"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L12828)

  **Call shape [`glmc_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L12828):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_make(input_src input_dest)
  ```

  **C implementation:** [mat2x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-25)

  Source: [mat2x3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-26) · [LMX adapter: math.lm2:12822](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12822) · [mat2x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_91512155a8df7e99).

  <a id="reading-method-capi_91512155a8df7e99"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15524)

  **Call shape [`glmc_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15524):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat2x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-31)

  Source: [mat2x3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-30) · [LMX adapter: math.lm2:15516](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15516) · [mat2x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e746da63cc56c528).

  <a id="reading-method-capi_e746da63cc56c528"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15545)

  **Call shape [`glmc_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15545):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat2x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-37)

  Source: [mat2x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-34) · [LMX adapter: math.lm2:15537](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15537) · [mat2x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dcec8ccb272f8df4).

  <a id="reading-method-capi_dcec8ccb272f8df4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15486)

  **Call shape [`glmc_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15486):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_scale(input_m input_s)
  ```

  **C implementation:** [mat2x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-49)

  Source: [mat2x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-42) · [LMX adapter: math.lm2:15480](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15480) · [mat2x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d4880231784e246e).

  <a id="reading-method-capi_d4880231784e246e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L15504)

  **Call shape [`glmc_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L15504):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_transpose(input_src input_dest)
  ```

  **C implementation:** [mat2x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-43)

  Source: [mat2x3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-38) · [LMX adapter: math.lm2:15498](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15498) · [mat2x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c965d24fddeb85e).

  <a id="reading-method-capi_8c965d24fddeb85e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11774)

  **Call shape [`glmc_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L11774):**

  ```lm2
  math.linear\cglm\glmc_mat2x3_zero(input_m)
  ```

  **C implementation:** [mat2x3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x3.c&lang=en#line-19)

  Source: [mat2x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-22) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11770) · [mat2x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x3.h&lang=en#line-22) · [LMX adapter: math.lm2:11770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11770)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_eaeaad4fbcda885f).

  <a id="reading-method-capi_eaeaad4fbcda885f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L11830)

  **Call shape [`glmc_mat2x4_copy`](../../docs/core_catalog/bindings/math.lm2#L11830):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_copy(input_src input_dest)
  ```

  **C implementation:** [mat2x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-13)

  Source: [mat2x4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-18) · [LMX adapter: math.lm2:11825](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11825) · [mat2x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa5ebbcaa355c663).

  <a id="reading-method-capi_aa5ebbcaa355c663"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L12846)

  **Call shape [`glmc_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L12846):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_make(input_src input_dest)
  ```

  **C implementation:** [mat2x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-25)

  Source: [mat2x4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-26) · [LMX adapter: math.lm2:12840](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12840) · [mat2x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2e4523752bef6a3c).

  <a id="reading-method-capi_2e4523752bef6a3c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15642)

  **Call shape [`glmc_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15642):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat2x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-31)

  Source: [mat2x4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-30) · [LMX adapter: math.lm2:15634](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15634) · [mat2x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e5d6bb7d84f4cc6).

  <a id="reading-method-capi_5e5d6bb7d84f4cc6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15663)

  **Call shape [`glmc_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15663):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat2x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-37)

  Source: [mat2x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-34) · [LMX adapter: math.lm2:15655](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15655) · [mat2x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9cf2a3b7153ef35).

  <a id="reading-method-capi_a9cf2a3b7153ef35"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15604)

  **Call shape [`glmc_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15604):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_scale(input_m input_s)
  ```

  **C implementation:** [mat2x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-49)

  Source: [mat2x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-42) · [LMX adapter: math.lm2:15598](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15598) · [mat2x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_26f0c13ff2cb0419).

  <a id="reading-method-capi_26f0c13ff2cb0419"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L15622)

  **Call shape [`glmc_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L15622):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_transpose(input_src input_dest)
  ```

  **C implementation:** [mat2x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-43)

  Source: [mat2x4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-38) · [LMX adapter: math.lm2:15616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15616) · [mat2x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d55d065dede6b89b).

  <a id="reading-method-capi_d55d065dede6b89b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L11815)

  **Call shape [`glmc_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L11815):**

  ```lm2
  math.linear\cglm\glmc_mat2x4_zero(input_m)
  ```

  **C implementation:** [mat2x4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat2x4.c&lang=en#line-19)

  Source: [mat2x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-22) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11811) · [mat2x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat2x4.h&lang=en#line-22) · [LMX adapter: math.lm2:11811](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11811)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4043c6d4619ee746).

  <a id="reading-method-capi_4043c6d4619ee746"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12079)

  **Call shape [`glmc_mat3x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12079):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_copy(input_src input_dest)
  ```

  **C implementation:** [mat3x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-13)

  Source: [mat3x2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-18) · [LMX adapter: math.lm2:12074](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12074) · [mat3x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2ac8bef7b055f18).

  <a id="reading-method-capi_b2ac8bef7b055f18"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L12882)

  **Call shape [`glmc_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L12882):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_make(input_src input_dest)
  ```

  **C implementation:** [mat3x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-25)

  Source: [mat3x2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-26) · [LMX adapter: math.lm2:12876](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12876) · [mat3x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d011905d742796c6).

  <a id="reading-method-capi_d011905d742796c6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16334)

  **Call shape [`glmc_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16334):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat3x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-31)

  Source: [mat3x2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-30) · [LMX adapter: math.lm2:16326](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16326) · [mat3x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e471ed098ed32b06).

  <a id="reading-method-capi_e471ed098ed32b06"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16355)

  **Call shape [`glmc_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16355):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat3x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-37)

  Source: [mat3x2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-34) · [LMX adapter: math.lm2:16347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16347) · [mat3x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6bc94be61280169).

  <a id="reading-method-capi_f6bc94be61280169"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16296)

  **Call shape [`glmc_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16296):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_scale(input_m input_s)
  ```

  **C implementation:** [mat3x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-49)

  Source: [mat3x2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-42) · [LMX adapter: math.lm2:16290](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16290) · [mat3x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_27bb171056f57dae).

  <a id="reading-method-capi_27bb171056f57dae"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16314)

  **Call shape [`glmc_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L16314):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_transpose(input_src input_dest)
  ```

  **C implementation:** [mat3x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-43)

  Source: [mat3x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-38) · [LMX adapter: math.lm2:16308](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16308) · [mat3x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1ff72f0b4bc9f37).

  <a id="reading-method-capi_b1ff72f0b4bc9f37"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12064)

  **Call shape [`glmc_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12064):**

  ```lm2
  math.linear\cglm\glmc_mat3x2_zero(input_m)
  ```

  **C implementation:** [mat3x2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x2.c&lang=en#line-19)

  Source: [mat3x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-22) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12060) · [mat3x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x2.h&lang=en#line-22) · [LMX adapter: math.lm2:12060](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12060)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84abc867bf421ce9).

  <a id="reading-method-capi_84abc867bf421ce9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12120)

  **Call shape [`glmc_mat3x4_copy`](../../docs/core_catalog/bindings/math.lm2#L12120):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_copy(input_src input_dest)
  ```

  **C implementation:** [mat3x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-13)

  Source: [mat3x4.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-18) · [LMX adapter: math.lm2:12115](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12115) · [mat3x4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0c5ccd630d095aec).

  <a id="reading-method-capi_0c5ccd630d095aec"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L12900)

  **Call shape [`glmc_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L12900):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_make(input_src input_dest)
  ```

  **C implementation:** [mat3x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-25)

  Source: [mat3x4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-26) · [LMX adapter: math.lm2:12894](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12894) · [mat3x4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_addf70237b710827).

  <a id="reading-method-capi_addf70237b710827"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16452)

  **Call shape [`glmc_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16452):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat3x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-31)

  Source: [mat3x4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-30) · [LMX adapter: math.lm2:16444](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16444) · [mat3x4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2fb7ecc1b0d45f51).

  <a id="reading-method-capi_2fb7ecc1b0d45f51"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16473)

  **Call shape [`glmc_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16473):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat3x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-37)

  Source: [mat3x4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-34) · [LMX adapter: math.lm2:16465](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16465) · [mat3x4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5c2885b99079cc7).

  <a id="reading-method-capi_a5c2885b99079cc7"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16414)

  **Call shape [`glmc_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16414):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_scale(input_m input_s)
  ```

  **C implementation:** [mat3x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-49)

  Source: [mat3x4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-42) · [LMX adapter: math.lm2:16408](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16408) · [mat3x4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_add4aca5f17ab9c1).

  <a id="reading-method-capi_add4aca5f17ab9c1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16432)

  **Call shape [`glmc_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L16432):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_transpose(input_src input_dest)
  ```

  **C implementation:** [mat3x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-43)

  Source: [mat3x4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-38) · [LMX adapter: math.lm2:16426](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16426) · [mat3x4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4ecd1f023ffcff76).

  <a id="reading-method-capi_4ecd1f023ffcff76"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12105)

  **Call shape [`glmc_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L12105):**

  ```lm2
  math.linear\cglm\glmc_mat3x4_zero(input_m)
  ```

  **C implementation:** [mat3x4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3x4.c&lang=en#line-19)

  Source: [mat3x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-22) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12101) · [mat3x4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3x4.h&lang=en#line-22) · [LMX adapter: math.lm2:12101](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12101)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_57ddd417430eabc6).

  <a id="reading-method-capi_57ddd417430eabc6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12741)

  **Call shape [`glmc_mat4x2_copy`](../../docs/core_catalog/bindings/math.lm2#L12741):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_copy(input_src input_dest)
  ```

  **C implementation:** [mat4x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-13)

  Source: [mat4x2.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-18) · [LMX adapter: math.lm2:12736](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12736) · [mat4x2.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_256c6bc471282264).

  <a id="reading-method-capi_256c6bc471282264"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L12936)

  **Call shape [`glmc_mat4x2_make`](../../docs/core_catalog/bindings/math.lm2#L12936):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_make(input_src input_dest)
  ```

  **C implementation:** [mat4x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-25)

  Source: [mat4x2.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-26) · [LMX adapter: math.lm2:12930](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12930) · [mat4x2.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b4b06746283ae183).

  <a id="reading-method-capi_b4b06746283ae183"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19116)

  **Call shape [`glmc_mat4x2_mul`](../../docs/core_catalog/bindings/math.lm2#L19116):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat4x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-31)

  Source: [mat4x2.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-30) · [LMX adapter: math.lm2:19108](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19108) · [mat4x2.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb841791ecfc10af).

  <a id="reading-method-capi_fb841791ecfc10af"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19137)

  **Call shape [`glmc_mat4x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L19137):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat4x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-37)

  Source: [mat4x2.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-34) · [LMX adapter: math.lm2:19129](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19129) · [mat4x2.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8c6e854fe796cf6f).

  <a id="reading-method-capi_8c6e854fe796cf6f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19074)

  **Call shape [`glmc_mat4x2_scale`](../../docs/core_catalog/bindings/math.lm2#L19074):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_scale(input_m input_s)
  ```

  **C implementation:** [mat4x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-49)

  Source: [mat4x2.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-42) · [LMX adapter: math.lm2:19068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19068) · [mat4x2.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_760b770845e3bd8f).

  <a id="reading-method-capi_760b770845e3bd8f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19103)

  **Call shape [`glmc_mat4x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L19103):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_transpose(input_src input_dest)
  ```

  **C implementation:** [mat4x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-43)

  Source: [mat4x2.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-38) · [LMX adapter: math.lm2:19097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19097) · [mat4x2.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04511c863dd9bd21).

  <a id="reading-method-capi_04511c863dd9bd21"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12726)

  **Call shape [`glmc_mat4x2_zero`](../../docs/core_catalog/bindings/math.lm2#L12726):**

  ```lm2
  math.linear\cglm\glmc_mat4x2_zero(input_m)
  ```

  **C implementation:** [mat4x2.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x2.c&lang=en#line-19)

  Source: [mat4x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-22) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12722) · [mat4x2.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x2.h&lang=en#line-22) · [LMX adapter: math.lm2:12722](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12722)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e16ad93b3d68f4ea).

  <a id="reading-method-capi_e16ad93b3d68f4ea"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12782)

  **Call shape [`glmc_mat4x3_copy`](../../docs/core_catalog/bindings/math.lm2#L12782):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_copy(input_src input_dest)
  ```

  **C implementation:** [mat4x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-13)

  Source: [mat4x3.h:18](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-18) · [LMX adapter: math.lm2:12777](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12777) · [mat4x3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-13)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_baadb54ca976da8e).

  <a id="reading-method-capi_baadb54ca976da8e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L12954)

  **Call shape [`glmc_mat4x3_make`](../../docs/core_catalog/bindings/math.lm2#L12954):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_make(input_src input_dest)
  ```

  **C implementation:** [mat4x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-25)

  Source: [mat4x3.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-26) · [LMX adapter: math.lm2:12948](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12948) · [mat4x3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9fd873cba96338ef).

  <a id="reading-method-capi_9fd873cba96338ef"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19234)

  **Call shape [`glmc_mat4x3_mul`](../../docs/core_catalog/bindings/math.lm2#L19234):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat4x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-31)

  Source: [mat4x3.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-30) · [LMX adapter: math.lm2:19226](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19226) · [mat4x3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6dc8596a9fdbc404).

  <a id="reading-method-capi_6dc8596a9fdbc404"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19255)

  **Call shape [`glmc_mat4x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L19255):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat4x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-37)

  Source: [mat4x3.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-34) · [LMX adapter: math.lm2:19247](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19247) · [mat4x3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5f18bce21b2bd967).

  <a id="reading-method-capi_5f18bce21b2bd967"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19196)

  **Call shape [`glmc_mat4x3_scale`](../../docs/core_catalog/bindings/math.lm2#L19196):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_scale(input_m input_s)
  ```

  **C implementation:** [mat4x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-49)

  Source: [mat4x3.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-42) · [LMX adapter: math.lm2:19190](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19190) · [mat4x3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba4caad737f6e512).

  <a id="reading-method-capi_ba4caad737f6e512"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19214)

  **Call shape [`glmc_mat4x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L19214):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_transpose(input_src input_dest)
  ```

  **C implementation:** [mat4x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-43)

  Source: [mat4x3.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-38) · [LMX adapter: math.lm2:19208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19208) · [mat4x3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b157181eec73afb1).

  <a id="reading-method-capi_b157181eec73afb1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12767)

  **Call shape [`glmc_mat4x3_zero`](../../docs/core_catalog/bindings/math.lm2#L12767):**

  ```lm2
  math.linear\cglm\glmc_mat4x3_zero(input_m)
  ```

  **C implementation:** [mat4x3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4x3.c&lang=en#line-19)

  Source: [mat4x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-22) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12763) · [mat4x3.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4x3.h&lang=en#line-22) · [LMX adapter: math.lm2:12763](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12763)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d19effaa0c0c35bb).

  <a id="reading-method-capi_d19effaa0c0c35bb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L28752)

  Zero out the mat2x3s (dest).

  **Result:** [out] dest constructed mat2x3s from raw pointer

  **Call shape [`glms_mat2x3_`](../../docs/core_catalog/bindings/math.lm2#L28752):**

  ```lm2
  math.linear\cglm\glms_mat2x3_(input_arg1)
  ```

  <a id="worked-capi_2fba5cb08feb3572"></a>
  **LMX example · `glms_mat2x3_`**

  Collect the inputs of `glms_mat2x3_` in one method description.

  ```lm2
  ReadGlmsMat2x3:
      inputZero1 :math.linear\cglm\zero
      return: math.linear\cglm\mat2x3s
      run:
          return: math.linear\cglm\glms_mat2x3_(inputZero1)
  ```

  Calling `run` yields a `mat2x3s` value that another method of the same input type can receive.

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-44) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28744)
  - [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-58) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28744)
  - [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-77) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28744)
  - [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-92) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28744)
  - [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-106) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28744)
  - [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-120) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28744)

  </details>

  Source: [mat2x3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-37) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28744) · [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-44) · [LMX adapter: math.lm2:28744](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28744)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2fba5cb08feb3572).

  <a id="reading-method-capi_2fba5cb08feb3572"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L8677)

  **Call shape [`glms_mat2x3_make`](../../docs/core_catalog/bindings/math.lm2#L8677):**

  ```lm2
  math.linear\cglm\glms_mat2x3_make(input_src)
  ```

  **Implementation in header:** [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-58) · [LMX adapter: math.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8671)

  Source: [mat2x3.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-58) · [LMX adapter: math.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8671) · [mat2x3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-53) · [LMX adapter: math.lm2:8671](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8671)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84829b9925b8b4f2).

  <a id="reading-method-capi_84829b9925b8b4f2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15579)

  **Call shape [`glms_mat2x3_mul`](../../docs/core_catalog/bindings/math.lm2#L15579):**

  ```lm2
  math.linear\cglm\glms_mat2x3_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-77) · [LMX adapter: math.lm2:15571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15571)

  Source: [mat2x3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-77) · [LMX adapter: math.lm2:15571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15571) · [mat2x3.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-71) · [LMX adapter: math.lm2:15571](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15571)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_634eb09ae5e2d1ac).

  <a id="reading-method-capi_634eb09ae5e2d1ac"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15593)

  **Call shape [`glms_mat2x3_mulv`](../../docs/core_catalog/bindings/math.lm2#L15593):**

  ```lm2
  math.linear\cglm\glms_mat2x3_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-92) · [LMX adapter: math.lm2:15584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15584)

  Source: [mat2x3.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-92) · [LMX adapter: math.lm2:15584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15584) · [mat2x3.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-86) · [LMX adapter: math.lm2:15584](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15584)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e635315e29362abd).

  <a id="reading-method-capi_e635315e29362abd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15566)

  **Call shape [`glms_mat2x3_scale`](../../docs/core_catalog/bindings/math.lm2#L15566):**

  ```lm2
  math.linear\cglm\glms_mat2x3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-120) · [LMX adapter: math.lm2:15558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15558)

  Source: [mat2x3.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-120) · [LMX adapter: math.lm2:15558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15558) · [mat2x3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-115) · [LMX adapter: math.lm2:15558](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15558)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_997c46ee11c6574c).

  <a id="reading-method-capi_997c46ee11c6574c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11806)

  **Call shape [`glms_mat2x3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11806):**

  ```lm2
  math.linear\cglm\glms_mat2x3_transpose(input_m)
  ```

  **Implementation in header:** [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-106) · [LMX adapter: math.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11801)

  Source: [mat2x3.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-106) · [LMX adapter: math.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11801) · [mat2x3.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-101) · [LMX adapter: math.lm2:11801](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11801)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2993c779352e2ef0).

  <a id="reading-method-capi_2993c779352e2ef0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L23841)

  **Call shape [`glms_mat2x3_zero`](../../docs/core_catalog/bindings/math.lm2#L23841):**

  ```lm2
  math.linear\cglm\glms_mat2x3_zero()
  ```

  **Implementation in header:** [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-44) · [LMX adapter: math.lm2:23836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23836)

  Source: [mat2x3.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x3.h&lang=en#line-44) · [LMX adapter: math.lm2:23836](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23836)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a665571595026521).

  <a id="reading-method-capi_a665571595026521"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L28764)

  Zero out the mat2x4s (dest).

  **Result:** [out] dest constructed mat2x4s from raw pointer

  **Call shape [`glms_mat2x4_`](../../docs/core_catalog/bindings/math.lm2#L28764):**

  ```lm2
  math.linear\cglm\glms_mat2x4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-44) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28756)
  - [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-58) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28756)
  - [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-77) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28756)
  - [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28756)
  - [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-106) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28756)
  - [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-120) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28756)

  </details>

  Source: [mat2x4.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-37) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28756) · [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-44) · [LMX adapter: math.lm2:28756](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28756)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dd025df74f4567f6).

  <a id="reading-method-capi_dd025df74f4567f6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L8687)

  **Call shape [`glms_mat2x4_make`](../../docs/core_catalog/bindings/math.lm2#L8687):**

  ```lm2
  math.linear\cglm\glms_mat2x4_make(input_src)
  ```

  **Implementation in header:** [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-58) · [LMX adapter: math.lm2:8681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8681)

  Source: [mat2x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-58) · [LMX adapter: math.lm2:8681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8681) · [mat2x4.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-53) · [LMX adapter: math.lm2:8681](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8681)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0bb9a4b907e1f232).

  <a id="reading-method-capi_0bb9a4b907e1f232"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15697)

  **Call shape [`glms_mat2x4_mul`](../../docs/core_catalog/bindings/math.lm2#L15697):**

  ```lm2
  math.linear\cglm\glms_mat2x4_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-77) · [LMX adapter: math.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15689)

  Source: [mat2x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-77) · [LMX adapter: math.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15689) · [mat2x4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-71) · [LMX adapter: math.lm2:15689](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15689)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9f6f1e7d731cbd2b).

  <a id="reading-method-capi_9f6f1e7d731cbd2b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15711)

  **Call shape [`glms_mat2x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L15711):**

  ```lm2
  math.linear\cglm\glms_mat2x4_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:15702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15702)

  Source: [mat2x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-92) · [LMX adapter: math.lm2:15702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15702) · [mat2x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-86) · [LMX adapter: math.lm2:15702](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15702)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b1e7b55e3cfe31f6).

  <a id="reading-method-capi_b1e7b55e3cfe31f6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15684)

  **Call shape [`glms_mat2x4_scale`](../../docs/core_catalog/bindings/math.lm2#L15684):**

  ```lm2
  math.linear\cglm\glms_mat2x4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-120) · [LMX adapter: math.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15676)

  Source: [mat2x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-120) · [LMX adapter: math.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15676) · [mat2x4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-115) · [LMX adapter: math.lm2:15676](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15676)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_198d683dd42315f0).

  <a id="reading-method-capi_198d683dd42315f0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L11847)

  **Call shape [`glms_mat2x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L11847):**

  ```lm2
  math.linear\cglm\glms_mat2x4_transpose(input_m)
  ```

  **Implementation in header:** [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-106) · [LMX adapter: math.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11842)

  Source: [mat2x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-106) · [LMX adapter: math.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11842) · [mat2x4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-101) · [LMX adapter: math.lm2:11842](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11842)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3c16c5c5b8326a6b).

  <a id="reading-method-capi_3c16c5c5b8326a6b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L23849)

  **Call shape [`glms_mat2x4_zero`](../../docs/core_catalog/bindings/math.lm2#L23849):**

  ```lm2
  math.linear\cglm\glms_mat2x4_zero()
  ```

  **Implementation in header:** [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-44) · [LMX adapter: math.lm2:23844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23844)

  Source: [mat2x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat2x4.h&lang=en#line-44) · [LMX adapter: math.lm2:23844](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23844)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3fe44f7c64efd8ea).

  <a id="reading-method-capi_3fe44f7c64efd8ea"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L28776)

  Zero out the mat3x2s (dest).

  **Result:** [out] dest constructed mat3x2s from raw pointer

  **Call shape [`glms_mat3x2_`](../../docs/core_catalog/bindings/math.lm2#L28776):**

  ```lm2
  math.linear\cglm\glms_mat3x2_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-44) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28768)
  - [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-58) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28768)
  - [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-77) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28768)
  - [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-92) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28768)
  - [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-106) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28768)
  - [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-120) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28768)

  </details>

  Source: [mat3x2.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-37) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28768) · [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-44) · [LMX adapter: math.lm2:28768](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28768)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3483386b2e3c6113).

  <a id="reading-method-capi_3483386b2e3c6113"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L8707)

  **Call shape [`glms_mat3x2_make`](../../docs/core_catalog/bindings/math.lm2#L8707):**

  ```lm2
  math.linear\cglm\glms_mat3x2_make(input_src)
  ```

  **Implementation in header:** [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-58) · [LMX adapter: math.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8701)

  Source: [mat3x2.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-58) · [LMX adapter: math.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8701) · [mat3x2.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-53) · [LMX adapter: math.lm2:8701](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8701)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_dadb2d5d8b974f0b).

  <a id="reading-method-capi_dadb2d5d8b974f0b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16389)

  **Call shape [`glms_mat3x2_mul`](../../docs/core_catalog/bindings/math.lm2#L16389):**

  ```lm2
  math.linear\cglm\glms_mat3x2_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-77) · [LMX adapter: math.lm2:16381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16381)

  Source: [mat3x2.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-77) · [LMX adapter: math.lm2:16381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16381) · [mat3x2.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-71) · [LMX adapter: math.lm2:16381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16381)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1bdfb2ca5a387303).

  <a id="reading-method-capi_1bdfb2ca5a387303"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16403)

  **Call shape [`glms_mat3x2_mulv`](../../docs/core_catalog/bindings/math.lm2#L16403):**

  ```lm2
  math.linear\cglm\glms_mat3x2_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-92) · [LMX adapter: math.lm2:16394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16394)

  Source: [mat3x2.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-92) · [LMX adapter: math.lm2:16394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16394) · [mat3x2.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-86) · [LMX adapter: math.lm2:16394](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16394)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2ef6b28a7bf2b50d).

  <a id="reading-method-capi_2ef6b28a7bf2b50d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16376)

  **Call shape [`glms_mat3x2_scale`](../../docs/core_catalog/bindings/math.lm2#L16376):**

  ```lm2
  math.linear\cglm\glms_mat3x2_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-120) · [LMX adapter: math.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16368)

  Source: [mat3x2.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-120) · [LMX adapter: math.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16368) · [mat3x2.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-115) · [LMX adapter: math.lm2:16368](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16368)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b18a089d1631b607).

  <a id="reading-method-capi_b18a089d1631b607"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12096)

  **Call shape [`glms_mat3x2_transpose`](../../docs/core_catalog/bindings/math.lm2#L12096):**

  ```lm2
  math.linear\cglm\glms_mat3x2_transpose(input_m)
  ```

  **Implementation in header:** [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-106) · [LMX adapter: math.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12091)

  Source: [mat3x2.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-106) · [LMX adapter: math.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12091) · [mat3x2.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-101) · [LMX adapter: math.lm2:12091](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12091)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_771fe2fd9622ed9f).

  <a id="reading-method-capi_771fe2fd9622ed9f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L23870)

  **Call shape [`glms_mat3x2_zero`](../../docs/core_catalog/bindings/math.lm2#L23870):**

  ```lm2
  math.linear\cglm\glms_mat3x2_zero()
  ```

  **Implementation in header:** [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-44) · [LMX adapter: math.lm2:23865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23865)

  Source: [mat3x2.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x2.h&lang=en#line-44) · [LMX adapter: math.lm2:23865](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23865)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f4bfedf79873f71).

  <a id="reading-method-capi_1f4bfedf79873f71"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L28788)

  Zero out the mat3x4s (dest).

  **Result:** [out] dest constructed mat3x4s from raw pointer

  **Call shape [`glms_mat3x4_`](../../docs/core_catalog/bindings/math.lm2#L28788):**

  ```lm2
  math.linear\cglm\glms_mat3x4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (6)</summary>

  - [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-44) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28780)
  - [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-58) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28780)
  - [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-77) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28780)
  - [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-92) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28780)
  - [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-106) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28780)
  - [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-120) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28780)

  </details>

  Source: [mat3x4.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-37) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28780) · [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-44) · [LMX adapter: math.lm2:28780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-28780)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6c09758f8503a8b5).

  <a id="reading-method-capi_6c09758f8503a8b5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L8717)

  **Call shape [`glms_mat3x4_make`](../../docs/core_catalog/bindings/math.lm2#L8717):**

  ```lm2
  math.linear\cglm\glms_mat3x4_make(input_src)
  ```

  **Implementation in header:** [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-58) · [LMX adapter: math.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8711)

  Source: [mat3x4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-58) · [LMX adapter: math.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8711) · [mat3x4.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-53) · [LMX adapter: math.lm2:8711](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8711)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fb680123d07095ce).

  <a id="reading-method-capi_fb680123d07095ce"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16507)

  **Call shape [`glms_mat3x4_mul`](../../docs/core_catalog/bindings/math.lm2#L16507):**

  ```lm2
  math.linear\cglm\glms_mat3x4_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-77) · [LMX adapter: math.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16499)

  Source: [mat3x4.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-77) · [LMX adapter: math.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16499) · [mat3x4.h:71](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-71) · [LMX adapter: math.lm2:16499](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16499)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_70c3a7b385e6bcdd).

  <a id="reading-method-capi_70c3a7b385e6bcdd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16521)

  **Call shape [`glms_mat3x4_mulv`](../../docs/core_catalog/bindings/math.lm2#L16521):**

  ```lm2
  math.linear\cglm\glms_mat3x4_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-92) · [LMX adapter: math.lm2:16512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16512)

  Source: [mat3x4.h:92](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-92) · [LMX adapter: math.lm2:16512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16512) · [mat3x4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-86) · [LMX adapter: math.lm2:16512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8eff33c6a705017e).

  <a id="reading-method-capi_8eff33c6a705017e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16494)

  **Call shape [`glms_mat3x4_scale`](../../docs/core_catalog/bindings/math.lm2#L16494):**

  ```lm2
  math.linear\cglm\glms_mat3x4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-120) · [LMX adapter: math.lm2:16486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16486)

  Source: [mat3x4.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-120) · [LMX adapter: math.lm2:16486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16486) · [mat3x4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-115) · [LMX adapter: math.lm2:16486](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16486)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a493b7a4608f490).

  <a id="reading-method-capi_9a493b7a4608f490"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12137)

  **Call shape [`glms_mat3x4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12137):**

  ```lm2
  math.linear\cglm\glms_mat3x4_transpose(input_m)
  ```

  **Implementation in header:** [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-106) · [LMX adapter: math.lm2:12132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12132)

  Source: [mat3x4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-106) · [LMX adapter: math.lm2:12132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12132) · [mat3x4.h:101](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-101) · [LMX adapter: math.lm2:12132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12132)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_58204f49ab9b778b).

  <a id="reading-method-capi_58204f49ab9b778b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L23878)

  **Call shape [`glms_mat3x4_zero`](../../docs/core_catalog/bindings/math.lm2#L23878):**

  ```lm2
  math.linear\cglm\glms_mat3x4_zero()
  ```

  **Implementation in header:** [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-44) · [LMX adapter: math.lm2:23873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23873)

  Source: [mat3x4.h:44](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3x4.h&lang=en#line-44) · [LMX adapter: math.lm2:23873](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23873)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b00ddf40906be4d0).

  <a id="reading-method-capi_b00ddf40906be4d0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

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

- [`math.linear\mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L11908)

  converts mat3 to Apple's simd type simd_float3x3

  **Result:** simd_float3x3

  **Call shape [`glm_mat3_applesimd`](../../docs/core_catalog/bindings/math.lm2#L11908):**

  ```lm2
  math.linear\cglm\mat3_applesimd(input_m)
  ```

  **Implementation in header:** [applesimd.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-57) · [LMX adapter: math.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11901)

  Source: [applesimd.h:51](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-51) · [LMX adapter: math.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11901) · [applesimd.h:57](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-57) · [LMX adapter: math.lm2:11901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9acce645af0b2a93).

  <a id="reading-method-capi_9acce645af0b2a93"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L11945)

  copy all members of [mat] to [dest]

  **Call shape [`glm_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L11945):**

  ```lm2
  math.linear\cglm\mat3_copy(input_mat input_dest)
  ```

  **Implementation in header:** [mat3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-74) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926)

  Source: [mat3.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-66) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926) · [mat3.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-74) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ce61dc967183e84).

  <a id="reading-method-capi_6ce61dc967183e84"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_det`](../../docs/core_catalog/bindings/math.lm2#L11968)

  mat3 determinant

  **Result:** determinant

  **Call shape [`glm_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L11968):**

  ```lm2
  math.linear\cglm\mat3_det(input_mat)
  ```

  <a id="worked-capi_d3d43c982222d916"></a>
  **LMX example · `glm_mat3_det`**

  Measure how far the result of `mat3_det` lies from `reference`.

  ```lm2
  float:
      observed := math.linear\cglm\mat3_det(mat), difference := observed - reference
  ```

  The sign gives the direction. For 2.5 and 2 the difference is 0.5.

  **Implementation in header:** [mat3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-333) · [LMX adapter: math.lm2:11956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11956)

  Source: [mat3.h:324](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-324) · [LMX adapter: math.lm2:11956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11956) · [mat3.h:333](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-333) · [LMX adapter: math.lm2:11956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11956)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d3d43c982222d916).

  <a id="reading-method-capi_d3d43c982222d916"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L11988)

  make given matrix identity. It is identical with below, but it is more easy to do that with this func especially for members e.g. glm_mat3_identity(aStruct->aMatrix);

  **Upstream example:**

  ```c
  glm_mat3_copy(GLM_MAT3_IDENTITY, mat); // C only

  // or
  mat3 mat = GLM_MAT3_IDENTITY_INIT;
  ```

  **Call shape [`glm_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L11988):**

  ```lm2
  math.linear\cglm\mat3_identity(input_mat)
  ```

  **Implementation in header:** [mat3.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-104) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11972)

  Source: [mat3.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-88) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11972) · [mat3.h:104](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-104) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11972)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bf24e4ec330d3006).

  <a id="reading-method-capi_bf24e4ec330d3006"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15951)

  make given matrix array's each element identity matrix

  **Call shape [`glm_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15951):**

  ```lm2
  math.linear\cglm\mat3_identity_array(input_mat input_count)
  ```

  **Implementation in header:** [mat3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-119) · [LMX adapter: math.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15938)

  Source: [mat3.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-109) · [LMX adapter: math.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15938) · [mat3.h:119](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-119) · [LMX adapter: math.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15938)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_950b38fadf8067de).

  <a id="reading-method-capi_950b38fadf8067de"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L11952)

  inverse mat3 and store in dest

  **Call shape [`glm_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L11952):**

  ```lm2
  math.linear\cglm\mat3_inv(input_mat input_dest)
  ```

  **Implementation in header:** [mat3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-349) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926)

  Source: [mat3.h:341](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-341) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926) · [mat3.h:349](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-349) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36557cec6e5871ba).

  <a id="reading-method-capi_36557cec6e5871ba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_make`](../../docs/core_catalog/bindings/math.lm2#L12871)

  Create mat3 matrix from pointer

  **Call shape [`glm_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L12871):**

  ```lm2
  math.linear\cglm\mat3_make(input_src input_dest)
  ```

  **Implementation in header:** [mat3.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-438) · [LMX adapter: math.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12858)

  Source: [mat3.h:430](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-430) · [LMX adapter: math.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12858) · [mat3.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-438) · [LMX adapter: math.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12858)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d998470c48b8040c).

  <a id="reading-method-capi_d998470c48b8040c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L11866)

  multiply m1 and m2 to dest

  **Upstream example:**

  ```c
  mat3 m = GLM_MAT3_IDENTITY_INIT;
  glm_mat3_mul(m, m, m);
  ```

  **Call shape [`glm_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L11866):**

  ```lm2
  math.linear\cglm\mat3_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  m1, m2 and dest matrices can be same matrix, it is possible to write this:

  </details>

  **Implementation in header:** [mat3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-156) · [LMX adapter: math.lm2:11852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11852)

  Source: [mat3.h:140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-140) · [LMX adapter: math.lm2:11852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11852) · [mat3.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-156) · [LMX adapter: math.lm2:11852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11852)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efef3286a4e91ac1).

  <a id="reading-method-capi_efef3286a4e91ac1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16085)

  multiply mat3 with vec3 (column vector) and store in dest vector

  **Call shape [`glm_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16085):**

  ```lm2
  math.linear\cglm\mat3_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-238) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16063)

  Source: [mat3.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-229) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16063) · [mat3.h:238](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-238) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16063)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3a04df81854ff11).

  <a id="reading-method-capi_f3a04df81854ff11"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_print`](../../docs/core_catalog/bindings/math.lm2#L15728)

  **Call shape [`glm_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L15728):**

  ```lm2
  math.linear\cglm\mat3_print(input_matrix input_ostream)
  ```

  **Implementation in header:** [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-163) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15716)

  Source: [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-163) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15716) · [io.h:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-163) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15716)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ee5e1fff86f90219).

  <a id="reading-method-capi_ee5e1fff86f90219"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L20749)

  helper for R (row vector) * M (matrix) * C (column vector)

  **Result:** scalar value e.g. Matrix1x1

  **Call shape [`glm_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L20749):**

  ```lm2
  math.linear\cglm\mat3_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rmc stands for Row * Matrix * Column

  the result is scalar because R * M = Matrix1x3 (row vector),
  then Matrix1x3 * Vec3 (column vector) = Matrix1x1 (Scalar)

  </details>

  **Implementation in header:** [mat3.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-424) · [LMX adapter: math.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20731)

  Source: [mat3.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-408) · [LMX adapter: math.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20731) · [mat3.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-424) · [LMX adapter: math.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20731)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0164fa3a8c0aca3b).

  <a id="reading-method-capi_0164fa3a8c0aca3b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L15805)

  scale (multiply with scalar) matrix

  **Call shape [`glm_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L15805):**

  ```lm2
  math.linear\cglm\mat3_scale(input_m input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply matrix with scalar

  </details>

  **Implementation in header:** [mat3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-318) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15786)

  Source: [mat3.h:308](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-308) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15786) · [mat3.h:318](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-318) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15786)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_17387c8e30370e5a).

  <a id="reading-method-capi_17387c8e30370e5a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15896)

  swap two matrix columns

  **Call shape [`glm_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15896):**

  ```lm2
  math.linear\cglm\mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat3.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-377) · [LMX adapter: math.lm2:15881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15881)

  Source: [mat3.h:368](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-368) · [LMX adapter: math.lm2:15881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15881) · [mat3.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-377) · [LMX adapter: math.lm2:15881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15881)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1851ba834dbb2e93).

  <a id="reading-method-capi_1851ba834dbb2e93"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15915)

  swap two matrix rows

  **Call shape [`glm_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15915):**

  ```lm2
  math.linear\cglm\mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-393) · [LMX adapter: math.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15900)

  Source: [mat3.h:384](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-384) · [LMX adapter: math.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15900) · [mat3.h:393](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-393) · [LMX adapter: math.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15900)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bfc2d8bdf90cc5cf).

  <a id="reading-method-capi_bfc2d8bdf90cc5cf"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13294)

  Create mat3 matrix from texture transform parameters

  **Call shape [`glm_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13294):**

  ```lm2
  math.linear\cglm\mat3_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **Implementation in header:** [mat3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-464) · [LMX adapter: math.lm2:13273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13273)

  Source: [mat3.h:452](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-452) · [LMX adapter: math.lm2:13273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13273) · [mat3.h:464](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-464) · [LMX adapter: math.lm2:13273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13273)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f5a8d36d95dca37b).

  <a id="reading-method-capi_f5a8d36d95dca37b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L11897)

  trace of matrix

  **Call shape [`glm_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L11897):**

  ```lm2
  math.linear\cglm\mat3_trace(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sum of the elements on the main diagonal from upper left to the lower right

  </details>

  **Implementation in header:** [mat3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-255) · [LMX adapter: math.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11886)

  Source: [mat3.h:246](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-246) · [LMX adapter: math.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11886) · [mat3.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-255) · [LMX adapter: math.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11886)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_05b6fe419b00ba6f).

  <a id="reading-method-capi_05b6fe419b00ba6f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11922)

  transpose mat3 and store result in same matrix

  **Call shape [`glm_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11922):**

  ```lm2
  math.linear\cglm\mat3_transpose(input_m)
  ```

  **Implementation in header:** [mat3.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-211) · [LMX adapter: math.lm2:11912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11912)

  Source: [mat3.h:204](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-204) · [LMX adapter: math.lm2:11912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11912) · [mat3.h:211](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-211) · [LMX adapter: math.lm2:11912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11912)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3b4bbbe816feff3b).

  <a id="reading-method-capi_3b4bbbe816feff3b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11882)

  transpose mat3 and store in dest

  **Call shape [`glm_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11882):**

  ```lm2
  math.linear\cglm\mat3_transpose_to(input_m input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  source matrix will not be transposed unless dest is m

  </details>

  **Implementation in header:** [mat3.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-192) · [LMX adapter: math.lm2:11870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11870)

  Source: [mat3.h:182](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-182) · [LMX adapter: math.lm2:11870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11870) · [mat3.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-192) · [LMX adapter: math.lm2:11870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11870)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ea520873881a52ba).

  <a id="reading-method-capi_ea520873881a52ba"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L11994)

  make given matrix zero.

  **Call shape [`glm_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L11994):**

  ```lm2
  math.linear\cglm\mat3_zero(input_mat)
  ```

  **Implementation in header:** [mat3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-135) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11972)

  Source: [mat3.h:128](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-128) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11972) · [mat3.h:135](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat3.h&lang=en#line-135) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11972)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8ff903ec81a113a8).

  <a id="reading-method-capi_8ff903ec81a113a8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L11932)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L11932):**

  ```lm2
  math.linear\cglm\glmc_mat3_copy(input_mat input_dest)
  ```

  **C implementation:** [mat3.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-13)

  Source: [mat3.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-16) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926) · [mat3.h:21](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-21) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d0a7aa6c93b8253c).

  <a id="reading-method-capi_d0a7aa6c93b8253c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L11961)

  **Call shape [`glmc_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L11961):**

  ```lm2
  math.linear\cglm\glmc_mat3_det(input_mat)
  ```

  **C implementation:** [mat3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-79)

  Source: [mat3.h:65](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-65) · [LMX adapter: math.lm2:11956](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11956) · [mat3.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33b9866f3eedd53d).

  <a id="reading-method-capi_33b9866f3eedd53d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L11976)

  **Call shape [`glmc_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L11976):**

  ```lm2
  math.linear\cglm\glmc_mat3_identity(input_mat)
  ```

  **C implementation:** [mat3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-19)

  Source: [mat3.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-25) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11972) · [mat3.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_29915ee3524ca1a1).

  <a id="reading-method-capi_29915ee3524ca1a1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15944)

  **Call shape [`glmc_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L15944):**

  ```lm2
  math.linear\cglm\glmc_mat3_identity_array(input_mat input_count)
  ```

  **C implementation:** [mat3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-31)

  Source: [mat3.h:33](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-33) · [LMX adapter: math.lm2:15938](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15938) · [mat3.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d7c19a0846022f58).

  <a id="reading-method-capi_d7c19a0846022f58"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L11938)

  **Call shape [`glmc_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L11938):**

  ```lm2
  math.linear\cglm\glmc_mat3_inv(input_mat input_dest)
  ```

  **C implementation:** [mat3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-85)

  Source: [mat3.h:69](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-69) · [LMX adapter: math.lm2:11926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11926) · [mat3.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e0aed49bfad3207d).

  <a id="reading-method-capi_e0aed49bfad3207d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L12864)

  **Call shape [`glmc_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L12864):**

  ```lm2
  math.linear\cglm\glmc_mat3_make(input_src input_dest)
  ```

  **C implementation:** [mat3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-109)

  Source: [mat3.h:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-85) · [LMX adapter: math.lm2:12858](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12858) · [mat3.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_227a28c1a0345835).

  <a id="reading-method-capi_227a28c1a0345835"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L11858)

  **Call shape [`glmc_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L11858):**

  ```lm2
  math.linear\cglm\glmc_mat3_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-37)

  Source: [mat3.h:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-37) · [LMX adapter: math.lm2:11852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11852) · [mat3.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0e36b6d451fbfa3f).

  <a id="reading-method-capi_0e36b6d451fbfa3f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16070)

  **Call shape [`glmc_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16070):**

  ```lm2
  math.linear\cglm\glmc_mat3_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-55)

  Source: [mat3.h:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-49) · [LMX adapter: math.lm2:16063](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16063) · [mat3.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a6bb55efb4e1ce0).

  <a id="reading-method-capi_3a6bb55efb4e1ce0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L15722)

  **Call shape [`glmc_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L15722):**

  ```lm2
  math.linear\cglm\glmc_mat3_print(input_matrix input_ostream)
  ```

  **C implementation:** [io.c:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-22)

  Source: [io.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-25) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15716) · [io.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-25) · [LMX adapter: math.lm2:15716](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15716)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_66ab7c844e72e3a6).

  <a id="reading-method-capi_66ab7c844e72e3a6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L20740)

  **Call shape [`glmc_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L20740):**

  ```lm2
  math.linear\cglm\glmc_mat3_rmc(input_r input_m input_c)
  ```

  **C implementation:** [mat3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-103)

  Source: [mat3.h:81](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-81) · [LMX adapter: math.lm2:20731](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-20731) · [mat3.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8aea5f5cb894f095).

  <a id="reading-method-capi_8aea5f5cb894f095"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L15792)

  **Call shape [`glmc_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L15792):**

  ```lm2
  math.linear\cglm\glmc_mat3_scale(input_m input_s)
  ```

  **C implementation:** [mat3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-73)

  Source: [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-61) · [LMX adapter: math.lm2:15786](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15786) · [mat3.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4deb030113f99327).

  <a id="reading-method-capi_4deb030113f99327"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15888)

  **Call shape [`glmc_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L15888):**

  ```lm2
  math.linear\cglm\glmc_mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **C implementation:** [mat3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-91)

  Source: [mat3.h:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-73) · [LMX adapter: math.lm2:15881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15881) · [mat3.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_36e921260a161123).

  <a id="reading-method-capi_36e921260a161123"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15907)

  **Call shape [`glmc_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L15907):**

  ```lm2
  math.linear\cglm\glmc_mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **C implementation:** [mat3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-97)

  Source: [mat3.h:77](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-77) · [LMX adapter: math.lm2:15900](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15900) · [mat3.c:97](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-97)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed714067a123c365).

  <a id="reading-method-capi_ed714067a123c365"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13283)

  **Call shape [`glmc_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L13283):**

  ```lm2
  math.linear\cglm\glmc_mat3_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **C implementation:** [mat3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-115)

  Source: [mat3.h:89](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-89) · [LMX adapter: math.lm2:13273](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13273) · [mat3.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_22b0ba1d4c8f828d).

  <a id="reading-method-capi_22b0ba1d4c8f828d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L11891)

  **Call shape [`glmc_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L11891):**

  ```lm2
  math.linear\cglm\glmc_mat3_trace(input_m)
  ```

  **C implementation:** [mat3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-61)

  Source: [mat3.h:53](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-53) · [LMX adapter: math.lm2:11886](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11886) · [mat3.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_384399c82e553aa3).

  <a id="reading-method-capi_384399c82e553aa3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11916)

  **Call shape [`glmc_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L11916):**

  ```lm2
  math.linear\cglm\glmc_mat3_transpose(input_m)
  ```

  **C implementation:** [mat3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-49)

  Source: [mat3.h:45](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-45) · [LMX adapter: math.lm2:11912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11912) · [mat3.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_473e366fb18751b6).

  <a id="reading-method-capi_473e366fb18751b6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11875)

  **Call shape [`glmc_mat3_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L11875):**

  ```lm2
  math.linear\cglm\glmc_mat3_transpose_to(input_m input_dest)
  ```

  **C implementation:** [mat3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-43)

  Source: [mat3.h:41](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-41) · [LMX adapter: math.lm2:11870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11870) · [mat3.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_11be9ec591e502a8).

  <a id="reading-method-capi_11be9ec591e502a8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L11981)

  **Call shape [`glmc_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L11981):**

  ```lm2
  math.linear\cglm\glmc_mat3_zero(input_mat)
  ```

  **C implementation:** [mat3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-25)

  Source: [mat3.h:29](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat3.h&lang=en#line-29) · [LMX adapter: math.lm2:11972](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11972) · [mat3.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat3.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ba907eaecc72ee1b).

  <a id="reading-method-capi_ba907eaecc72ee1b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L8634)

  **Call shape [`glms_mat3_`](../../docs/core_catalog/bindings/math.lm2#L8634):**

  ```lm2
  math.linear\cglm\glms_mat3_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (18)</summary>

  - [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-116) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-61) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-83) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-99) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-115) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-137) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-150) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-164) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-179) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:191](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-191) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-208) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-222) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-234) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-250) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-265) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-286) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-298) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)
  - [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-316) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)

  </details>

  Source: [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-116) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627) · [applesimd.h:116](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-116) · [LMX adapter: math.lm2:8627](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8627)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a2dd92748a16605).

  <a id="reading-method-capi_6a2dd92748a16605"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12041)

  **Call shape [`glms_mat3_copy`](../../docs/core_catalog/bindings/math.lm2#L12041):**

  ```lm2
  math.linear\cglm\glms_mat3_copy(input_mat)
  ```

  **Implementation in header:** [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-61) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12036)

  Source: [mat3.h:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-61) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12036) · [mat3.h:56](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-56) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_16ee7a2217969088).

  <a id="reading-method-capi_16ee7a2217969088"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12055)

  **Call shape [`glms_mat3_det`](../../docs/core_catalog/bindings/math.lm2#L12055):**

  ```lm2
  math.linear\cglm\glms_mat3_det(input_mat)
  ```

  **Implementation in header:** [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-222) · [LMX adapter: math.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12050)

  Source: [mat3.h:222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-222) · [LMX adapter: math.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12050) · [mat3.h:216](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-216) · [LMX adapter: math.lm2:12050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12050)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a9d41174206a89c6).

  <a id="reading-method-capi_a9d41174206a89c6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L23857)

  **Call shape [`glms_mat3_identity`](../../docs/core_catalog/bindings/math.lm2#L23857):**

  ```lm2
  math.linear\cglm\glms_mat3_identity()
  ```

  **Implementation in header:** [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-83) · [LMX adapter: math.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23852)

  Source: [mat3.h:83](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-83) · [LMX adapter: math.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23852)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5e9f3affbda237a8).

  <a id="reading-method-capi_5e9f3affbda237a8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16244)

  **Call shape [`glms_mat3_identity_array`](../../docs/core_catalog/bindings/math.lm2#L16244):**

  ```lm2
  math.linear\cglm\glms_mat3_identity_array(input_mat input_count)
  ```

  **Implementation in header:** [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-99) · [LMX adapter: math.lm2:16237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16237)

  Source: [mat3.h:99](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-99) · [LMX adapter: math.lm2:16237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16237) · [mat3.h:95](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-95) · [LMX adapter: math.lm2:16237](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16237)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a8b4b9795b3b2ae).

  <a id="reading-method-capi_6a8b4b9795b3b2ae"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12046)

  **Call shape [`glms_mat3_inv`](../../docs/core_catalog/bindings/math.lm2#L12046):**

  ```lm2
  math.linear\cglm\glms_mat3_inv(input_mat)
  ```

  **Implementation in header:** [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-234) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12036)

  Source: [mat3.h:234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-234) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12036) · [mat3.h:229](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-229) · [LMX adapter: math.lm2:12036](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12036)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2d34143a1aee75e9).

  <a id="reading-method-capi_2d34143a1aee75e9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L8697)

  **Call shape [`glms_mat3_make`](../../docs/core_catalog/bindings/math.lm2#L8697):**

  ```lm2
  math.linear\cglm\glms_mat3_make(input_src)
  ```

  **Implementation in header:** [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-298) · [LMX adapter: math.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8691)

  Source: [mat3.h:298](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-298) · [LMX adapter: math.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8691) · [mat3.h:293](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-293) · [LMX adapter: math.lm2:8691](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8691)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_45b49e2484f82c0c).

  <a id="reading-method-capi_45b49e2484f82c0c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12014)

  **Call shape [`glms_mat3_mul`](../../docs/core_catalog/bindings/math.lm2#L12014):**

  ```lm2
  math.linear\cglm\glms_mat3_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-137) · [LMX adapter: math.lm2:12008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12008)

  Source: [mat3.h:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-137) · [LMX adapter: math.lm2:12008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12008) · [mat3.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-131) · [LMX adapter: math.lm2:12008](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12008)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_5d4fb722f30ebac2).

  <a id="reading-method-capi_5d4fb722f30ebac2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16279)

  **Call shape [`glms_mat3_mulv`](../../docs/core_catalog/bindings/math.lm2#L16279):**

  ```lm2
  math.linear\cglm\glms_mat3_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-164) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16271)

  Source: [mat3.h:164](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-164) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16271) · [mat3.h:158](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-158) · [LMX adapter: math.lm2:16271](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16271)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_783568032c832c72).

  <a id="reading-method-capi_783568032c832c72"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16122)

  **Call shape [`glms_mat3_print`](../../docs/core_catalog/bindings/math.lm2#L16122):**

  ```lm2
  math.linear\cglm\glms_mat3_print(input_matrix input_ostream)
  ```

  **Implementation in header:** [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-42) · [LMX adapter: math.lm2:16116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16116)

  Source: [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-42) · [LMX adapter: math.lm2:16116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16116) · [io.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-42) · [LMX adapter: math.lm2:16116](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16116)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_af641f6055e3de4f).

  <a id="reading-method-capi_af641f6055e3de4f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L22213)

  **Call shape [`glms_mat3_rmc`](../../docs/core_catalog/bindings/math.lm2#L22213):**

  ```lm2
  math.linear\cglm\glms_mat3_rmc(input_r input_m input_c)
  ```

  **Implementation in header:** [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-286) · [LMX adapter: math.lm2:22204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22204)

  Source: [mat3.h:286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-286) · [LMX adapter: math.lm2:22204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22204) · [mat3.h:280](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-280) · [LMX adapter: math.lm2:22204](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22204)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_c32ef2f150a036d9).

  <a id="reading-method-capi_c32ef2f150a036d9"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16155)

  **Call shape [`glms_mat3_scale`](../../docs/core_catalog/bindings/math.lm2#L16155):**

  ```lm2
  math.linear\cglm\glms_mat3_scale(input_m input_s)
  ```

  **Implementation in header:** [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-208) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16148)

  Source: [mat3.h:208](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-208) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16148) · [mat3.h:202](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-202) · [LMX adapter: math.lm2:16148](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16148)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ccd02b815132c965).

  <a id="reading-method-capi_ccd02b815132c965"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16204)

  **Call shape [`glms_mat3_swap_col`](../../docs/core_catalog/bindings/math.lm2#L16204):**

  ```lm2
  math.linear\cglm\glms_mat3_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-250) · [LMX adapter: math.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16194)

  Source: [mat3.h:250](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-250) · [LMX adapter: math.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16194) · [mat3.h:244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-244) · [LMX adapter: math.lm2:16194](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16194)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b3f59ac46b6bfd16).

  <a id="reading-method-capi_b3f59ac46b6bfd16"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16218)

  **Call shape [`glms_mat3_swap_row`](../../docs/core_catalog/bindings/math.lm2#L16218):**

  ```lm2
  math.linear\cglm\glms_mat3_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-265) · [LMX adapter: math.lm2:16208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16208)

  Source: [mat3.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-265) · [LMX adapter: math.lm2:16208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16208) · [mat3.h:258](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-258) · [LMX adapter: math.lm2:16208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16208)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2e8e77b7af9af09).

  <a id="reading-method-capi_a2e8e77b7af9af09"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L9359)

  **Call shape [`glms_mat3_textrans`](../../docs/core_catalog/bindings/math.lm2#L9359):**

  ```lm2
  math.linear\cglm\glms_mat3_textrans(input_sx input_sy input_rot input_tx input_ty)
  ```

  **Implementation in header:** [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-316) · [LMX adapter: math.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9345)

  Source: [mat3.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-316) · [LMX adapter: math.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9345) · [mat3.h:309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-309) · [LMX adapter: math.lm2:9345](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9345)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_746afeb4637c6cbb).

  <a id="reading-method-capi_746afeb4637c6cbb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12023)

  **Call shape [`glms_mat3_trace`](../../docs/core_catalog/bindings/math.lm2#L12023):**

  ```lm2
  math.linear\cglm\glms_mat3_trace(input_m)
  ```

  **Implementation in header:** [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-179) · [LMX adapter: math.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12018)

  Source: [mat3.h:179](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-179) · [LMX adapter: math.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12018) · [mat3.h:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-175) · [LMX adapter: math.lm2:12018](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12018)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8f0a178bb455fa44).

  <a id="reading-method-capi_8f0a178bb455fa44"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12004)

  **Call shape [`glms_mat3_transpose`](../../docs/core_catalog/bindings/math.lm2#L12004):**

  ```lm2
  math.linear\cglm\glms_mat3_transpose(input_m)
  ```

  **Implementation in header:** [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-150) · [LMX adapter: math.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11999)

  Source: [mat3.h:150](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-150) · [LMX adapter: math.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11999) · [mat3.h:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-146) · [LMX adapter: math.lm2:11999](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-11999)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6b7bd9facda74d3c).

  <a id="reading-method-capi_6b7bd9facda74d3c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L23862)

  **Call shape [`glms_mat3_zero`](../../docs/core_catalog/bindings/math.lm2#L23862):**

  ```lm2
  math.linear\cglm\glms_mat3_zero()
  ```

  **Implementation in header:** [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-115) · [LMX adapter: math.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23852)

  Source: [mat3.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat3.h&lang=en#line-115) · [LMX adapter: math.lm2:23852](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23852)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f064c24fcdbf8c3f).

  <a id="reading-method-capi_f064c24fcdbf8c3f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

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

- [`math.linear\mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L12260)

  converts mat4 to Apple's simd type simd_float4x4

  **Result:** simd_float4x4

  **Call shape [`glm_mat4_applesimd`](../../docs/core_catalog/bindings/math.lm2#L12260):**

  ```lm2
  math.linear\cglm\mat4_applesimd(input_m)
  ```

  **Implementation in header:** [applesimd.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-25) · [LMX adapter: math.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12253)

  Source: [applesimd.h:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-19) · [LMX adapter: math.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12253) · [applesimd.h:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-25) · [LMX adapter: math.lm2:12253](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12253)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_60d8b12d965d6c89).

  <a id="reading-method-capi_60d8b12d965d6c89"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12315)

  copy all members of [mat] to [dest]

  **Call shape [`glm_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12315):**

  ```lm2
  math.linear\cglm\mat4_copy(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-129) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  Source: [mat4.h:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-121) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.h:129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-129) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ff0d447059c4003e).

  <a id="reading-method-capi_ff0d447059c4003e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12352)

  mat4 determinant

  **Result:** determinant

  **Call shape [`glm_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12352):**

  ```lm2
  math.linear\cglm\mat4_det(input_mat)
  ```

  <a id="worked-capi_a2860b7bf5633658"></a>
  **LMX example · `glm_mat4_det`**

  Check whether transform can be inverted after flattening points onto a plane.

  ```lm2
  determinant :float math.linear\cglm\mat4_det(transform)
  singular :int (determinant = 0.0)
  ```

  A zero scale along one axis gives a zero determinant. The original height cannot be recovered.

  **Implementation in header:** [mat4.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-615) · [LMX adapter: math.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12340)

  Source: [mat4.h:606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-606) · [LMX adapter: math.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12340) · [mat4.h:615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-615) · [LMX adapter: math.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12340)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2860b7bf5633658).

  <a id="reading-method-capi_a2860b7bf5633658"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12383)

  make given matrix identity. It is identical with below, but it is more easy to do that with this func especially for members e.g. glm_mat4_identity(aStruct->aMatrix);

  **Upstream example:**

  ```c
  glm_mat4_copy(GLM_MAT4_IDENTITY, mat); // C only

  // or
  mat4 mat = GLM_MAT4_IDENTITY_INIT;
  ```

  **Call shape [`glm_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12383):**

  ```lm2
  math.linear\cglm\mat4_identity(input_mat)
  ```

  **Implementation in header:** [mat4.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-169) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12356)

  Source: [mat4.h:153](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-153) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12356) · [mat4.h:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-169) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_355bd679d6a80ea4).

  <a id="reading-method-capi_355bd679d6a80ea4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17734)

  make given matrix array's each element identity matrix

  **Call shape [`glm_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17734):**

  ```lm2
  math.linear\cglm\mat4_identity_array(input_mat input_count)
  ```

  **Implementation in header:** [mat4.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-184) · [LMX adapter: math.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17721)

  Source: [mat4.h:174](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-174) · [LMX adapter: math.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17721) · [mat4.h:184](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-184) · [LMX adapter: math.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17721)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d119d2ba670993e3).

  <a id="reading-method-capi_d119d2ba670993e3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L15933)

  copy mat3 to mat4's upper-left

  **Call shape [`glm_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L15933):**

  ```lm2
  math.linear\cglm\mat4_ins3(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-287) · [LMX adapter: math.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15920)

  Source: [mat4.h:279](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-279) · [LMX adapter: math.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15920) · [mat4.h:287](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-287) · [LMX adapter: math.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15920)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_84715a405a889d74).

  <a id="reading-method-capi_84715a405a889d74"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12322)

  inverse mat4 and store in dest

  **Call shape [`glm_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12322):**

  ```lm2
  math.linear\cglm\mat4_inv(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-652) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  Source: [mat4.h:644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-644) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.h:652](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-652) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bb4b07b2f306e2cc).

  <a id="reading-method-capi_bb4b07b2f306e2cc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12329)

  inverse mat4 and store in dest

  **Call shape [`glm_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12329):**

  ```lm2
  math.linear\cglm\mat4_inv_fast(input_mat input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this func uses reciprocal approximation without extra corrections
  e.g Newton-Raphson. this should work faster than normal,
  to get more precise use glm_mat4_inv version.

  NOTE: You will lose precision, glm_mat4_inv is more accurate

  </details>

  **Implementation in header:** [mat4.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-708) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  Source: [mat4.h:694](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-694) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.h:708](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-708) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_65462554eecd91b0).

  <a id="reading-method-capi_65462554eecd91b0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_make`](../../docs/core_catalog/bindings/math.lm2#L12925)

  Create mat4 matrix from pointer

  **Call shape [`glm_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L12925):**

  ```lm2
  math.linear\cglm\mat4_make(input_src input_dest)
  ```

  **Implementation in header:** [mat4.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-791) · [LMX adapter: math.lm2:12912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12912)

  Source: [mat4.h:783](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-783) · [LMX adapter: math.lm2:12912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12912) · [mat4.h:791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-791) · [LMX adapter: math.lm2:12912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12912)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0909f96d80e59d45).

  <a id="reading-method-capi_0909f96d80e59d45"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12171)

  multiply m1 and m2 to dest

  **Upstream example:**

  ```c
  mat4 m = GLM_MAT4_IDENTITY_INIT;
  glm_mat4_mul(m, m, m);
  ```

  **Call shape [`glm_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12171):**

  ```lm2
  math.linear\cglm\mat4_mul(input_m1 input_m2 input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  m1, m2 and dest matrices can be same matrix, it is possible to write this:

  </details>

  **Implementation in header:** [mat4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-317) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12142)

  Source: [mat4.h:301](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-301) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12142) · [mat4.h:317](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-317) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12142)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a4cc7e27221a3f88).

  <a id="reading-method-capi_a4cc7e27221a3f88"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L17716)

  mupliply N mat4 matrices and store result in dest

  **Upstream example:**

  ```c
  mat4 m1, m2, m3, m4, res;

  glm_mat4_mulN((mat4 *[]){&m1, &m2, &m3, &m4}, 4, res);
  ```

  **Call shape [`glm_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L17716):**

  ```lm2
  math.linear\cglm\mat4_mulN(input_matrices input_len input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  this function lets you multiply multiple (more than two or more...) matrices
  multiplication will be done in loop, this may reduce instructions
  size but if  len  is too small then compiler may unroll whole loop,
  usage:

  warning: matrices parameter is pointer array not mat4 array!

  </details>

  **Implementation in header:** [mat4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-377) · [LMX adapter: math.lm2:17700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17700)

  Source: [mat4.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-356) · [LMX adapter: math.lm2:17700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17700) · [mat4.h:377](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-377) · [LMX adapter: math.lm2:17700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17700)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_86f17b27f15a4441).

  <a id="reading-method-capi_86f17b27f15a4441"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18071)

  multiply mat4 with vec4 (column vector) and store in dest vector

  **Call shape [`glm_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18071):**

  ```lm2
  math.linear\cglm\mat4_mulv(input_m input_v input_dest)
  ```

  **Implementation in header:** [mat4.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-399) · [LMX adapter: math.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18056)

  Source: [mat4.h:390](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-390) · [LMX adapter: math.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18056) · [mat4.h:399](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-399) · [LMX adapter: math.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18056)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1f7e6f3282d9e04c).

  <a id="reading-method-capi_1f7e6f3282d9e04c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L17920)

  multiply vector with mat4

  **Call shape [`glm_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L17920):**

  ```lm2
  math.linear\cglm\mat4_mulv3(input_m input_v input_last input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  actually the result is vec4, after multiplication the last component
  is trimmed. if you need it don't use this func.

  </details>

  **Implementation in header:** [mat4.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-504) · [LMX adapter: math.lm2:17901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17901)

  Source: [mat4.h:491](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-491) · [LMX adapter: math.lm2:17901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17901) · [mat4.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-504) · [LMX adapter: math.lm2:17901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17901)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f14fbd7287d3fe20).

  <a id="reading-method-capi_f14fbd7287d3fe20"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L17668)

  copy upper-left of mat4 to mat3

  **Call shape [`glm_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L17668):**

  ```lm2
  math.linear\cglm\mat4_pick3(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-241) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17649)

  Source: [mat4.h:233](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-233) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17649) · [mat4.h:241](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-241) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17649)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb02048ee946e482).

  <a id="reading-method-capi_cb02048ee946e482"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L17675)

  copy upper-left of mat4 to mat3 (transposed)

  **Call shape [`glm_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L17675):**

  ```lm2
  math.linear\cglm\mat4_pick3t(input_mat input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  the postfix t stands for transpose

  </details>

  **Implementation in header:** [mat4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-265) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17649)

  Source: [mat4.h:255](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-255) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17649) · [mat4.h:265](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-265) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17649)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_23e781e575437456).

  <a id="reading-method-capi_23e781e575437456"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_print`](../../docs/core_catalog/bindings/math.lm2#L16538)

  **Call shape [`glm_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L16538):**

  ```lm2
  math.linear\cglm\mat4_print(input_matrix input_ostream)
  ```

  **Implementation in header:** [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-120) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16526)

  Source: [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-120) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16526) · [io.h:120](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fio.h&lang=en#line-120) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8e6a82e30429a6be).

  <a id="reading-method-capi_8e6a82e30429a6be"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L22827)

  helper for R (row vector) * M (matrix) * C (column vector)

  **Result:** scalar value e.g. B(s)

  **Call shape [`glm_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L22827):**

  ```lm2
  math.linear\cglm\mat4_rmc(input_r input_m input_c)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  rmc stands for Row * Matrix * Column

  the result is scalar because R * M = Matrix1x4 (row vector),
  then Matrix1x4 * Vec4 (column vector) = Matrix1x1 (Scalar)

  </details>

  **Implementation in header:** [mat4.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-777) · [LMX adapter: math.lm2:22809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22809)

  Source: [mat4.h:761](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-761) · [LMX adapter: math.lm2:22809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22809) · [mat4.h:777](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-777) · [LMX adapter: math.lm2:22809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22809)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aac8747f13d29f26).

  <a id="reading-method-capi_aac8747f13d29f26"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L16590)

  scale (multiply with scalar) matrix

  **Call shape [`glm_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L16590):**

  ```lm2
  math.linear\cglm\mat4_scale(input_m input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply matrix with scalar

  </details>

  **Implementation in header:** [mat4.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-592) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16565)

  Source: [mat4.h:582](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-582) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16565) · [mat4.h:592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-592) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16565)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_1ed7b2987d645d36).

  <a id="reading-method-capi_1ed7b2987d645d36"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L16597)

  scale (multiply with scalar) matrix without simd optimization

  **Call shape [`glm_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L16597):**

  ```lm2
  math.linear\cglm\mat4_scale_p(input_m input_s)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  multiply matrix with scalar

  </details>

  **Implementation in header:** [mat4.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-575) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16565)

  Source: [mat4.h:565](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-565) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16565) · [mat4.h:575](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-575) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16565)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_cb6f2b27c119bfcb).

  <a id="reading-method-capi_cb6f2b27c119bfcb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L17625)

  swap two matrix columns

  **Call shape [`glm_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L17625):**

  ```lm2
  math.linear\cglm\mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-727) · [LMX adapter: math.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17610)

  Source: [mat4.h:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-718) · [LMX adapter: math.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17610) · [mat4.h:727](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-727) · [LMX adapter: math.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17610)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8cd39844fa2e2d4e).

  <a id="reading-method-capi_8cd39844fa2e2d4e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L17644)

  swap two matrix rows

  **Call shape [`glm_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L17644):**

  ```lm2
  math.linear\cglm\mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat4.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-743) · [LMX adapter: math.lm2:17629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17629)

  Source: [mat4.h:734](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-734) · [LMX adapter: math.lm2:17629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17629) · [mat4.h:743](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-743) · [LMX adapter: math.lm2:17629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17629)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3fc973a721fb6c5).

  <a id="reading-method-capi_f3fc973a721fb6c5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13320)

  Create mat4 matrix from texture transform parameters

  **Call shape [`glm_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13320):**

  ```lm2
  math.linear\cglm\mat4_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **Implementation in header:** [mat4.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-815) · [LMX adapter: math.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13299)

  Source: [mat4.h:803](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-803) · [LMX adapter: math.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13299) · [mat4.h:815](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-815) · [LMX adapter: math.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13299)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a2f9bb0d220c2a62).

  <a id="reading-method-capi_a2f9bb0d220c2a62"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12234)

  trace of matrix

  **Call shape [`glm_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12234):**

  ```lm2
  math.linear\cglm\mat4_trace(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sum of the elements on the main diagonal from upper left to the lower right

  </details>

  **Implementation in header:** [mat4.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-425) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12218)

  Source: [mat4.h:416](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-416) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12218) · [mat4.h:425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-425) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d07dff840ae4f726).

  <a id="reading-method-capi_d07dff840ae4f726"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12240)

  trace of matrix (rotation part)

  **Call shape [`glm_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12240):**

  ```lm2
  math.linear\cglm\mat4_trace3(input_m)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  sum of the elements on the main diagonal from upper left to the lower right

  </details>

  **Implementation in header:** [mat4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-438) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12218)

  Source: [mat4.h:429](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-429) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12218) · [mat4.h:438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-438) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12218)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b38c39ce0348e685).

  <a id="reading-method-capi_b38c39ce0348e685"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12274)

  transpose mat4 and store result in same matrix

  **Call shape [`glm_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12274):**

  ```lm2
  math.linear\cglm\mat4_transpose(input_m)
  ```

  **Implementation in header:** [mat4.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-549) · [LMX adapter: math.lm2:12264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12264)

  Source: [mat4.h:542](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-542) · [LMX adapter: math.lm2:12264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12264) · [mat4.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-549) · [LMX adapter: math.lm2:12264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12264)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efc09ea4a688b1ea).

  <a id="reading-method-capi_efc09ea4a688b1ea"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12203)

  transpose mat4 and store in dest

  **Call shape [`glm_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12203):**

  ```lm2
  math.linear\cglm\mat4_transpose_to(input_m input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  source matrix will not be transposed unless dest is m

  </details>

  **Implementation in header:** [mat4.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-521) · [LMX adapter: math.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12191)

  Source: [mat4.h:511](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-511) · [LMX adapter: math.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12191) · [mat4.h:521](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-521) · [LMX adapter: math.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12191)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0f2135b132e66b19).

  <a id="reading-method-capi_0f2135b132e66b19"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12336)

  copy all members of [mat] to [dest]

  **Call shape [`glm_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12336):**

  ```lm2
  math.linear\cglm\mat4_ucopy(input_mat input_dest)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  matrix may not be aligned, u stands for unaligned, this may be useful when
  copying a matrix from external source e.g. asset importer...

  </details>

  **Implementation in header:** [mat4.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-109) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  Source: [mat4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-98) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.h:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-109) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_efa85cefd03e3092).

  <a id="reading-method-capi_efa85cefd03e3092"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12389)

  make given matrix zero.

  **Call shape [`glm_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12389):**

  ```lm2
  math.linear\cglm\mat4_zero(input_mat)
  ```

  **Implementation in header:** [mat4.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-200) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12356)

  Source: [mat4.h:193](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-193) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12356) · [mat4.h:200](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fmat4.h&lang=en#line-200) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12356)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_12bfb98b76ecff09).

  <a id="reading-method-capi_12bfb98b76ecff09"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L19788)

  define a picking region

  **Call shape [`glm_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L19788):**

  ```lm2
  math.linear\cglm\pickmatrix(input_center input_size input_vp input_dest)
  ```

  **Implementation in header:** [project.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-149) · [LMX adapter: math.lm2:19770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19770)

  Source: [project.h:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-139) · [LMX adapter: math.lm2:19770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19770) · [project.h:149](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fproject.h&lang=en#line-149) · [LMX adapter: math.lm2:19770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19770)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_df0278646d179916).

  <a id="reading-method-capi_df0278646d179916"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12283)

  **Call shape [`glmc_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12283):**

  ```lm2
  math.linear\cglm\glmc_mat4_copy(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-19)

  Source: [mat4.h:26](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-26) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.c:19](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-19)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3213789def1336b3).

  <a id="reading-method-capi_3213789def1336b3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12345)

  **Call shape [`glmc_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12345):**

  ```lm2
  math.linear\cglm\glmc_mat4_det(input_mat)
  ```

  **C implementation:** [mat4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-127)

  Source: [mat4.h:98](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-98) · [LMX adapter: math.lm2:12340](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12340) · [mat4.c:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-127)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_bdabbf5d261364c6).

  <a id="reading-method-capi_bdabbf5d261364c6"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12365)

  **Call shape [`glmc_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L12365):**

  ```lm2
  math.linear\cglm\glmc_mat4_identity(input_mat)
  ```

  **C implementation:** [mat4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-25)

  Source: [mat4.h:30](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-30) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12356) · [mat4.c:25](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-25)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a30d7bdaa044b41).

  <a id="reading-method-capi_6a30d7bdaa044b41"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17727)

  **Call shape [`glmc_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L17727):**

  ```lm2
  math.linear\cglm\glmc_mat4_identity_array(input_mat input_count)
  ```

  **C implementation:** [mat4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-31)

  Source: [mat4.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-34) · [LMX adapter: math.lm2:17721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17721) · [mat4.c:31](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-31)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c896128b3ac1588).

  <a id="reading-method-capi_2c896128b3ac1588"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L15926)

  **Call shape [`glmc_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L15926):**

  ```lm2
  math.linear\cglm\glmc_mat4_ins3(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-55)

  Source: [mat4.h:50](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-50) · [LMX adapter: math.lm2:15920](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-15920) · [mat4.c:55](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-55)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d96d2043e94ead5b).

  <a id="reading-method-capi_d96d2043e94ead5b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12289)

  **Call shape [`glmc_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12289):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-133)

  Source: [mat4.h:102](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-102) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.c:133](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-133)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a73f0eddbc6b3015).

  <a id="reading-method-capi_a73f0eddbc6b3015"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12295)

  **Call shape [`glmc_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12295):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv_fast(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-145)

  Source: [mat4.h:110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-110) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.c:145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-145)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_80c9827f779ecbd5).

  <a id="reading-method-capi_80c9827f779ecbd5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L12301)

  **Call shape [`glmc_mat4_inv_precise`](../../docs/core_catalog/bindings/math.lm2#L12301):**

  ```lm2
  math.linear\cglm\glmc_mat4_inv_precise(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:139](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-139)

  Source: [mat4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-106) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.h:106](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-106) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b82f9a839cc2f52a).

  <a id="reading-method-capi_b82f9a839cc2f52a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L12918)

  **Call shape [`glmc_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L12918):**

  ```lm2
  math.linear\cglm\glmc_mat4_make(input_src input_dest)
  ```

  **C implementation:** [mat4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-169)

  Source: [mat4.h:126](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-126) · [LMX adapter: math.lm2:12912](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12912) · [mat4.c:169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-169)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6498661a64de2cfe).

  <a id="reading-method-capi_6498661a64de2cfe"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12148)

  **Call shape [`glmc_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12148):**

  ```lm2
  math.linear\cglm\glmc_mat4_mul(input_m1 input_m2 input_dest)
  ```

  **C implementation:** [mat4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-61)

  Source: [mat4.h:54](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-54) · [LMX adapter: math.lm2:12142](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12142) · [mat4.c:61](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-61)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9a2f5f2d3ef418d1).

  <a id="reading-method-capi_9a2f5f2d3ef418d1"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L17708)

  **Call shape [`glmc_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L17708):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulN(input_matrices input_len input_dest)
  ```

  **C implementation:** [mat4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-67)

  Source: [mat4.h:58](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-58) · [LMX adapter: math.lm2:17700](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17700) · [mat4.c:67](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-67)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_4cacc0a6447e835d).

  <a id="reading-method-capi_4cacc0a6447e835d"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18063)

  **Call shape [`glmc_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18063):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulv(input_m input_v input_dest)
  ```

  **C implementation:** [mat4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-73)

  Source: [mat4.h:62](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-62) · [LMX adapter: math.lm2:18056](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18056) · [mat4.c:73](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-73)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_db52befa28de7620).

  <a id="reading-method-capi_db52befa28de7620"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L17911)

  **Call shape [`glmc_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L17911):**

  ```lm2
  math.linear\cglm\glmc_mat4_mulv3(input_m input_v input_last input_dest)
  ```

  **C implementation:** [mat4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-79)

  Source: [mat4.h:66](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-66) · [LMX adapter: math.lm2:17901](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17901) · [mat4.c:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-79)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d682f19e481a33ca).

  <a id="reading-method-capi_d682f19e481a33ca"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L17655)

  **Call shape [`glmc_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L17655):**

  ```lm2
  math.linear\cglm\glmc_mat4_pick3(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-43)

  Source: [mat4.h:42](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-42) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17649) · [mat4.c:43](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-43)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a5699a557d462ccc).

  <a id="reading-method-capi_a5699a557d462ccc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L17661)

  **Call shape [`glmc_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L17661):**

  ```lm2
  math.linear\cglm\glmc_mat4_pick3t(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-49)

  Source: [mat4.h:46](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-46) · [LMX adapter: math.lm2:17649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17649) · [mat4.c:49](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-49)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3efd4daa396ab53).

  <a id="reading-method-capi_f3efd4daa396ab53"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L16532)

  **Call shape [`glmc_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L16532):**

  ```lm2
  math.linear\cglm\glmc_mat4_print(input_matrix input_ostream)
  ```

  **C implementation:** [io.c:15](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fio.c&lang=en#line-15)

  Source: [io.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-20) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16526) · [io.h:20](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fio.h&lang=en#line-20) · [LMX adapter: math.lm2:16526](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16526)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_40a4b9ff625188bc).

  <a id="reading-method-capi_40a4b9ff625188bc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L22818)

  **Call shape [`glmc_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L22818):**

  ```lm2
  math.linear\cglm\glmc_mat4_rmc(input_r input_m input_c)
  ```

  **C implementation:** [mat4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-163)

  Source: [mat4.h:122](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-122) · [LMX adapter: math.lm2:22809](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-22809) · [mat4.c:163](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-163)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a10cc9eb078f1c4e).

  <a id="reading-method-capi_a10cc9eb078f1c4e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L16571)

  **Call shape [`glmc_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L16571):**

  ```lm2
  math.linear\cglm\glmc_mat4_scale(input_m input_s)
  ```

  **C implementation:** [mat4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-121)

  Source: [mat4.h:94](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-94) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16565) · [mat4.c:121](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-121)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_428e2320b986de07).

  <a id="reading-method-capi_428e2320b986de07"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L16577)

  **Call shape [`glmc_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L16577):**

  ```lm2
  math.linear\cglm\glmc_mat4_scale_p(input_m input_s)
  ```

  **C implementation:** [mat4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-115)

  Source: [mat4.h:90](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-90) · [LMX adapter: math.lm2:16565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16565) · [mat4.c:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-115)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aa6bdb924b2f1511).

  <a id="reading-method-capi_aa6bdb924b2f1511"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L17617)

  **Call shape [`glmc_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L17617):**

  ```lm2
  math.linear\cglm\glmc_mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **C implementation:** [mat4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-151)

  Source: [mat4.h:114](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-114) · [LMX adapter: math.lm2:17610](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17610) · [mat4.c:151](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-151)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_33321eeebb3119f4).

  <a id="reading-method-capi_33321eeebb3119f4"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L17636)

  **Call shape [`glmc_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L17636):**

  ```lm2
  math.linear\cglm\glmc_mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **C implementation:** [mat4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-157)

  Source: [mat4.h:118](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-118) · [LMX adapter: math.lm2:17629](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-17629) · [mat4.c:157](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-157)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_d8acca9b7a7a1e82).

  <a id="reading-method-capi_d8acca9b7a7a1e82"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13309)

  **Call shape [`glmc_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L13309):**

  ```lm2
  math.linear\cglm\glmc_mat4_textrans(input_sx input_sy input_rot input_tx input_ty input_dest)
  ```

  **C implementation:** [mat4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-175)

  Source: [mat4.h:130](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-130) · [LMX adapter: math.lm2:13299](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-13299) · [mat4.c:175](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-175)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f3047d557bed9743).

  <a id="reading-method-capi_f3047d557bed9743"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12223)

  **Call shape [`glmc_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12223):**

  ```lm2
  math.linear\cglm\glmc_mat4_trace(input_m)
  ```

  **C implementation:** [mat4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-85)

  Source: [mat4.h:70](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-70) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12218) · [mat4.c:85](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-85)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_aedf7fd8481f08bb).

  <a id="reading-method-capi_aedf7fd8481f08bb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12228)

  **Call shape [`glmc_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12228):**

  ```lm2
  math.linear\cglm\glmc_mat4_trace3(input_m)
  ```

  **C implementation:** [mat4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-91)

  Source: [mat4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-74) · [LMX adapter: math.lm2:12218](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12218) · [mat4.c:91](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-91)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_90d3ea895843d49a).

  <a id="reading-method-capi_90d3ea895843d49a"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12268)

  **Call shape [`glmc_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12268):**

  ```lm2
  math.linear\cglm\glmc_mat4_transpose(input_m)
  ```

  **C implementation:** [mat4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-109)

  Source: [mat4.h:86](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-86) · [LMX adapter: math.lm2:12264](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12264) · [mat4.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-109)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6ab2824c086d3789).

  <a id="reading-method-capi_6ab2824c086d3789"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12196)

  **Call shape [`glmc_mat4_transpose_to`](../../docs/core_catalog/bindings/math.lm2#L12196):**

  ```lm2
  math.linear\cglm\glmc_mat4_transpose_to(input_m input_dest)
  ```

  **C implementation:** [mat4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-103)

  Source: [mat4.h:82](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-82) · [LMX adapter: math.lm2:12191](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12191) · [mat4.c:103](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-103)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_9eeb2a24b86b8ffb).

  <a id="reading-method-capi_9eeb2a24b86b8ffb"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12308)

  DEPRECATED! use _copy, _ucopy versions

  **Call shape [`glmc_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12308):**

  ```lm2
  math.linear\cglm\glmc_mat4_ucopy(input_mat input_dest)
  ```

  **C implementation:** [mat4.c:13](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-13)

  Source: [mat4.h:16](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-16) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278) · [mat4.h:22](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-22) · [LMX adapter: math.lm2:12278](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12278)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_8d2de2f948e8e56c).

  <a id="reading-method-capi_8d2de2f948e8e56c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12370)

  **Call shape [`glmc_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L12370):**

  ```lm2
  math.linear\cglm\glmc_mat4_zero(input_mat)
  ```

  **C implementation:** [mat4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-37)

  Source: [mat4.h:38](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fmat4.h&lang=en#line-38) · [LMX adapter: math.lm2:12356](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12356) · [mat4.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fmat4.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_01c42f042c6e41b3).

  <a id="reading-method-capi_01c42f042c6e41b3"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L19779)

  **Call shape [`glmc_pickmatrix`](../../docs/core_catalog/bindings/math.lm2#L19779):**

  ```lm2
  math.linear\cglm\glmc_pickmatrix(input_center input_size input_vp input_dest)
  ```

  **C implementation:** [project.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-37)

  Source: [project.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fcall%2Fproject.h&lang=en#line-34) · [LMX adapter: math.lm2:19770](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-19770) · [project.c:37](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Fsrc%2Fproject.c&lang=en#line-37)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_249d66d86f0357b2).

  <a id="reading-method-capi_249d66d86f0357b2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L8656)

  **Call shape [`glms_mat4_`](../../docs/core_catalog/bindings/math.lm2#L8656):**

  ```lm2
  math.linear\cglm\glms_mat4_(input_arg1)
  ```

  <details>
  <summary>Implementation in header — source variants (27)</summary>

  - [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-115) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-79) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-93) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-115) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-131) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-147) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-161) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-177) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-192) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-213) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-240) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-260) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-275) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-288) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:300](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-300) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-316) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-330) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-346) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-362) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-376) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-388) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-408) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-424) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-439) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-460) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-472) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)
  - [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-490) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)

  </details>

  Source: [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-115) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649) · [applesimd.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fapplesimd.h&lang=en#line-115) · [LMX adapter: math.lm2:8649](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8649)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_895e1970b4127dfc).

  <a id="reading-method-capi_895e1970b4127dfc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12611)

  **Call shape [`glms_mat4_copy`](../../docs/core_catalog/bindings/math.lm2#L12611):**

  ```lm2
  math.linear\cglm\glms_mat4_copy(input_mat)
  ```

  **Implementation in header:** [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-93) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606)

  Source: [mat4.h:93](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-93) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606) · [mat4.h:88](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-88) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_120c9b077cc7a096).

  <a id="reading-method-capi_120c9b077cc7a096"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12635)

  **Call shape [`glms_mat4_det`](../../docs/core_catalog/bindings/math.lm2#L12635):**

  ```lm2
  math.linear\cglm\glms_mat4_det(input_mat)
  ```

  **Implementation in header:** [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-376) · [LMX adapter: math.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12630)

  Source: [mat4.h:376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-376) · [LMX adapter: math.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12630) · [mat4.h:370](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-370) · [LMX adapter: math.lm2:12630](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12630)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_297fca80c2e428b8).

  <a id="reading-method-capi_297fca80c2e428b8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L23886)

  **Call shape [`glms_mat4_identity`](../../docs/core_catalog/bindings/math.lm2#L23886):**

  ```lm2
  math.linear\cglm\glms_mat4_identity()
  ```

  **Implementation in header:** [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-115) · [LMX adapter: math.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23881)

  Source: [mat4.h:115](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-115) · [LMX adapter: math.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23881)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b2cdb806c8a617b5).

  <a id="reading-method-capi_b2cdb806c8a617b5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18894)

  **Call shape [`glms_mat4_identity_array`](../../docs/core_catalog/bindings/math.lm2#L18894):**

  ```lm2
  math.linear\cglm\glms_mat4_identity_array(input_mat input_count)
  ```

  **Implementation in header:** [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-131) · [LMX adapter: math.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18887)

  Source: [mat4.h:131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-131) · [LMX adapter: math.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18887) · [mat4.h:127](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-127) · [LMX adapter: math.lm2:18887](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18887)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72d717c85b91e357).

  <a id="reading-method-capi_72d717c85b91e357"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16232)

  **Call shape [`glms_mat4_ins3`](../../docs/core_catalog/bindings/math.lm2#L16232):**

  ```lm2
  math.linear\cglm\glms_mat4_ins3(input_mat input_dest)
  ```

  **Implementation in header:** [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-192) · [LMX adapter: math.lm2:16223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16223)

  Source: [mat4.h:192](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-192) · [LMX adapter: math.lm2:16223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16223) · [mat4.h:187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-187) · [LMX adapter: math.lm2:16223](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-16223)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e8ebf636080c57cc).

  <a id="reading-method-capi_e8ebf636080c57cc"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12616)

  **Call shape [`glms_mat4_inv`](../../docs/core_catalog/bindings/math.lm2#L12616):**

  ```lm2
  math.linear\cglm\glms_mat4_inv(input_mat)
  ```

  **Implementation in header:** [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-388) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606)

  Source: [mat4.h:388](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-388) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606) · [mat4.h:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-383) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_96bdb9c393e6d4db).

  <a id="reading-method-capi_96bdb9c393e6d4db"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12621)

  **Call shape [`glms_mat4_inv_fast`](../../docs/core_catalog/bindings/math.lm2#L12621):**

  ```lm2
  math.linear\cglm\glms_mat4_inv_fast(input_mat)
  ```

  **Implementation in header:** [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-408) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606)

  Source: [mat4.h:408](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-408) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606) · [mat4.h:403](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-403) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e7375195aa6bea46).

  <a id="reading-method-capi_e7375195aa6bea46"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L8727)

  **Call shape [`glms_mat4_make`](../../docs/core_catalog/bindings/math.lm2#L8727):**

  ```lm2
  math.linear\cglm\glms_mat4_make(input_src)
  ```

  **Implementation in header:** [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-472) · [LMX adapter: math.lm2:8721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8721)

  Source: [mat4.h:472](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-472) · [LMX adapter: math.lm2:8721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8721) · [mat4.h:467](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-467) · [LMX adapter: math.lm2:8721](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-8721)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_2c29bd63e98c87a5).

  <a id="reading-method-capi_2c29bd63e98c87a5"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12534)

  **Call shape [`glms_mat4_mul`](../../docs/core_catalog/bindings/math.lm2#L12534):**

  ```lm2
  math.linear\cglm\glms_mat4_mul(input_m1 input_m2)
  ```

  **Implementation in header:** [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-213) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12528)

  Source: [mat4.h:213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-213) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12528) · [mat4.h:207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-207) · [LMX adapter: math.lm2:12528](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12528)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_0443a9e23c4f96b0).

  <a id="reading-method-capi_0443a9e23c4f96b0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18882)

  **Call shape [`glms_mat4_mulN`](../../docs/core_catalog/bindings/math.lm2#L18882):**

  ```lm2
  math.linear\cglm\glms_mat4_mulN(input_matrices input_len)
  ```

  **Implementation in header:** [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-240) · [LMX adapter: math.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18874)

  Source: [mat4.h:240](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-240) · [LMX adapter: math.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18874) · [mat4.h:235](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-235) · [LMX adapter: math.lm2:18874](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18874)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_815a05a8d935e49f).

  <a id="reading-method-capi_815a05a8d935e49f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18993)

  **Call shape [`glms_mat4_mulv`](../../docs/core_catalog/bindings/math.lm2#L18993):**

  ```lm2
  math.linear\cglm\glms_mat4_mulv(input_m input_v)
  ```

  **Implementation in header:** [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-260) · [LMX adapter: math.lm2:18985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18985)

  Source: [mat4.h:260](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-260) · [LMX adapter: math.lm2:18985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18985) · [mat4.h:254](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-254) · [LMX adapter: math.lm2:18985](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18985)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b431a7ae01ffc8a2).

  <a id="reading-method-capi_b431a7ae01ffc8a2"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L18952)

  **Call shape [`glms_mat4_mulv3`](../../docs/core_catalog/bindings/math.lm2#L18952):**

  ```lm2
  math.linear\cglm\glms_mat4_mulv3(input_m input_v input_last)
  ```

  **Implementation in header:** [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-316) · [LMX adapter: math.lm2:18940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18940)

  Source: [mat4.h:316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-316) · [LMX adapter: math.lm2:18940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18940) · [mat4.h:311](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-311) · [LMX adapter: math.lm2:18940](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18940)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_652925a7498585a0).

  <a id="reading-method-capi_652925a7498585a0"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L12644)

  **Call shape [`glms_mat4_pick3`](../../docs/core_catalog/bindings/math.lm2#L12644):**

  ```lm2
  math.linear\cglm\glms_mat4_pick3(input_mat)
  ```

  **Implementation in header:** [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-161) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12639)

  Source: [mat4.h:161](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-161) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12639) · [mat4.h:156](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-156) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12639)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ed352ec5fa8723dd).

  <a id="reading-method-capi_ed352ec5fa8723dd"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L12649)

  **Call shape [`glms_mat4_pick3t`](../../docs/core_catalog/bindings/math.lm2#L12649):**

  ```lm2
  math.linear\cglm\glms_mat4_pick3t(input_mat)
  ```

  **Implementation in header:** [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-177) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12639)

  Source: [mat4.h:177](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-177) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12639) · [mat4.h:172](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-172) · [LMX adapter: math.lm2:12639](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12639)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_b829653aab7cb700).

  <a id="reading-method-capi_b829653aab7cb700"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L18166)

  Functions: CGLM_INLINE void glms_mat4_print(mat4s matrix, FILE *ostream); CGLM_INLINE void glms_mat3_print(mat3s matrix, FILE *ostream); CGLM_INLINE void glms_vec4_print(vec4s vec, FILE *ostream); CGLM_INLINE void glms_ivec4_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec3_print(vec3s vec, FILE *ostream); CGLM_INLINE void glms_ivec3_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec2_print(vec2s vec, FILE *ostream); CGLM_INLINE void glms_ivec2_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_versor_print(versor vec, FILE *ostream); CGLM_INLINE void glms_aabb_print(vec3s bbox[2], const char *tag, FILE *ostream);

  **Call shape [`glms_mat4_print`](../../docs/core_catalog/bindings/math.lm2#L18166):**

  ```lm2
  math.linear\cglm\glms_mat4_print(input_matrix input_ostream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Functions: CGLM_INLINE void glms_mat4_print(mat4s matrix, FILE *ostream); CGLM_INLINE void glms_mat3_print(mat3s matrix, FILE *ostream); CGLM_INLINE void glms_vec4_print(vec4s vec, FILE *ostream); CGLM_INLINE void glms_ivec4_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec3_print(vec3s vec, FILE *ostream); CGLM_INLINE void glms_ivec3_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_vec2_print(vec2s vec, FILE *ostream); CGLM_INLINE void glms_ivec2_print(ivec3s vec, FILE *ostream); CGLM_INLINE void glms_versor_print(versor vec, FILE *ostream); CGLM_INLINE void glms_aabb_print(vec3s bbox[2], const char *tag, FILE *ostream);

  </details>

  **Implementation in header:** [io.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-34) · [LMX adapter: math.lm2:18156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18156)

  Source: [io.h:8](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-8) · [LMX adapter: math.lm2:18156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18156) · [io.h:34](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fio.h&lang=en#line-34) · [LMX adapter: math.lm2:18156](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18156)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_ad4888263904b46e).

  <a id="reading-method-capi_ad4888263904b46e"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23267)

  **Call shape [`glms_mat4_rmc`](../../docs/core_catalog/bindings/math.lm2#L23267):**

  ```lm2
  math.linear\cglm\glms_mat4_rmc(input_r input_m input_c)
  ```

  **Implementation in header:** [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-460) · [LMX adapter: math.lm2:23258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23258)

  Source: [mat4.h:460](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-460) · [LMX adapter: math.lm2:23258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23258) · [mat4.h:454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-454) · [LMX adapter: math.lm2:23258](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23258)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_67db02e1e1ebb798).

  <a id="reading-method-capi_67db02e1e1ebb798"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L18231)

  **Call shape [`glms_mat4_scale`](../../docs/core_catalog/bindings/math.lm2#L18231):**

  ```lm2
  math.linear\cglm\glms_mat4_scale(input_m input_s)
  ```

  **Implementation in header:** [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-362) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18224)

  Source: [mat4.h:362](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-362) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18224) · [mat4.h:356](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-356) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18224)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_749d9187635cb702).

  <a id="reading-method-capi_749d9187635cb702"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L18237)

  **Call shape [`glms_mat4_scale_p`](../../docs/core_catalog/bindings/math.lm2#L18237):**

  ```lm2
  math.linear\cglm\glms_mat4_scale_p(input_m input_s)
  ```

  **Implementation in header:** [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-346) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18224)

  Source: [mat4.h:346](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-346) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18224) · [mat4.h:340](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-340) · [LMX adapter: math.lm2:18224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18224)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_a7c6138f7a86567f).

  <a id="reading-method-capi_a7c6138f7a86567f"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L18841)

  **Call shape [`glms_mat4_swap_col`](../../docs/core_catalog/bindings/math.lm2#L18841):**

  ```lm2
  math.linear\cglm\glms_mat4_swap_col(input_mat input_col1 input_col2)
  ```

  **Implementation in header:** [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-424) · [LMX adapter: math.lm2:18831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18831)

  Source: [mat4.h:424](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-424) · [LMX adapter: math.lm2:18831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18831) · [mat4.h:418](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-418) · [LMX adapter: math.lm2:18831](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18831)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_fe55c4653a45c443).

  <a id="reading-method-capi_fe55c4653a45c443"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L18855)

  **Call shape [`glms_mat4_swap_row`](../../docs/core_catalog/bindings/math.lm2#L18855):**

  ```lm2
  math.linear\cglm\glms_mat4_swap_row(input_mat input_row1 input_row2)
  ```

  **Implementation in header:** [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-439) · [LMX adapter: math.lm2:18845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18845)

  Source: [mat4.h:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-439) · [LMX adapter: math.lm2:18845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18845) · [mat4.h:432](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-432) · [LMX adapter: math.lm2:18845](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-18845)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_72e29cba8eed1c2b).

  <a id="reading-method-capi_72e29cba8eed1c2b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L9377)

  **Call shape [`glms_mat4_textrans`](../../docs/core_catalog/bindings/math.lm2#L9377):**

  ```lm2
  math.linear\cglm\glms_mat4_textrans(input_sx input_sy input_rot input_tx input_ty)
  ```

  **Implementation in header:** [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-490) · [LMX adapter: math.lm2:9363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9363)

  Source: [mat4.h:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-490) · [LMX adapter: math.lm2:9363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9363) · [mat4.h:483](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-483) · [LMX adapter: math.lm2:9363](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-9363)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_f6142efb7075361c).

  <a id="reading-method-capi_f6142efb7075361c"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12570)

  **Call shape [`glms_mat4_trace`](../../docs/core_catalog/bindings/math.lm2#L12570):**

  ```lm2
  math.linear\cglm\glms_mat4_trace(input_m)
  ```

  **Implementation in header:** [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-275) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12565)

  Source: [mat4.h:275](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-275) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12565) · [mat4.h:271](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-271) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12565)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_93126aa0c10451a8).

  <a id="reading-method-capi_93126aa0c10451a8"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12575)

  **Call shape [`glms_mat4_trace3`](../../docs/core_catalog/bindings/math.lm2#L12575):**

  ```lm2
  math.linear\cglm\glms_mat4_trace3(input_m)
  ```

  **Implementation in header:** [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-288) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12565)

  Source: [mat4.h:288](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-288) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12565) · [mat4.h:284](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-284) · [LMX adapter: math.lm2:12565](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12565)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_6a7231b863ac1f01).

  <a id="reading-method-capi_6a7231b863ac1f01"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12524)

  **Call shape [`glms_mat4_transpose`](../../docs/core_catalog/bindings/math.lm2#L12524):**

  ```lm2
  math.linear\cglm\glms_mat4_transpose(input_m)
  ```

  **Implementation in header:** [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-330) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12512)

  Source: [mat4.h:330](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-330) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12512) · [mat4.h:325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-325) · [LMX adapter: math.lm2:12512](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12512)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_04c4444955d0a31b).

  <a id="reading-method-capi_04c4444955d0a31b"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12626)

  **Call shape [`glms_mat4_ucopy`](../../docs/core_catalog/bindings/math.lm2#L12626):**

  ```lm2
  math.linear\cglm\glms_mat4_ucopy(input_mat)
  ```

  **Implementation in header:** [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-79) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606)

  Source: [mat4.h:79](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-79) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606) · [mat4.h:74](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-74) · [LMX adapter: math.lm2:12606](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-12606)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_3a6e8840ba194874).

  <a id="reading-method-capi_3a6e8840ba194874"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

- [`math.linear\glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L23891)

  **Call shape [`glms_mat4_zero`](../../docs/core_catalog/bindings/math.lm2#L23891):**

  ```lm2
  math.linear\cglm\glms_mat4_zero()
  ```

  **Implementation in header:** [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-147) · [LMX adapter: math.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23881)

  Source: [mat4.h:147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fcglm%2Finclude%2Fcglm%2Fstruct%2Fmat4.h&lang=en#line-147) · [LMX adapter: math.lm2:23881](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Fmath.lm2&lang=en#line-23881)

  [Full method reference](../../docs/core_catalog/bindings/help/extras_cglm.md#method-capi_e5e18573c5fc1593).

  <a id="reading-method-capi_e5e18573c5fc1593"></a>

  [Explore: How vectors, matrices and scene files describe objects in space](../read.html?doc=html/reading/vectors-transforms.en.md&lang=en)

[All operator groups](../operators.en.md) · [Linear algebra](math-linear.en.md)
